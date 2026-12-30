import rasterio,numpy as np,json,math
from rasterio.windows import from_bounds
from cities import C
R=5000;out={}
def tile(lat,lon,n): 
    a=math.floor(lat/n)*n;o=math.floor(lon/n)*n;return a,o
def read(urlf,n,lat,lon):
    dy=R/110574;dx=R/(111320*math.cos(math.radians(lat)))
    H=W=1000;res=np.zeros((H,W),dtype='float32')*np.nan
    ys=lat+dy-(np.arange(H)+.5)*2*dy/H; xs=lon-dx+(np.arange(W)+.5)*2*dx/W
    ts={tile(y,x,n) for y in(ys[0],ys[-1]) for x in(xs[0],xs[-1])}
    for a,o in ts:
        try: r=rasterio.open(urlf(a,o))
        except Exception as e: print('missing',a,o,str(e)[:80]);continue
        mi=(np.floor(ys/n)*n==a);mj=(np.floor(xs/n)*n==o)
        rows=((r.bounds.top-ys)/abs(r.res[1])).astype(int);cols=((xs-r.bounds.left)/r.res[0]).astype(int)
        i=np.where(mi)[0];j=np.where(mj)[0]
        r0,r1=np.clip([rows[i].min(),rows[i].max()],0,r.height-1);c0,c1=np.clip([cols[j].min(),cols[j].max()],0,r.width-1)
        w=r.read(1,window=((r0,r1+1),(c0,c1+1)))
        res[np.ix_(i,j)]=w[np.clip(rows[i]-r0,0,w.shape[0]-1)][:,np.clip(cols[j]-c0,0,w.shape[1]-1)]
        r.close()
    yy,xx=np.mgrid[0:H,0:W];m=((yy-499.5)**2+(xx-499.5)**2)<=500**2
    return res,m
import os
os.environ['AWS_NO_SIGN_REQUEST']='YES'
wc=lambda a,o:f"/vsicurl/https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_N{a:02d}E{o:03d}_Map.tif"
def dm(a,o):
    k=f"Copernicus_DSM_COG_10_N{a:02d}_00_E{o:03d}_00_DEM";return f"/vsicurl/https://copernicus-dem-30m.s3.eu-central-1.amazonaws.com/{k}/{k}.tif"
for n,_,lat,lon in C:
    a,m=read(wc,3,lat,lon);v=a[m];land=(v!=80)&(v!=0)&~np.isnan(v)
    e,_=read(dm,1,lat,lon);ev=np.where(np.isnan(e[m]),0,e[m]);L=land.sum()
    f=lambda k:round(100*np.isin(v,k).sum()/v.size,1)
    q=dict(built=f([50]),tree=f([10,95]),green=f([10,20,30,90,95]),crop=f([40]),water=f([80]),bare=f([60]),nodata=round(100*(np.isnan(v)|(v==0)).mean(),1),low10=round(100*(land&(ev<10)).sum()/L,1),elev=round(float(np.median(ev[land])),0))
    q['tree_in_built']=None
    q={k:(None if v is None else float(v)) for k,v in q.items()};out[n]=q;print(n,q,flush=True)
json.dump(out,open('lc.json','w'))
