import rasterio,shapely,json,numpy as np,math,os
from rasterio.features import rasterize
from rasterio.transform import from_bounds
from shapely.geometry import shape,Polygon
from concurrent.futures import ThreadPoolExecutor
from load import *
os.environ['AWS_NO_SIGN_REQUEST']='YES';os.environ['GDAL_DISABLE_READDIR_ON_OPEN']='EMPTY_DIR'
D='/vsicurl/https://dataforgood-fb-data.s3.amazonaws.com/hrsl-cogs/'
V={'pop':('hrsl_general','general'),'old':('hrsl_elderly_60_plus','elderly_60_plus'),'kid':('hrsl_children_under_five','children_under_five')}
F={f['properties']['Corporatio'].lower():shapely.make_valid(shape(f['geometry'])) for f in json.load(open(B+'corporations_light.json'))['features']}
def zonal(url,polys,fn):
    """sum/mean of pixels whose centre falls in each polygon, for the part of the raster that overlaps"""
    out=np.full(len(polys),np.nan)
    b=np.array([p.bounds for p in polys]);
    with rasterio.open(url) as r:
        t=r.bounds;x0,y0,x1,y1=max(b[:,0].min(),t.left),max(b[:,1].min(),t.bottom),min(b[:,2].max(),t.right),min(b[:,3].max(),t.top)
        if x0>=x1 or y0>=y1:return None
        w=r.window(x0,y0,x1,y1).round_offsets().round_lengths();a=r.read(1,window=w).astype(float)
        if r.nodata is not None and not np.isnan(r.nodata):a[a==r.nodata]=np.nan
        z=rasterize([(p,i+1) for i,p in enumerate(polys)],out_shape=a.shape,transform=r.window_transform(w))
    s=np.bincount(z.ravel(),np.nan_to_num(a).ravel(),len(polys)+1)[1:];n=np.bincount(z.ravel(),(~np.isnan(a)).ravel(),len(polys)+1)[1:]
    return s,n
def one(s):
    Y,C,o=city(s,'summer');P=[Polygon(corners(c)) for c in C];E=F[s];In=[p.intersection(E) for p in P]
    r={'frac':[round(i.area/p.area,3) for i,p in zip(In,P)]}
    xs=[x for p in P for x in(p.bounds[0],p.bounds[2])];ys=[y for p in P for y in(p.bounds[1],p.bounds[3])]
    # elevation
    S=N=0
    for a in range(int(min(ys)),int(max(ys))+1):
        for b in range(int(min(xs)),int(max(xs))+1):
            k=f"Copernicus_DSM_COG_10_N{a:02d}_00_E{b:03d}_00_DEM"
            try:q=zonal(f"/vsicurl/https://copernicus-dem-30m.s3.eu-central-1.amazonaws.com/{k}/{k}.tif",P,0)
            except rasterio.RasterioIOError:q=None
            if q:S,N=S+q[0],N+q[1]
    r['elev']=[round(float(a/b),1) if b else 0 for a,b in zip(S,N)]
    # people living inside both the cell and the corporation
    ok=[i for i,g in enumerate(In) if g.area>0]
    for v,(d,f) in V.items():
        T=np.zeros(len(C))
        for a in {int(y//10*10) for y in(min(ys),max(ys))}:
            for b in {int(x//10*10) for x in(min(xs),max(xs))}:
                q=zonal(D+f'{d}/v1.5/cog_globallat_{a}_lon_{b}_{f}-v1.5.1.tif',[In[i] for i in ok],0)
                if q:T[ok]+=q[0]
        r[v]=[round(float(x)) for x in T]
    return s,r
with ThreadPoolExecutor(6) as ex:R=dict(ex.map(one,SL))
json.dump(R,open('ctx.json','w'))
for s,r in R.items():print(s,len(r['frac']),sum(np.array(r['frac'])==0),'area',round(F[s].area*111.3**2*.98,1),'pop',sum(r['pop']),'old',sum(r['old']),'kid',sum(r['kid']),'elev',min(r['elev']),max(r['elev']))
