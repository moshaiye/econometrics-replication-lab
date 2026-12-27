"""Probit MLE (Newton-Raphson): P(y=1)=Phi(x'b)."""
import math
from .ols import _mat_inv
def _phi(z): return math.exp(-z*z/2)/math.sqrt(2*math.pi)
def _Phi(z): return 0.5*(1+math.erf(z/math.sqrt(2)))
def probit(X,y,iters=50):
    k=len(X[0]); b=[0.0]*k; H=[[0.0]*k for _ in range(k)]
    for _ in range(iters):
        g=[0.0]*k; H=[[0.0]*k for _ in range(k)]
        for row,yy in zip(X,y):
            z=sum(row[j]*b[j] for j in range(k)); p=min(max(_Phi(z),1e-10),1-1e-10); ph=_phi(z)
            lam=ph*(yy-p)/(p*(1-p)); w=ph*ph/(p*(1-p))
            for i in range(k):
                g[i]+=row[i]*lam
                for j in range(k): H[i][j]+=row[i]*row[j]*w
        try: Hi=_mat_inv(H)
        except ZeroDivisionError: raise ValueError("perfect separation: a linear combination of X predicts y exactly, so the probit MLE does not exist (coefficients diverge)")
        d=[sum(Hi[i][j]*g[j] for j in range(k)) for i in range(k)]
        b=[b[i]+d[i] for i in range(k)]
        if max(abs(v) for v in b)>50: raise ValueError("perfect separation: a linear combination of X predicts y exactly, so the probit MLE does not exist (coefficients diverge)")
        if max(abs(v) for v in d)<1e-8: break
    Hi=_mat_inv(H)
    return {"beta":b,"se":[math.sqrt(Hi[i][i]) for i in range(k)],"n":len(y)}
