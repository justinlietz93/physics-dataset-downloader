#!/usr/bin/env python3
"""
Setup script for Physics Dataset Downloader
"""

from setuptools import setup, find_packages
import os

# Read README for long description
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

# Read requirements
with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="physics-dataset-downloader",
    version="1.0.0",
    author="Justin Lietz",
    author_email="justin@neuroca.ai",
    description="A configurable Python application for downloading physics datasets",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/justinlietz93/physics-dataset-downloader",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Physics",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "requests>=2.28.0",
        "h5py>=3.7.0",
        "numpy>=1.21.0",
    ],
    extras_require={
        "full": requirements,
        "aws": ["boto3>=1.26.0", "botocore>=1.29.0"],
        "gdrive": ["PyDrive2>=1.15.0", "google-auth>=2.15.0"],
        "kaggle": ["kaggle>=1.5.12"],
        "materials": ["mp-api>=0.33.0"],
        "globus": ["globus-sdk>=3.15.0"],
        "analysis": ["pandas>=1.5.0", "scipy>=1.9.0", "matplotlib>=3.6.0"],
    },
    entry_points={
        "console_scripts": [
            "physics-downloader=physics_dataset_downloader:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.json", "*.md", "*.txt"],
    },
    keywords="physics datasets machine-learning scientific-computing data-download",
    project_urls={
        "Bug Reports": "https://github.com/justinlietz93/physics-dataset-downloader/issues",
        "Source": "https://github.com/justinlietz93/physics-dataset-downloader",
        "Documentation": "https://github.com/justinlietz93/physics-dataset-downloader/blob/main/README.md",
    },
)

