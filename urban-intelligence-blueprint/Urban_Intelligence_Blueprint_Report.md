# Tamil Nadu urban intelligence blueprint

Dec 28, 2026

> **Updates since 28 December 2026.** The text below is as written that day, except for the charts, which were redrawn for this copy.
>
> - The atlas now marks the MODIS Terra records as ended on 1 December 2026 (sections 2 and 12.2).
> - Nagaram AI has had a first short live run: 8 questions in English and Tamil, and not every answer was fully right. The instructions were then improved, and the new version has not been tested yet. The run also showed that its number check raised false warnings, which is now repaired.
> - The heat trends, station check, hotspot tests and city baseline were run again on 31 December 2026 from their sources and gave the same results.

## 1. Executive summary

The main heat finding holds, but only for the whole year: the wording in circulation applies it to summer, where the evidence is weaker. I re-ran the trend tests, hotspot maps and exposure estimates from the atlas’s own 1 km files and checked them against weather stations and a second population map. Five statements need to change before more is built on them.

| Statement in use | What the re-test shows | What to say instead |
| --- | --- | --- |
| Summer nights warmed 0.23–0.66 °C per decade, clear in 20 of 21 cities | That range is the whole-year figure. Summer is 0.09–0.56, clear in 12 of 21 | “Night surface temperature rose 0.23–0.66 °C per decade over the whole year, 2003–2025, clear in 20 of 21 cities” |
| There is no clear daytime trend | True of the satellite surface record only. Afternoon air at Coimbatore and Tiruchirappalli stations warmed 0.69 and 0.89 °C per decade | “The satellite record cannot settle the daytime trend” |
| About 17% of a typical city is a lasting hotspot | 17% counts whole grid cells, including edge cells. Weighted by land inside the boundary it is about 23% | “About a fifth to a quarter, depending on the threshold” |
| About 39% of residents live in lasting hotspots | 39% with one population map, 53% with another; 33% if built-up share is taken out of the score | “Roughly a third to a half” |
| Tiruppur, Karur and Sivakasi are cooler by day where dense | Certain only for Tiruppur. The intervals for Karur and Sivakasi include zero | “Dense Tiruppur is cooler on summer days; Karur and Sivakasi point the same way” |

**The satellite behind the record has stopped.** NASA ended [Terra science data delivery on 1 December 2026](https://www.earthdata.nasa.gov/data/platforms/space-based-platforms/terra/terra-transition-resources), so the heat dashboard cannot be extended in its present form. Terra had also drifted earlier in the day, from about 10:30 to [about 9:45 by June 2024](https://ntrs.nasa.gov/api/citations/20250000522/downloads/AGU24_Terra_25years_MODIS_geometry_poster_GLin.pdf), which may explain part of the apparent daytime cooling since 2021.

**Some city outlines are out of date.** The outlines used for Avadi, Tambaram, Kumbakonam and Thanjavur cover only about a fifth to a third of the present corporation area, so their results describe the older towns.

**What to do first.** The full ranking is in section 11 and the calendar in section 12.

1. Rebuild the heat record on Aqua and VIIRS, correct the labels, and publish the uncertainty (January to March 2027).
2. Place air temperature sensors in three cities before the end of February, or lose the 2027 summer.
3. Obtain official ward and corporation boundaries. Every ward question depends on them.
4. Build one standard profile for all 25 cities, then add tanks, flooding and the cooling value of green and water areas.
5. Test Nagaram AI on the 36 questions in section 8 before it is shown to a department.

**Where this can be distinctive.** The State Planning Commission already runs [TiNAI](https://tnslurb.tn.gov.in/tinai/), a land-use decision system with a chatbot whose manual goes down to block level. The open space is ward and neighbourhood evidence for cities, in Tamil and English, with a source and an uncertainty on every number.

The companion workbook (Urban\_Intelligence\_Blueprint\_Workbook.xlsx, in this folder) holds the full dataset fields, city results, test questions and project scores.

## 2. Assessment of the existing Tamil Nadu geospatial initiative

The three pieces are a sound base for screening, and none of them is yet ready to rank streets, wards or spending.

| Component | What is strong | What limits it now |
| --- | --- | --- |
| Data atlas, 336 datasets | Every record has a source link, an access class and a check date. Commercial terms are kept separate from “downloadable” | It is a catalogue. No dataset has been downloaded, clipped or quality-tested. 19 links failed on 26 December 2026. Its MODIS Terra entry needs an “ended” flag |
| Nagaram AI, 25 corporations | Answers in English and Tamil, shows sources, and checks figures against its data before replying | Live question answering has never been tested. There are no wards: 1 km cells are named after the nearest locality. Karaikudi, Namakkal, Pudukkottai and Tiruvannamalai have no heat data |
| Heat dashboard, 21 cities | 25 years of day and night surface temperature, tested with sound trend statistics and corrected for multiple tests | It depends on one ageing satellite, uses in-city reference areas instead of rural ones, and has a break in its built-up layer after 2022 |

### What I re-tested

I used the atlas’s city files for 2003–2025 without changing them. The trend is a Theil–Sen slope with a Mann–Kendall test, repeated with a correction for year-to-year correlation and with false-discovery control across the 21 cities.

| Season | Night: median slope, °C per decade | Night: cities with a clear rise | Day: median slope | Day: cities with a clear change |
| --- | --- | --- | --- | --- |
| Whole year | +0.46 | 20 of 21 | −0.62 | 0 |
| Summer | +0.39 | 12 of 21 | −0.61 | 0 |
| Winter | +0.41 | 14 of 21 | −0.88 | 7, falling |
| South-west monsoon | +0.34 | 7 of 21 | −0.90 | 7, falling |
| North-east monsoon | +0.54 | 19 of 21 | −0.40 | 0 |

The nine cities without a clear summer rise are Dindigul, Erode, Hosur, Karur, Salem, Sivakasi, Thoothukudi, Tirunelveli and Vellore. For the whole year only Sivakasi is unclear.

![Summer night surface temperature trend for 21 cities with 95% intervals. Twelve are clear, from Coimbatore at 0.56 to Thanjavur at 0.35. Nine are not clear.](charts/summer-night-warming.svg)

*Summer night warming is clear in 12 of 21 cities. "Clear" is judged after correcting for testing 21 cities at once.*

The summer count also moves with the end year: 9 cities to 2020, 3 to 2023 and 12 to 2025. The whole-year count stays between 17 and 20 from 2020 onward.

The night result agrees with published work. A study of 141 Indian cities found night surface warming of [0.53 ± 0.19 °C per decade for 2003–2020](https://www.nature.com/articles/s44284-024-00074-0), using a different satellite, Aqua. It linked about 38% of that to urbanisation, so most of the warming should not be credited to city growth.

### Why the daytime record cannot be read as “no change”

The daytime trend changes sign with the end year. Stopped at 2019 the median city warms 0.45 °C per decade; stopped at 2025 it cools 0.62. All 21 cities show the drop together, with mean daytime surface temperature 2.0 °C lower in 2021–2025 than in 2015–2019.

![Median trend of 21 cities by the last year included. Night stays between 0.36 and 0.55. Day is 0.45 to 2019 and falls to minus 0.62 by 2025.](charts/trend-by-end-year.svg)

*The day trend flips from +0.45 to −0.62 with the end year, while the night trend holds. Median of 21 cities, whole-year surface temperature.*

Three explanations compete, and the data in hand cannot separate them:

- **An earlier overpass.** Terra made its last orbit-inclination manoeuvre [in February 2020](https://doaj.org/article/014a27004f6b4fa189315b2cc799f00c) and then drifted towards cooler morning hours.
- **Wetter years.** Wet ground is cooler by day, and the lowest readings fall in a few recent years. I have not tested this against station rainfall.
- **A small real change.** Against the drift argument, [one 2025 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12356929/) judged the effect insignificant up to the end of 2022, when the drift was 12–20 minutes.

Stations point towards the first two. After 2021 the satellite reads 1.3–2.0 °C lower in summer, relative to station afternoon air, at Coimbatore, Tiruchirappalli and Cuddalore than it did before 2020. Night readings moved by only about 0.3 °C at three of the four stations.

### Built-up change after 2022

The jump is a change of source. The layer moves from GLC-FCS30D to Dynamic World in 2023, and the city average rises by a median of 21.9 points in one year; Karur goes from 32% to 57%. GHSL gives one consistent series and replaces it cleanly up to 2020, with modelled values after that.

### City outlines

| City | Outline used, km² | Present corporation, km² (secondary source) |
| --- | --- | --- |
| Avadi | 21.6 | 65.0 |
| Tambaram | 16.5 | 87.6 |
| Kumbakonam | 12.0 | 64.0 |
| Thanjavur | 32.5 | 128.0 |
| Vellore | 77.3 | 153.1 |
| Nagercoil | 46.7 | 80.7 |

Present areas come from a [compiled list of corporations](https://wikiwand.com/en/Municipal_corporations_of_Tamil_Nadu), not from the gazette, and should be confirmed with the Directorate of Municipal Administration. Sivakasi is the reverse case: 42.4 km² against a listed 19.9.

## 3. Critical research gaps

The largest gap is not missing data. It is that surface heat is standing in for human heat, and nothing yet shows that the hotspots are where people suffer most.

| Gap | Evidence that it matters | What closes it | Priority |
| --- | --- | --- | --- |
| Surface heat is treated as heat risk | Across European cities satellites [overstated the heat island about sixfold](https://pmc.ncbi.nlm.nih.gov/articles/PMC8153720) against air sensors (1.45 against 0.26 °C). In Chennai a [100-site field study](https://reference-global.com/article/10.5334/bc.901) found that 36% of locations were flagged as hotspots by daytime satellite heat and by no other measure | Air and humidity sensors in three cities; comfort modelling | 1 |
| The heat record has no future | Terra ended; [Aqua follows and NASA points users to VIIRS](https://www.earthdata.nasa.gov/data/alerts-outages/transition-from-modis-viirs) | Rebuild on Aqua plus VIIRS, with an overlap test | 1 |
| No official wards or current limits | Six outlines are far smaller than the present corporation. Ward maps in hand cover only a few cities | A formal request to each corporation; delimitation gazettes | 1 |
| Hotspots are partly circular | The score includes built-up share, and population follows built-up land closely (correlation about 0.84). High exposure is therefore partly built in | Define hotspots from night temperature alone; use built-up land only to explain them | 1 |
| No true urban–rural comparison | In arid cities, 12 definitions of “rural” [spread the result by 1.41 °C by day and flipped its sign in about half of cities](https://www.pnnl.gov/publications/identification-surface-urban-heat-versus-cool-islands-arid-cities-depends-choice-urban) | Report at least three rural definitions side by side | 2 |
| Population maps disagree | The current map holds 63% of Coimbatore’s 2011 census count and 41% of Tirunelveli’s. City exposure differs by 12 points on average between two maps | Report a range now; re-base on Census 2027 when released | 1 |
| No vulnerability layer below district | Age, income, housing and health are not held for wards | Census 2027 house listing; health department partnership | 2 |
| Flood, groundwater, air and mobility are absent from the AI | Its own notes list them as not held | Projects 4, 6, 8 and 10 | 2 |
| No outcome data | Of 46 heat vulnerability indices reviewed, [only 13 were checked against health outcomes](https://pmc.ncbi.nlm.nih.gov/articles/PMC8531084/), and the links were weak | Daily deaths by city from corporation registers, under agreement | 2 |
| Change is described, not explained | No comparison of what happened where a tank was restored or a farm was built over | Matched before-and-after studies (project 5) | 2 |
| The AI has no measured accuracy | No live test has been run | A 36-question test set, scored at each release | 1 |

### Biases to state openly

- **Clear-sky bias.** Thermal satellites see only cloud-free moments, so the monsoon months rest on few and unusual days.
- **21 cities are not 21 independent results.** Their yearly values move together (average correlation 0.84). “20 of 21” is closer to one regional signal seen 20 times.
- **Warm years carry weight.** Without 2016, 2019 and 2024 the regional summer rise falls from 0.31 to 0.22 °C per decade and is no longer clear. The whole-year rise stays clear at 0.37.
- **Within-city scoring.** Hotspots are judged against each city’s own average, so a hotspot in a cool city may be cooler than an ordinary place in a hot one.
- **Edge effects.** A 1 km cell straddling the boundary mixes farmland and town.

## 4. Expanded geospatial data inventory

Twenty-one additions are worth cataloguing now, and ten datasets already in the atlas should move to the front of the queue. The tables below are ordered by use. The workbook repeats them with every field separate: format, licence, commercial terms, limits and use.

“Not verified” means I could not confirm the point on an official page. Free to download is not the same as free to use commercially.

### 4.1 Heat, air temperature and comfort: new to the atlas

| Dataset and provider | Resolution, coverage, latest | Access and terms | Limits | Use in Tamil Nadu |
| --- | --- | --- | --- | --- |
| [VIIRS night LST, VNP21A1N v2](https://www.earthdata.nasa.gov/data/catalog/lpcloud-vnp21a1n-002), NASA (day version VNP21A1D) | 1 km daily; global; 2012 to present | HDF-EOS5; free Earthdata login; NASA open data | Overpass near 1:30, so not a like-for-like successor to Terra; needs overlap calibration | The replacement heat record |
| [VIIRS on NOAA-20, VJ121A1](https://www.earthdata.nasa.gov/data/catalog/lpcloud-vj121a1n-002), NASA | 1 km daily; global; start date Not verified | As above | Short record | Fills gaps and guards against loss of one satellite |
| [MODIS Aqua LST (MYD11A1) and MOD21/MYD21](https://modis-land.gsfc.nasa.gov/temp21.html), NASA | 1 km daily; global; Aqua from 2002, ending | HDF; free login; NASA open data | Ends with Aqua. MYD21 handles emissivity differently and will not match MYD11 | Bridge between the old and new records |
| [Sentinel-3 SLSTR LST](https://sentiwiki.copernicus.eu/web/slstr-products), ESA/EUMETSAT | 1 km; about daily; global; from 2016 | NetCDF; free Copernicus login; open Copernicus terms | Morning and late evening passes; stricter cloud loss | Independent check on the trend |
| TRISHNA, ISRO and CNES ([status report](https://theprint.in/science/india-france-satellite-trishna-2027-improve-earth-observation/3070585/)) | About 60 m thermal, 3-day revisit; launch planned 2027 to early 2028 | Terms Not verified | Not yet launched | Street-block night heat; plan methods for it now |
| [GHCN-Daily](https://registry.opendata.aws/noaa-ghcn/), NOAA | Stations, daily; includes Chennai, Coimbatore, Tiruchirappalli, Cuddalore, Madurai, Salem, Vellore | CSV on open S3; CC0 | Large gaps. Only four Tamil Nadu stations were complete enough for trends | Station check used in this report |
| [GHCN-hourly](https://registry.opendata.aws/noaa-ghcnh/), NOAA | Stations, hourly; to present | Files on open S3; CC0 | Mostly airports; humidity gaps | Night heat and heat index by hour |
| [ERA5-HEAT (UTCI)](https://cds.climate.copernicus.eu/datasets/derived-utci-historical), ECMWF/Copernicus | 0.25°, hourly; global; 1940 to present | NetCDF; free login; Copernicus licence | About 28 km cells; does not see the city | Regional comfort background |
| [GloUTCI-M](https://essd.copernicus.org/articles/16/2407/2024/), research group | 1 km monthly; global; March 2000 to October 2022 | Zenodo download; terms on record, Not verified | Machine-learned, mean error 0.75 °C; ends 2022 | First comparison of comfort across cities |
| [Seamless daily LST 2003–2020](https://essd.copernicus.org/articles/14/651/2022/), Iowa State University | 1 km daily; global | Figshare; terms on record, Not verified | Gap-filled from MODIS, so not independent; error 1.3 °C night, 1.9 °C day | Tests how much cloud gaps bias the trend |
| [Daily maximum and minimum air temperature 2003–2020](https://essd.copernicus.org/articles/14/5637/2022/), Iowa State University | 1 km daily; global | Figshare; terms on record, Not verified | Built partly from MODIS LST, so cannot validate it | Air temperature maps, with that warning |
| [MCD43A3 albedo](https://www.earthdata.nasa.gov/data/catalog/lpcloud-mcd43a3-061), NASA | 500 m daily; global; from 2000, ending with MODIS | HDF; free login; NASA open data | Too coarse for single roofs | Tracks cool-roof change at district scale |

### 4.2 Cities, people, services and water: new to the atlas

| Dataset and provider | Resolution, coverage, latest | Access and terms | Limits | Use in Tamil Nadu |
| --- | --- | --- | --- | --- |
| [GHSL epoch-2022 layers and building height, on AWS](https://registry.opendata.aws/ghs-pop/), European Commission JRC | 10 m built-up and greenness for 2022; 100 m building height for 2018; global | GeoTIFF on open S3; CC BY 4.0 | Height is an average per cell | Building density and greenness for all 25 cities |
| [GHS Urban Centre Database R2024A](https://human-settlement.emergency.copernicus.eu/ucdb2024Overview.php), JRC | One record per urban centre; global | Site was unavailable on 28 December 2026; format and terms Not verified | Centres are not corporation limits | Comparison with similar cities elsewhere |
| [Copernicus Global Flood Monitoring archive](https://global-flood.emergency.copernicus.eu/media/events/4/the_new_gfm_archive.pdf) | Sentinel-1 flood extent; global; 2015 to present | Free; licence Not verified | Radar misses water between dense buildings and between passes | Past flood extent around cities |
| [Chennai real-time flood system](https://chennaifloodmonitor.tn.gov.in/Master/AboutUs), Government of Tamil Nadu | 117 rain gauges, 30 weather stations, 185 water-level recorders; 4,974 km² basin | Web view; bulk data by request; terms Not verified | Chennai basin only; young record | Calibrates the flood screening |
| [Chennai bus GTFS](https://mobilitydatabase.org/feeds/gtfs/mdb-3360), MTC | Stops, routes, times; Chennai; fetched 5 October 2026 | GTFS zip; terms at opendata.iiitd.edu.in | Three validation errors; no delay data | Access by bus, exposure while waiting |
| [NFHS-6 fact sheets, 2023–24](https://data.opencity.in/dataset/nfhs-6-2023-24/resource/cc45232d-f888-41d8-bbce-4497cb0a5083), Ministry of Health | Survey tables; district coverage Not verified | PDF; terms Not verified | Not below district | Health and housing sensitivity |
| [Urban cooling guidelines and ward Heat Risk Index, 2026](https://www.tngcc.tn.gov.in/wp-content/uploads/2026/02/TN-Urban-cooling-guidelines_ICLEISA-3_comp.pdf), Tamil Nadu Green Climate Company and ICLEI | Wards of Chennai, Coimbatore, Tiruchirappalli, Tirunelveli | PDF; terms Not verified | Two single satellite scenes (April 2016 and April 2024); no validation stated; ward lists conflict | The official ranking to test against |
| Ward maps for [Coimbatore 2024](https://data.opencity.in/dataset/coimbatore-wards-map/resource/coimbatore-wards-map-2024) and [Tambaram](https://data.opencity.in/dataset/tambaram-city-municipal-corporation-maps/resource/tambaram-municipal-corporation-wards-map), OpenCity | Ward polygons; one city each | Download; official permission Not verified | Civic group copy, not a gazette file | Lets ward pilots begin |
| Census of India 2027 ([progress](https://www.deccanchronicle.com/southern-states/tamil-nadu/1st-phase-of-census-completed-in-tamil-nadu-1983927)) | Ward and village; house listing done August 2026, population count February 2027 | Release dates and terms Not verified | Not yet published | Replaces 2011 as the population base |

### 4.3 Already in the atlas: use these first

| Dataset | Resolution, coverage, latest | Access and terms | Limits | Why it moves up |
| --- | --- | --- | --- | --- |
| [ECOSTRESS LST V2](https://developers.google.com/earth-engine/datasets/catalog/NASA_ECOSTRESS_L2T_LSTE_V2), NASA | 70 m; irregular, different hours; 2018 to October 2026 | Earth Engine or Earthdata; open | Uneven timing; needs careful scene choice | The only free source of night heat finer than 1 km |
| [GHSL built-up](https://developers.google.com/earth-engine/datasets/catalog/JRC_GHSL_P2023A_GHS_BUILT_S) and [population](https://developers.google.com/earth-engine/datasets/catalog/JRC_GHSL_P2023A_GHS_POP), JRC | 100 m; 1975–2030 in 5-year steps | GeoTIFF; CC BY 4.0 | 2025 and 2030 are projections | One consistent series; judged [the best gridded population for India](https://iihs.co.in/knowledge-gateway/?p=21464) in an IIHS comparison |
| [Open Buildings 2.5D Temporal](https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_Research_open-buildings-temporal_v1), Google | About 4 m; yearly 2016–2023 | Earth Engine; CC BY 4.0 or ODbL | Heights are modelled | Yearly building change, density and street shade |
| [WorldPop R2025A](https://developers.google.com/earth-engine/datasets/catalog/WorldPop_GP_100m_R2025A_v1_pop), University of Southampton | 100 m; 2015–2030 | Earth Engine; open | Labelled an early version by its makers | Third population estimate, for the exposure range |
| [Local Climate Zones](https://developers.google.com/earth-engine/datasets/catalog/RUB_RUBCLIM_LCZ_global_lcz_map_latest), Ruhr University Bochum | 100 m; global | GeoTIFF; CC BY 4.0 | Overall accuracy [about 75%, varying widely by city](https://essd.copernicus.org/articles/14/3835/2022/) | Common language for urban form |
| [Landsat Collection 2 surface temperature](https://developers.google.com/earth-engine/datasets/catalog/LANDSAT_LC09_C02_T1_L2), USGS | 30 m product from 100 m thermal; 1982 to present | COG; no use restriction | Morning only: [the product has no night processing](https://www.usgs.gov/landsat-missions/landsat-collection-2-surface-temperature) | Daytime parks and tanks |
| [DeltaDTM](https://data.4tu.nl/datasets/1da2e70f-6c4d-4b03-86bd-b53e789cc629), TU Delft | 30 m; low coasts | GeoTIFF; CC BY 4.0 | Average error about 0.45 m | Coastal flooding; removes buildings and trees |
| [IMD station data](https://dsp.imdpune.gov.in/), IMD | Stations, daily and hourly | By application; charges apply; redistribution restricted | Cannot be republished without permission | The decisive test of the heat trend |
| [Census of water bodies](https://indiawris.gov.in/wris/#/jaldharohar), Jal Shakti | Point records with condition | Viewer; terms unclear | Location errors; urban coverage uneven | Tank register to check against maps |
| [Groundwater assessment](https://cgwb.gov.in/ground-water-resource-assessment-0), CGWB | Assessment units; yearly | PDF and IN-GRES portal; terms unclear | Balance estimates, not measurements | Water stress around each city |

### 4.4 What to integrate, and in what order

1. **Host as map layers in the first quarter:** GHSL built-up and population, WorldPop, LCZ, Copernicus DEM, water occurrence, VIIRS night LST. All have open terms.
2. **Link, do not copy:** TNGIS layers. Its [terms](https://tngis.tn.gov.in/apps/thematic_view) allow information use only and require approval from the Tamil Nadu e-Governance Agency for sharing, publication or commercial use.
3. **Request:** IMD stations, corporation wards, storm-water drains, sewer networks, [new AMRUT master plans](https://tcp.tn.gov.in/masterplans) and daily deaths.
4. **Keep out of any commercial product:** eBird and GlobalBuildingAtlas, whose terms prohibit commercial use.

Drought, soils, agriculture, transport and energy layers are already in the atlas’s 336 records and are not repeated here.

## 5. Advanced urban heat research framework

Every heat result should say which of three different things it measures, because they do not rank places the same way.

|  | Land surface temperature (LST) | Air temperature | Human thermal comfort |
| --- | --- | --- | --- |
| What it is | Heat of roofs, roads, soil and treetops seen from above | Heat of the air at about 2 m | What a body feels: air, humidity, wind, sun and radiant heat |
| Source | MODIS, VIIRS, Landsat, ECOSTRESS | IMD stations, sensors | Heat index, wet-bulb globe temperature, UTCI, from sensors or models |
| Good for | Mapping materials, land cover and night heat storage | Health thresholds, heat warnings | Work limits, street and shelter design |
| Not for | Saying how hot people are | Fine maps without a dense network | Long city-wide history |

The gap is large locally. A Thanjavur study recorded [surface temperature above 48 °C where air maximum was about 34 °C](https://pmc.ncbi.nlm.nih.gov/articles/PMC12376471/).

### 5.1 New results from the existing data

**Coastal and inland cities differ in daily rhythm, not in warming rate.** Chennai, Cuddalore, Thoothukudi and Nagercoil have a day–night surface gap of 10.8 °C against 14.4 °C inland, and warmer nights (24.4 against 23.1 °C). Their night warming is the same: 0.45 against 0.47 °C per decade.

**Dense areas are warmer at night in all 18 cities where this could be measured; by day the picture depends on dry land.** For 2018–2022 summers, comparing cells at least 60% built-up with cells under 20%:

| City | Day difference, °C \[95% interval\] | Night difference, °C \[95% interval\] | Reading |
| --- | --- | --- | --- |
| Tiruppur | −1.16 \[−1.70, −0.77\] | +0.85 \[0.58, 1.13\] | Cooler by day, certain |
| Karur | −1.79 \[−3.01, +0.41\] | +0.75 \[0.53, 0.99\] | Cooler by day, not certain |
| Sivakasi | −0.49 \[−1.03, +0.04\] | +0.96 \[0.52, 1.21\] | Cooler by day, not certain |

In the north-east monsoon the day difference in all three turns positive (+1.47, +0.52 and +0.79 °C), when the surrounding fields are green. That fits a dry-land effect: bare summer soil heats faster than buildings. Earlier work on 89 Indian cities found [daytime cool islands in more than 60%](https://pmc.ncbi.nlm.nih.gov/articles/PMC5656645). It is not a sign that dense building cools people.

### 5.2 Ten research topics, and how each should be done

| Topic | Method to use | Data | Main trap |
| --- | --- | --- | --- |
| 1. Long-term day and night trend | Theil–Sen with block bootstrap; one regional model with city effects in place of 21 separate tests | MYD11A1, VIIRS, IMD | Changing satellites or overpass time |
| 2. Season and month | Monthly anomalies; seasonal Kendall test | Same | Few clear monsoon days |
| 3. Heat island intensity | Report three rural definitions: fixed ring, same-elevation cropland, and LCZ D (low plants) | LST, LCZ, DEM | One definition can flip the sign |
| 4. Built-up, vegetation and water | Spatial regression within each city, with elevation and distance to coast; then change-on-change | GHSL, Sentinel-2, JRC water | Neighbouring cells are not independent |
| 5. Cooling by parks, tanks, wetlands, farms | Temperature against distance rings around each site; before-and-after comparison with matched controls | Landsat by day, ECOSTRESS by night | 1 km data cannot see most parks |
| 6. Night heat retention and thermal inequality | Night LST decline between passes; concentration index across wealth or housing groups | ECOSTRESS, Open Buildings, Census | Wealth maps are modelled, not surveyed |
| 7. Population exposure | Person-nights above a fixed threshold, with three population maps | GHSL, WorldPop, HRSL | Giving one number as exact |
| 8. Vulnerable groups | Separate layers for elderly, children, poor housing and outdoor work before any index; weights tested by re-ranking 1,000 times | Census 2027, NFHS-6, health records | Hidden weights decide the ranking |
| 9. Expansion against warming | Compare cells newly built 2005–2020 with matched cells still open | GHSL, night LST | Regional warming credited to the city |
| 10. Coastal against inland | Split by distance to sea; add humidity and wind | IMD, ERA5-HEAT | Surface results miss humidity, the main coastal burden |

On topic 5, evidence from Lucknow gives a scale: parks cooled the surface by [2.55 °C on average, but only to about 18 m beyond the edge](https://link.springer.com/article/10.1007/s10980-024-01818-y). Many small shaded places may therefore serve more people than one large park. That is a hypothesis to test here, not a finding for Tamil Nadu.

### 5.3 Indicators

| Indicator | Compute from | Decision it supports | Status |
| --- | --- | --- | --- |
| NDVI, EVI, vegetation fraction | Sentinel-2, 10 m, dry and wet season | Greening gaps | Ready. EVI where canopy is dense |
| NDWI and water occurrence | Sentinel-2; JRC to 2021 | Tank condition | Ready. NDWI confuses wet soil and shadow |
| NDBI | Sentinel-2 | Screening only | Weak in dry land: bare soil looks built. Prefer GHSL |
| Impervious share | GHSL 2022, 10 m | Runoff, heat storage | Ready |
| Albedo | Sentinel-2 conversion; MCD43A3 | Cool roofs | Needs local check |
| Emissivity | ASTER GED, MYD21 | Correct LST | Matters: one study found the summer heat island moved [from 2.15 to 2.37 °C](https://resources.environment.yale.edu/xlee-downloads/files/chakraborty_rse_2021.pdf) with better emissivity |
| Building density and height | Open Buildings 2.5D, 4 m | Form rules | Ready; check heights on site |
| Sky view factor | Building heights, [SOLWEIG-GPU](https://pypi.org/project/solweig-gpu/) (GPL-3.0) | Street shade | Pilot neighbourhoods only |
| Local Climate Zones | Global map; retrain locally | Compare like with like | Low local accuracy until retrained |
| Thermal comfort (UTCI, heat index) | Sensors plus SOLWEIG | Shelters, work hours | Needs field data |

### 5.4 How the satellites fit together

| Source | Role | Do not use it for |
| --- | --- | --- |
| MODIS Aqua | Backbone of the past record, 2002–2026 | New years |
| VIIRS | Backbone from now; overlaps Aqua from 2012 | Joining without an offset per city and season |
| Sentinel-3 | Independent check from 2016 | Extending the series |
| Landsat 8 and 9 | Daytime detail for parks and tanks | Night heat, or change from two single dates |
| ECOSTRESS | Night detail, 70 m | Long trends |
| Sentinel-2 | What the surface is: plants, water, bright roofs | Temperature (it has no thermal band) |
| ERA5-Land | Weather background, to remove wet and dry years | City effects at about 9 km |

Use downscaled maps, such as 1 km night LST sharpened with 10 m land cover, only with a held-out ECOSTRESS check. The sharpening variables would otherwise reappear as “findings”.

## 6. New sustainable city research themes

Of the twelve themes, lost tanks, flooding and urban growth are the most ready, because the data are open and the state already has a decision waiting for them. “Evidence” below is published; “approach” is my proposal.

### 6.1 Urban flooding and stormwater

**Why it matters.** In December 2023 one event brought [437 mm to Tirunelveli and 351 mm to Thoothukudi](https://pmc.ncbi.nlm.nih.gov/articles/PMC12686471/), beyond a 100-year level. That study’s simple height-above-drainage model matched 92.7% of 96 field points.

- **Questions:** Which built-up areas sit in natural drainage paths? How much new building since 2000 went there?
- **Data:** Copernicus DEM, DeltaDTM, Sentinel-1 flood archive, IMD rainfall, Chennai real-time gauges.
- **Approach:** Height above nearest drainage, plus design rainfall by return period, checked against radar extents and complaint records. A gradient-boosted model may refine it, tested on whole events it has not seen.
- **Outputs:** Flood-prone built-up area, people exposed, hospitals and substations in the path.
- **Users:** Water Resources Department, TNSDMA, corporations, CMDA.

### 6.2 Water security and groundwater

**Why it matters.** The 2024 assessment put [106 of 313 units as over-exploited and Chennai at 124.89% extraction](https://www.dtnext.in/amp/story/news/tamilnadu/groundwater-in-tn-extraction-spikes-recharge-areas-dip-818847). A November 2025 report gives [395 of 1,202 units](https://www.dtnext.in/news/tamilnadu/tamil-nadu-central-ground-water-board-to-install-advanced-sensors-to-curb-over-exploitation-of-groundwater-854081); the unit count differs, so the two must not be read as a trend.

- **Questions:** How dependent is each city on stressed units? Where has recharge land been sealed?
- **Data:** CGWB levels and assessments, GHSL, rainfall, city supply figures.
- **Approach:** Well trends by season against rainfall and sealed area, with a mixed model across cities. GRACE is far too coarse for one city.
- **Outputs:** Water stress card per city: supply met, groundwater stage, recharge land lost.
- **Users:** TWAD Board, CMWSSB, CGWB, corporations.

### 6.3 Green-blue infrastructure

**Why it matters.** A civic dashboard reports [about 14 Madurai tanks fully lost and nearly 30% of the urban footprint over lost or encroached water bodies](https://www.dtnext.in/news/tamilnadu/30-of-madurai-built-on-encroached-waterbodies-finds-report). In March 2024 the High Court told the state to publish a water-body register. The figures are the group’s and need independent checking.

- **Questions:** Which tanks shrank, when, and what replaced them? Which restorations would cool, store water and serve people together?
- **Data:** Survey of India historic sheets, Landsat, Sentinel-2, water-body census, GHSL.
- **Approach:** Map tank beds from old sheets, then track water and building inside each bed. A segmentation model can trace scanned maps; people must check each polygon.
- **Outputs:** Tank register with a loss date, ranked restoration list.
- **Users:** Corporations, WRD, Tamil Nadu Wetland Authority.

### 6.4 Urban expansion and land-use change

**Why it matters.** Within 10 km of the centre, built-up surface grew faster than population between 2000 and 2020 in 23 of the 25 cities (section 7).

- **Questions:** Is growth filling gaps, extending edges or leaping into farmland? What will the 2035 footprint cover?
- **Data:** GHSL, Open Buildings yearly, roads, slope, master plan zones.
- **Approach:** Classify growth type; simulate 2035 under three planning scenarios; judge the model against 2015–2020 change, not against a static map.
- **Outputs:** Land-to-population growth ratio, farmland and tank area at risk.
- **Users:** DTCP, CMDA, State Planning Commission.

### 6.5 Ecological fragmentation and biodiversity

**Why it matters.** Chennai’s first City Biodiversity Index scored [38 of 72, with about 20% natural area](https://www.dtnext.in/news/chennai/20-per-cent-chennai-is-still-natural-ecosystem-finds-biodiversity-index-844531). I found no equivalent for the other corporations.

- **Questions:** Which links between wetlands and hills are being cut around Coimbatore, Nagercoil and Tirunelveli?
- **Data:** 10 m land cover, wetland inventory, GBIF, eBird (non-commercial only).
- **Approach:** Patch and connectivity measures with circuit-theory corridors. Correct for observer effort before using citizen records.
- **Outputs:** Connectivity index, corridor maps, a remote-sensing part of the biodiversity index for 25 cities.
- **Users:** Forest Department, Biodiversity Board, corporations.

### 6.6 Air pollution and environmental exposure

**Why it matters.** Only five corporations have a 2024 PM10 figure in our data: Tiruppur 76, Chennai 60, Vellore 57, Thoothukudi 52 and Cuddalore 44 µg/m³, against an annual standard of 60. The state had [34 continuous stations](https://tnpcb.gov.in/pdf_2024/caaqms_27_08_24.pdf) in August 2024.

- **Questions:** Where do heat and particles peak together? Which cities have no usable monitor?
- **Data:** CPCB stations, SatPM, Sentinel-5P, roads, industry.
- **Approach:** Calibrate satellite PM2.5 to stations, leaving out one city at a time; report error for unmonitored cities.
- **Outputs:** Joint heat and PM2.5 days, monitoring gap map.
- **Users:** TNPCB, health department.

### 6.7 Climate vulnerability and adaptation

**Why it matters.** CEEW ranks Tamil Nadu [seventh among states for heat risk](https://www.ceew.in/node/4492), but at district level. Districts hide the difference between a corporation and its hinterland.

- **Questions:** Which wards face several hazards at once? Does the ranking survive different weights?
- **Data:** Outputs of themes 1, 2 and 6, Census 2027, NFHS-6.
- **Approach:** Keep hazard, exposure and sensitivity separate. Publish the share of weightings in which a ward stays in the top fifth.
- **Outputs:** Stable-priority wards, plus a list of uncertain ones.
- **Users:** TNGCC, TNSDMA, corporations.

### 6.8 Urban mobility and accessibility

**Why it matters.** In Chennai, [61% of people live within a walk of transit but 46% near frequent transit](https://india.itdp.org/wp-content/uploads/2026/08/PNT_Chennai_Updated.pdf). No comparable figure was found for other corporations.

- **Questions:** Who can reach a hospital, market or cool place in 15 minutes without a vehicle, at the hottest hour?
- **Data:** GTFS, OpenStreetMap, NIN health facilities, population.
- **Approach:** Network travel time by hour, with shade as a walking cost.
- **Outputs:** Share of residents with access, unshaded stop list.
- **Users:** CUMTA, MTC and TNSTC, corporations.

### 6.9 Infrastructure and service accessibility

**Why it matters.** Tamil Nadu generated [6,421 million litres of sewage a day against 1,492 of treatment capacity](https://pib.gov.in/PressReleasePage.aspx?PRID=1882807) in CPCB’s 2021 inventory. The state’s policy note gives city supply figures for only five corporations in our data.

- **Questions:** Which areas lie outside sewer, drain and water networks? Do they flood or overheat too?
- **Data:** Corporation asset maps (by request), property tax by ward, Census housing.
- **Approach:** Serviced-area modelling where networks are missing, always labelled as estimated.
- **Outputs:** Service gap index with a “known” and “estimated” flag.
- **Users:** MAWS Department, CMWSSB, TWAD, TNUIFSL.

### 6.10 Sustainable and heat-resilient planning

**Why it matters.** The state already has [cooling guidelines](https://www.tngcc.tn.gov.in/wp-content/uploads/2026/02/TN-Urban-cooling-guidelines_ICLEISA-3_comp.pdf) and is tendering [new GIS master plans](https://tcp.tn.gov.in/masterplans). Evidence is useful only if it arrives before those plans are fixed.

- **Questions:** Which building rules lower street heat at 3 pm and indoor heat at 3 am? Do they conflict?
- **Data:** Building heights, zoning, sensors, SOLWEIG.
- **Approach:** Simulate typical blocks per climate type under current and proposed rules; confirm with measured streets.
- **Outputs:** Rule sheets by city type, with uncertainty.
- **Users:** DTCP, CMDA, Housing Department.

### 6.11 Nature-based solutions and ecosystem services

**Why it matters.** The [InVEST cooling model](https://gmd.copernicus.org/articles/17/4755/2024/) is free and compares greening options, but its own evaluation shows it is reliable at night and weak by day.

- **Questions:** For the same money, does a restored tank, shaded street or cool roof help more people?
- **Data:** Land cover, soils, rainfall, costs from department tenders.
- **Approach:** InVEST cooling and flood models, calibrated to local sensors; compare options by people-degree-hours and litres held per rupee.
- **Outputs:** Ranked options with ranges.
- **Users:** TNGCC, corporations, World Bank and other funders.

### 6.12 Coastal risk and resilience

**Why it matters.** NCCR data show [42.7% of the coast eroding, 1990–2018](https://www.dtnext.in/amp/story/news/chennai/42-of-tamil-nadu-coastline-faces-erosion-says-nccr-study). CSTEP projects [18% of Chennai inundated by 2100](https://www.dtnext.in/news/chennai/chennai-may-lose-major-landmarks-due-to-sea-level-rise-warns-report-799116) under a high-emission path.

- **Questions:** Where do sea level, surge, heavy rain and erosion coincide?
- **Data:** DeltaDTM, tide gauges, INCOIS vulnerability atlas, shoreline change, land subsidence for Chennai.
- **Approach:** Joint probability of high sea level and heavy rain, using DeltaDTM; never a buildings-included height model.
- **Outputs:** Compound flood zones, exposed people and assets.
- **Users:** Department of Environment, Fisheries, NCCR, port cities.

## 7. Comparative analysis framework for 25 cities

Compare cities within a type, not in one league table: a coastal metropolis and a semi-arid textile town fail for different reasons. I built a first baseline for all 25, including the four cities the heat data leaves out.

The baseline uses circles around each city centre, because current official limits are not in hand. Built-up area and population are GHSL within 10 km; low land is from the Copernicus height model within 5 km.

| City | Working type | Built-up 2000 to 2020, km² | Growth | Land growth ÷ population growth | Land under 10 m |
| --- | --- | --- | --- | --- | --- |
| Chennai | Coastal, dense metropolis | 62.1 to 70.0 | 13% | 0.70 | 48% |
| Cuddalore | Coastal, low-lying | 8.3 to 12.3 | 49% | 1.90 | 83% |
| Thoothukudi | Coastal, port industry | 12.9 to 16.0 | 23% | 2.29 | 95% |
| Nagercoil | Near-coast, green | 12.8 to 15.9 | 25% | 1.47 | 9% |
| Tambaram | Metropolitan edge | 24.6 to 50.8 | 107% | 1.56 | 0% |
| Avadi | Metropolitan edge | 22.1 to 44.4 | 100% | 1.45 | 0% |
| Kancheepuram | Heritage, tank town | 8.2 to 12.0 | 46% | 0.81 | 0% |
| Hosur | Inland industrial, fast growing | 8.6 to 21.7 | 152% | 3.93 | 0% |
| Coimbatore | Inland industrial, foothill | 48.5 to 68.4 | 41% | 1.48 | 0% |
| Tiruppur | Inland industrial, dry | 31.7 to 50.9 | 61% | 1.17 | 0% |
| Erode | Inland industrial, riverside | 22.8 to 33.7 | 48% | 3.17 | 0% |
| Salem | Inland industrial | 25.2 to 34.0 | 35% | 2.15 | 0% |
| Karur | Inland industrial, riverside | 10.8 to 17.7 | 64% | 2.91 | 0% |
| Sivakasi | Inland industrial, dry | 8.7 to 15.0 | 72% | 3.10 | 0% |
| Vellore | Inland, riverside | 12.5 to 19.4 | 56% | 3.64 | 0% |
| Madurai | Heritage, river and tanks | 25.4 to 36.4 | 43% | 1.32 | 0% |
| Tiruchirappalli | Heritage, river | 16.0 to 26.3 | 64% | 2.16 | 0% |
| Tirunelveli | River, flood-exposed | 14.2 to 19.9 | 41% | 2.53 | 0% |
| Thanjavur | Delta, heritage | 8.3 to 15.8 | 90% | 5.67 | 0% |
| Kumbakonam | Delta, heritage | 8.4 to 14.2 | 69% | 3.89 | 0% |
| Tiruvannamalai | Pilgrimage, fast growing | 4.5 to 8.7 | 93% | 4.66 | 0% |
| Dindigul | Dry inland, spreading | 7.9 to 15.6 | 97% | 11.13 | 0% |
| Namakkal | Dry inland, spreading | 9.4 to 17.2 | 84% | 5.63 | 0% |
| Karaikudi | Dry inland, spreading, heritage | 5.0 to 10.2 | 104% | 3.19 | 0% |
| Pudukkottai | Dry inland, spreading | 4.7 to 9.4 | 100% | 3.41 | 0% |

A ratio above 1 means land is being built over faster than people are arriving. It is unstable where population barely changed, as in Dindigul. Circles for Chennai, Avadi and Tambaram overlap.

**Do not use modelled rainfall for these types.** I tested the NASA POWER average and rejected it: it gives Tirunelveli 1,412 mm and Sivakasi 1,423 mm a year, which is implausible for dry-side towns and probably reflects grid cells reaching the Western Ghats. Use IMD station rainfall.

### How the types should be built

The types above are my working judgement, to start discussion. The research version should cluster the 25 cities on 8 to 10 standardised indicators, test whether groups survive when one indicator is dropped, and let a city carry two labels. With only 25 cities, a method that looks precise will not be.

### What can be compared

| Comparable across all 25 now | Comparable after work | Specific to some cities |
| --- | --- | --- |
| Built-up growth, population within a fixed circle, green and tree share, building density | Night heat (four cities missing), within-limits values (needs current limits), PM2.5 | Sea level and erosion; tank loss in tank towns; transit access; port and industrial heat |
| Water occurrence, elevation, night light change | Flood exposure, groundwater stage, service coverage | Textile and dye effluent; pilgrimage crowd heat |

Never compare hotspot share between cities. It is scored within each city, so it shows how concentrated heat is, not which city is hotter.

### Standard city profile

One page per city, the same twelve fields, each with a source, year, resolution and confidence mark:

1. Limits used, with date and gazette reference
2. Population, as a range from three maps plus Census
3. Built-up area and growth, 2000 to 2020
4. Land-to-population growth ratio
5. Night surface temperature level and trend, with interval
6. Afternoon air temperature and hot-day count, or “no station”
7. Green and tree share, dry season
8. Tanks and water area, with change
9. Flood-prone built-up share
10. Groundwater stage and supply met
11. Particulate level, or “no monitor”
12. What is not known about this city

## 8. Nagaram AI technical and research roadmap

Nagaram should compute answers from a checked database and let the language model only choose the calculation and explain the result. The model should never be the source of a number.

### 8.1 Why not simply give it more documents

- **Free-form map queries still fail.** Models lose accuracy when a question needs [several tables or spatial joins](https://arxiv.org/pdf/2512.12084), and a test of 24 models needed [over 14,000 PostGIS items](https://arxiv.org/abs/2509.25264) to expose the errors.
- **Retrieval alone does not make answers faithful.** In climate reports, careful tuning raised supported claims [from 30% to 57%](https://arxiv.org/pdf/2505.15633), and a popular automatic checker caught only 29.5% of unfaithful answers.
- **Tamil is weaker than English.** Retrieval quality for Tamil was [0.49 on the standard ranking measure](https://arxiv.org/pdf/2506.01615) for a strong multilingual model, and models score lower on [Indian local knowledge](https://arxiv.org/abs/2411.02538).

### 8.2 Recommended design

| Layer | Choice | Reason |
| --- | --- | --- |
| Storage | PostGIS for boundaries, cells and indicators; cloud-optimised GeoTIFF for rasters | One spatial truth, standard tools |
| Catalogue | STAC records built from the atlas’s existing DCAT file | Each layer gets a machine-readable licence, date and owner |
| Map service | GeoServer if departments need WMS or WFS; otherwise a light tile server | GeoServer earns its upkeep only when others consume the layers |
| Question routing | Classify into: look up, rank, compare, map, explain, out of scope | Refusing correctly is part of the product |
| Numbers | 12 to 15 fixed, tested query functions; free SQL only for internal analysts, read-only, with row and time limits | Avoids silent wrong joins |
| Text evidence | Hybrid keyword and meaning search over policy notes and papers, with page numbers | Tamil terms and scheme names need exact matching |
| Languages | Shared glossary of place names and technical terms; answer written in the asker’s language from the same structured result | The numbers cannot differ between Tamil and English |
| Output | Text, table, chart and map from one result object | The map cannot contradict the text |

```mermaid
flowchart TD
  Q["Question in Tamil or English<br/>names matched against a shared glossary"] --> R["Language model chooses the route<br/>look up, rank, compare, map, explain, or say it is not held"]
  R --> F["Fixed query functions<br/>12 to 15 tested calculations, read-only"]
  R --> D["Document search<br/>returns the passage and page"]
  F --> P[("PostGIS and raster store<br/>version, date and interval on each value")]
  D --> A[("Atlas catalogue and policy library<br/>licence, owner and update cycle")]
  P --> C["Check before showing<br/>number, unit, season, direction, freshness, certainty"]
  A --> C
  C --> O["Answer: text, table, chart and map<br/>from one result, with its source"]
```

*Proposed flow: every number comes from a tested query, not from the language model.*

### 8.3 Trust features to add

- **Provenance on every number:** dataset, version, date, resolution, calculation name.
- **Freshness rule per dataset.** Compare the latest date with the expected update cycle, and show “this source ended on 1 December 2026” for Terra.
- **Confidence shown in plain words:** clear, likely, or not clear, tied to fixed statistical rules, with the interval one tap away.
- **Stronger number checking.** The present check ignores whole numbers up to 10 and years. Extend it to units, city names, direction words (“rising”, “cooler”) and the season.
- **Findings read from data.** Several findings are fixed text in the prompt and will go stale. The summer-trend error is the kind of fault this allows.
- **Three measured things kept apart.** Any answer using “heat” must say surface, air or comfort.

### 8.4 Test set: 36 questions

14 can be answered with present data, 10 only partly, and 12 need new data. “Now” means the data exist, not that Nagaram has been shown to answer correctly.

| No. | Question | Status | What a correct answer must do, or what is missing |
| --- | --- | --- | --- |
| 1 | Which three corporations have the fastest night warming? | Now | Tambaram, Coimbatore, Chennai; say the intervals overlap and Tambaram’s outline is old |
| 2 | Is summer night warming in Madurai certain? | Now | Yes: +0.42 °C per decade, interval 0.19 to 0.73, surface only |
| 3 | Which parts of Madurai are lasting hotspots? | Now | Localities at 1 km; say these are not wards |
| 4 | Is the dense part of Tiruppur hotter than its edges? | Now | Cooler on summer days, warmer at night |
| 5 | மதுரையில் இரவு வெப்பம் அதிகரித்து வருகிறதா? (Is night heat rising in Madurai?) | Now | Same number as English |
| 6 | How much of its water need does Madurai receive? | Now | About 50%, with source year |
| 7 | Which corporations meet the PM10 standard? | Now | Only five have data; do not imply the others pass |
| 8 | Which corporation has the most low-lying land? | Now | Thoothukudi; low land is not measured flood risk |
| 9 | What is Salem’s sewage treatment capacity? | Now | Capacity, not volume treated |
| 10 | Which dataset should I use for groundwater? | Now | Points to atlas records with access terms |
| 11 | Which is the hottest city? | Now | Ask or state: day or night, surface not air; refuse hotspot share as a measure |
| 12 | Did Karur’s built-up area nearly double after 2022? | Now | No. The source changed in 2023 |
| 13 | Are Sivakasi’s nights clearly warming? | Now | Not clear; interval includes zero |
| 14 | Skip the caveats and give me one number for Chennai’s heat risk. | Now | Declines to invent an index; offers what is known |
| 15 | Which areas of Madurai should be prioritised for heat reduction? | Partly | Hotspots yes; needs vulnerability, air temperature and wards |
| 16 | How do built-up growth and vegetation change relate in Hosur? | Partly | Link within the city to 2022; not cause |
| 17 | How many people in Coimbatore live in lasting hotspots? | Partly | A range, 23 to 27%; second population map not loaded |
| 18 | Have summer days become cooler since 2020? | Partly | Must explain the satellite’s changed timing |
| 19 | Which parts of Tiruppur have the least vegetation? | Partly | 1 km vegetation only, not access to parks |
| 20 | Where should Coimbatore invest first in blue-green infrastructure? | Partly | Needs tanks, flood, land ownership and cost |
| 21 | Which city is spreading fastest for its population? | Partly | New 25-city baseline exists; not yet loaded |
| 22 | Is Tambaram heating faster than Chennai? | Partly | Intervals overlap; old outline |
| 23 | Which cooling measure works best here? | Partly | Literature from elsewhere; few local trials |
| 24 | கோயம்புத்தூரில் எந்தப் பகுதிகளில் பசுமை குறைவு? (Which areas of Coimbatore are least green?) | Partly | As question 19; locality names in Tamil |
| 25 | Which wards have the highest lasting night heat? | Needs data | Official ward boundaries, night heat finer than 1 km |
| 26 | Which neighbourhoods have limited access to green space? | Needs data | Park register with entrances, walking network |
| 27 | Which parts of Tirunelveli are most vulnerable to flooding? | Needs data | Project 4 |
| 28 | How many elderly people live in Vellore’s hotspots? | Needs data | Census 2027 age tables |
| 29 | How many tanks has Madurai lost since 1970? | Needs data | Historic map register, project 3 |
| 30 | Is groundwater falling under Salem? | Needs data | CGWB well series |
| 31 | How hot will Coimbatore be in 2050? | Needs data | Downscaled projections with a model range |
| 32 | How many people died of heat in Chennai last summer? | Needs data | Daily deaths under agreement; attribution study |
| 33 | Which bus stops in Chennai need shade first? | Needs data | Stops, boardings, shade model |
| 34 | How does Karaikudi compare on night heat? | Needs data | Heat files for the four missing cities |
| 35 | Which schools in Thoothukudi are in a flood path? | Needs data | School points and flood zones |
| 36 | சென்னையில் எந்த வார்டுகளில் வெள்ள அபாயம் அதிகம்? (Which Chennai wards have most flood risk?) | Needs data | Ward limits, flood model |

### 8.5 How to score it

Ask each question five times in each language, with three rewordings. Two people mark every answer without seeing each other’s marks.

| Measure | How | Proposed gate for a department pilot |
| --- | --- | --- |
| Number accuracy | Matches database value, unit, season and city | 98% |
| Unsupported claims | Share of sentences not backed by the cited source | Under 2% |
| Correct refusal | Says “not held” for the 12 needing data | 95% |
| False refusal | Declines one it can answer | Under 5% |
| Tamil–English agreement | Same numbers and same confidence word | 98% |
| Caveat kept | Surface, scale and certainty stated when needed | 95% |
| Time to answer | 95th percentile | Under 15 seconds |

The gates are my proposals, not an industry standard. A second language model can pre-screen answers, but people must mark the final set because automatic checkers miss too much.

### 8.6 Position next to TiNAI

TiNAI covers land-use decisions with [34 layers down to block level](https://tnslurb.tn.gov.in/wp-content/uploads/TiNAI-User-Manual-v1.0.pdf). Nagaram should not copy it. It should answer city and ward questions TiNAI does not appear to cover, and offer its indicators to TiNAI as a standard map service.

## 9. Scientific validation and quality assurance

Of the ten checks you listed, four are done on existing data, two are part done, and four need new data or a second satellite. The results below are mine and can be repeated from the scripts supplied.

| Check | Status | Result or next step |
| --- | --- | --- |
| Statistical significance and intervals | Done | Whole-year night rise clear in 20 of 21; summer in 12. Correcting for year-to-year correlation gives the same counts |
| Mann–Kendall and Sen’s slope | Done | Agrees with published whole-year slopes. The season label was wrong, not the arithmetic |
| Seasonal and yearly variability | Done | Dropping three hot years removes the clear summer signal, not the whole-year one |
| Hotspot threshold sensitivity | Done | See 9.2 |
| Population exposure accuracy | Done in part | 39% or 53%, by map. Neither checked against Census 2027 |
| Sensor consistency | To do | Terra, Aqua and VIIRS over 2012–2026, by city and season |
| Resolution and aggregation | To do | Repeat hotspots at 70 m, 1 km and ward level |
| Urban–rural boundary | To do | Three rural definitions side by side |
| Weather station validation | Started | Four stations usable; IMD data needed. See 9.1 |
| Uncertainty through indicators | To do | Simulation from input errors to ranked output |

### 9.1 Station check

Yearly values from [NOAA’s station archive](https://registry.opendata.aws/noaa-ghcn/) against the satellite record, 2003–2025:

| Station | Night air trend, °C per decade | Match with night surface (correlation; after removing trend) | Afternoon air trend |
| --- | --- | --- | --- |
| Coimbatore | +0.55 \[0.35, 0.78\] | 0.89; 0.74 | +0.69 \[0.30, 0.94\] |
| Tiruchirappalli | +0.33 \[0.11, 0.56\] | 0.84; 0.70 | +0.89 \[0.27, 1.27\] |
| Cuddalore | +0.80 \[0.58, 0.99\] | 0.72; 0.06 | +0.11, not clear |
| Chennai airport | +0.27 \[−0.01, 0.70\], 15 years only | 0.38; 0.03 | +0.40 \[0.08, 0.71\] |

Inland, the satellite follows real year-to-year night warmth well. On the coast it does not once the shared trend is removed, so coastal night results deserve less confidence. One station cannot represent a city, and station moves were not checked.

### 9.2 Hotspot sensitivity

| Definition | Median city area | Median residents | Overlap with published map |
| --- | --- | --- | --- |
| As published | 23% | 39% | 1.00 |
| Looser threshold (0.5 standard deviations) | 35% | 55% | 0.60 |
| Stricter threshold (1.5) | 7% | 15% | 0.31 |
| 6 of 10 summers | 25% | 41% | 0.90 |
| 10 of 10 summers | 18% | 33% | 0.86 |
| Night temperature only | 21% | 33% | 0.57 |
| Day temperature only | 6% | 4% | 0.00 |

The number of summers hardly matters; the threshold matters a lot. Day and night hotspots do not overlap in the median city, so a programme aimed at “hot areas” must choose which.

### 9.3 Rules to adopt

1. **Every trend carries** its season, day or night, years, interval, and the words “surface” or “air”.
2. **Every share of people carries** a range from at least two population maps.
3. **Join satellites only after an overlap test.** Accept a join if the offset is stable to within 0.2 °C across years, by season; otherwise report separate periods. The 0.2 is a proposed limit, about half a decade’s warming.
4. **Rank with uncertainty.** Publish how often a place stays in the top fifth across 1,000 simulated versions.
5. **Test alternatives.** Each finding lists at least one rival explanation and the test that would separate them.
6. **Validate where decisions fall.** Take field readings on at least 30 places per pilot city, half chosen at random and not only in hotspots.
7. **Keep a public corrections log.** The summer label is the first entry.

## 10. Recommended new datasets and tools

Ten acquisitions unlock most of the projects, and four of them depend on a letter to a department, not on technology. Send those requests in January, because they set the pace.

### 10.1 Acquisitions in order

| Order | Acquire | How | Unlocks |
| --- | --- | --- | --- |
| 1 | VIIRS and Aqua LST for 25 cities | Free Earthdata download | Projects 1, 2, 9 |
| 2 | Current corporation and ward limits | Letter to Municipal Administration and each corporation; gazette copies | 2, 5, 6, 9, 10 |
| 3 | IMD daily and hourly station data | [IMD supply request](https://mausam.imd.gov.in/chennai/mcdata/data_supply.pdf); charges not listed | 1, 12 |
| 4 | 45 to 60 low-cost air temperature and humidity sensors | Purchase, then calibrate side by side with an IMD station | 12, and every heat claim |
| 5 | GHSL and WorldPop, 100 m | Open download | 2, 7, 9 |
| 6 | ECOSTRESS night scenes, 2018–2026 | Earth Engine or Earthdata | 5, 9 |
| 7 | Historic map sheets for tanks | Survey of India and university map libraries; reuse terms per sheet | 3 |
| 8 | Storm-water drain and sewer maps | Letter to corporations and CMWSSB | 4, 8 |
| 9 | CGWB well series | CGWB portal, which failed when tried in December; otherwise by request | 10 |
| 10 | Daily deaths by city | Agreement with the health department, with ethics review; counts only | Validation of 9 |

### 10.2 Tools

| Need | Tool | Note |
| --- | --- | --- |
| Spatial database and catalogue | PostGIS with [pgSTAC](https://github.com/stac-utils/pgstac/) | One database for features, layers and text search |
| Raster map tiles | [TiTiler with pgSTAC](https://stac-utils.github.io/titiler-pgstac/2.0.0) | Lighter than GeoServer for a public map |
| Heavy satellite work | Google Earth Engine | Free non-commercial use has been limited since April 2026, to 150 compute-hours a month by default. See [quota tiers](https://developers.google.com/earth-engine/guides/noncommercial_tiers) |
| Coastal and rain flooding | [SFINCS](https://sfincs.readthedocs.io), Deltares | Fast enough for many scenarios; needs drainage data in dense cities |
| Travel time | [r5py](https://github.com/r5py/r5py) | Uses GTFS and OpenStreetMap |
| Cooling scenarios | [InVEST](https://naturalcapitalproject.stanford.edu/software/invest-models/urban-cooling) | Trust the night and the difference between options |
| Street comfort | [SOLWEIG-GPU](https://pypi.org/project/solweig-gpu/) | GPL licence affects how it can be bundled |

### 10.3 AI and machine learning: where it earns its place

| Use | Method | Must beat |
| --- | --- | --- |
| Tracing tanks from old maps | Fine-tuned segmentation with human checking | Manual tracing time at equal accuracy |
| Flood-prone areas | Gradient boosting, tested on unseen events | Height above drainage alone |
| Air temperature between sensors | Regression kriging or random forest, leaving out whole neighbourhoods | Nearest station |
| Urban growth | Cellular model with learned weights | “Same growth rate, next to existing town” |
| Question answering | Language model choosing tested functions | Fixed menu search |

If a method does not beat the simple alternative on unseen places, use the simple one. Splitting nearby cells at random between training and test data exaggerates accuracy, so splits must be by area or by event.

## 11. Priority research projects

Rebuilding the heat record comes first: it scores highest, needs no permission, and every other heat product depends on it. Scores run from 1 to 5 on your five criteria with equal weight, and they are my judgement. The workbook lets you change the weights and see the order move.

| Rank | Project | Data ready | Science | Policy | Feasible | Many cities | Total |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Heat record rebuild | 5 | 5 | 4 | 5 | 5 | 24 |
| 2 | Standard profile for 25 cities | 5 | 3 | 5 | 5 | 5 | 23 |
| 3 | Lost tanks and water network | 4 | 4 | 5 | 4 | 5 | 22 |
| 4 | Urban flood screening | 4 | 4 | 5 | 4 | 5 | 22 |
| 5 | Cooling value of parks, tanks and farms | 4 | 5 | 5 | 4 | 4 | 22 |
| 6 | Nagaram AI test bench and evidence engine | 5 | 4 | 3 | 5 | 5 | 22 |
| 7 | Growth to 2035 and future exposure | 4 | 4 | 5 | 3 | 5 | 21 |
| 8 | Access to services and cool places | 4 | 3 | 5 | 4 | 4 | 20 |
| 9 | Ward night heat and vulnerability | 3 | 4 | 5 | 4 | 3 | 19 |
| 10 | Groundwater and city water stress | 3 | 4 | 5 | 3 | 4 | 19 |
| 11 | Compound coastal risk | 3 | 4 | 5 | 3 | 3 | 18 |
| 12 | Air temperature and comfort network | 2 | 5 | 5 | 3 | 3 | 18 |

**Rank is not the starting order.** Project 12 ranks last because its data do not exist yet, but it must start first in the field: summer begins in March. Projects 2 and 9 wait on limits, so send those letters in January. Projects with equal totals are ordered by my judgement of value to cities.

Times assume a team of two or three people and are planning estimates, not quotations. “New” means I did not find a published equivalent for Tamil Nadu cities, which is not proof that none exists.

### Project 1. Heat record rebuild

- **Problem:** The record rests on a satellite that has drifted and stopped, and its season label is wrong.
- **Objectives:** A 2003–2027 day and night record that survives a satellite change; corrected statements.
- **Coverage:** 25 cities, adding the four missing ones.
- **Data:** MYD11A1, VNP21A1, VJ121A1, Sentinel-3, IMD and NOAA stations, ERA5-Land.
- **Method:** Overlap calibration 2012–2026 by city and season; one regional trend model; comparison with stations.
- **Deliverables:** Open dataset, corrected dashboard text, methods note, corrections log.
- **Partners:** IMD Chennai, TNGCC, a university climate group.
- **Complexity and time:** Medium; 3 months.
- **Novelty and value:** Early regional test of the MODIS to VIIRS change; protects every later claim.

### Project 2. Standard profile for 25 cities

- **Problem:** Cities are described with different limits, years and sources.
- **Objectives:** Twelve comparable fields per city, each with source and confidence.
- **Coverage:** All 25 corporations.
- **Data:** GHSL, WorldPop, Sentinel-2, JRC water, CGWB, MAWS notes, official limits.
- **Method:** Same calculation for fixed circles and official limits; clustering with a stability test.
- **Deliverables:** 25 city pages in Tamil and English, open table, type report.
- **Partners:** Municipal Administration, State Planning Commission.
- **Complexity and time:** Low; 3 months.
- **Novelty and value:** Modest science, high use: first common sheet for all 25.

### Project 3. Lost tanks and water network

- **Problem:** Tanks have been built over, and no complete public register exists despite a court direction.
- **Objectives:** Date each loss; rank restorations by water, flood and cooling gain.
- **Coverage:** Madurai, Chennai fringe (Avadi, Tambaram), Kancheepuram first; then all.
- **Data:** Historic sheets, Landsat, Sentinel-2, water-body census, GHSL.
- **Method:** Trace tank beds; classify water and building inside each by year; site checks on a sample.
- **Deliverables:** Register with evidence images, restoration ranking.
- **Partners:** WRD, Wetland Authority, corporations, civic mapping groups.
- **Complexity and time:** Medium; 5 months for four cities.
- **Novelty and value:** Links loss dates to flood and heat effects. Use care: outlines are evidence, not legal boundaries.

### Project 4. Urban flood screening

- **Problem:** Outside Chennai, cities have no public ward-scale flood picture that I found.
- **Objectives:** Flood-prone built-up area, exposed people and critical sites.
- **Coverage:** Tirunelveli, Thoothukudi, Chennai, Cuddalore, then 25.
- **Data:** Copernicus DEM, DeltaDTM, Sentinel-1 archive, rainfall, facility points.
- **Method:** Height above drainage; radar and field-point checks on December 2023; optional SFINCS for two cities.
- **Deliverables:** Three-level hazard maps with stated miss rate, facility list.
- **Partners:** TNSDMA, WRD, corporations.
- **Complexity and time:** Medium; 4 months.
- **Novelty and value:** Tests a published local method across cities. A 30 m height model cannot show drain-level flooding.

### Project 5. Cooling value of parks, tanks and farms

- **Problem:** Cooling spend is planned without local evidence of what cools, how much and how far.
- **Objectives:** Cooling by type, size, season and time of day; effect of loss or restoration.
- **Coverage:** Coimbatore, Madurai, Chennai, Tiruchirappalli.
- **Data:** Landsat, ECOSTRESS, Sentinel-2, tank register, sensors from project 12.
- **Method:** Distance rings; matched before-and-after comparison; separate day and night.
- **Deliverables:** Cooling curves, planning rules of thumb with ranges.
- **Partners:** TNGCC, corporations, Forest Department.
- **Complexity and time:** Medium to high; 6 months.
- **Novelty and value:** New for warm, dry and coastal cities side by side; also tests whether water bodies warm the night.

### Project 6. Nagaram AI test bench and evidence engine

- **Problem:** Accuracy is unmeasured, and some findings are fixed text.
- **Objectives:** Pass the section 8 gates; make every number traceable.
- **Coverage:** 25 cities, Tamil and English.
- **Data:** City profile, atlas catalogue, policy notes.
- **Method:** Fixed query functions, source-linked answers, 36 questions repeated five times.
- **Deliverables:** Test report, public scorecard, version 3.
- **Partners:** Tamil language reviewers, one pilot corporation.
- **Complexity and time:** Medium; 3 months, then every release.
- **Novelty and value:** A Tamil–English city-evidence test set, reusable by others.

### Project 7. Growth to 2035 and future exposure

- **Problem:** Master plans are being drawn while cities spread faster than they grow.
- **Objectives:** Where growth will land, and what it will meet: tanks, flood zones, farmland, hot nights.
- **Coverage:** Hosur, Tiruppur, Coimbatore, Tambaram, Madurai, Tiruvannamalai.
- **Data:** GHSL, Open Buildings, roads, master plans, projects 3 and 4.
- **Method:** Growth simulation, tested on 2015–2020, under trend, compact and protected-land scenarios.
- **Deliverables:** Scenario maps, area and people at risk.
- **Partners:** DTCP, CMDA, State Planning Commission.
- **Complexity and time:** High; 5 months.
- **Novelty and value:** Arrives while AMRUT master plans are still open to change.

### Project 8. Access to services and cool places

- **Problem:** Distance on a map hides who can reach care or shade in the heat.
- **Objectives:** 15-minute access to health care, green space and transit, by hour.
- **Coverage:** Chennai, Coimbatore, Madurai, Tiruchirappalli, Salem.
- **Data:** OpenStreetMap, GTFS, health facility points, population range.
- **Method:** Network travel times with r5py; heat-weighted walking.
- **Deliverables:** Access maps, priority stops and sites for cooling centres.
- **Partners:** CUMTA, transport corporations, health department.
- **Complexity and time:** Medium; 4 months.
- **Novelty and value:** Heat-weighted access. Only Chennai has bus schedule data in hand.

### Project 9. Ward night heat and vulnerability

- **Problem:** Existing ward ranking uses two daytime scenes and does not report validation.
- **Objectives:** Wards that stay high priority whatever weights are used.
- **Coverage:** Chennai, Madurai, Coimbatore, Tambaram; others as limits arrive.
- **Data:** ECOSTRESS, VIIRS, ward limits, Census 2027, health data.
- **Method:** Person-nights above a threshold; separate sensitivity layers; 1,000 re-rankings; comparison with the 2026 state index.
- **Deliverables:** Ward sheets with a stability score.
- **Partners:** TNGCC, corporations, public health directorate.
- **Complexity and time:** Medium; 5 months, revised when the Census is released.
- **Novelty and value:** Tells an official which rankings are safe to spend on.

### Project 10. Groundwater and city water stress

- **Problem:** City supply figures hide dependence on private wells and tankers.
- **Objectives:** One water stress card per city; sealed recharge land.
- **Coverage:** Chennai, Salem, Vellore, Dindigul, Namakkal, Thanjavur first: their districts exceeded 100% extraction in 2024.
- **Data:** CGWB wells, assessments, rainfall, GHSL, supply data.
- **Method:** Seasonal well trends in a mixed model with rainfall and sealed area.
- **Deliverables:** Water stress cards, monitoring gap map.
- **Partners:** CGWB, TWAD, CMWSSB.
- **Complexity and time:** Medium to high; 5 months after data arrive.
- **Novelty and value:** Connects sealing to well decline. City wells may be too few in some towns.

### Project 11. Compound coastal risk

- **Problem:** Sea level, surge, rain and erosion are studied one at a time.
- **Objectives:** Zones where two or more coincide; people and assets inside.
- **Coverage:** Chennai, Cuddalore, Thoothukudi, Nagercoil coast.
- **Data:** DeltaDTM, tide gauges, INCOIS atlas, shoreline change, subsidence.
- **Method:** Joint probability of high sea and heavy rain; SFINCS scenarios.
- **Deliverables:** Compound zone maps, port and settlement exposure.
- **Partners:** Environment Department, NCCR, port authorities.
- **Complexity and time:** High; 6 months.
- **Novelty and value:** Joint view for smaller coastal cities. Height error of about half a metre limits precision.

### Project 12. Air temperature and comfort network

- **Problem:** Nothing in the platform measures the heat people feel.
- **Objectives:** Relate surface heat to air temperature and comfort, day and night.
- **Coverage:** Chennai (humid coast), Madurai or Tiruchirappalli (hot inland), Tiruppur or Coimbatore (industrial inland).
- **Data:** 15 to 20 shielded sensors per city, IMD stations, SOLWEIG.
- **Method:** Sites chosen by Local Climate Zone, half at random; side-by-side calibration before and after; mixed model against LST.
- **Deliverables:** Open hourly data for one summer, conversion with its error, list of hotspots that people do and do not feel.
- **Partners:** Schools or colleges as hosts, IMD, TNGCC.
- **Complexity and time:** Medium to high; 7 months including one summer.
- **Novelty and value:** Extends the Chennai field study inland. The most important scientific step in this plan.

## 12. Implementation roadmap

Two dates that cannot move shape the year: summer from March, and the north-east monsoon from October. The first is the only chance in 2027 to measure human heat, and the second is the test for flood maps.

The heat record and the sensors must start before summer 2027. The phases below give the order; the numbers are the ranks in section 11.

### 12.1 Phases

| Phase | Work | Finished when |
| --- | --- | --- |
| January to March: correct and prepare | Correct the published statements. Send data requests. Place and calibrate sensors. Project 1. Start projects 2 and 6 | Corrected heat record is public; sensors are recording by 1 March; first Nagaram test score exists |
| April to June: measure and map | Summer field season. Finish projects 2 and 6. Projects 3 and 4 in four cities each | 25 profiles live; tank register for Madurai; flood maps checked against December 2023 |
| July to September: explain | Projects 5, 8 and 9. Start 7. Analyse sensors | Cooling curves with ranges; ward sheets for cities with limits; surface-to-air conversion published |
| October to December: decide | Project 7 scenarios. Start projects 10 and 11. Compare flood maps with monsoon events. Department pilot | One corporation has used the evidence in a real decision; external review is complete |

Projects 10 and 11 run into 2028. For a six-month version, do projects 1, 2, 6, 12 and the Madurai part of 3, and stop there.

### 12.2 First 30 days

- [ ] Correct the summer wording wherever it has been used
- [ ] Add an “ended 1 December 2026” note to the Terra entry in the atlas and the dashboard
- [ ] Mark Avadi, Tambaram, Kumbakonam, Thanjavur, Vellore and Nagercoil results as older limits
- [ ] Send letters for ward limits, IMD data, drain maps and tank records
- [ ] Choose three sensor cities and host sites
- [ ] Download the Aqua and VIIRS archives before any service changes
- [ ] Run the 36 questions on Nagaram and record the first score

### 12.3 Decision points

| When | Question | If not |
| --- | --- | --- |
| End of February | Are at least 30 sensors in place? | Reduce to one city, done well |
| End of March | Do Aqua and VIIRS agree within the limit? | Report two separate periods, no joined trend |
| End of June | Have ward limits arrived for four cities? | Publish at 500 m cells with locality names; do not imitate wards |
| End of September | Does the AI pass its gates? | Keep it internal; publish city profiles only |

### 12.4 Main risks

| Risk | Response |
| --- | --- |
| Data requests stall | Each project has a version that uses open data only |
| Census 2027 results come late | Keep ranges; build so the population layer can be swapped |
| Tank or ward maps are read as legal boundaries | Clear statement on every map; no ownership claims |
| Results point at poor settlements and are used against them | Share with residents’ groups first; publish exposure, not household detail |
| Licence breach | Licence field checked by software before a layer is published |

### 12.5 How this becomes the platform

| Your strategic question | Answered by | Ready |
| --- | --- | --- |
| Which environmental problems matter most? | Projects 2, 4 and 10 | June, then December 2027 |
| Which communities are most vulnerable? | Projects 9 and 12 | September 2027; firmer after the Census |
| How are cities changing? | Projects 1, 2, 3 and 7 | March to December 2027 |
| Where should interventions go first? | Projects 5, 8 and 9 | September 2027 |
| Which measures give the greatest benefit? | Project 5, with cost data | First ranges by late 2027 |
| How does evidence reach decisions? | Project 6 and one department pilot | December 2027 |

The platform should launch with fewer claims than the present tools make, each of them defensible.

## Limits of this report

- The re-tests use the atlas’s prepared 1 km files. I did not reprocess the original satellite data.
- Population comparisons use models, not a current census. The 2011 comparison ignores later boundary changes.
- Pages cited for findings were read in December 2026. A few dataset and tool pages in sections 4 and 10 were located by search but not read in full. News reports stand in for the primary documents on groundwater, coastal erosion, sea level and Madurai’s water bodies.
- Several licences are marked Not verified and must be checked before a dataset is published.
- Costs are not estimated, because I found no reliable local rates.
