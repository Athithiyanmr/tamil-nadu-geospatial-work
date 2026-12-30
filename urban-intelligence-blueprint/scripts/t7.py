# growth effect robustness + drift: late-minus-early day/night by city, seasonal contrast, coastal vs inland, extra exposures
exec(open('t3.py').read().split("def sc(a)")[0])
from scipy import stats
T=json.load(open('t1.json'));yr=np.arange(2003,2026)
coast=['chennai','cuddalore','thoothukidi'.replace('kidi','kudi'),'nagercoil']
for se in('annual','summer'):
    M=np.array(T[se+'n_mean']['M']);Dd=np.array(T[se+'d_mean']['M'])
    print(se,'day 2015-19',Dd[:,12:17].mean().round(2),'2021-25',Dd[:,18:].mean().round(2),'cities falling',((Dd[:,18:].mean(1)-Dd[:,12:17].mean(1))<0).sum(),'median change',np.median(Dd[:,18:].mean(1)-Dd[:,12:17].mean(1)).round(2),'night change',np.median(M[:,18:].mean(1)-M[:,12:17].mean(1)).round(2))
    # end-year sensitivity: number significant and median
    for e in range(2017,2026):
        k=e-2002;sl=[stats.theilslopes(m[:k],yr[:k])[0]*10 for m in M];p=np.array([stats.kendalltau(yr[:k],m[:k]).pvalue for m in M]);sd=[stats.theilslopes(m[:k],yr[:k])[0]*10 for m in Dd]
        o=np.sort(p);q=(o*21/np.arange(1,22));print('  end',e,'night med',round(np.median(sl),2),'n sig FDR',int((np.minimum.accumulate(q[::-1])[::-1]<.05).sum()),'day med',round(np.median(sd),2))
    c=[SL.index(s) for s in coast];i=[k for k in range(21) if k not in c]
    print('coastal DTR',(Dd-M)[c].mean().round(1),'inland',(Dd-M)[i].mean().round(1),'night',M[c].mean().round(1),M[i].mean().round(1),'day',Dd[c].mean().round(1),Dd[i].mean().round(1))
    A=np.array(T[se+'n_mean']['sl'])[:,0];print('night slope coast',A[c].mean().round(2),'inland',A[i].mean().round(2),stats.mannwhitneyu(A[c],A[i]).pvalue.round(2))
    # regional pooled: one regional series
    m=M.mean(0);t=stats.theilslopes(m,yr);print('regional mean series slope',round(t[0]*10,2),round(t[2]*10,2),round(t[3]*10,2),'p',stats.kendalltau(yr,m).pvalue); 
    Mx=np.delete(M,[13,16,21],1);yy=np.delete(yr,[13,16,21]);print('  without 2016,2019,2024',round(stats.theilslopes(Mx.mean(0),yy)[0]*10,2),stats.kendalltau(yy,Mx.mean(0)).pvalue)
    # GLC and DW built jump
for s in('chennai','erode','karur','salem'):
    Y,C,o=D[s]['summer'];b=np.nanmean(o['built'],1);print(s,dict(zip(Y[18:].tolist(),b[18:].round(1).tolist())))
j=[np.nanmean(D[s]['summer'][2]['built'][23])-np.nanmean(D[s]['summer'][2]['built'][22]) for s in SL];print('jump 22->23',np.median(j).round(1),min(j),max(j))
