# Physics Dataset Catalog

This catalog contains direct download links and access information for physics datasets organized by tier as specified in the research documents.

## Tier 0: Foundational Datasets

### PDEBench (2022)
- **Description**: Benchmark dataset for scientific machine learning with PDE solutions
- **Size**: ~2.6TB (336 files × 7.7GB each)
- **Format**: HDF5
- **License**: CC BY 4.0
- **Direct Access**: https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi:10.18419/darus-2986
- **Download Method**: Direct HTTP download from DaRUS repository
- **Files Include**:
  - 1D Advection equations (various β values)
  - 1D Burgers' equations
  - 1D Diffusion-Reaction systems
  - 2D Navier-Stokes equations
  - 2D Shallow Water equations
  - 3D Navier-Stokes equations
- **API Access**: DaRUS API with file IDs
- **Status**: ✅ Publicly available

## Tier 2: Fluid Dynamics Benchmarks

### BLASTNet (2023)
- **Description**: High-fidelity reacting and non-reacting compressible turbulent flow simulation data
- **Total Size**: 17TB across all datasets
- **Format**: Binary .dat format (single-precision floating point, little-endian)
- **License**: CC BY-NC-SA 4.0
- **Main Website**: https://blastnet.github.io/
- **Distribution**: Via Kaggle (partitioned into <100 GB subsets)

#### BLASTNet Momentum128 3D SR Dataset
- **Kaggle URL**: https://www.kaggle.com/datasets/waitongchung/blastnet-momentum-3d-sr-dataset
- **Size**: 75.15 GB
- **Content**: 2,000 volumetric samples of 128³ grid points
- **Features**: Multiple downsampling ratios (8×, 16×, 32×) for super-resolution tasks
- **Download Method**: Kaggle API
- **Status**: ✅ Publicly available (requires Kaggle account)

#### Other BLASTNet Datasets Available on Kaggle:
- Reacting Jet Flows (2 cases)
- Non-reacting HIT (1 case)
- Premixed Flame NH3-H2-Air (1 case)
- Forced HIT (6 cases)
- Non-Reacting Channel Flow (6 cases)
- H2/CH4 Turbulent Jet Flows (4 cases)
- Reacting Channel Flow (1 case)
- Slot Burner (1 case)
- Reacting Forced HIT (1 case)
- Premixed Flame H2-Air (5 cases)
- Rayleigh-Bénard Convection (5 cases)
- Freely-Propagating Flame (22 cases)
- Canonical Decaying HIT (1 case)
- Lifted hydrogen jet flame (10 cases)
- FireBench data above ground level (117 cases)

## Tier 6: Cosmology and Astrophysics

### CAMELS Simulations
- **Description**: Cosmology and Astrophysics with MachinE Learning Simulations
- **Main URL**: https://www.camel-simulations.org/
- **Content**: 4,233 cosmological simulations (>200TB)
- **Format**: HDF5 snapshots
- **Access Method**: Form-based request (not yet fully public)
- **Simulations**: 1,092 Arepo/IllustrisTNG + 1,092 GIZMO/SIMBA + N-body counterparts
- **Status**: ⚠️ Requires access request

### CAMELS Multifield Dataset (CMD)
- **Description**: Hundreds of thousands of 2D maps and 3D grids from 12,000+ universes
- **Documentation**: https://camels-multifield-dataset.readthedocs.io/
- **Size**: 
  - 2D maps: ~325 GB
  - 3D grids: ~120 TB
- **License**: Publicly available
- **Access Methods**:
  1. **Globus**: https://auth.globus.org/ (requires institutional login)
  2. **Direct URL**: Available but slower for large files
  3. **Binder**: Online access without download
- **Data Types**: Gas temperature, pressure, neutral hydrogen, metallicity, dark matter, stellar mass, magnetic fields, velocities
- **Parameters**: Cosmological (Ωm, σ8) and astrophysical (supernova, AGN) parameters
- **Status**: ✅ Publicly available

## Tier 8: Condensed Matter

### Materials Project
- **Description**: DFT-computed properties for ~150,000 inorganic compounds
- **Main URL**: https://next-gen.materialsproject.org/
- **API Documentation**: https://docs.materialsproject.org/downloading-data/
- **Size**: ~90GB (build bucket)
- **Format**: JSON, HDF5, CIF (crystal structures)
- **License**: CC BY 4.0
- **Access Methods**:
  1. **Python API**: `mp-api` package (recommended)
  2. **AWS OpenData**: Direct S3 bucket access
- **API Key**: Required (free registration)
- **Status**: ✅ Publicly available

#### Materials Project AWS S3 Buckets:
- **Raw Data**: `s3://materialsproject-raw` (VASP output files)
- **Parsed Data**: `s3://materialsproject-parsed` (~15TB total)
  - `/dos` - 692k objects, 63.2 GB
  - `/bandstructures` - 705k objects, 1.5 TB
  - `/chgcars` - 415k objects, 7.7 TB
  - `/aeccar{0,1,2}s` - 138.8k each, 1.1 TB each
  - `/elfcars` - 107.5k objects, 101 GB
  - `/locpots` - 158k objects, 2.5 TB
  - `/tasks` - 1556 objects, 34 GB
  - `/tasks_atomate2` - 1286 objects, 28 GB
- **Build Data**: `s3://materialsproject-build` (~90GB)
  - `/collections/2024-11-14` - 213k objects, 83 GB
  - `/objects/2022-10-28` - 289k objects, 55.9 GB
  - `/images` - 200k objects, 58 GB

#### AWS CLI Access Examples:
```bash
# List available data
aws s3 ls --no-sign-request s3://materialsproject-build/

# Download collections
aws s3 cp --no-sign-request --recursive s3://materialsproject-build/collections/2024-11-14/ ./mp-collections/

# Download images
aws s3 cp --no-sign-request --recursive s3://materialsproject-build/images/structures/ ./mp-images/
```

## Additional Datasets from Research Documents

### Tier 1: Reaction-Diffusion Systems
- **Polymathic-AI Gray-Scott Dataset**: HDF5 format, GitHub repository
- **PDEBench RD systems**: Included in PDEBench dataset above

### Tier 3: Active Matter Systems
- **Polymathic-AI Active Matter Dataset**: 51GB, 225 simulations
- **AMEP sample datasets**: Various formats

### Tier 4: Stochastic Field Theory
- **PennyLane Ising Dataset**: Quantum ML dataset
- **PennyLane Transverse-Field Ising Dataset**: Quantum ML dataset

### Tier 5: Quantum Open Systems
- **QDataSet project**: ~14TB, 52 datasets

### Tier 7: Magnetohydrodynamics (MHD)
- **TURB-MHD database**: SMART-Turb portal
- **BATS-R-US MHD simulations**: University of Michigan

### Tier 9: Nuclear and High-Energy Physics
- **CERN Open Data Portal**: ROOT format, CC0 license
- **UCI HIGGS dataset**: CSV, public domain
- **UCI SUSY dataset**: CSV, public domain

## Download Instructions

### Using the Physics Dataset Downloader

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **List available datasets**:
   ```bash
   python physics_dataset_downloader.py --list
   ```

3. **Download to local directory**:
   ```bash
   python physics_dataset_downloader.py --download pdebench --output ./datasets
   ```

4. **Download to Google Drive**:
   ```bash
   python physics_dataset_downloader.py --download materials_project --output gdrive:your_folder_id
   ```

5. **Download specific files**:
   ```bash
   python physics_dataset_downloader.py --download pdebench --subset file1.hdf5 file2.hdf5 --output ./datasets
   ```

### Manual Download Methods

#### For PDEBench:
- Visit: https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi:10.18419/darus-2986
- Click "Access Dataset" → "Download"
- Select specific files or download all

#### For BLASTNet:
- Install Kaggle API: `pip install kaggle`
- Setup credentials: Place `kaggle.json` in `~/.kaggle/`
- Download: `kaggle datasets download -d waitongchung/blastnet-momentum-3d-sr-dataset`

#### For Materials Project:
- Register at: https://next-gen.materialsproject.org/
- Get API key from dashboard
- Use `mp-api` package or AWS S3 direct access

#### For CAMELS:
- CMD (public): Use Globus or direct URLs from documentation
- Full CAMELS: Fill access request form at https://www.camel-simulations.org/

## API Keys and Authentication

### Required API Keys:
- **Materials Project**: Free registration at materialsproject.org
- **Kaggle**: Free account at kaggle.com
- **Globus**: Institutional login or Globus ID

### Environment Variables:
```bash
export MP_API_KEY="your_materials_project_key"
export KAGGLE_USERNAME="your_kaggle_username"
export KAGGLE_KEY="your_kaggle_api_key"
```

## Data Formats and Sizes

| Dataset | Format | Size | License |
|---------|--------|------|---------|
| PDEBench | HDF5 | 2.6TB | CC BY 4.0 |
| BLASTNet | Binary .dat | 17TB | CC BY-NC-SA 4.0 |
| Materials Project | JSON/HDF5 | 90GB | CC BY 4.0 |
| CAMELS CMD | Various | 120TB | Public |

## Notes

- All datasets are for research and educational use
- Some datasets require citation of original papers
- Large datasets may require significant download time and storage space
- Consider using subsets for initial exploration
- Verify data integrity after download using provided checksums when available

## Last Updated

This catalog was last updated on September 3, 2025. Dataset availability and access methods may change over time.

