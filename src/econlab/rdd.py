"""Sharp RDD, local linear: y = a + tau*D + b1*(x-c) + b2*D*(x-c) + e, D=1[x>=c], within bandwidth h."""
from .ols import ols
def rdd_sharp(x,y,cutoff=0.0,bandwidth=None):
    pts=[(xx,yy) for xx,yy in zip(x,y) if bandwidth is None or abs(xx-cutoff)<=bandwidth]
    X=[]; Y=[]
    for xx,yy in pts:
        d=1.0 if xx>=cutoff else 0.0; xc=xx-cutoff
        X.append([1.0,d,xc,d*xc]); Y.append(yy)
    r=ols(X,Y)
    return {"tau":r["beta"][1],"se_robust_hc1":r["se_robust_hc1"][1],"n":r["n"],"bandwidth":bandwidth,"cutoff":cutoff}
