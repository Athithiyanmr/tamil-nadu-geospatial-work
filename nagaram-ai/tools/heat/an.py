import json,numpy as np,warnings
from scipy import stats
import pyarrow.parquet as pq
from load import *
warnings.filterwarnings('ignore')
X=json.load(open('ctx.json'));rng=np.random.default_rng(7)
def mk(y):
    y=np.asarray(y,float);x=np.arange(len(y));r=stats.theilslopes(y,x);return r[0]*10,stats.kendalltau(x,y).pvalue,r[2]*10,r[3]*10
def ols(y,Z):
    Z=np.column_stack([np.ones(len(y))]+Z);b,*_=np.linalg.lstsq(Z,y,rcond=None);return b
def blocks(C):   # 4 x 4 km blocks keep neighbouring cells together
    k=[tuple(int(v)//4 for v in c.split(',')) for c in C];u={b:i for i,b in enumerate(dict.fromkeys(k))};return np.array([u[b] for b in k])
def boot(fn,bl,n=600):
    u=[np.where(bl==i)[0] for i in range(bl.max()+1)];o=[]
    for _ in range(n):
        i=np.concatenate([u[j] for j in rng.integers(0,len(u),len(u))])
        try:v=fn(i)
        except Exception:continue
        if np.isfinite(v):o.append(v)
    return [float(np.percentile(o,p)) for p in(2.5,97.5)] if len(o)>n*.8 else None
def z(a):return (a-np.nanmean(a))/np.nanstd(a)
def scale(a):
    s=np.sort(a);n=len(s)-1;lo,hi=s[int(np.floor(.05*n))],s[int(np.ceil(.95*n))];return np.clip((a-lo)/(hi-lo),0,1)
R={};DD=[]
for s in SL:
    r=R[s]={};c=X[s];el=np.array(c['elev']);pop=np.array(c['pop'],float)
    for se in('summer','annual'):
        Y,C,o=city(s,se);yi={y:i for i,y in enumerate(Y)};bl=blocks(C);q=r[se]={}
        yr=np.arange(2003,2026);S=[yi[y] for y in yr]
        for k,v in(('night','n_mean'),('day','d_mean'),('ndvi','ndvi')):
            m=np.nanmean(o[v][S],1);q[k+'Y']=m.round(3).tolist();q[k+'T']=mk(m);q[k+'T20']=mk(m[:18]);
        rec=[yi[y] for y in range(2018,2023)];ear=[yi[y] for y in range(2003,2008)]
        N,D,V=(np.nanmean(o[k][rec],0) for k in('n_mean','d_mean','ndvi'));Bu=np.nanmean(o['built'][rec],0)
        ok=np.isfinite(N+D+V+Bu)
        for k,T in(('night',N),('day',D)):
            f=lambda i,T=T:ols(T[i],[Bu[i],el[i]])[1]*10
            I=np.where(ok)[0];q[k+'PerBuilt']=float(f(I));q[k+'PerBuiltCI']=boot(lambda i:f(i[ok[i]]),bl)
            q[k+'R']=float(np.corrcoef(Bu[ok],T[ok])[0,1])
            f2=lambda i,T=T:ols(T[i],[V[i],el[i]])[1]*.1;q[k+'PerNdvi']=float(f2(I));q[k+'PerNdviCI']=boot(lambda i:f2(i[ok[i]]),bl)
            hi,lo=ok&(Bu>=60),ok&(Bu<20);q[k+'Gap']=[float(T[hi].mean()-T[lo].mean()),int(hi.sum()),int(lo.sum())] if min(hi.sum(),lo.sum())>=5 else None
        # growth comparison: cells under 30% built in 2003, that later gained 20+ points or under 5
        B0=o['built'][yi[2003]];g=o['built'][yi[2022]]-B0
        for k,v in(('night','n_mean'),('day','d_mean')):
            ch=np.nanmean(o[v][rec],0)-np.nanmean(o[v][ear],0);a,b=(B0<30)&(g>=20),(B0<30)&(g<5)
            q[k+'DD']=[float(ch[a].mean()-ch[b].mean()),int(a.sum()),int(b.sum())] if min(a.sum(),b.sum())>=5 else None
            if q[k+'DD']:
                h=lambda i:ch[i][a[i]].mean()-ch[i][b[i]].mean();q[k+'DDCI']=boot(h,bl)
            if k=='night' :
                for i in np.where(a|b)[0]:DD.append((s,se,int(a[i]),float(ch[i]),float(np.nanmean(o['d_mean'][rec],0)[i]-np.nanmean(o['d_mean'][ear],0)[i]),int(bl[i])))
        if se=='summer':
            # same heat score and class rule as the dashboard (js/heat.js)
            H=np.zeros(len(C));Zc=np.zeros(len(C));sc=[]
            for y in range(2016,2026):
                i=yi[y];n,bu,nd=o['n_mean'][i],o['built'][i],o['ndvi'][i]
                p=np.array([scale(n),scale(bu),scale(-np.nan_to_num(nd,nan=np.nanmean(nd)))]);t=100*p.mean(0);sc.append(t)
                ref=(o['built'][yi[2022]]<10)&~(o['ndwi'][yi[2022]]>0);su=n-(n[ref].mean() if ref.sum()>=5 else -99)
                H+=(z(t)>=1)&(su>0);Zc+=z(t)<=-1
            L=H>=8;q0=r['hot']=dict(cells=len(C),lasting=int(L.sum()),cool=int((Zc>=8).sum()),popShare=round(100*pop[L].sum()/pop.sum(),1),areaShare=round(100*L.mean(),1),
              builtL=float(o['built'][yi[2022]][L].mean()),ndviL=float(np.nanmean(o['ndvi'][rec][:,L])),ndviAll=float(np.nanmean(V)),nightExtra=float(N[L].mean()-N.mean()),dayExtra=float(D[L].mean()-D.mean()))
            r['cellset']=[dict(id=C[i],xy=[round(v,4) for v in box(C[i])],hot=int(H[i]),cool=int(Zc[i]),n=round(float(N[i]),2),d=round(float(D[i]),2),v=round(float(V[i]),2),b22=round(float(o['built'][yi[2022]][i])),g=round(float(g[i])),ps=round(100*pop[i]/pop.sum(),2),sc=round(float(np.mean(sc,0)[i])),el=round(float(el[i]))) for i in range(len(C))]
# BH false discovery over the 21 cities
for se in('summer','annual'):
    for k in('night','day'):
        for t in('T','T20'):
            p=np.array([R[s][se][k+t][1] for s in SL]);o=np.argsort(p);q=p[o]*len(p)/np.arange(1,len(p)+1);q=np.minimum.accumulate(q[::-1])[::-1];Q=np.empty(len(p));Q[o]=q
            for s,v in zip(SL,Q):R[s][se][k+t+'q']=float(v)
json.dump(R,open('res.json','w'));json.dump(DD,open('dd.json','w'))
f=lambda v:'-' if v is None else np.round(v,2).tolist() if not isinstance(v,float) else round(v,2)
for se in('summer','annual'):
    print('=====',se)
    for s in SL:
        q=R[s][se];print(s,'| N/dec',f(q['nightT'][0]),'q',f(q['nightTq']),'to20',f(q['nightT20'][0]),f(q['nightT20q']),'| D/dec',f(q['dayT'][0]),f(q['dayTq']),'| N/10b',f(q['nightPerBuilt']),f(q['nightPerBuiltCI']),'D/10b',f(q['dayPerBuilt']),f(q['dayPerBuiltCI']),'gap',f(q['nightGap']),f(q['dayGap']),'DDn',f(q['nightDD']),f(q.get('nightDDCI')),'DDd',f(q['dayDD']),f(q.get('dayDDCI')))
for s in SL:print(s,{k:f(v) if isinstance(v,float) else v for k,v in R[s]['hot'].items()})
# pooled
for se in('summer','annual'):
    A=[d for d in DD if d[1]==se];cs=sorted({d[0] for d in A})
    for j,k in((3,'night'),(4,'day')):
        def pooled(sel):
            w=[]
            for c in sel:
                a=[d[j] for d in A if d[0]==c and d[2]];b=[d[j] for d in A if d[0]==c and not d[2]]
                if min(len(a),len(b))>=5:w.append(np.mean(a)-np.mean(b))
            return np.mean(w),len(w)
        e=pooled(cs);bs=[pooled(rng.choice(cs,len(cs)))[0] for _ in range(300)];print('pooled',se,k,e,np.percentile(bs,[2.5,97.5]))
