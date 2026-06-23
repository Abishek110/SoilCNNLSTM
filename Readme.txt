Project: Soil and Climate Dataset collection (organized by network and station)

Purpose
This repository stores and documents soil moisture, soil temperature, and related climate data collected by multiple monitoring networks (for example: COSMOS, SCAN, ISMN and local station collections). Files are provided as separate data files with a header describing the station and then time-series records.

What is in this folder
- Readme.txt : (this file) explanation and quick usage notes.
- cosmos_audit.py : audit script for COSMOS station data.
- Metadata.json : metadata used across datasets.
- ISMN_* and SCAN/ and COSMOS/ directories : raw and processed station data grouped by network and station.
- Final_SCAN/ : scripts and outputs used to combine and validate SCAN datasets (see combine_scan.py, merge_station.py, validate_master.py).

Data organization and naming conventions
- Folder layout: each network has its own folder. Inside a network folder, stations are stored in subfolders named by station.
- Dataset file name format:
  Network_Station_Variable_depthFrom_depthTo_startDate_endDate.ext
  - Example: OZNET_Widgiewa_Soil-Temperature_0.150000_0.150000_20010103_20090812.stm
  - Fields:
    - Network: network or project name (e.g., OZNET, COSMOS, SCAN)
    - Station: station identifier or name
    - Variable: variable measured (e.g., Soil-Moisture, Soil-Temperature)
    - depthFrom, depthTo: measurement depth interval in meters
    - startDate, endDate: YYYYMMDD of first/last record
    - ext: file extension. We commonly use .stm for soil temperature/moisture time series (CEOP-style)

File content format
- Header: a single header line describes the station and measurement location, typically containing: StationID, StationName, Operator, Latitude (decimal degrees), Longitude (decimal degrees), Elevation (m), depthFrom, depthTo.
  - Example header line:
    REMEDHUS   REMEDHUS        Zamarron          41.24100    -5.54300  855.00    0.05    0.05
- Records: time-series rows in UTC with the measurement value and optional quality flags.
  - Date/time format: YYYY/MM/DD HH:MM (UTC)
  - Columns typically: Timestamp, Value, ISMN_QualityFlag, Provider_QualityFlag (if present)
  - Example records:
    2005/03/16 00:00    10.30 U    M
    2005/03/16 01:00     9.80 U    M

Networks included (examples)
- COSMOS: cosmic-ray soil moisture stations. See http://cosmos.hwr.arizona.edu/ for project details and references.
- SCAN: USDA NRCS Soil Climate Analysis Network. See http://www.wcc.nrcs.usda.gov/ for details.
- ISMN: International Soil Moisture Network files and flags (files like ISMN_network_flags_descriptions.csv and ISMN_qualityflags_description.txt are included to explain quality flags used in the files).

Scripts and workflows
- Final_SCAN/combine_scan.py : combines station files into merged outputs for SCAN.
- Final_SCAN/merge_station.py : helper to merge station-level files.
- Final_SCAN/validate_master.py : validates the combined master SCAN CSV.
- cosmos_audit.py : simple audit/inspection utilities for COSMOS station data.

Quick start
1. Install Python 3.8+ (recommended).
2. From the repository root, run scripts with Python. Example to validate SCAN master file:

    python3 Final_SCAN/validate_master.py

3. To combine SCAN data (example):

    python3 Final_SCAN/combine_scan.py

Notes and recommendations
- Quality flags: consult ISMN_qualityflags_description.txt and ISMN_network_flags_descriptions.csv to interpret quality flags that appear in time-series files.
- Time zone: timestamps are stored in UTC unless otherwise noted.
- File integrity: filenames encode the time range; always check the header to confirm station coordinates and depths match expectations before merging.

If something is unclear or you need help
- Contact: the repository owner or the person who shared this dataset with you.
- If you want, I can create a short example script that reads one station file and plots the time series — tell me which variable/station you prefer.

License / attribution
- Datasets and metadata in this repository come from various official networks and projects. Respect each dataset's original license and citation requirements when using the data in publications or derived products.

End of Readme
