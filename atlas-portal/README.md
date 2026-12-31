# Tamil Nadu Geospatial Data Atlas portal

Open `index.html` in a browser. It needs no server or installation. An internet connection is used only for the typeface and for opening source links.

- `index.html`, `style.css`, `app.js`: the portal
- `data.js`: the dataset records, made from the workbook
- `catalog.jsonld`: the same records in DCAT, the W3C standard for data catalogues
- `map.js`: district, river and coast shapes for the opening map. Districts are from OpenStreetMap (ODbL)
- `tools/build_map.py`: rebuilds the district shapes from Overture Maps
- `tools/Tamil_Nadu_Geospatial_Dataset_Inventory.xlsx`: a copy of the inventory workbook
- `tools/build_data.py`: turns the workbook into `data.js` and `catalog.jsonld`

To update the records, edit the workbook, then run:

    pip install openpyxl
    python3 tools/build_data.py

Each dataset page shows its own link check date, from the workbook's Verification Log. The general wording about check dates is typed in `index.html` and `app.js`. Change it when you recheck the records.
To put the portal on a website, upload `index.html`, `style.css`, `app.js`, `map.js`, `data.js` and `catalog.jsonld` together.
