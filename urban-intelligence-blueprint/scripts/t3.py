import os,pickle,json,numpy as np,warnings
warnings.filterwarnings('ignore')
from load import *
D=pickle.load(open('D.pkl','rb'));X=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../nagaram-ai/tools')+'/source/ctx.json'));R2=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../nagaram-ai/tools')+'/source/res2.json'))
z=lambda a:(a-np.nanmean(a))/np.nanstd(a)
def sc(a):
    s=np.sort(a);n=len(s)-1;lo,hi=s[int(np.floor(.05*n))],s[int(np.ceil(.95*n))];return np.clip((a-lo)/(hi-lo),0,1)
def run(s,meth='score',zt=1,years=range(2016,2026),need=.8,ref=True,seas='summer'):
    Y,C,o=D[s][seas];yi={y:i for i,y in enumerate(Y)};H=np.zeros(len(C))
    r=(o['built'][yi[2022]]<10)&~(o['ndwi'][yi[2022]]>0)
    for y in years:
        i=yi[y];n=o['n_mean'][i];b=o['built'][i];v=o['ndvi'][i];v=np.nan_to_num(v,nan=np.nanmean(v))
        if meth=='score':t=(sc(n)+sc(b)+sc(-v))/3
        elif meth=='night':t=n
        elif meth=='nogreen':t=(sc(n)+sc(b))/2
        elif meth=='nobuilt':t=(sc(n)+sc(-v))/2
        elif meth=='day':t=o['d_mean'][i]
        su=n-(n[r].mean() if r.sum()>=5 else -99)
        H+=(z(t)>=zt)&((su>0) if ref else True)
    return H>=need*len(list(years))-1e-9
def summ(**k):
    a=[];p=[];L={}
    for s in SL:
        h=run(s,**k);pop=np.array(X[s]['pop'],float);fr=np.array(X[s]['frac']);a.append(100*(h*fr).sum()/fr.sum());p.append(100*pop[h].sum()/pop.sum());L[s]=h
    return np.array(a),np.array(p),L
base=summ();print('base cell-area-weighted med/mean/range',np.median(base[0]).round(1),base[0].mean().round(1),base[0].min().round(1),base[0].max().round(1),'pop',np.median(base[1]).round(1),base[1].mean().round(1),base[1].min().round(1),base[1].max().round(1))
ar=[R2[s]['hot']['areaShare'] for s in SL];pp=[R2[s]['hot']['popShare'] for s in SL];print('reported',np.median(ar),np.mean(ar).round(1),np.median(pp),np.mean(pp).round(1),min(ar),max(ar),min(pp),max(pp))
V={'As published':{},'z 0.5':dict(zt=.5),'z 0.75':dict(zt=.75),'z 1.25':dict(zt=1.25),'z 1.5':dict(zt=1.5),'6 of 10':dict(need=.6),'7 of 10':dict(need=.7),'9 of 10':dict(need=.9),'10 of 10':dict(need=1.),
 '2013-2022 (one built-up source)':dict(years=range(2013,2023)),'Night LST only':dict(meth='night'),'Night LST + vegetation':dict(meth='nobuilt'),'Night LST only 2013-2022':dict(meth='night',years=range(2013,2023)),'Day LST only':dict(meth='day',ref=False)}
T=[]
for n,k in V.items():
    A,P,L=summ(**k);J=[ (L[s]&base[2][s]).sum()/max(1,(L[s]|base[2][s]).sum()) for s in SL];T.append((n,float(np.median(A)),float(A.min()),float(A.max()),float(np.median(P)),float(P.min()),float(P.max()),float(np.median(J))));print(n,[round(v,2) for v in T[-1][1:]])
print({s:(round(a,1),round(p,1)) for s,a,p in zip(SL,summ(meth='night')[0],summ(meth='night')[1])})
# correlation of population share per cell with built
c=[];pt={}
for s in SL:
    Y,C,o=D[s]['summer'];yi={y:i for i,y in enumerate(Y)};c.append(np.corrcoef(o['built'][yi[2022]],X[s]['pop'])[0,1]);pt[s]=sum(X[s]['pop'])
print('pop~built r',np.median(c));print(pt)
# nights gap for contrast cities & all, by season with block bootstrap, alt thresholds, elevation matched
rng=np.random.default_rng(1)
def bl(C):
    k=[tuple(int(v)//4 for v in c.split(',')) for c in C];u={b:i for i,b in enumerate(dict.fromkeys(k))};return np.array([u[b] for b in k])
G={}
for se in('summer','sw_monsoon','ne_monsoon','winter','annual'):
  for s in SL:
    Y,C,o=D[s][se];yi={y:i for i,y in enumerate(Y)};rec=[yi[y] for y in range(2018,2023)];B=np.nanmean(o['built'][rec],0);b=bl(C);el=np.array(X[s]['elev'])
    for v in('d_mean','n_mean'):
        t=np.nanmean(o[v][rec],0)
        for hi,lo in((60,20),(50,10),(70,30)):
            f=lambda i:t[i][B[i]>=hi].mean()-t[i][B[i]<lo].mean()
            h,l=(B>=hi).sum(),(B<lo).sum()
            if min(h,l)<5:continue
            u=[np.where(b==j)[0] for j in range(b.max()+1)];bs=[f(np.concatenate([u[j] for j in rng.integers(0,len(u),len(u))])) for _ in range(300)];bs=[q for q in bs if np.isfinite(q)]
            G[f'{s}|{se}|{v}|{hi}-{lo}']=[round(float(f(np.arange(len(C)))),2),*np.percentile(bs,[2.5,97.5]).round(2).tolist(),int(h),int(l)]
for s in('tiruppur','karur','sivakasi'):
    for k,v in G.items():
        if k.startswith(s) and(('60-20' in k) or 'summer' in k):print(k,v)
d=[(k.split('|')[0],v[0],G[k.replace('d_mean','n_mean')][0]) for k,v in G.items() if 'summer|d_mean|60-20' in k];print(d)
json.dump(dict(T=T,G=G,c=c,pt=pt),open('t3.json','w'))
