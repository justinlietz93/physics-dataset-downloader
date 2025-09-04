# Physics Dataset Download Links

## Tier 0 - Foundational Datasets

### PDEBench (2022)
- **URL**: https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi:10.18419/darus-2986
- **DOI**: https://doi.org/10.18419/DARUS-2986
- **Format**: HDF5
- **License**: Open access (256,999 downloads recorded)
- **Size**: Multiple files, each ~7.7 GB
- **Content**: 1D advection, 1D Burgers', 1D and 2D diffusion-reaction, 1D diffusion-sorption, 1D/2D/3D compressible Navier-Stokes, 2D Darcy flow, 2D shallow water equation
- **Array Format**: [batch, time, x1,...,xd, variables]
- **GitHub**: https://github.com/pdebench/PDEBench
- **Paper**: arXiv:2210.07182
- **Access**: Direct download available, no login required



- **File Structure**: 336 individual HDF5 files organized by PDE type
- **Individual File Size**: ~7.7 GB each
- **Download Method**: Individual file selection and download via web interface
- **File Examples**: 
  - 1D_Advection_Sols_beta0.1.hdf5
  - 1D_Advection_Sols_beta0.2.hdf5
  - 1D_Burgers_Sols_beta*.hdf5
  - etc.



## Tier 2 - Fluid Dynamics Benchmarks

### BLASTNet (2023)
- **Main URL**: https://blastnet.github.io/
- **Total Size**: 17 TB across all datasets
- **License**: CC BY-NC-SA 4.0
- **Format**: Binary .dat format (single-precision floating point, little-endian)
- **Content**: High-fidelity reacting and non-reacting compressible turbulent flow simulation data
- **Distribution**: Via Kaggle (partitioned into <100 GB subsets)
- **Access Method**: Kaggle API with bash script for bulk download

#### BLASTNet Momentum128 3D SR Dataset
- **Kaggle URL**: https://www.kaggle.com/datasets/waitongchung/blastnet-momentum-3d-sr-dataset
- **Size**: 75.15 GB
- **Downloads**: 23.7K
- **Content**: 2,000 volumetric samples of 128³ grid points (velocity u,v,w + density)
- **Features**: Multiple downsampling ratios (8×, 16×, 32×) for super-resolution tasks
- **GitHub Code**: https://github.com/blastnet/blastnet2_sr_benchmark
- **Tutorial**: https://blastnet.github.io/tutorial
- **DOI**: https://doi.org/10.5281/zenodo.7242864

#### Other BLASTNet Datasets Available:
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



### Materials Project
- **Main URL**: https://next-gen.materialsproject.org/
- **API Documentation**: https://docs.materialsproject.org/downloading-data/
- **Content**: ~150,000 inorganic compounds with DFT-computed properties
- **License**: CC BY 4.0
- **Access Methods**:
  1. **Python API**: `mp-api` package (recommended)
  2. **AWS OpenData**: Direct S3 bucket access
- **AWS S3 Buckets**:
  - `materialsproject-raw` (VASP output files)
  - `materialsproject-parsed` (processed data, ~15TB total)
  - `materialsproject-build` (high-level derived data, ~90GB)
- **AWS CLI Access**: `aws s3 ls --no-sign-request s3://materialsproject-build/`
- **Data Formats**: JSON, HDF5, CSV, CIF (crystal structures)
- **API Key Required**: Yes (free registration)

## Tier 6 - Cosmology and Astrophysics

### CAMELS Simulations
- **Main URL**: https://www.camel-simulations.org/
- **Content**: 4,233 cosmological simulations (>200TB)
- **Access**: Form-based request (not yet fully public)
- **Format**: HDF5 snapshots
- **Simulations**: 1,092 Arepo/IllustrisTNG + 1,092 GIZMO/SIMBA + N-body counterparts

### CAMELS Multifield Dataset (CMD)
- **Documentation**: https://camels-multifield-dataset.readthedocs.io/
- **Content**: Hundreds of thousands of 2D maps and 3D grids from 12,000+ universes
- **Size**: 
  - 2D maps: ~325 GB
  - 3D grids: ~120 TB
- **Access Methods**:
  1. **Globus**: https://auth.globus.org/ (requires institutional login)
  2. **Direct URL**: Available but slower for large files
  3. **Binder**: Online access without download
- **License**: Publicly available
- **Data Types**: Gas temperature, pressure, neutral hydrogen, metallicity, dark matter, stellar mass, magnetic fields, velocities
- **Parameters**: Cosmological (Ωm, σ8) and astrophysical (supernova, AGN) parameters

