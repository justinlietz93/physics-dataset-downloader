# Installation Guide

## Quick Start

1. **Download the project**:
   ```bash
   # Extract the physics-dataset-downloader.zip file
   unzip physics-dataset-downloader.zip
   cd physics-dataset-downloader
   ```

2. **Install Python dependencies**:
   ```bash
   # Install core dependencies
   pip install -r requirements.txt
   
   # Or install with all optional features
   pip install -e .[full]
   ```

3. **Test the installation**:
   ```bash
   python physics_dataset_downloader.py --list
   ```

## Detailed Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager
- Internet connection for downloads

### Core Dependencies

The following packages are required for basic functionality:
- `requests` - HTTP downloads
- `h5py` - HDF5 file handling
- `numpy` - Numerical operations

### Optional Dependencies

Install these for additional features:

#### AWS S3 Access (Materials Project OpenData)
```bash
pip install boto3 botocore
```

#### Google Drive Integration
```bash
pip install PyDrive2 google-auth google-auth-oauthlib
```

#### Kaggle Datasets
```bash
pip install kaggle
```

#### Materials Project API
```bash
pip install mp-api
```

#### Globus Transfers
```bash
pip install globus-sdk
```

#### Data Analysis Tools
```bash
pip install pandas scipy matplotlib
```

### Configuration

1. **Copy configuration template**:
   ```bash
   cp config_template.json my_config.json
   ```

2. **Edit configuration** with your preferences and API keys

3. **Set environment variables**:
   ```bash
   export MP_API_KEY="your_materials_project_api_key"
   export KAGGLE_USERNAME="your_kaggle_username"
   export KAGGLE_KEY="your_kaggle_api_key"
   ```

### API Setup

#### Materials Project
1. Register at https://next-gen.materialsproject.org/
2. Get API key from dashboard
3. Set `MP_API_KEY` environment variable

#### Kaggle
1. Create account at https://www.kaggle.com/
2. Go to Account → API → Create New API Token
3. Download `kaggle.json` to `~/.kaggle/kaggle.json`
4. Set permissions: `chmod 600 ~/.kaggle/kaggle.json`

#### Google Drive
1. Go to Google Cloud Console
2. Create project and enable Google Drive API
3. Create OAuth 2.0 credentials
4. Download as `client_secrets.json`

### Verification

Test your installation:

```bash
# List available datasets
python physics_dataset_downloader.py --list

# Run example script
python examples/example_usage.py

# Test with configuration
python physics_dataset_downloader.py --config my_config.json --list
```

### Troubleshooting

#### Common Issues

1. **Import errors**: Install missing dependencies
2. **API key errors**: Check environment variables
3. **Permission errors**: Check file permissions
4. **Network errors**: Check internet connection

#### Getting Help

- Check the README.md for usage examples
- Review docs/DATASET_CATALOG.md for dataset details
- Run with `--help` for command-line options

### Development Installation

For development or contributing:

```bash
# Clone/download the project
cd physics-dataset-downloader

# Install in development mode
pip install -e .

# Install development dependencies
pip install -e .[full]

# Run tests (if available)
python -m pytest tests/
```

