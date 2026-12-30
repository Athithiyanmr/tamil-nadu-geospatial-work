import json,numpy as np,re
import pyarrow.parquet as pq
from load import *
t=pq.read_table('places.parquet').to_pylist();P=[]
rank={'neighborhood':0,'macrohood':0,'microhood':1,'locality':0}
for p in t:
    if p['subtype'] not in rank or p['cls'] in('city',):continue
    en=dict(p['common'] or []).get('en') or p['name']
    if not en or not re.fullmatch(r"[A-Za-z .'\-()]+",en) or len(en)<4 or re.search(r'colony|street|layout|phase|sector|block|quarters|ward|zone|apartment|avenue|extension',en,re.I):continue
    P.append((p['x'],p['y'],re.sub(r' *\(.*','',en).strip(),rank[p['subtype']]))
A=np.array([[p[0],p[1]] for p in P]);print(len(P))
R=json.load(open('res.json'))
for s in SL:
    miss=0
    for c in R[s]['cellset']:
        d=np.hypot((A[:,0]-c['xy'][0])*109.5,(A[:,1]-c['xy'][1])*110.6);o=np.argsort(d+np.array([p[3] for p in P])*.3)[0]
        c['near']=P[o][2] if d[o]<=3 else None;miss+=c['near'] is None
    h=sorted([c for c in R[s]['cellset'] if c['hot']>=8],key=lambda c:-c['ps'])[:7]
    print(s,'unnamed',miss,[(c['near'],c['hot'],c['n'],c['b22'],c['v'],c['ps']) for c in h])
json.dump(R,open('res2.json','w'))
