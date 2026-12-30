"""Adds to res2.json what the 28 December 2026 re-test called for. Run after places.py, before build_heat.py.
hot.areaIn   hotspot share of the land inside the city outline (cells weighted by the part inside)
hot.popShare2 residents in the same hotspots by a second population map (GHSL 2020, ghspop.json)
*.dayGapCI, *.nightGapCI   ranges for dense against open land, from resampling 4 km blocks"""
import json,numpy as np
from load import *
X=json.load(open('ctx.json'));P=json.load(open('ghspop.json'));R=json.load(open('res2.json'));rng=np.random.default_rng(1)
for s in SL:
    r=R[s];L=np.array([c['hot']>=8 for c in r['cellset']]);f=np.array(X[s]['frac']);p=np.array(P[s]['pop2020'])
    r['hot']['areaIn']=round(100*float((L*f).sum()/f.sum()),1);r['hot']['popShare2']=round(100*float(p[L].sum()/p.sum()),1)
    for se in('summer','annual'):
        Y,C,o=city(s,se);rec=[list(Y).index(y) for y in range(2018,2023)];B=np.nanmean(o['built'][rec],0);hi,lo=B>=60,B<20
        k=[tuple(int(v)//4 for v in c.split(',')) for c in C];U=list(dict.fromkeys(k));k=np.array([U.index(b) for b in k]);U=[np.where(k==j)[0] for j in range(len(U))]
        for n,v in(('day','d_mean'),('night','n_mean')):
            r[se][n+'GapCI']=None
            if not r[se][n+'Gap']:continue
            t=np.nanmean(o[v][rec],0);g=[]
            for _ in range(600):
                i=np.concatenate([U[j] for j in rng.integers(0,len(U),len(U))])
                if hi[i].any() and lo[i].any():g.append(t[i][hi[i]].mean()-t[i][lo[i]].mean())
            r[se][n+'GapCI']=np.percentile(g,[2.5,97.5]).tolist()
json.dump(R,open('res2.json','w'))
h=[R[s]['hot'] for s in SL]
for k in('areaShare','areaIn','popShare','popShare2'):v=[x[k] for x in h];print(k,'median',np.median(v),'range',min(v),max(v))
for s in SL:
    g=R[s]['summer'];print(s,h[SL.index(s)]['areaShare'],h[SL.index(s)]['areaIn'],h[SL.index(s)]['popShare'],h[SL.index(s)]['popShare2'],'day gap',g['dayGap'] and round(g['dayGap'][0],2),g['dayGapCI'] and np.round(g['dayGapCI'],2).tolist(),'night',g['nightGap'] and round(g['nightGap'][0],2),g['nightGapCI'] and np.round(g['nightGapCI'],2).tolist())
