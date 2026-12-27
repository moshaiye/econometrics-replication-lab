"""Panel fixed effects (within estimator): demean y and X by unit, then OLS without constant.
beta_FE = (sum_i sum_t x_tilde x_tilde')^-1 sum_i sum_t x_tilde y_tilde"""
from .ols import ols
def fixed_effects(units,y,X):
    """units: list of ids, y: list, X: list of rows WITHOUT constant."""
    groups={}
    for i,u in enumerate(units): groups.setdefault(u,[]).append(i)
    yd=[0.0]*len(y); Xd=[[0.0]*len(X[0]) for _ in X]
    for idx in groups.values():
        ym=sum(y[i] for i in idx)/len(idx)
        xm=[sum(X[i][j] for i in idx)/len(idx) for j in range(len(X[0]))]
        for i in idx:
            yd[i]=y[i]-ym; Xd[i]=[X[i][j]-xm[j] for j in range(len(X[0]))]
    r=ols(Xd,yd)
    return {"beta":r["beta"],"se_robust_hc1":r["se_robust_hc1"],"n":r["n"],"n_units":len(groups),"r2_within":r["r2"]}
