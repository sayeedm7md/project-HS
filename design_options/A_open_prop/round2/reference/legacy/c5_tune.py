import json, numpy as np, sys
import c5_study as S, tune as U, trials as TR
from concurrent.futures import ProcessPoolExecutor
k="bare240"
def c(q): return U.total(k,np.array(q),range(24))
if __name__=="__main__":
    rng=np.random.default_rng(31); g=np.array(S.GAINS); best=first=c(g); sig=.12; n=0
    with ProcessPoolExecutor(15) as ex:
        for it in range(14):
            Q=[]
            for _ in range(15):
                q=g*np.exp(sig*rng.standard_normal(len(g))*(rng.random(len(g))<.3)); q[12]=min(q[12],2.); q[19]=min(q[19],2.); Q.append(q)
            C=list(ex.map(c,Q)); n+=15; i=int(np.argmin(C))
            if C[i]<best: best,g=C[i],Q[i]
            else: sig=max(sig*.8,.04)
            json.dump(dict(entry="C5",evaluations=n,start_cost=first,cost=best,note="C5 without fins; started from the settings of C4, missions 0 to 23",gains=[float(x) for x in g]),open("gains/C5.json","w"),indent=1); print(it,round(best,3),flush=True)
