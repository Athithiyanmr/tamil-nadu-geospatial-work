# Tamil Nadu geospatial and sustainable cities work

Three connected pieces on geospatial data and urban sustainability in Tamil Nadu, India.

| Folder | What it is | Start with |
| --- | --- | --- |
| `atlas-portal/` | A searchable catalogue of 336 geospatial datasets, with source links, licences and access conditions. It holds records about datasets, not the datasets | `index.html`; the inventory workbook is in `tools/` |
| `nagaram-ai/` | Nagaram AI (working name): sustainability profiles and heat findings for the 25 municipal corporations. Heat data covers 21 of them | `index.html` |
| `urban-intelligence-blueprint/` | A research report on what to build next, its workbook, and the scripts that re-tested the heat findings | `Urban_Intelligence_Blueprint_Report.md` |

Both web pages are static. Download the repository and open the `index.html` file in a browser.

## Know before you use it

- No dataset in the catalogue was downloaded or quality-tested. Links were checked on 26 December 2026.
- In this copy, Nagaram AI answers by fixed rules that match words to its data table. The full AI answers work only in its version on claude.ai, and have not been tested yet.
- The report is a draft for review, dated 28 December 2026. Its charts are left out of the Markdown copy; the city results are in the workbook.
- The heat results come from the [Urban Heat Island Mapping](https://athithiyanmr.github.io/urban-heat-island-mapping/) atlas. The scripts that read its files need a copy of that project: set the environment variable `UHI_ATLAS` to its folder.
- Maps are for orientation only and are not a legal record of boundaries.

Sources and their terms are in [DATA_SOURCES.md](DATA_SOURCES.md). No licence has been chosen for this repository yet.
