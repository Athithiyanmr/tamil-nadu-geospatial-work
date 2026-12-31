import pandas as pd,numpy as np,json,warnings
from scipy import stats
warnings.filterwarnings('ignore')

import os;G=os.path.join(os.environ.get('GHCN_DIR','ghcn'),'')  # folder of the station CSV files
st={'IN020040900':('Chennai airport','chennai'),'IN020031700':('Coimbatore airport','coimbatore'),'IN020130700':('Tiruchirappalli airport','trichy'),'IN020081700':('Madurai airport','madurai'),'IN020110800':('Salem','salem'),'IN020011100':('Vellore','vellore'),'IN020020300':('Cuddalore','cuddalore')}
T=json.load(open('t1.json'));from load import SL
yr=np.arange(2003,2026);R=[]
SE={'annual':range(1,13),'summer':(3,4,5)}
for k,(nm,s) in st.items():
    d=pd.read_csv(G+k+'.csv',low_memory=False);d.columns=[c.upper() for c in d.columns]
    d=d[d['Q_FLAG'].isna()&d.ELEMENT.isin(['TMIN','TMAX'])];d['DATE']=pd.to_datetime(d.DATE.astype(str));d['v']=d.DATA_VALUE/10
    for el,var in(('TMIN','n_mean'),('TMAX','d_mean')):
        x=d[d.ELEMENT==el].set_index('DATE').v;x=x[~x.index.duplicated()]
        for se,ms in SE.items():
            z=x[x.index.month.isin(ms)];mm=z.groupby([z.index.year,z.index.month]).agg(['mean','count'])
            ok=mm[mm['count']>=15]['mean'].unstack();cl=ok.loc[ok.index>=2003].mean();an=ok-cl
            n=an.notna().sum(axis=1);a=an.mean(axis=1)[n>=(10 if se=='annual' else 3)].reindex(yr)
            L=pd.Series(T[se+var]['M'][SL.index(s)],yr);g=a.notna()
            if g.sum()<10:print(nm,el,se,'only',g.sum(),'years');continue
            t=stats.theilslopes(a[g],yr[g]);p=stats.kendalltau(yr[g],a[g]).pvalue
            tl=stats.theilslopes(L[g],yr[g])
            r=np.corrcoef(a[g],L[g])[0,1];rd=np.corrcoef(stats.linregress(yr[g],a[g]).slope*-yr[g]+a[g],L[g]-stats.linregress(yr[g],L[g]).slope*yr[g])[0,1]
            df=(L-L[g].mean())-(a-a[g].mean());late=df[(yr>=2021)&g].mean()-df[(yr<=2019)&g].mean()
            R.append(dict(station=nm,el=el,season=se,years=int(g.sum()),miss=[int(y) for y in yr[~g]],air=round(t[0]*10,2),lo=round(t[2]*10,2),hi=round(t[3]*10,2),p=round(p,3),lst_same_years=round(tl[0]*10,2),r=round(r,2),r_detr=round(rd,2),lst_minus_air_shift_2021on=round(late,2)));print(R[-1])
json.dump(R,open('t2.json','w'))
