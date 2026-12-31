# Nagaram AI (working name)

A question-and-answer platform on sustainability in Tamil Nadu's 25 municipal corporations, similar in idea to CEEW's CRAVIS.

Open `index.html` in a browser. The map, profiles, comparison and data pages work anywhere. Full AI answers work only in the published claude.ai version; this copy answers by matching words to the data table.

- `index.html`, `style.css`, `app.js`: the page. Instructions to the AI are in `SYSTEM` in `app.js`.
- `cities.js`: the city table. `atlas.js`: dataset names from the data atlas. Both are generated.
- `heat.js`: 1 km heat results for 21 cities. Generated.
- `map.js`: district shapes from OpenStreetMap (ODbL), orientation only. Made by `../atlas-portal/tools/build_map.py`.
- `tools/build_cities.py`: official figures are typed at the top with their source. Edit, then run `python3 tools/build_cities.py`. It needs the data atlas folder next to this one, `../atlas-portal`.
- `tools/clim.py` then `tools/met.py`: temperature from NASA POWER on AWS, written to `clim.json`. `tools/lc.py`: ESA WorldCover and Copernicus DEM within 5 km of each centre, written to `lc.json`. Copy both results to `tools/source/`. They need xarray, zarr, fsspec, aiohttp, rasterio and pandas.

## Version 2: heat findings
The heat data comes from the Urban Heat Island Mapping atlas (`data/city`, summer and annual files). Its files are only read, never changed.
- `tools/heat/load.py` reads the atlas files (set the environment variable `UHI_ATLAS` to its folder). Run from one folder holding `cities.py`: `ctx2.py` (height and population per cell), `ov.py` (place names), `an.py` (trends, links, hotspots), `places.py`, `check.py` (ranges, outline share, second population map; needs `source/ghspop.json`), then `build_heat.py`.
- `FACTS` in `app.js` holds the statewide findings as typed text. Update it if the analysis is run again.
- `TOOLS` and `SYSTEM` in `app.js` set what the AI can look up and how it must reason. `checkNumbers` flags figures not found in the data.

## Version 3, 28 December 2026: corrected heat figures and a test page
- Trends say whole year or summer. Hotspot area counts land inside the outline. Residents are a range from two population maps. Day-cooler dense areas are certain only for Tiruppur. The daytime trend is called unsettled.
- `OUT` in `app.js` lists cities whose heat outline differs a lot from the area now listed for the corporation.
- `tests.js` holds the 36 test questions in English and Tamil and the Test page. It runs only in the published version, on the viewer's Claude account. Answers are saved in the page's database, collection `answers`, readable by the owner and editors only. Raise `V` in `tests.js` when the data or instructions change, so old answers are kept apart.
- The heat dashboard's 28 December data fix was checked: re-running the analysis on it gave the same results.

## 31 December 2026: number check, Tamil city names and map
- The check that compares figures in an answer with the data misread lists and tables, so it warned about correct figures. It now reads them properly. Answers saved before this have no `by: 2` mark in `check`, and the Test page ignores their old warnings.
- If Claude returns an unreadable answer, the page asks once more before giving up.
- The fixed-rule answers recognise all 25 city names in Tamil, with their usual endings.
- This step left the data and AI instructions unchanged. The next one changed the instructions.

## 31 December 2026: after the first live test
The first run used the short set on 28 December. Marks and reasons are saved on each answer (`mark`, `why`) in the private page's database, not here. Changes: outline notes travel with rankings, the year of service figures is stated, stricter rules on sources, places give the lowest number of hotspot summers and not the average, and simpler Tamil wording. `V` was raised, and the Test page still shows earlier answers.
