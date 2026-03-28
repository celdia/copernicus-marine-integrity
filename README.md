
# copernicus-marine-integrity



Copernicus Marine Data Integrity Checker

Ensuring reliable long-term time-series for Marine Data Science


## 🌊 The Challenge


When downloading massive multi-year datasets (NetCDF/HDF5) from the Copernicus Marine Service (CMEMS), network latencies or server-side aggregation processes can occasionally lead to "silent corruption." This manifests as:

Invalid HDF5 structures (files that fail to open or are improperly closed).

Missing Global Attributes/Headers (metadata loss during subsetting).

Data Gaps (files containing only NaNs despite successful download status).

These issues often break automated processing pipelines hours after they have started.


## 🛠️ The Solution

CMDIC is a lightweight Python utility designed to act as a QA/QC gateway between your download process and your analysis. It provides a robust validation layer to ensure every file in your local storage is technically sound and metadata-compliant before you hit "run" on your models.

## Key Features


Structural Integrity Check: Uses the netCDF4 low-level API to verify if the HDF5/NetCDF container is well-formed.

Metadata Validation: Leverages xarray to ensure mandatory headers and coordinate systems are present.

Read-Test Verification: Performs a "lazy-load" test to confirm that data blocks are actually accessible, preventing "empty file" errors.

Automated Quarantine: Automatically moves corrupted files to an isolated directory to prevent pipeline contamination.

Auto-Recovery (Experimental): Integration with the copernicusmarine CLI to trigger automated re-downloads of detected corrupted files.


## Quick Start

```python


from cmdic import MarineDataValidator

# Initialize validator on your download directory
validator = MarineDataValidator(directory="./my_satellite_data")

# Run validation and automatically move corrupted files
validator.process(redownload=True)

```

## Why this exists?

This project was born out of a need for higher reliability in climate-scale marine data processing. By implementing a systematic Check-before-Process workflow, we reduce compute waste and ensure the reproducibility of scientific results.

## Contribution & Feedback


This module is proposed as a community-driven improvement for the Copernicus Marine Service ecosystem. If you encounter specific corruption patterns or have ideas for additional QA/QC metrics, feel free to open an Issue or a Pull Request.
