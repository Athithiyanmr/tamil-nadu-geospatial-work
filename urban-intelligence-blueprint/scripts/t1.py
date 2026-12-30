import json,numpy as np,warnings
from scipy import stats
from load import *
warnings.filterwarnings('ignore')
SEA=['annual','summer','winter','sw_monsoon','ne_monsoon']
def fdr(p):
    p=np.array(p);o=np.argsort(p);q=p[o]*len(p)/np.arange(1,len(p)+1);q=np.minimum.accumulate(q[::-1])[::-1];Q=np.empty(len(p));Q[o]=q;return Q
def mkS(y):
    n=len(y);return sum(np.sign(y[j]-y[i]) for i in range(n) for j in range(i+1,n))
def hamed(y):
    # Hamed & Rao 1998 variance correction, significant lags of detrended ranks, first n/4 lags
    y=np.asarray(y,float);n=len(y);x=np.arange(n);S=mkS(y);b=stats.theilslopes(y,x)[0];r=stats.rankdata(y-b*x);r=r-r.mean()
    c=1
    for k in range(1,n//4+1):
        a=(r[:-k]*r[k:]).sum()/(r*r).sum()
        if abs(a)>1.96/np.sqrt(n):c+=2/(n*(n-1)*(n-2))*(n-k)*(n-k-1)*(n-k-2)*a
    v=n*(n-1)*(2*n+5)/18*max(c,1);z=(S-np.sign(S))/np.sqrt(v);return 2*stats.norm.sf(abs(z)),c
out={}
D={s:{se:city(s,se) for se in SEA} for s in SL}
import pickle;pickle.dump(D,open('D.pkl','wb'))
for se in SEA:
  for k in('n_mean','d_mean'):
    rows=[]
    for s in SL:
        Y,C,o=D[s][se];yi={y:i for i,y in enumerate(Y)};yr=np.arange(2003,2026)
        m=np.array([np.nanmean(o[k][yi[y]]) for y in yr]);
        f=lambda a,b:stats.theilslopes(m[a-2003:b-2002],np.arange(b-a+1))
        t=f(2003,2025);p=stats.kendalltau(np.arange(23),m).pvalue;ph,c=hamed(m);t19=f(2003,2019);p19=stats.kendalltau(np.arange(17),m[:17]).pvalue
        rows.append((t[0]*10,t[2]*10,t[3]*10,p,ph,t19[0]*10,p19,m))
    A=np.array([r[:7] for r in rows],float);q=fdr(A[:,3]);qh=fdr(A[:,4]);q19=fdr(A[:,6])
    print(se,k,'range',A[:,0].min().round(2),A[:,0].max().round(2),'median',np.median(A[:,0]).round(2),'| MK q<.05',(q<.05).sum(),'HamedRao q<.05',(qh<.05).sum(),'| to2019 med',np.median(A[:,5]).round(2),'range',A[:,5].min().round(2),A[:,5].max().round(2),'q<.05',(q19<.05).sum())
    M=np.array([r[7] for r in rows]);out[se+k]=dict(sl=A.tolist(),q=q.tolist(),qh=qh.tolist(),q19=q19.tolist(),M=M.tolist())
    if k=='n_mean' and se in('annual','summer'):
        for s,a,qq,qqh in zip(SL,A,q,qh):print('  ',s,a[:3].round(2),'q',qq.round(3),'qh',qqh.round(3),'to19',a[5].round(2))
        e=M-M.mean(1,keepdims=True);print('   mean inter-city corr',np.corrcoef(M)[np.triu_indices(21,1)].mean().round(2));print('   regional anomaly',dict(zip(range(2003,2026),e.mean(0).round(2))))
    if k=='d_mean' and se in('annual','summer'):
        e=M-M.mean(1,keepdims=True);print('   regional day anomaly',dict(zip(range(2003,2026),e.mean(0).round(2))))
json.dump(out,open('t1.json','w'))
