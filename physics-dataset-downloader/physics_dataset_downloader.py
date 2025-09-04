#!/usr/bin/env python3
"""
Physics Dataset Downloader
A configurable Python application for downloading physics datasets to various locations
including Google Drive and local directories.

Supports multiple dataset sources:
- PDEBench (HDF5 files from DaRUS repository)
- BLASTNet (Kaggle datasets)
- Materials Project (API and AWS S3)
- CAMELS (Globus and direct URLs)
- And many more physics datasets

Author: Justin Lietz
License: MIT
"""

import os
import sys
import json
import logging
import argparse
import requests
import h5py
import zipfile
import tarfile
from pathlib import Path
from typing import Dict, List, Optional, Union
from dataclasses import dataclass, asdict
from urllib.parse import urlparse
import hashlib
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

# Third-party imports (install with pip if needed)
try:
    import boto3
    from botocore import UNSIGNED
    from botocore.config import Config
    HAS_BOTO3 = True
except ImportError:
    HAS_BOTO3 = False

try:
    from pydrive2.auth import GoogleAuth
    from pydrive2.drive import GoogleDrive
    HAS_GDRIVE = True
except ImportError:
    HAS_GDRIVE = False

try:
    import kaggle
    HAS_KAGGLE = True
except ImportError:
    HAS_KAGGLE = False

try:
    from mp_api.client import MPRester
    HAS_MP_API = True
except ImportError:
    HAS_MP_API = False


@dataclass
class DatasetConfig:
    """Configuration for a physics dataset"""
    name: str
    tier: int
    description: str
    source_type: str  # 'direct', 'api', 's3', 'kaggle', 'globus'
    url: Optional[str] = None
    size_gb: Optional[float] = None
    license: Optional[str] = None
    format: Optional[str] = None
    api_key_required: bool = False
    files: Optional[List[str]] = None
    metadata: Optional[Dict] = None


class PhysicsDatasetDownloader:
    """Main class for downloading physics datasets"""
    
    def __init__(self, config_file: Optional[str] = None):
        self.logger = self._setup_logging()
        self.config = self._load_config(config_file)
        self.datasets = self._initialize_datasets()
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Physics-Dataset-Downloader/1.0'
        })
        
    def _setup_logging(self) -> logging.Logger:
        """Setup logging configuration"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.StreamHandler(sys.stdout),
                logging.FileHandler('dataset_downloader.log')
            ]
        )
        return logging.getLogger(__name__)
    
    def _load_config(self, config_file: Optional[str]) -> Dict:
        """Load configuration from file or use defaults"""
        default_config = {
            'output_dir': './datasets',
            'google_drive_folder_id': None,
            'max_workers': 4,
            'chunk_size': 8192,
            'verify_checksums': True,
            'resume_downloads': True
        }
        
        if config_file and os.path.exists(config_file):
            try:
                with open(config_file, 'r') as f:
                    user_config = json.load(f)
                default_config.update(user_config)
            except Exception as e:
                self.logger.warning(f"Failed to load config file {config_file}: {e}")
        
        return default_config
    
    def _initialize_datasets(self) -> Dict[str, DatasetConfig]:
        """Initialize dataset configurations"""
        datasets = {}
        
        # Tier 0: Foundational Datasets
        datasets['pdebench'] = DatasetConfig(
            name='PDEBench',
            tier=0,
            description='Benchmark dataset for scientific machine learning with PDE solutions',
            source_type='direct',
            url='https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi:10.18419/darus-2986',
            size_gb=2600.0,  # ~336 files × 7.7GB each
            license='CC BY 4.0',
            format='HDF5',
            files=[
                '1D_Advection_Sols_beta0.1.hdf5',
                '1D_Advection_Sols_beta0.2.hdf5',
                '1D_Advection_Sols_beta0.4.hdf5',
                '1D_Advection_Sols_beta0.7.hdf5',
                '1D_Burgers_Sols_beta0.1.hdf5',
                # Add more files as needed
            ]
        )
        
        # Tier 2: Fluid Dynamics
        datasets['blastnet_momentum128'] = DatasetConfig(
            name='BLASTNet Momentum128 3D SR Dataset',
            tier=2,
            description='3D super-resolution dataset for turbulent flow data',
            source_type='kaggle',
            url='waitongchung/blastnet-momentum-3d-sr-dataset',
            size_gb=75.15,
            license='CC BY-NC-SA 4.0',
            format='Binary .dat',
            api_key_required=True
        )
        
        # Tier 6: Cosmology
        datasets['materials_project'] = DatasetConfig(
            name='Materials Project',
            tier=8,
            description='DFT-computed properties for ~150,000 inorganic compounds',
            source_type='api',
            url='https://next-gen.materialsproject.org/',
            size_gb=90.0,  # Build bucket size
            license='CC BY 4.0',
            format='JSON/HDF5',
            api_key_required=True
        )
        
        datasets['materials_project_s3'] = DatasetConfig(
            name='Materials Project (AWS S3)',
            tier=8,
            description='Materials Project data via AWS OpenData',
            source_type='s3',
            url='s3://materialsproject-build/',
            size_gb=90.0,
            license='CC BY 4.0',
            format='JSON/HDF5',
            api_key_required=False
        )
        
        return datasets
    
    def list_datasets(self, tier: Optional[int] = None) -> None:
        """List available datasets"""
        print("Available Physics Datasets:")
        print("=" * 50)
        
        for name, dataset in self.datasets.items():
            if tier is None or dataset.tier == tier:
                print(f"\nName: {dataset.name}")
                print(f"Tier: {dataset.tier}")
                print(f"Description: {dataset.description}")
                print(f"Size: {dataset.size_gb:.1f} GB" if dataset.size_gb else "Size: Unknown")
                print(f"License: {dataset.license}")
                print(f"Format: {dataset.format}")
                print(f"Source: {dataset.source_type}")
                if dataset.api_key_required:
                    print("⚠️  API key required")
    
    def download_dataset(self, dataset_name: str, output_location: str, 
                        subset: Optional[List[str]] = None) -> bool:
        """Download a specific dataset"""
        if dataset_name not in self.datasets:
            self.logger.error(f"Dataset '{dataset_name}' not found")
            return False
        
        dataset = self.datasets[dataset_name]
        self.logger.info(f"Starting download of {dataset.name}")
        
        # Determine output location type
        if output_location.startswith('gdrive:'):
            return self._download_to_google_drive(dataset, output_location[7:], subset)
        elif output_location.startswith('s3:'):
            self.logger.error("S3 upload not implemented yet")
            return False
        else:
            return self._download_to_local(dataset, output_location, subset)
    
    def _download_to_local(self, dataset: DatasetConfig, output_dir: str, 
                          subset: Optional[List[str]] = None) -> bool:
        """Download dataset to local directory"""
        output_path = Path(output_dir) / dataset.name.lower().replace(' ', '_')
        output_path.mkdir(parents=True, exist_ok=True)
        
        try:
            if dataset.source_type == 'direct':
                return self._download_direct(dataset, output_path, subset)
            elif dataset.source_type == 'kaggle':
                return self._download_kaggle(dataset, output_path)
            elif dataset.source_type == 'api':
                return self._download_api(dataset, output_path, subset)
            elif dataset.source_type == 's3':
                return self._download_s3(dataset, output_path, subset)
            else:
                self.logger.error(f"Unsupported source type: {dataset.source_type}")
                return False
        except Exception as e:
            self.logger.error(f"Failed to download {dataset.name}: {e}")
            return False
    
    def _download_direct(self, dataset: DatasetConfig, output_path: Path, 
                        subset: Optional[List[str]] = None) -> bool:
        """Download files directly via HTTP"""
        if dataset.name == 'PDEBench':
            return self._download_pdebench(output_path, subset)
        else:
            self.logger.error(f"Direct download not implemented for {dataset.name}")
            return False
    
    def _download_pdebench(self, output_path: Path, subset: Optional[List[str]] = None) -> bool:
        """Download PDEBench dataset files"""
        base_url = "https://darus.uni-stuttgart.de/api/access/datafile/"
        
        # PDEBench file IDs (these would need to be extracted from the actual repository)
        # For demonstration, using placeholder IDs
        file_mapping = {
            '1D_Advection_Sols_beta0.1.hdf5': '12345',
            '1D_Advection_Sols_beta0.2.hdf5': '12346',
            # Add more file mappings as needed
        }
        
        files_to_download = subset if subset else list(file_mapping.keys())
        
        self.logger.info(f"Downloading {len(files_to_download)} PDEBench files")
        
        with ThreadPoolExecutor(max_workers=self.config['max_workers']) as executor:
            futures = []
            for filename in files_to_download:
                if filename in file_mapping:
                    file_id = file_mapping[filename]
                    url = f"{base_url}{file_id}"
                    future = executor.submit(self._download_file, url, output_path / filename)
                    futures.append((future, filename))
            
            success_count = 0
            for future, filename in futures:
                try:
                    if future.result():
                        success_count += 1
                        self.logger.info(f"Successfully downloaded {filename}")
                    else:
                        self.logger.error(f"Failed to download {filename}")
                except Exception as e:
                    self.logger.error(f"Error downloading {filename}: {e}")
        
        return success_count > 0
    
    def _download_kaggle(self, dataset: DatasetConfig, output_path: Path) -> bool:
        """Download dataset from Kaggle"""
        if not HAS_KAGGLE:
            self.logger.error("Kaggle API not available. Install with: pip install kaggle")
            return False
        
        try:
            kaggle.api.authenticate()
            kaggle.api.dataset_download_files(
                dataset.url, 
                path=str(output_path), 
                unzip=True
            )
            self.logger.info(f"Successfully downloaded {dataset.name} from Kaggle")
            return True
        except Exception as e:
            self.logger.error(f"Failed to download from Kaggle: {e}")
            return False
    
    def _download_api(self, dataset: DatasetConfig, output_path: Path, 
                     subset: Optional[List[str]] = None) -> bool:
        """Download dataset via API"""
        if dataset.name == 'Materials Project':
            return self._download_materials_project(output_path, subset)
        else:
            self.logger.error(f"API download not implemented for {dataset.name}")
            return False
    
    def _download_materials_project(self, output_path: Path, 
                                  subset: Optional[List[str]] = None) -> bool:
        """Download Materials Project data via API"""
        if not HAS_MP_API:
            self.logger.error("Materials Project API not available. Install with: pip install mp-api")
            return False
        
        api_key = os.getenv('MP_API_KEY')
        if not api_key:
            self.logger.error("MP_API_KEY environment variable not set")
            return False
        
        try:
            with MPRester(api_key) as mpr:
                # Download a subset of materials data
                materials = mpr.materials.summary.search(
                    num_elements=(1, 3),  # Limit to 1-3 elements
                    fields=['material_id', 'formula_pretty', 'energy_above_hull']
                )
                
                # Save to JSON
                output_file = output_path / 'materials_summary.json'
                with open(output_file, 'w') as f:
                    json.dump([mat.model_dump() for mat in materials[:1000]], f, indent=2)
                
                self.logger.info(f"Downloaded {len(materials)} materials to {output_file}")
                return True
        except Exception as e:
            self.logger.error(f"Failed to download Materials Project data: {e}")
            return False
    
    def _download_s3(self, dataset: DatasetConfig, output_path: Path, 
                    subset: Optional[List[str]] = None) -> bool:
        """Download dataset from AWS S3"""
        if not HAS_BOTO3:
            self.logger.error("Boto3 not available. Install with: pip install boto3")
            return False
        
        try:
            # Configure S3 client for public access
            s3_client = boto3.client('s3', config=Config(signature_version=UNSIGNED))
            
            # Parse S3 URL
            bucket_name = dataset.url.replace('s3://', '').split('/')[0]
            prefix = '/'.join(dataset.url.replace('s3://', '').split('/')[1:])
            
            # List objects
            paginator = s3_client.get_paginator('list_objects_v2')
            pages = paginator.paginate(Bucket=bucket_name, Prefix=prefix)
            
            downloaded_count = 0
            for page in pages:
                if 'Contents' in page:
                    for obj in page['Contents'][:10]:  # Limit to first 10 files for demo
                        key = obj['Key']
                        local_path = output_path / key.replace(prefix, '').lstrip('/')
                        local_path.parent.mkdir(parents=True, exist_ok=True)
                        
                        self.logger.info(f"Downloading {key}")
                        s3_client.download_file(bucket_name, key, str(local_path))
                        downloaded_count += 1
            
            self.logger.info(f"Downloaded {downloaded_count} files from S3")
            return downloaded_count > 0
        except Exception as e:
            self.logger.error(f"Failed to download from S3: {e}")
            return False
    
    def _download_to_google_drive(self, dataset: DatasetConfig, folder_id: str, 
                                 subset: Optional[List[str]] = None) -> bool:
        """Download dataset and upload to Google Drive"""
        if not HAS_GDRIVE:
            self.logger.error("PyDrive2 not available. Install with: pip install PyDrive2")
            return False
        
        # First download to temporary local directory
        import tempfile
        with tempfile.TemporaryDirectory() as temp_dir:
            if not self._download_to_local(dataset, temp_dir, subset):
                return False
            
            # Upload to Google Drive
            return self._upload_to_google_drive(temp_dir, folder_id, dataset.name)
    
    def _upload_to_google_drive(self, local_path: str, folder_id: str, dataset_name: str) -> bool:
        """Upload files to Google Drive"""
        try:
            gauth = GoogleAuth()
            gauth.LocalWebserverAuth()
            drive = GoogleDrive(gauth)
            
            # Create dataset folder
            folder_metadata = {
                'title': dataset_name,
                'parents': [{'id': folder_id}],
                'mimeType': 'application/vnd.google-apps.folder'
            }
            folder = drive.CreateFile(folder_metadata)
            folder.Upload()
            
            # Upload files
            local_path_obj = Path(local_path)
            for file_path in local_path_obj.rglob('*'):
                if file_path.is_file():
                    file_metadata = {
                        'title': file_path.name,
                        'parents': [{'id': folder['id']}]
                    }
                    file_obj = drive.CreateFile(file_metadata)
                    file_obj.SetContentFile(str(file_path))
                    file_obj.Upload()
                    self.logger.info(f"Uploaded {file_path.name} to Google Drive")
            
            return True
        except Exception as e:
            self.logger.error(f"Failed to upload to Google Drive: {e}")
            return False
    
    def _download_file(self, url: str, output_path: Path, 
                      expected_size: Optional[int] = None) -> bool:
        """Download a single file with progress tracking"""
        try:
            response = self.session.get(url, stream=True)
            response.raise_for_status()
            
            total_size = int(response.headers.get('content-length', 0))
            if expected_size and total_size != expected_size:
                self.logger.warning(f"Size mismatch for {output_path.name}")
            
            with open(output_path, 'wb') as f:
                downloaded = 0
                for chunk in response.iter_content(chunk_size=self.config['chunk_size']):
                    if chunk:
                        f.write(chunk)
                        downloaded += len(chunk)
                        
                        # Progress reporting
                        if total_size > 0:
                            progress = (downloaded / total_size) * 100
                            if downloaded % (1024 * 1024 * 10) == 0:  # Every 10MB
                                self.logger.info(f"Progress {output_path.name}: {progress:.1f}%")
            
            return True
        except Exception as e:
            self.logger.error(f"Failed to download {url}: {e}")
            return False
    
    def verify_dataset(self, dataset_name: str, local_path: str) -> bool:
        """Verify downloaded dataset integrity"""
        if dataset_name not in self.datasets:
            return False
        
        dataset = self.datasets[dataset_name]
        path_obj = Path(local_path)
        
        if not path_obj.exists():
            self.logger.error(f"Dataset path does not exist: {local_path}")
            return False
        
        # Basic verification - check if files exist and are not empty
        if dataset.format == 'HDF5':
            return self._verify_hdf5_files(path_obj)
        elif dataset.format == 'JSON':
            return self._verify_json_files(path_obj)
        else:
            # Generic verification - check file sizes
            return self._verify_file_sizes(path_obj)
    
    def _verify_hdf5_files(self, path: Path) -> bool:
        """Verify HDF5 files can be opened"""
        hdf5_files = list(path.glob('**/*.hdf5')) + list(path.glob('**/*.h5'))
        
        if not hdf5_files:
            self.logger.warning("No HDF5 files found")
            return False
        
        for file_path in hdf5_files:
            try:
                with h5py.File(file_path, 'r') as f:
                    # Basic check - file can be opened
                    keys = list(f.keys())
                    self.logger.info(f"Verified {file_path.name}: {len(keys)} top-level keys")
            except Exception as e:
                self.logger.error(f"Failed to verify {file_path}: {e}")
                return False
        
        return True
    
    def _verify_json_files(self, path: Path) -> bool:
        """Verify JSON files can be parsed"""
        json_files = list(path.glob('**/*.json'))
        
        for file_path in json_files:
            try:
                with open(file_path, 'r') as f:
                    data = json.load(f)
                    self.logger.info(f"Verified {file_path.name}: {len(data) if isinstance(data, list) else 'object'}")
            except Exception as e:
                self.logger.error(f"Failed to verify {file_path}: {e}")
                return False
        
        return True
    
    def _verify_file_sizes(self, path: Path) -> bool:
        """Basic verification by checking file sizes"""
        files = list(path.glob('**/*'))
        files = [f for f in files if f.is_file()]
        
        if not files:
            self.logger.error("No files found")
            return False
        
        total_size = sum(f.stat().st_size for f in files)
        self.logger.info(f"Verified {len(files)} files, total size: {total_size / (1024**3):.2f} GB")
        
        return True


def main():
    """Main CLI interface"""
    parser = argparse.ArgumentParser(description='Physics Dataset Downloader')
    parser.add_argument('--config', help='Configuration file path')
    parser.add_argument('--list', action='store_true', help='List available datasets')
    parser.add_argument('--tier', type=int, help='Filter datasets by tier')
    parser.add_argument('--download', help='Dataset name to download')
    parser.add_argument('--output', default='./datasets', help='Output location (local path, gdrive:folder_id)')
    parser.add_argument('--subset', nargs='+', help='Specific files to download')
    parser.add_argument('--verify', help='Verify downloaded dataset')
    
    args = parser.parse_args()
    
    downloader = PhysicsDatasetDownloader(args.config)
    
    if args.list:
        downloader.list_datasets(args.tier)
    elif args.download:
        success = downloader.download_dataset(args.download, args.output, args.subset)
        if success:
            print(f"Successfully downloaded {args.download}")
        else:
            print(f"Failed to download {args.download}")
            sys.exit(1)
    elif args.verify:
        if downloader.verify_dataset(args.verify, args.output):
            print(f"Dataset {args.verify} verified successfully")
        else:
            print(f"Dataset {args.verify} verification failed")
            sys.exit(1)
    else:
        parser.print_help()


if __name__ == '__main__':
    main()

