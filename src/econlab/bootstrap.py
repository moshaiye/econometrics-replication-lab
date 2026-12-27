"""Pairs bootstrap for OLS: resample rows, percentile CI and bootstrap SE."""
import random,math
from .ols import ols
def bootstrap_ols(X,y,reps=500,seed=5):
    random.seed(seed); n=len(y); k=len(X[0]); draws=[]
    base=ols(X,y)["beta"]
    for _ in range(reps):
        idx=[random.randrange(n) for _ in range(n)]
        try: draws.append(ols([X[i] for i in idx],[y[i] for i in idx])["beta"])
        except Exception: pass
    se=[]; ci=[]
    for j in range(k):
        vals=sorted(d[j] for d in draws); m=sum(vals)/len(vals)
        se.append(math.sqrt(sum((v-m)**2 for v in vals)/len(vals)))
        ci.append((vals[int(.025*len(vals))],vals[int(.975*len(vals))]))
    return {"beta":base,"boot_se":se,"ci95_percentile":ci,"reps":len(draws)}
