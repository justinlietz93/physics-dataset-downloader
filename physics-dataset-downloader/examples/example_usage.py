#!/usr/bin/env python3
"""
Example usage of the Physics Dataset Downloader

This script demonstrates various ways to use the downloader for different datasets
and output locations.
"""

import os
import sys
from pathlib import Path
from physics_dataset_downloader import PhysicsDatasetDownloader

def example_list_datasets():
    """Example: List all available datasets"""
    print("=== Example 1: List All Datasets ===")
    downloader = PhysicsDatasetDownloader()
    downloader.list_datasets()
    print()

def example_list_by_tier():
    """Example: List datasets by tier"""
    print("=== Example 2: List Datasets by Tier ===")
    downloader = PhysicsDatasetDownloader()
    
    print("Tier 0 (Foundational) Datasets:")
    downloader.list_datasets(tier=0)
    print()
    
    print("Tier 2 (Fluid Dynamics) Datasets:")
    downloader.list_datasets(tier=2)
    print()

def example_download_local():
    """Example: Download dataset to local directory"""
    print("=== Example 3: Download to Local Directory ===")
    downloader = PhysicsDatasetDownloader()
    
    # Create output directory
    output_dir = "./example_datasets"
    Path(output_dir).mkdir(exist_ok=True)
    
    # Download Materials Project data (requires API key)
    if os.getenv('MP_API_KEY'):
        print("Downloading Materials Project data...")
        success = downloader.download_dataset('materials_project', output_dir)
        if success:
            print("✓ Materials Project download completed")
        else:
            print("✗ Materials Project download failed")
    else:
        print("⚠️  MP_API_KEY not set, skipping Materials Project download")
    
    print()

def example_download_subset():
    """Example: Download specific files from a dataset"""
    print("=== Example 4: Download Dataset Subset ===")
    downloader = PhysicsDatasetDownloader()
    
    output_dir = "./example_datasets"
    Path(output_dir).mkdir(exist_ok=True)
    
    # Download specific PDEBench files (this is a demo - actual file IDs needed)
    print("Downloading PDEBench subset...")
    subset_files = [
        '1D_Advection_Sols_beta0.1.hdf5',
        '1D_Burgers_Sols_beta0.1.hdf5'
    ]
    
    success = downloader.download_dataset('pdebench', output_dir, subset=subset_files)
    if success:
        print("✓ PDEBench subset download completed")
    else:
        print("✗ PDEBench subset download failed (expected - demo file IDs)")
    
    print()

def example_kaggle_download():
    """Example: Download from Kaggle"""
    print("=== Example 5: Download from Kaggle ===")
    downloader = PhysicsDatasetDownloader()
    
    # Check if Kaggle credentials are available
    kaggle_config = Path.home() / '.kaggle' / 'kaggle.json'
    if kaggle_config.exists():
        print("Downloading BLASTNet dataset from Kaggle...")
        output_dir = "./example_datasets"
        success = downloader.download_dataset('blastnet_momentum128', output_dir)
        if success:
            print("✓ BLASTNet download completed")
        else:
            print("✗ BLASTNet download failed")
    else:
        print("⚠️  Kaggle credentials not found at ~/.kaggle/kaggle.json")
    
    print()

def example_s3_download():
    """Example: Download from AWS S3"""
    print("=== Example 6: Download from AWS S3 ===")
    downloader = PhysicsDatasetDownloader()
    
    print("Downloading Materials Project data from S3...")
    output_dir = "./example_datasets"
    success = downloader.download_dataset('materials_project_s3', output_dir)
    if success:
        print("✓ Materials Project S3 download completed")
    else:
        print("✗ Materials Project S3 download failed")
    
    print()

def example_verify_dataset():
    """Example: Verify downloaded dataset"""
    print("=== Example 7: Verify Dataset ===")
    downloader = PhysicsDatasetDownloader()
    
    dataset_path = "./example_datasets"
    
    # Verify Materials Project data
    if Path(dataset_path).exists():
        print("Verifying downloaded datasets...")
        
        # Check for Materials Project data
        mp_path = Path(dataset_path) / "materials_project"
        if mp_path.exists():
            success = downloader.verify_dataset('materials_project', str(mp_path))
            if success:
                print("✓ Materials Project verification passed")
            else:
                print("✗ Materials Project verification failed")
        else:
            print("⚠️  Materials Project data not found")
    else:
        print("⚠️  No datasets found to verify")
    
    print()

def example_custom_config():
    """Example: Use custom configuration"""
    print("=== Example 8: Custom Configuration ===")
    
    # Create custom config
    custom_config = {
        'output_dir': './custom_datasets',
        'max_workers': 2,
        'chunk_size': 4096,
        'verify_checksums': True
    }
    
    # Save config to file
    import json
    config_file = 'custom_config.json'
    with open(config_file, 'w') as f:
        json.dump(custom_config, f, indent=2)
    
    # Use custom config
    downloader = PhysicsDatasetDownloader(config_file)
    print(f"Created downloader with custom config: {config_file}")
    
    # Clean up
    os.remove(config_file)
    print()

def example_google_drive():
    """Example: Upload to Google Drive (requires setup)"""
    print("=== Example 9: Google Drive Upload ===")
    
    # Check if Google Drive credentials exist
    if Path('client_secrets.json').exists():
        downloader = PhysicsDatasetDownloader()
        
        # This would upload to Google Drive (requires folder ID)
        print("Google Drive upload example (requires folder ID):")
        print("downloader.download_dataset('materials_project', 'gdrive:your_folder_id')")
    else:
        print("⚠️  Google Drive not configured (client_secrets.json not found)")
    
    print()

def main():
    """Run all examples"""
    print("Physics Dataset Downloader - Usage Examples")
    print("=" * 50)
    print()
    
    # Check dependencies
    missing_deps = []
    try:
        import h5py
    except ImportError:
        missing_deps.append('h5py')
    
    try:
        import requests
    except ImportError:
        missing_deps.append('requests')
    
    if missing_deps:
        print(f"⚠️  Missing dependencies: {', '.join(missing_deps)}")
        print("Install with: pip install -r requirements.txt")
        return
    
    # Run examples
    try:
        example_list_datasets()
        example_list_by_tier()
        example_download_local()
        example_download_subset()
        example_kaggle_download()
        example_s3_download()
        example_verify_dataset()
        example_custom_config()
        example_google_drive()
        
        print("=== Examples Complete ===")
        print("Check the ./example_datasets directory for downloaded files")
        
    except KeyboardInterrupt:
        print("\n⚠️  Examples interrupted by user")
    except Exception as e:
        print(f"❌ Error running examples: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()

