"""ADF unit-root test (no trend) and VAR(1) by equation-by-equation OLS."""
from .ols import ols
def adf(y,lags=1):
    # dy_t = a + gamma*y_{t-1} + sum delta_i dy_{t-i} + e ; H0: gamma=0 (unit root)
    X=[]; Y=[]
    for t in range(lags+1,len(y)):
        row=[1.0,y[t-1]]+[y[t-i]-y[t-i-1] for i in range(1,lags+1)]
        X.append(row); Y.append(y[t]-y[t-1])
    r=ols(X,Y); gamma=r["beta"][1]; se=r["se_classical"][1]
    return {"gamma":gamma,"adf_stat":gamma/se,"n":r["n"],"crit_5pct":-2.86,"reject_unit_root_5pct":gamma/se<-2.86}
def var1(Y):
    """Y: list of [y1,y2,...] rows. Returns intercepts, A matrix, residuals."""
    k=len(Y[0]); X=[[1.0]+Y[t-1] for t in range(1,len(Y))]
    coefs=[]
    for j in range(k):
        coefs.append(ols(X,[Y[t][j] for t in range(1,len(Y))])["beta"])
    return {"intercept":[c[0] for c in coefs],"A":[c[1:] for c in coefs],"n":len(Y)-1}
