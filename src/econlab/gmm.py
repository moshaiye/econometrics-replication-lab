"""GMM for linear IV model: min_b g(b)'Wg(b), g=Z'(y-Xb)/n. Two-step: W=I, then W=S^-1."""
from .ols import _mat_inv,_xtx
def _solve(A,b):
    Ai=_mat_inv(A); return [sum(Ai[i][j]*b[j] for j in range(len(b))) for i in range(len(b))]
def gmm_iv(X,y,Z):
    n,k,l=len(y),len(X[0]),len(Z[0])
    def estimate(W):
        # beta=(X'Z W Z'X)^-1 X'Z W Z'y
        ZX=[[sum(Z[t][i]*X[t][j] for t in range(n)) for j in range(k)] for i in range(l)]
        Zy=[sum(Z[t][i]*y[t] for t in range(n)) for i in range(l)]
        A=[[sum(ZX[m][i]*W[m][p]*ZX[p][j] for m in range(l) for p in range(l)) for j in range(k)] for i in range(k)]
        bvec=[sum(ZX[m][i]*W[m][p]*Zy[p] for m in range(l) for p in range(l)) for i in range(k)]
        return _solve(A,bvec)
    W=[[1.0 if i==j else 0.0 for j in range(l)] for i in range(l)]
    beta=estimate(W)
    resid=[y[t]-sum(X[t][j]*beta[j] for j in range(k)) for t in range(n)]
    S=[[sum(Z[t][i]*Z[t][j]*resid[t]**2 for t in range(n))/n for j in range(l)] for i in range(l)]
    W2=_mat_inv(S); beta2=estimate(W2)
    resid=[y[t]-sum(X[t][j]*beta2[j] for j in range(k)) for t in range(n)]
    g=[sum(Z[t][i]*resid[t] for t in range(n))/n for i in range(l)]
    J=n*sum(g[i]*W2[i][j]*g[j] for i in range(l) for j in range(l))
    return {"beta":beta2,"J_stat":J,"df_overid":l-k,"n":n}
