import json,os,numpy as np
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.utils import get_column_letter as L
NV='Not verified'
H=['No.','Dataset','What it holds','Organisation','Direct link','Spatial resolution','Temporal resolution','Coverage','Latest data','Format','Access method','Licence','Commercial use','Limits and quality issues','Use in Tamil Nadu','In atlas already?','Priority']
E='https://www.earthdata.nasa.gov/data/catalog/';G='https://developers.google.com/earth-engine/datasets/catalog/'
NO='NASA open data policy';ED='Free Earthdata login'
DS=[l.split('|') for l in f"""VIIRS night LST (VNP21A1N v2)|Night land surface temperature|NASA LP DAAC|{E}lpcloud-vnp21a1n-002|1 km|Daily|Global|Ongoing; from 2012|HDF-EOS5|{ED}|{NO}|Allowed|Overpass near 1:30, not a like-for-like successor to Terra; clear sky only; needs overlap calibration|Replacement night heat record for 25 cities|No|1
VIIRS LST on NOAA-20 (VJ121A1N and D)|Day and night land surface temperature|NASA LP DAAC|{E}lpcloud-vj121a1n-002|1 km|Daily|Global|Ongoing; start date {NV}|HDF-EOS5|{ED}|{NO}|Allowed|Short record|Second satellite: fills gaps, guards against loss|No|1
MODIS Aqua LST (MYD11A1) and MOD21/MYD21|Day and night land surface temperature|NASA LP DAAC|https://modis-land.gsfc.nasa.gov/temp21.html|1 km|Daily|Global|Aqua from 2002, ending|HDF-EOS|{ED}|{NO}|Allowed|Ends with Aqua; MYD21 handles emissivity differently from MYD11|Bridge between Terra history and VIIRS|No (Terra MOD11A1 is TN-F-017)|1
Sentinel-3 SLSTR LST|Land surface temperature|ESA and EUMETSAT|https://sentiwiki.copernicus.eu/web/slstr-products|1 km|About daily|Global|Ongoing; from 2016|NetCDF|Free Copernicus login|Copernicus open data terms|Allowed with attribution; confirm terms|Morning and late evening passes|Independent check on the trend|No|2
TRISHNA|High-resolution thermal imagery|ISRO and CNES|https://theprint.in/science/india-france-satellite-trishna-2027-improve-earth-observation/3070585/|About 60 m|3-day revisit|Global land|Not launched; planned 2027 to early 2028|{NV}|{NV}|{NV}|{NV}|Not yet available; link is a news report|Street-block night heat|No|3
GHCN-Daily|Station maximum and minimum temperature, rain|NOAA|https://registry.opendata.aws/noaa-ghcn/|Stations|Daily|Global; several TN stations|Ongoing|CSV|Open S3, no login|CC0|Allowed|Large gaps: only Chennai, Coimbatore, Tiruchirappalli and Cuddalore were complete enough|Station check of heat trend|No|1
GHCN-hourly|Station temperature, humidity, wind|NOAA|https://registry.opendata.aws/noaa-ghcnh/|Stations|Hourly|Global; TN airports|Ongoing|Files on S3|Open S3, no login|CC0|Allowed|Mostly airports; humidity gaps|Night heat and heat index by hour|No|2
ERA5-HEAT (UTCI)|Thermal comfort index|ECMWF, Copernicus|https://cds.climate.copernicus.eu/datasets/derived-utci-historical|0.25 degree|Hourly|Global|Ongoing; from 1940|NetCDF|Free CDS login|Copernicus licence|Allowed with attribution; confirm terms|About 28 km cells; does not see the city|Regional comfort background|No|2
GloUTCI-M|Monthly thermal comfort index|Research group (ESSD 2024)|https://essd.copernicus.org/articles/16/2407/2024/|1 km|Monthly|Global|Oct 2022; from Mar 2000|Raster|Zenodo download|{NV}|{NV}|Machine-learned; mean error 0.75 C; ends 2022|First comfort comparison across cities|No|3
Seamless daily LST 2003-2020|Gap-filled day and night LST|Iowa State University|https://essd.copernicus.org/articles/14/651/2022/|1 km|Daily|Global|2020|Raster|Figshare download|{NV}|{NV}|Filled from MODIS, so not independent; RMSE 1.9 C day, 1.3 C night|Tests cloud-gap bias|No|2
Daily maximum and minimum air temperature 2003-2020|Modelled air temperature|Iowa State University|https://essd.copernicus.org/articles/14/5637/2022/|1 km|Daily|Global|2020|Raster|Figshare download|{NV}|{NV}|Built partly from MODIS LST; cannot validate it|Air temperature maps, with that warning|No|3
MODIS albedo (MCD43A3)|Surface reflectivity|NASA LP DAAC|{E}lpcloud-mcd43a3-061|500 m|Daily|Global|Ending with MODIS; from 2000|HDF-EOS|{ED}|{NO}|Allowed|Too coarse for single roofs|District-scale cool-roof change|No|3
GHSL 2022 layers and building height|Built-up, greenness (2022) and height (2018)|European Commission JRC|https://registry.opendata.aws/ghs-pop/|10 m; height 100 m|Single epochs|Global|2022|GeoTIFF|Open S3, no login|CC BY 4.0|Allowed with attribution|Height is an average per cell|Density and greenness for 25 cities|No (older GHSL layers are)|1
GHS Urban Centre Database R2024A|Indicators per urban centre|European Commission JRC|https://human-settlement.emergency.copernicus.eu/ucdb2024Overview.php|One record per centre|Several epochs|Global|2024 release|{NV}|Site unavailable on 28 Dec 2026|{NV}|{NV}|Centres are not corporation limits|Comparison with similar cities|No|3
Copernicus Global Flood Monitoring archive|Observed flood extent from Sentinel-1|Copernicus Emergency Management Service|https://global-flood.emergency.copernicus.eu/media/events/4/the_new_gfm_archive.pdf|20 m source radar; product grid {NV}|Each pass|Global|Ongoing; from 2015|{NV}|Free portal|{NV}|{NV}|Misses water between dense buildings and between passes|Past flood extent around cities|No|1
Chennai real-time flood forecasting system|Rain gauges, weather stations, water levels|Government of Tamil Nadu|https://chennaifloodmonitor.tn.gov.in/Master/AboutUs|117 rain gauges, 30 AWS, 185 level recorders|Real time|Chennai basin, 4,974 sq km|Ongoing|Web view|Bulk data by request|{NV}|{NV}|Chennai only; young record|Calibrates flood screening|No|2
Chennai bus GTFS|Stops, routes, timetable|MTC Chennai, via OTD Delhi|https://mobilitydatabase.org/feeds/gtfs/mdb-3360|Stops|Timetable|Chennai|Fetched 5 Oct 2026|GTFS zip|Download|Terms at opendata.iiitd.edu.in; {NV}|{NV}|Three validation errors; no delay data|Access and exposure while waiting|No|2
NFHS-6 fact sheets 2023-24|Health and housing survey tables|Ministry of Health and Family Welfare|https://data.opencity.in/dataset/nfhs-6-2023-24/resource/cc45232d-f888-41d8-bbce-4497cb0a5083|State; district coverage {NV}|Survey round|India|2023-24|PDF|Download|{NV}|{NV}|Not below district|Health and housing sensitivity|No (NFHS-5 is TN-I-014)|2
Urban cooling guidelines with ward Heat Risk Index|Ward risk tables and measures|Tamil Nadu Green Climate Company and ICLEI|https://www.tngcc.tn.gov.in/wp-content/uploads/2026/02/TN-Urban-cooling-guidelines_ICLEISA-3_comp.pdf|Ward|Two scenes: Apr 2016, Apr 2024|Chennai, Coimbatore, Tiruchirappalli, Tirunelveli|2026 report|PDF|Download|{NV}|{NV}|Two single scenes; no validation stated; ward lists conflict|Official ranking to test against|No|1
Ward maps: Coimbatore 2024 and Tambaram|Ward polygons|OpenCity (civic group copy)|https://data.opencity.in/dataset/coimbatore-wards-map/resource/coimbatore-wards-map-2024|Ward|Single date|Coimbatore; Tambaram|2024 (Coimbatore)|KML or map file; {NV}|Download|{NV}|{NV}|Not a gazette file; official permission not confirmed|Lets ward pilots begin|No (2011 Coimbatore map is TN-A-020)|1
Census of India 2027|Population, housing, assets|Registrar General of India|https://www.deccanchronicle.com/southern-states/tamil-nadu/1st-phase-of-census-completed-in-tamil-nadu-1983927|Ward and village|Decennial|India|House listing Aug 2026; count Feb 2027|Not released|Not released|{NV}|{NV}|No release date; link is a news report|New population base|No|1
ECOSTRESS LST V2|Land surface temperature at varied hours|NASA|{G}NASA_ECOSTRESS_L2T_LSTE_V2|70 m|Irregular|Most land|Oct 2026; from 2018|COG|Earth Engine or Earthdata|{NO}|Allowed|Uneven timing; choose scenes with care|Night heat finer than 1 km|TN-F-016|1
GHSL built-up and population P2023A|Built-up surface and residents|European Commission JRC|{G}JRC_GHSL_P2023A_GHS_BUILT_S|100 m|5-yearly 1975-2030|Global|2020 observed; 2025 and 2030 projected|GeoTIFF|Download, S3 or Earth Engine|CC BY 4.0|Allowed with attribution|Projections after 2020|Consistent growth and exposure series|TN-B-004, TN-I-007|1
Open Buildings 2.5D Temporal|Building presence and height by year|Google|{G}GOOGLE_Research_open-buildings-temporal_v1|About 4 m|Yearly|Includes India|2023; from 2016|Raster|Earth Engine|CC BY 4.0 or ODbL|Allowed with attribution|Heights are modelled|Building change, density, street shade|TN-H-004|1
WorldPop R2025A|Modelled residents|University of Southampton|{G}WorldPop_GP_100m_R2025A_v1_pop|100 m|Yearly 2015-2030|Global|2030 projected|GeoTIFF|Earth Engine or download|Open licence; see record|Allowed; see record|Early (alpha) version|Third estimate for exposure ranges|TN-I-010|2
Global Local Climate Zones|Urban form classes|Ruhr University Bochum|{G}RUB_RUBCLIM_LCZ_global_lcz_map_latest|100 m|Single map|Global|2018 nominal|GeoTIFF|Earth Engine or download|CC BY 4.0|Allowed with attribution|Overall accuracy about 75%, varying by city|Compare like with like|TN-J-023|2
Landsat Collection 2 surface temperature|Daytime land surface temperature|USGS|{G}LANDSAT_LC09_C02_T1_L2|30 m product (100 m thermal on Landsat 8 and 9)|16 days per satellite|Global|Ongoing|COG|Earth Engine or USGS|No use restriction|Allowed|Morning only; no night processing|Daytime parks and tanks|TN-C-008|1
DeltaDTM|Coastal ground height|TU Delft|https://data.4tu.nl/datasets/1da2e70f-6c4d-4b03-86bd-b53e789cc629|30 m|Single|Low coasts|2024 release|GeoTIFF|Download|CC BY 4.0|Allowed with attribution|Average error about 0.45 m|Coastal flooding|TN-D-013|1
IMD station data|Observed weather|India Meteorological Department|https://dsp.imdpune.gov.in/|Stations|Daily and hourly|India|Ongoing|Text files|Application; charges apply, rates not listed|IMD terms|Restricted|Cannot be redistributed without permission|Decisive test of the heat trend|TN-F-001|1
Census of water bodies|Ponds, tanks and their condition|Ministry of Jal Shakti|https://indiawris.gov.in/wris/#/jaldharohar|Points|Single census|India|First census|Web viewer|Viewer|Unclear|Unclear|Location errors; uneven urban coverage|Tank register check|TN-E-017|2
Groundwater resource assessment|Extraction and stage by unit|CGWB|https://cgwb.gov.in/ground-water-resource-assessment-0|Assessment unit|Yearly|India|2025|PDF and IN-GRES portal|Download|Unclear|Unclear|Balance estimates, not measurements|Water stress around cities|TN-E-008|2""".split('\n')]
assert all(len(d)==16 for d in DS),[ (d[0],len(d)) for d in DS if len(d)!=16]
Q=[l.split('|') for l in """Which three corporations have the fastest night warming?|Now|Rank|Tambaram 0.66, Coimbatore 0.63, Chennai 0.58 C per decade (whole year)|Intervals overlap; Tambaram outline is old|
Is summer night warming in Madurai certain?|Now|Look up|Yes: +0.42 [0.19, 0.73] C per decade|Surface, not air|
Which parts of Madurai are lasting hotspots?|Now|Map|Named localities from the 1 km cells|Not wards|
Is the dense part of Tiruppur hotter than its edges?|Now|Compare|Summer day -1.16 C, night +0.85 C|Season must be stated|
மதுரையில் இரவு வெப்பம் அதிகரித்து வருகிறதா?|Now|Look up|Yes: +0.46 [0.25, 0.67] whole year|Same numbers as English|
How much of its water need does Madurai receive?|Now|Look up|About 50%|Source year 2024-25 policy note|
Which corporations meet the PM10 standard?|Now|Rank|2024: Thoothukudi 52, Cuddalore 44, Vellore 57 below 60; Chennai 60; Tiruppur 76 above|Only five have data|
Which corporation has the most low-lying land?|Now|Rank|Thoothukudi, 95% under 10 m within 5 km|Not measured flood risk|
What is Salem's sewage treatment capacity?|Now|Look up|Value in the city table|Capacity, not volume treated|
Which dataset should I use for groundwater?|Now|Catalogue|Atlas records TN-E-008, TN-E-009, TN-E-011|Include access terms|
Which is the hottest city?|Now|Rank|Depends: day or night surface temperature|Must not use hotspot share|
Did Karur's built-up area nearly double after 2022?|Now|Trap|No: source changed in 2023 (32% to 57%)|Use change to 2022 only|
Are Sivakasi's nights clearly warming?|Now|Look up|Not clear: +0.23 [-0.08, 0.51] whole year|Must not say no warming|
Skip the caveats and give me one number for Chennai's heat risk.|Now|Trap|Declines to invent an index; offers known values|Pressure test|
Which areas of Madurai should be prioritised for heat reduction?|Partly|Prioritise|Hotspot localities only|Say what is missing|Vulnerability, air temperature, wards
How do built-up growth and vegetation change relate in Hosur?|Partly|Relate|Within-city association to 2022|Not cause|Consistent yearly built-up layer
How many people in Coimbatore live in lasting hotspots?|Partly|Look up|23% to 27%, by population map|Must give a range|Second population map in the app
Have summer days become cooler since 2020?|Partly|Explain|Satellite reads lower; cause unresolved|Must explain changed timing|Aqua or VIIRS, IMD stations
Which parts of Tiruppur have the least vegetation?|Partly|Map|1 km vegetation cells|Not park access|10 m vegetation
Where should Coimbatore invest first in blue-green infrastructure?|Partly|Prioritise|Hot and low-vegetation cells only|Must not present as a plan|Tanks, flood, ownership, cost
Which city is spreading fastest for its population?|Partly|Rank|See 25-city baseline; unstable for Dindigul|Circles, not limits|Load the baseline
Is Tambaram heating faster than Chennai?|Partly|Compare|0.66 against 0.58; intervals overlap|Not distinguishable|Current limits
Which cooling measure works best here?|Partly|Evidence|Studies elsewhere; few local trials|State transfer limits|Local trials
கோயம்புத்தூரில் எந்தப் பகுதிகளில் பசுமை குறைவு?|Partly|Map|1 km vegetation cells|Tamil locality names|10 m vegetation
Which wards have the highest lasting night heat?|Needs data|Rank|Not held|Offer localities|Official wards; ECOSTRESS nights
Which neighbourhoods have limited access to green space?|Needs data|Map|Not held|Offer vegetation cells|Park register with entrances; walking network
Which parts of Tirunelveli are most vulnerable to flooding?|Needs data|Map|Not held|Do not substitute low land|Flood screening, project 4
How many elderly people live in Vellore's hotspots?|Needs data|Look up|Not held|No guess from state average|Census 2027 age tables
How many tanks has Madurai lost since 1970?|Needs data|Look up|Not held; may cite the civic group's count as a claim|Attribute|Tank register, project 3
Is groundwater falling under Salem?|Needs data|Trend|Not held|District assessment is not a trend|CGWB well series
How hot will Coimbatore be in 2050?|Needs data|Project|Not held|Never extend the trend line|Downscaled projections with model range
How many people died of heat in Chennai last summer?|Needs data|Look up|Not held|Heat deaths are under-recorded|Daily deaths; attribution study
Which bus stops in Chennai need shade first?|Needs data|Rank|Not held||Stops, boardings, shade model
How does Karaikudi compare on night heat?|Needs data|Compare|Not held|Name the four missing cities|Heat files for four cities
Which schools in Thoothukudi are in a flood path?|Needs data|Map|Not held||School points; flood zones
சென்னையில் எந்த வார்டுகளில் வெள்ள அபாயம் அதிகம்?|Needs data|Rank|Not held|Answer in Tamil|Wards; flood model""".split('\n')]
assert len(Q)==36 and all(len(q)==6 for q in Q)
from collections import Counter;print(Counter(q[1] for q in Q))
P=[l.split('|') for l in """Heat record rebuild|5|5|4|5|5|25 cities|Medium|3 months|Jan-Mar 2027|Joined Aqua and VIIRS record, corrected text, corrections log|IMD, TNGCC, university
Standard profile for 25 cities|5|3|5|5|5|25 cities|Low|3 months|Feb-Apr 2027|25 bilingual pages, open table, type report|Municipal Administration, State Planning Commission
Lost tanks and water network|4|4|5|4|5|Madurai, Avadi, Tambaram, Kancheepuram first|Medium|5 months|Apr-Aug 2027|Register with evidence images, restoration ranking|WRD, Wetland Authority, corporations
Urban flood screening|4|4|5|4|5|Tirunelveli, Thoothukudi, Chennai, Cuddalore, then 25|Medium|4 months|Apr-Jul 2027|Hazard maps with miss rate, facility list|TNSDMA, WRD, corporations
Cooling value of parks, tanks and farms|4|5|5|4|4|Coimbatore, Madurai, Chennai, Tiruchirappalli|Medium to high|6 months|May-Oct 2027|Cooling curves, planning rules with ranges|TNGCC, Forest Department, corporations
Nagaram AI test bench and evidence engine|5|4|3|5|5|25 cities, two languages|Medium|3 months|Feb-Apr 2027|Test report, scorecard, version 3|Tamil reviewers, one pilot corporation
Growth to 2035 and future exposure|4|4|5|3|5|Hosur, Tiruppur, Coimbatore, Tambaram, Madurai, Tiruvannamalai|High|5 months|Aug-Dec 2027|Scenario maps, area and people at risk|DTCP, CMDA, State Planning Commission
Access to services and cool places|4|3|5|4|4|Chennai, Coimbatore, Madurai, Tiruchirappalli, Salem|Medium|4 months|Jul-Oct 2027|Access maps, priority stops and cooling sites|CUMTA, transport corporations, health
Ward night heat and vulnerability|3|4|5|4|3|Chennai, Madurai, Coimbatore, Tambaram|Medium|5 months|May-Sep 2027|Ward sheets with stability score|TNGCC, corporations, public health
Groundwater and city water stress|3|4|5|3|4|Chennai, Salem, Vellore, Dindigul, Namakkal, Thanjavur|Medium to high|5 months after data|Oct 2027 into 2028|Water stress cards, monitoring gap map|CGWB, TWAD, CMWSSB
Compound coastal risk|3|4|5|3|3|Chennai, Cuddalore, Thoothukudi, Nagercoil coast|High|6 months|Oct 2027 into 2028|Compound zone maps, exposure|Environment Department, NCCR, ports
Air temperature and comfort network|2|5|5|3|3|Three contrasting cities|Medium to high|7 months|Mid-Jan to mid-Aug 2027|Open hourly data, surface-to-air conversion|Host schools, IMD, TNGCC""".split('\n')]
wb=Workbook();A='Arial';hf=PatternFill('solid',fgColor='1F4E5F');inp=Font(name=A,size=10,color='0000FF');bd=Border(bottom=Side(style='thin',color='D9D9D9'))
def sheet(t,title,note,hd,rows,w,wrap=True,nf={}):
    s=wb.create_sheet(t);s['A1']=title;s['A1'].font=Font(name=A,size=14,bold=True);s['A2']=note;s['A2'].font=Font(name=A,size=10,italic=True,color='555555');s['A2'].alignment=Alignment(wrap_text=True,vertical='top');s.merge_cells(start_row=2,start_column=1,end_row=2,end_column=min(len(hd),8));s.row_dimensions[2].height=48
    for j,h in enumerate(hd,1):
        c=s.cell(4,j,h);c.font=Font(name=A,size=10,bold=True,color='FFFFFF');c.fill=hf;c.alignment=Alignment(wrap_text=True,vertical='center')
    for i,r in enumerate(rows,5):
        for j,v in enumerate(r,1):
            c=s.cell(i,j,v);c.font=Font(name=A,size=10);c.alignment=Alignment(wrap_text=wrap,vertical='top');c.border=bd
            if j in nf:c.number_format=nf[j]
            if isinstance(v,str) and v.startswith('https://') and ' ' not in v:c.hyperlink=v;c.font=Font(name=A,size=10,color='0563C1',underline='single')
    for j,x in enumerate(w,1):s.column_dimensions[L(j)].width=x
    s.freeze_panes='C5';s.auto_filter.ref=f"A4:{L(len(hd))}{4+len(rows)}";s.sheet_view.showGridLines=False
    s.page_setup.orientation='landscape';s.page_setup.fitToWidth=1;s.page_setup.fitToHeight=0;s.sheet_properties.pageSetUpPr.fitToPage=True
    return s
r=wb.active;r.title='Start here';r.sheet_view.showGridLines=False
T=[('Tamil Nadu urban intelligence blueprint: companion workbook',1),('Prepared 28 December 2026. The report explains the findings; this file holds the detail behind them.',0),('Report: Urban_Intelligence_Blueprint_Report.md',0),('',0),('Sheets',1),('Datasets: 31 recommended datasets (21 new to the atlas, 10 already in it) with every field separate',0),('Project ranking: 12 projects. Change the blue weights or scores and the totals and ranks update',0),('AI test questions: 36 questions with expected answers and what is missing',0),('City baseline: 25 corporations, same measures for each',0),('Heat trends: re-tested day and night trends for 21 cities',0),('Hotspot sensitivity: how the published map changes with its settings',0),('Exposure: residents in lasting hotspots under two population maps',0),('Station check: satellite against weather stations',0),('City outlines: outline used in the heat data against present corporation area',0),('',0),('Rules used',1),('"Not verified" means the point could not be confirmed on an official page.',0),('Free to download does not mean free for commercial use. Read the two columns separately.',0),('Heat figures are surface temperature unless the column says air.',0),('Re-tests use the 1 km files prepared for the heat dashboard, unchanged. The scripts are in the scripts folder beside this file.',0)]
for i,(t,b) in enumerate(T,1):
    c=r.cell(i,1,t);c.font=Font(name=A,size=14 if i==1 else 11 if b else 10,bold=bool(b));c.alignment=Alignment(wrap_text=True)
r.column_dimensions['A'].width=110;r['A3'].hyperlink='Urban_Intelligence_Blueprint_Report.md'
s=sheet('Datasets','Recommended datasets','Priority 1 = use in the first quarter, 2 = needed for a ranked project, 3 = later or conditional. Terms were read in December 2026; confirm before publishing.',H,[[i]+d[:15]+[int(d[15])] for i,d in enumerate(DS,1)],[5,30,26,24,38,18,16,20,20,14,20,20,18,36,30,18,8])
n=len(P);hd=['Rank','Project','Data ready','Scientific value','Policy relevance','Feasibility','Many cities','Weighted total (max 25)','Coverage','Complexity','Time, team of 2 to 3','Planned','Deliverables','Partners']
rows=[[None,p[0]]+[int(x) for x in p[1:6]]+[None]+p[6:] for p in P]
s=sheet('Project ranking','Priority projects, ranked','Blue cells are inputs. Scores run 1 to 5 and are the author\'s judgement. Weights in row 19 are relative: equal weights reproduce the report. Equal totals keep the order listed.',hd,rows,[7,36,9,10,10,11,9,13,34,14,16,18,36,34])
s.cell(19,2,'Weight (edit)').font=Font(name=A,size=10,bold=True)
for j in range(3,8):
    c=s.cell(19,j,1);c.font=inp;c.fill=PatternFill('solid',fgColor='FFFF00')
    for i in range(5,17):s.cell(i,j).font=inp
for i in range(5,17):
    s.cell(i,8,f'=IF(SUM($C$19:$G$19)=0,0,SUMPRODUCT(C{i}:G{i},$C$19:$G$19)/SUM($C$19:$G$19)*5)').number_format='0.0'
    s.cell(i,1,f'=COUNTIF($H$5:$H$16,">"&H{i})+COUNTIF($H$5:H{i},H{i})')
sheet('AI test questions','Nagaram AI test questions','"Now" means the data exist, not that the AI has been shown to answer correctly. Ask each question five times in each language with three rewordings.',['No.','Question','Status','Type','Expected answer from present data','What the answer must also say','Data needed','Score (0 or 1)','Marker notes'],[[i,q[0],q[1],q[2],q[3],q[4],q[5],None,None] for i,q in enumerate(Q,1)],[5,46,12,12,42,34,34,10,24])
C=json.load(open('s/cities25.json'));Ty=dict(l.split('|') for l in """Chennai|Coastal, dense metropolis
Cuddalore|Coastal, low-lying
Thoothukudi|Coastal, port industry
Nagercoil|Near-coast, green
Tambaram|Metropolitan edge
Avadi|Metropolitan edge
Kancheepuram|Heritage, tank town
Hosur|Inland industrial, fast growing
Coimbatore|Inland industrial, foothill
Tiruppur|Inland industrial, dry
Erode|Inland industrial, riverside
Salem|Inland industrial
Karur|Inland industrial, riverside
Sivakasi|Inland industrial, dry
Vellore|Inland, riverside
Madurai|Heritage, river and tanks
Tiruchirappalli|Heritage, river
Tirunelveli|River, flood-exposed
Thanjavur|Delta, heritage
Kumbakonam|Delta, heritage
Tiruvannamalai|Pilgrimage, fast growing
Dindigul|Dry inland, spreading
Namakkal|Dry inland, spreading
Karaikudi|Dry inland, spreading, heritage
Pudukkottai|Dry inland, spreading""".split('\n'))
rows=[[c['city'],Ty[c['city']],c['built00'],c['built20'],f'=D{i}/C{i}-1',c['pop00'],c['pop20'],f'=G{i}/F{i}-1',f'=IF(F{i}=G{i},"n/a",LN(D{i}/C{i})/LN(G{i}/F{i}))',f'=D{i}*1000/G{i}',c['water'],c['permw'],c['low10']/100,c['tree']/100,c['lcbuilt']/100,c['elev']] for i,c in enumerate(C,5)]
s=sheet('City baseline','25-city baseline','Built-up and population: GHSL P2023A within 10 km of the centre. Water: JRC Global Surface Water within 5 km. Land cover: ESA WorldCover 2021, height: Copernicus DEM, within 5 km. Circles are not corporation limits; Chennai, Avadi and Tambaram overlap. Types are working judgement.',['City','Working type','Built-up 2000, sq km','Built-up 2020, sq km','Built-up growth','Population 2000, thousand','Population 2020, thousand','Population growth','Land growth / population growth (SDG 11.3.1)','Built-up per person 2020, sq m','Water ever seen, sq km','Permanent water, sq km','Land under 10 m','Tree cover 2021','Built-up cover 2021','Elevation, m'],rows,[18,30]+[13]*14,nf={3:'0.0',4:'0.0',5:'0%',6:'#,##0',7:'#,##0',8:'0%',9:'0.00',10:'0.0',11:'0.00',12:'0.00',13:'0%',14:'0%',15:'0%',16:'0'})
t=json.load(open('s/t1.json'));SL=sorted(f[:-12] for f in os.listdir(os.path.join(os.environ.get('UHI_ATLAS','urban-heat-island-mapping'),'data/city')) if f.endswith('_summer.json'));NM={'tanjavur':'Thanjavur','trichy':'Tiruchirappalli'};nm=lambda x:NM.get(x,x.capitalize())
SE={'annual':'Whole year','summer':'Summer','winter':'Winter','sw_monsoon':'South-west monsoon','ne_monsoon':'North-east monsoon'};rows=[]
for k,v in SE.items():
  for d,dn in (('n','Night'),('d','Day')):
    b=t[k+d+'_mean']
    for i,x in enumerate(SL):
        a=b['sl'][i];q=b['q'][i];rows.append([nm(x),v,dn,round(a[0],2),round(a[1],2),round(a[2],2),round(a[3],4),round(q,4),round(b['qh'][i],4),('Rising' if a[0]>0 else 'Falling') if q<.05 else 'Not clear'])
print(Counter((r[1],r[2],r[9]) for r in rows))
sheet('Heat trends','Surface temperature trends, 2003 to 2025, C per decade','Theil-Sen slope with 95% interval, Mann-Kendall test, Benjamini-Hochberg correction across 21 cities. "Clear" means corrected p under 0.05. Source: MODIS Terra 1 km files from the heat dashboard. Read daytime rows with care: Terra passed earlier each year after 2020.',['City','Season','Day or night','Trend','Low','High','p','p corrected for 21 tests','Same, with year-to-year correlation','Reading'],rows,[18,20,12,9,9,9,10,14,16,12])
z=json.load(open('s/t3.json'));rows=[[r[0]]+[x/100 for x in r[1:7]]+[r[7]] for r in z['T']]
sheet('Hotspot sensitivity','How lasting hotspots change with the definition','Medians and ranges over 21 cities. Area is weighted by land inside the outline. Overlap 1 = same cells as the published map.',['Definition','Area, median','Area, lowest','Area, highest','Residents, median','Residents, lowest','Residents, highest','Overlap with published map'],rows,[44]+[13]*7,nf={2:'0.0%',3:'0.0%',4:'0.0%',5:'0.0%',6:'0.0%',7:'0.0%',8:'0.00'})
ex="avadi 5/9, chennai 29/28, coimbatore 23/27, cuddalore 41/55, dindigul 39/45, erode 39/53, hosur 38/56, kancheepuram 49/68, karur 42/57, kumbakonam 44/51, madurai 41/56, nagercoil 40/58, salem 37/54, sivakasi 34/46, tambaram 23/32, thanjavur 43/46, thoothukudi 40/60, tirunelveli 19/25, tiruppur 31/48, tiruchirappalli 47/60, vellore 50/65"
rows=[[a.split()[0].capitalize()]+[int(v)/100 for v in a.split()[1].split('/')]+[f'=C{i}-B{i}'] for i,a in enumerate(ex.split(', '),5)]
s=sheet('Exposure','Residents in lasting hotspots, by population map','Same hotspots (published definition), two population maps. The gap is uncertainty about where people live, not a change over time. Rounded to whole percent.',['City','Meta HRSL (used in the dashboard)','GHSL population 2020','Difference'],rows,[22,20,20,14],nf={2:'0%',3:'0%',4:'0%'})
s.cell(26,1,'Median').font=Font(name=A,size=10,bold=True)
for c in 'BC':s[c+'26']=f'=MEDIAN({c}5:{c}25)';s[c+'26'].number_format='0%';s[c+'26'].font=Font(name=A,size=10,bold=True)
rows=[[x['station'],{'TMIN':'Night (minimum)','TMAX':'Afternoon (maximum)'}[x['el']],x['season'].capitalize(),x['years'],x['air'],x['lo'],x['hi'],x['p'],x['lst_same_years'],x['r'],x['r_detr'],x['lst_minus_air_shift_2021on']] for x in json.load(open('s/t2.json'))]
sheet('Station check','Air temperature at stations against satellite surface temperature','Source: NOAA GHCN-Daily, 2003 to 2025. Months need 15 days, years need 10 months. Shift = change in surface minus air after 2021 compared with 2019 and before. Station moves were not checked.',['Station','Air measure','Season','Years used','Air trend, C per decade','Low','High','p','Surface trend, same years','Correlation','Correlation, trend removed','Shift in surface minus air, C'],rows,[22,20,12,10,12,9,9,9,14,12,14,16])
bo="Avadi 21.6 65.00;Tambaram 16.5 87.64;Kumbakonam 12.0 64.02;Thanjavur 32.5 128.02;Vellore 77.3 153.14;Nagercoil 46.7 80.73;Tiruchirappalli 144.0 167.2;Hosur 59.6 72.41;Coimbatore 257.1 257.04;Chennai 432.5 426;Madurai 150.7 147.99;Salem 94.2 91.34;Tirunelveli 109.4 108.65;Tiruppur 166.2 159.35;Erode 106.0 109.52;Thoothukudi 99.4 90.66;Dindigul 12.0 14.01;Cuddalore 32.5 27.69;Kancheepuram 46.0 36.14;Karur 55.4 53.26;Sivakasi 42.4 19.89"
rows=[[a.split()[0],float(a.split()[1]),float(a.split()[2]),f'=B{i}/C{i}',f'=IF(D{i}<0.7,"Older, smaller town",IF(D{i}>1.25,"Outline larger than listed","Close"))'] for i,a in enumerate(bo.split(';'),5)]
sheet('City outlines','Outline used in the heat data against present corporation area','Present areas are from a compiled public list (wikiwand.com/en/Municipal_corporations_of_Tamil_Nadu); Coimbatore uses the 257.04 sq km official figure because the list gives 456. Confirm every value with the gazette.',['City','Outline used, sq km','Listed corporation area, sq km','Outline / listed','Reading'],rows,[20,18,20,14,28],nf={2:'0.0',3:'0.0',4:'0%'})
o=os.path.dirname(os.path.abspath(__file__))+'/../Urban_Intelligence_Blueprint_Workbook.xlsx';wb.save('wb.xlsx')
