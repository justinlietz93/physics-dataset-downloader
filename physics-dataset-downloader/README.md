# Physics Dataset Downloader

A configurable Python application for downloading physics datasets to various locations including Google Drive and local directories.

## Features

- **Multi-source support**: Download from direct URLs, APIs, AWS S3, Kaggle, and Globus
- **Flexible output**: Save to local directories or upload directly to Google Drive
- **Parallel downloads**: Multi-threaded downloading for faster transfers
- **Resume capability**: Resume interrupted downloads
- **Data verification**: Verify dataset integrity after download
- **Comprehensive logging**: Track download progress and errors
- **Configurable**: Customize behavior via JSON configuration files

## Supported Datasets

### Tier 0: Foundational Datasets
- **PDEBench**: Benchmark dataset for scientific machine learning with PDE solutions (2.6TB, HDF5)

### Tier 2: Fluid Dynamics Benchmarks  
- **BLASTNet**: High-fidelity turbulent flow simulation data (17TB total, various subsets)
- **BLASTNet Momentum128**: 3D super-resolution dataset (75GB, Binary .dat)

### Tier 6: Cosmology and Astrophysics
- **CAMELS Multifield Dataset**: 2D maps and 3D grids from cosmological simulations (120TB)

### Tier 8: Condensed Matter
- **Materials Project**: DFT-computed properties for ~150,000 compounds (90GB, JSON/HDF5)

## Installation

1. Clone or download this repository
2. Install Python dependencies:

```bash
pip install -r requirements.txt
```

3. Set up API keys and credentials (see Configuration section)

## Quick Start

### List Available Datasets

```bash
python physics_dataset_downloader.py --list
```

### Download to Local Directory

```bash
# Download PDEBench dataset
python physics_dataset_downloader.py --download pdebench --output ./my_datasets

# Download specific files only
python physics_dataset_downloader.py --download pdebench --output ./my_datasets --subset 1D_Advection_Sols_beta0.1.hdf5 1D_Burgers_Sols_beta0.1.hdf5
```

### Download to Google Drive

```bash
# Upload to Google Drive folder (requires setup)
python physics_dataset_downloader.py --download blastnet_momentum128 --output gdrive:your_folder_id
```

### Verify Downloaded Dataset

```bash
python physics_dataset_downloader.py --verify pdebench --output ./my_datasets
```

## Configuration

### Environment Variables

Set these environment variables for API access:

```bash
# Materials Project API
export MP_API_KEY="your_materials_project_api_key"

# Kaggle API (alternative to kaggle.json)
export KAGGLE_USERNAME="your_kaggle_username"
export KAGGLE_KEY="your_kaggle_api_key"
```

### Configuration File

Create a configuration file based on `config_template.json`:

```bash
cp config_template.json my_config.json
# Edit my_config.json with your settings
python physics_dataset_downloader.py --config my_config.json --download dataset_name
```

### Google Drive Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable Google Drive API
4. Create credentials (OAuth 2.0 Client ID)
5. Download the credentials as `client_secrets.json`
6. Place the file in the same directory as the script

### Kaggle API Setup

1. Go to [Kaggle Account Settings](https://www.kaggle.com/account)
2. Click "Create New API Token"
3. Download `kaggle.json` to `~/.kaggle/kaggle.json`
4. Set permissions: `chmod 600 ~/.kaggle/kaggle.json`

### Materials Project API Setup

1. Register at [Materials Project](https://next-gen.materialsproject.org/)
2. Get your API key from your dashboard
3. Set the `MP_API_KEY` environment variable

## Usage Examples

### Example 1: Download PDEBench Subset

```python
from physics_dataset_downloader import PhysicsDatasetDownloader

downloader = PhysicsDatasetDownloader()

# Download specific PDEBench files
success = downloader.download_dataset(
    'pdebench', 
    './datasets',
    subset=['1D_Advection_Sols_beta0.1.hdf5', '1D_Burgers_Sols_beta0.1.hdf5']
)
```

### Example 2: Download Materials Project Data

```python
import os
os.environ['MP_API_KEY'] = 'your_api_key_here'

downloader = PhysicsDatasetDownloader()
success = downloader.download_dataset('materials_project', './datasets')
```

### Example 3: Download BLASTNet from Kaggle

```python
# Requires kaggle.json in ~/.kaggle/
downloader = PhysicsDatasetDownloader()
success = downloader.download_dataset('blastnet_momentum128', './datasets')
```

### Example 4: Upload to Google Drive

```python
# Requires Google Drive API setup
downloader = PhysicsDatasetDownloader()
success = downloader.download_dataset('materials_project', 'gdrive:your_folder_id')
```

## Dataset Details

### PDEBench
- **Source**: University of Stuttgart DaRUS repository
- **Size**: ~2.6TB (336 files × 7.7GB each)
- **Format**: HDF5 with dimensions [batch, time, spatial..., variables]
- **Content**: 1D advection, Burgers', diffusion-reaction, Navier-Stokes, etc.
- **License**: CC BY 4.0

### BLASTNet
- **Source**: Kaggle datasets
- **Size**: 17TB total (partitioned into <100GB subsets)
- **Format**: Binary .dat files (single-precision floating point)
- **Content**: High-fidelity turbulent flow simulations
- **License**: CC BY-NC-SA 4.0

### Materials Project
- **Source**: API and AWS S3 OpenData
- **Size**: ~90GB (build bucket)
- **Format**: JSON, HDF5, CIF (crystal structures)
- **Content**: DFT properties for ~150,000 compounds
- **License**: CC BY 4.0

### CAMELS Multifield Dataset
- **Source**: Globus and direct URLs
- **Size**: 325GB (2D maps) + 120TB (3D grids)
- **Format**: Various (HDF5, binary)
- **Content**: Cosmological simulation data
- **License**: Publicly available

## Advanced Usage

### Custom Dataset Configuration

You can add custom datasets by extending the `_initialize_datasets` method:

```python
datasets['my_custom_dataset'] = DatasetConfig(
    name='My Custom Dataset',
    tier=1,
    description='Custom physics dataset',
    source_type='direct',
    url='https://example.com/dataset.zip',
    size_gb=10.0,
    license='MIT',
    format='CSV'
)
```

### Parallel Downloads

Configure the number of parallel workers in your config file:

```json
{
    "max_workers": 8,
    "chunk_size": 16384
}
```

### Resume Downloads

The downloader automatically resumes interrupted downloads when `resume_downloads` is enabled in the configuration.

## Troubleshooting

### Common Issues

1. **API Key Errors**: Ensure environment variables are set correctly
2. **Permission Errors**: Check file permissions and directory access
3. **Network Timeouts**: Increase timeout values in configuration
4. **Disk Space**: Ensure sufficient disk space for large datasets
5. **Memory Issues**: Reduce `max_workers` for large file downloads

### Debug Mode

Enable debug logging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Verify Installation

Test your installation:

```bash
python -c "from physics_dataset_downloader import PhysicsDatasetDownloader; print('Installation OK')"
```

## Contributing

To add support for new datasets:

1. Add dataset configuration in `_initialize_datasets`
2. Implement download method for the source type
3. Add verification logic if needed
4. Update documentation

## License

MIT License - see LICENSE file for details.

## Acknowledgments

This tool provides access to datasets from various research institutions and projects:

- PDEBench: University of Stuttgart
- BLASTNet: Stanford HAI
- Materials Project: Lawrence Berkeley National Laboratory
- CAMELS: Flatiron Institute and Princeton University

Please cite the original dataset papers when using the data in your research.

