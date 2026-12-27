"""OLS from first principles. beta = (X'X)^-1 X'y; HC1 robust SEs."""
import math
def _mat_inv(A):
    n=len(A); M=[row[:]+[1.0 if i==j else 0.0 for j in range(n)] for i,row in enumerate(A)]
    for c in range(n):
        p=max(range(c,n),key=lambda r:abs(M[r][c])); M[c],M[p]=M[p],M[c]
        d=M[c][c]; M[c]=[v/d for v in M[c]]
        for r in range(n):
            if r!=c and M[r][c]!=0:
                f=M[r][c]; M[r]=[v-f*w for v,w in zip(M[r],M[c])]
    return [row[n:] for row in M]
def _xtx(X): return [[sum(r[i]*r[j] for r in X) for j in range(len(X[0]))] for i in range(len(X[0]))]
def _xty(X,y): return [sum(r[i]*yy for r,yy in zip(X,y)) for i in range(len(X[0]))]
def ols(X,y):
    """X: list of rows (include constant column), y: list. Returns dict."""
    n,k=len(y),len(X[0]); XtXi=_mat_inv(_xtx(X)); Xty=_xty(X,y)
    beta=[sum(XtXi[i][j]*Xty[j] for j in range(k)) for i in range(k)]
    resid=[yy-sum(r[j]*beta[j] for j in range(k)) for r,yy in zip(X,y)]
    ybar=sum(y)/n; tss=sum((yy-ybar)**2 for yy in y); rss=sum(e*e for e in resid)
    r2=1-rss/tss if tss else 0.0; s2=rss/(n-k)
    se_class=[math.sqrt(s2*XtXi[i][i]) for i in range(k)]
    meat=[[sum(X[t][i]*X[t][j]*resid[t]**2 for t in range(n)) for j in range(k)] for i in range(k)]
    # V = (n/(n-k)) XtXi meat XtXi
    tmp=[[sum(XtXi[i][m]*meat[m][j] for m in range(k)) for j in range(k)] for i in range(k)]
    V=[[n/(n-k)*sum(tmp[i][m]*XtXi[m][j] for m in range(k)) for j in range(k)] for i in range(k)]
    se_robust=[math.sqrt(V[i][i]) for i in range(k)]
    return {"beta":beta,"se_classical":se_class,"se_robust_hc1":se_robust,
            "t_robust":[b/s if s else float('inf') for b,s in zip(beta,se_robust)],
            "r2":r2,"n":n,"k":k,"resid":resid}
