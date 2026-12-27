"""Panel fixed effects (within estimator): demean y and X by unit, then OLS without constant.
beta_FE = (sum_i sum_t x_tilde x_tilde')^-1 sum_i sum_t x_tilde y_tilde."""
import math
from .ols import ols
def fixed_effects(units,y,X):
    """units: list of ids, y: list, X: list of rows WITHOUT constant.

    HC1 counts absorbed unit intercepts in the residual degrees of freedom;
    these standard errors are not clustered by unit.
    """
    if len(units)!=len(y) or len(X)!=len(y) or not X or not X[0]:
        raise ValueError("fixed_effects requires nonempty, equal-length units, y and X")
    groups={}
    for i,u in enumerate(units): groups.setdefault(u,[]).append(i)
    n,k,G=len(y),len(X[0]),len(groups)
    df_resid=n-G-k
    if df_resid<=0:
        raise ValueError("fixed_effects requires positive residual degrees of freedom (n - n_units - k > 0)")
    yd=[0.0]*len(y); Xd=[[0.0]*len(X[0]) for _ in X]
    for idx in groups.values():
        ym=sum(y[i] for i in idx)/len(idx)
        xm=[sum(X[i][j] for i in idx)/len(idx) for j in range(len(X[0]))]
        for i in idx:
            yd[i]=y[i]-ym; Xd[i]=[X[i][j]-xm[j] for j in range(len(X[0]))]
    r=ols(Xd,yd)
    # ols uses n/(n-k); with G unit intercepts, HC1 uses n/(n-G-k).
    correction=math.sqrt((n-k)/df_resid)
    return {"beta":r["beta"],"se_robust_hc1":[s*correction for s in r["se_robust_hc1"]],"n":r["n"],"n_units":len(groups),"r2_within":r["r2"]}
