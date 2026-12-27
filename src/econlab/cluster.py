"""OLS with cluster-robust variance: V=(X'X)^-1 [sum_g X_g'e_g e_g'X_g] (X'X)^-1, finite-sample correction."""
import math
from .ols import ols,_mat_inv,_xtx
def ols_cluster(X,y,clusters):
    r=ols(X,y); beta=r["beta"]; resid=r["resid"]; n,k=len(y),len(X[0])
    XtXi=_mat_inv(_xtx(X)); groups={}
    for i,g in enumerate(clusters): groups.setdefault(g,[]).append(i)
    meat=[[0.0]*k for _ in range(k)]
    for idx in groups.values():
        s=[sum(X[i][j]*resid[i] for i in idx) for j in range(k)]
        for a in range(k):
            for b in range(k): meat[a][b]+=s[a]*s[b]
    G=len(groups)
    if G<2: raise ValueError("cluster-robust SEs need at least 2 clusters; with 1 cluster the meat is zero by the OLS first-order conditions")
    corr=(G/(G-1))*((n-1)/(n-k))
    tmp=[[sum(XtXi[i][m]*meat[m][j] for m in range(k)) for j in range(k)] for i in range(k)]
    V=[[corr*sum(tmp[i][m]*XtXi[m][j] for m in range(k)) for j in range(k)] for i in range(k)]
    return {"beta":beta,"se_cluster":[math.sqrt(V[i][i]) for i in range(k)],"n":n,"n_clusters":G,"r2":r["r2"]}
