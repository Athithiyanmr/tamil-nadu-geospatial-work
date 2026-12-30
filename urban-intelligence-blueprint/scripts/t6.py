import json,os,numpy as np,pickle,math,sys
exec(open('t3.py').read().split("base=summ()")[0])
E=json.load(open('ghspop.json'));G=json.load(open('ghsl.json'));Lc=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../nagaram-ai/tools')+'/source/lc.json'));W=json.load(open('gsw.json'));Cl=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../nagaram-ai/tools')+'/source/clim.json'))
cen={'coimbatore':1604925,'madurai':1573616,'trichy':915569,'salem':829267,'tirunelveli':474838,'dindigul':207327,'avadi':344701,'tambaram':None}
A={}
for m in('score','night'):
    a=[];b=[];c=[]
    for s in SL:
        h=run(s,meth=m);p=np.array(X[s]['pop'],float);q=np.array(E[s]['pop2020']);a.append(100*p[h].sum()/p.sum());b.append(100*q[h].sum()/q.sum());A.setdefault(s,{})[m]=(round(a[-1],1),round(b[-1],1))
    print(m,'HRSL med',np.median(a).round(1),'GHS med',np.median(b).round(1),'mean abs diff',np.mean(np.abs(np.array(a)-b)).round(1),'max',np.max(np.abs(np.array(a)-b)).round(1),'range GHS',min(b),max(b))
for s in SL:print(s,'hrsl',sum(X[s]['pop']),'ghs10',round(sum(E[s]['pop2010'])),'ghs20',round(sum(E[s]['pop2020'])),'census',cen.get(s),A[s])
# in-people terms
tot=0
for s in SL:
    h=run(s);tot+=np.array(E[s]['pop2020'])[h].sum()
print('people GHS2020 in lasting hotspots, 21 cities',round(tot),'of',round(sum(sum(E[s]['pop2020']) for s in SL)))
# city table
rows=[]
yr=np.arange(1991,2021)
for n in G:
    g=G[n];lcr=math.log(g['b2020_10']/g['b2000_10'])/20;pgr=math.log(g['pop2020_10']/g['pop2000_10'])/20;c=Cl[n]
    r=np.array(c['r'][10:40]);rows.append(dict(city=n,built00=round(g['b2000_10']/1e6,1),built20=round(g['b2020_10']/1e6,1),growth=round(100*(g['b2020_10']/g['b2000_10']-1)),pop00=round(g['pop2000_10']/1e3),pop20=round(g['pop2020_10']/1e3),lcrpgr=round(lcr/pgr,2),b_percap00=round(g['b2000_10']/g['pop2000_10'],1),b_percap20=round(g['b2020_10']/g['pop2020_10'],1),rain=round(r.mean()),raincv=round(100*r.std()/r.mean()),water=round(W[n]['everwater'],2),permw=round(W[n]['perm']+W[n]['newperm']+W[n]['s2p'],2),lostw=round(W[n]['lostperm']+W[n]['p2s']+W[n]['lostseas']+W[n]['ephp']+W[n]['ephs'],2),low10=Lc[n]['low10'],tree=Lc[n]['tree'],lcbuilt=Lc[n]['built'],crop=Lc[n]['crop'],elev=Lc[n]['elev']))
json.dump(rows,open('cities25.json','w'))
import pandas as pd;pd.set_option('display.width',250);print(pd.DataFrame(rows).sort_values('growth',ascending=False).to_string(index=False))
