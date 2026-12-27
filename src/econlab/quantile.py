"""Quantile regression by smoothed check-loss minimisation (gradient descent with line search).
min_b sum rho_tau(y-Xb), rho_tau(u)=u*(tau-1[u<0])."""
import math
def quantile_regression(X,y,tau=0.5,iters=3000,lr=0.02):
    k=len(X[0]); b=[0.0]*k; n=len(y)
    for it in range(iters):
        grad=[0.0]*k
        for t in range(n):
            u=y[t]-sum(X[t][j]*b[j] for j in range(k))
            # smooth indicator
            ind=1/(1+math.exp(u/0.05)) if abs(u)<20 else (1.0 if u<0 else 0.0)
            w=tau-ind
            for j in range(k): grad[j]-=X[t][j]*w/n
        step=lr/(1+it*0.002)
        b=[b[j]-step*grad[j]*10 for j in range(k)]
    return {"beta":b,"tau":tau,"n":n}
