"""2SLS: beta=(X'Pz X)^-1 X'Pz y. Simplified: one endogenous regressor + constant, one instrument + constant."""
from .ols import ols
def tsls(y,x,z):
    # first stage x on z
    fs=ols([[1.0,zz] for zz in z],x)
    xhat=[fs["beta"][0]+fs["beta"][1]*zz for zz in z]
    second=ols([[1.0,xh] for xh in xhat],y)
    # first-stage F approx = t^2 on instrument
    f=fs["t_robust"][1]**2
    return {"beta":second["beta"],"first_stage_F":f,"first_stage_beta":fs["beta"],"weak_instrument":f<10}
