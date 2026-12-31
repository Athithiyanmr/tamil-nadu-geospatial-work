# Tamil Nadu geospatial and sustainable cities work

Three connected pieces on geospatial data and urban sustainability in Tamil Nadu, India.

| Folder | What it is | Start with |
| --- | --- | --- |
| `atlas-portal/` | A searchable catalogue of 336 geospatial datasets, with source links, licences and access conditions. It holds records about datasets, not the datasets | `index.html`; the inventory workbook is in `tools/` |
| `nagaram-ai/` | Nagaram AI (working name): sustainability profiles and heat findings for the 25 municipal corporations. Heat data covers 21 of them | `index.html` |
| `urban-intelligence-blueprint/` | A research report on what to build next, its workbook, and the scripts that re-tested the heat findings | `Urban_Intelligence_Blueprint_Report.md` |

Both web pages are static. Download the repository and open `index.html` in a browser.

To put them online for free, open the repository's Settings, then Pages, choose the `main` branch and the root folder, and save. The front page then appears at https://athithiyanmr.github.io/tamil-nadu-geospatial-work/.

## Know before you use it

- No dataset in the catalogue was downloaded or quality-tested. Links were checked on 26 December 2026.
- In this copy, Nagaram AI answers by fixed rules that match words to its data table. The full AI answers work only in its version on claude.ai. They have had one short trial of 8 questions in English and Tamil, and not every answer was fully right. The instructions were then improved, and the new version has not been tested yet.
- The report is a draft for review, dated 28 December 2026. Later changes are listed at its top.
- The heat results come from the [Urban Heat Island Mapping](https://athithiyanmr.github.io/urban-heat-island-mapping/) atlas. The scripts that read its files need a copy of that project: set the environment variable `UHI_ATLAS` to its folder.
- Maps are for orientation only and are not a legal record of boundaries.

## Licence

Free to use, change and share, with credit: MIT for the code, CC BY 4.0 for our writing and tables, and ODbL for the files that contain OpenStreetMap data. [LICENSING.md](LICENSING.md) says which files are which. Other people's data keeps its own terms, listed in [DATA_SOURCES.md](DATA_SOURCES.md).

## Running the scripts

`pip install -r requirements.txt`, then see the README in each folder. Changes are listed in [CHANGELOG.md](CHANGELOG.md).
