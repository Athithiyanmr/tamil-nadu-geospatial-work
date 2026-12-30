import rasterio,numpy as np,json,math,sys,os,shapely,warnings
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../nagaram-ai/tools'));warnings.filterwarnings('ignore')
os.environ['GDAL_DISABLE_READDIR_ON_OPEN']='EMPTY_DIR'
from rasterio.windows import from_bounds
from rasterio.features import rasterize
from shapely.geometry import shape,Polygon
from cities import C as CC
from load import *
P='/vsicurl/https://jrc-ghsl.s3.eu-central-1.amazonaws.com/'
f3=lambda k,K,y:f'{P}{k}/r2023a/4326/3asec/{y}/{K}_E{y}_GLOBE_R2023A_4326_3ss_V1_0.tif'
L={'pop2000':f3('ghs-pop','GHS_POP',2000),'pop2010':f3('ghs-pop','GHS_POP',2010),'pop2020':f3('ghs-pop','GHS_POP',2020),'b2000':f3('ghs-built-s','GHS_BUILT_S',2000),'b2010':f3('ghs-built-s','GHS_BUILT_S',2010),'b2020':f3('ghs-built-s','GHS_BUILT_S',2020),
 'gr22':P+'emc-built-greenness/r2025a/4326/3asec/2022/EMC_BUILT_GREENNESS_E2022_GLOBE_R2025A_4326_3ss_V1_0.tif'}
out={n:{} for n,*_ in CC};E={}
F={f['properties']['Corporatio'].lower():shapely.make_valid(shape(f['geometry'])) for f in json.load(open(B+'corporations_light.json'))['features']}
for k,u in L.items():
    with rasterio.open(u) as r:
        nd=r.nodata
        for n,_,la,lo in CC:
            for R in(5,10):
                dy=R/110.574;dx=R/(111.32*math.cos(math.radians(la)));w=from_bounds(lo-dx,la-dy,lo+dx,la+dy,r.transform).round_offsets().round_lengths();a=r.read(1,window=w).astype(float)
                if nd is not None:a[a==nd]=np.nan
                T=r.window_transform(w);H,W=a.shape;xs=T.c+(np.arange(W)+.5)*T.a;ys=T.f+(np.arange(H)+.5)*T.e
                m=np.hypot((xs[None]-lo)*111.32*math.cos(math.radians(la)),(ys[:,None]-la)*110.574)<=R
                out[n][f'{k}_{R}']=float(np.nanmean(a[m]) if k=='gr22' else np.nansum(a[m]))
        if k in('pop2020','pop2010'):
            for s in SL:
                Y,C,o=city(s,'summer');In=[Polygon(corners(c)).intersection(F[s]) for c in C]
                b=F[s].bounds;w=from_bounds(b[0]-.02,b[1]-.02,b[2]+.02,b[3]+.02,r.transform).round_offsets().round_lengths();a=r.read(1,window=w).astype(float)
                if nd is not None:a[a==nd]=0
                a[a<0]=0
                z=rasterize([(p,i+1) for i,p in enumerate(In) if p.area>0],out_shape=a.shape,transform=r.window_transform(w))
                E.setdefault(s,{})[k]=np.bincount(z.ravel(),a.ravel(),len(C)+1)[1:].tolist()
    print(k,'ok',flush=True)
json.dump(out,open('ghsl.json','w'));json.dump(E,open('ghspop.json','w'))
for n,q in out.items():print(n,{k:round(v/(1e6 if k[0]=='b' else 1),2) for k,v in q.items() if k!='gr22_5'})
