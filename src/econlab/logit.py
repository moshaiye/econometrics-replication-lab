"""Logit by maximum likelihood (Newton-Raphson). P(y=1)=1/(1+exp(-x'b))."""
import math
from .ols import _mat_inv
def logit(X,y,iters=50):
    k=len(X[0]); b=[0.0]*k
    for _ in range(iters):
        g=[0.0]*k; H=[[0.0]*k for _ in range(k)]
        for row,yy in zip(X,y):
            z=sum(row[j]*b[j] for j in range(k)); p=1/(1+math.exp(-z)) if z>-30 else 0.0
            w=p*(1-p)
            for i in range(k):
                g[i]+=row[i]*(yy-p)
                for j in range(k): H[i][j]+=row[i]*row[j]*w
        try: step=_mat_inv(H)
        except ZeroDivisionError: raise ValueError("perfect separation: a linear combination of X predicts y exactly, so the logit MLE does not exist (coefficients diverge)")
        delta=[sum(step[i][j]*g[j] for j in range(k)) for i in range(k)]
        b=[b[i]+delta[i] for i in range(k)]
        if max(abs(v) for v in b)>50: raise ValueError("perfect separation: a linear combination of X predicts y exactly, so the logit MLE does not exist (coefficients diverge)")
        if max(abs(d) for d in delta)<1e-8: break
    Hinv=_mat_inv(H); se=[math.sqrt(Hinv[i][i]) for i in range(k)]
    ll=sum(yy*math.log(max(1e-12,1/(1+math.exp(-sum(r[j]*b[j] for j in range(k))))))+(1-yy)*math.log(max(1e-12,1-1/(1+math.exp(-sum(r[j]*b[j] for j in range(k)))))) for r,yy in zip(X,y))
    return {"beta":b,"se":se,"loglik":ll,"n":len(y)}
