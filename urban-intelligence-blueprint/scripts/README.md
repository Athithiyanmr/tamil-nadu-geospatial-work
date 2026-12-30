Re-test scripts for the Tamil Nadu urban intelligence blueprint, 28 December 2026.

- load.py reads the heat dashboard's 1 km city files (tn-atlas/data). Set the environment variable `UHI_ATLAS` to that folder.
- t1.py trends for 21 cities; t2.py weather stations (needs GHCN-Daily CSVs from s3://noaa-ghcn-pds/csv/by_station/); t3.py hotspot sensitivity and dense/open contrast.
- t4.py to t6.py 25-city baseline, water, population and outline checks; t7.py end-year, coastal and regional-series checks.
- *.json are the results. build_wb.py builds the workbook; run LibreOffice recalculation afterwards.
- Python packages: numpy, scipy, pandas, rasterio, shapely, xarray, zarr, s3fs, openpyxl.

These are analysis scripts kept for checking the numbers, not a packaged tool. Nothing in tn-atlas was changed.
