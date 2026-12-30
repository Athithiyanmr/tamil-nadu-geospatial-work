# JRC Global Surface Water within 5 km of each of the 25 city centres, plus polygon areas of the 21 heat-atlas boundaries
import rasterio,numpy as np,json,math,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../nagaram-ai/tools'))
os.environ['GDAL_DISABLE_READDIR_ON_OPEN']='EMPTY_DIR'
from rasterio.windows import from_bounds
from cities import C
import shapely
from shapely.geometry import shape
out={}
for v in('occurrence','change','transitions'):
    for tl in('70E_20N','80E_20N','70E_10N'):
        u=f'/vsicurl/https://storage.googleapis.com/global-surface-water/downloads2021/{v}/{v}_{tl}v1_4_2021.tif'
        with rasterio.open(u) as r:
            t=r.bounds
            for n,_,la,lo in C:
                dy=5/110.574;dx=5/(111.32*math.cos(math.radians(la)))
                x0,x1=max(lo-dx,t.left),min(lo+dx,t.right);y0,y1=max(la-dy,t.bottom),min(la+dy,t.top)
                if x0>=x1 or y0>=y1:continue
                w=from_bounds(x0,y0,x1,y1,r.transform).round_offsets().round_lengths();a=r.read(1,window=w)
                T=r.window_transform(w);H,W=a.shape;xs=T.c+(np.arange(W)+.5)*T.a;ys=T.f+(np.arange(H)+.5)*T.e
                m=np.hypot((xs[None]-lo)*111.32*math.cos(math.radians(la)),(ys[:,None]-la)*110.574)<=5
                q=out.setdefault(n,{});ar=(T.a*111.32*math.cos(math.radians(la)))*(-T.e*110.574)
                if v=='transitions':
                    for k,c in(('perm',1),('newperm',2),('lostperm',3),('seas',4),('newseas',5),('lostseas',6),('s2p',7),('p2s',8),('ephp',9),('ephs',10)):q[k]=q.get(k,0)+float((a[m]==c).sum()*ar)
                elif v=='occurrence':q['everwater']=q.get('everwater',0)+float(((a[m]>0)&(a[m]<=100)).sum()*ar)
json.dump(out,open('gsw.json','w'))
for n,q in out.items():print(n,{k:round(v,2) for k,v in q.items()})
F=json.load(open(os.path.join(os.environ.get('UHI_ATLAS','urban-heat-island-mapping'),'data/corporations_light.json')))
for f in F['features']:
    g=shapely.make_valid(shape(f['geometry']));la=g.centroid.y;print(f['properties']['Corporatio'],round(g.area*111.32*math.cos(math.radians(la))*110.574,1),end='; ')
