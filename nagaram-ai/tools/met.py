import pickle,numpy as np,json,pandas as pd
from cities import C
s=pickle.load(open('d.pkl','rb'));t=pd.DatetimeIndex(s.time.values);y=t.year.values
o={}
for i,c in enumerate(C):
    g=lambda v:s[v].values[:,i].astype(float)
    tm,tx,tn,p=g('T2M'),g('T2M_MAX'),g('T2M_MIN'),g('PRECTOTCORR')
    b=(y<=2010);hx=np.percentile(tx[b],95);hn=np.percentile(tn[b],95)
    f=lambda fn:[fn(y==k) for k in range(1981,2026)]
    o[c[0]]=dict(cell=[float(s.lat[i]),float(s.lon[i])],hx=round(hx,1),hn=round(hn,1),
     t=[round(float(tm[m].mean()),2) for m in [y==k for k in range(1981,2026)]],
     hd=[int((tx[y==k]>hx).sum()) for k in range(1981,2026)],wn=[int((tn[y==k]>hn).sum()) for k in range(1981,2026)],
     r=[round(float(p[y==k].sum())) for k in range(1981,2026)],r20=[int((p[y==k]>=20).sum()) for k in range(1981,2026)])
json.dump(o,open('clim.json','w'))
for n,q in o.items():
    a=lambda k:(round(np.mean(q[k][:30]),1),round(np.mean(q[k][30:]),1))
    print(n,q['cell'],q['hx'],q['hn'],*[k+str(a(k)) for k in('t','hd','wn','r','r20')])
