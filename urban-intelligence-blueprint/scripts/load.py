import json,numpy as np,os,math
B=os.path.join(os.environ.get('UHI_ATLAS','urban-heat-island-mapping'),'data','')  # folder of the heat dashboard; set UHI_ATLAS
SL=sorted(f[:-12] for f in os.listdir(B+'city') if f.endswith('_summer.json'))
NAME={'tanjavur':'Thanjavur','trichy':'Tiruchirappalli'}
nm=lambda s:NAME.get(s,s.capitalize())
def city(s,se):
    d=json.load(open(B+f'city/{s}_{se}.json'));Y,C=d['years'],d['cells'];o={}
    for k,v in d['values'].items():
        a=np.array([np.nan if x is None else x for x in v],float).reshape(len(Y),len(C));m=np.isnan(a)
        a=np.cumsum(np.where(m,0,a),0);a[m]=np.nan;o[k]=a/d['scale'][k]
    return np.array(Y),C,o
def box(cid):
    c,r=map(int,cid.split(','));la=90-(r+.5)/120
    f=lambda x,l:(x/120-180)/math.cos(math.radians(l))
    return f(c+.5,la),la
def corners(cid):
    c,r=map(int,cid.split(','));f=lambda c,r:((c/120-180)/math.cos(math.radians(90-r/120)),90-r/120)
    return [f(c,r),f(c,r+1),f(c+1,r+1),f(c+1,r)]
