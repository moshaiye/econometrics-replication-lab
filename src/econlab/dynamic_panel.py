"""Dynamic panel, Arellano-Bond idea in first differences:
y_it = rho*y_{i,t-1}+alpha_i+e_it  =>  dy_it = rho*dy_{i,t-1}+de_it, instrument dy_{i,t-1} with y_{i,t-2}."""
from .iv import tsls
def arellano_bond(panels):
    """panels: list of lists, each unit's y over time (T>=4)."""
    Y=[]; Xd=[]; Z=[]
    for series in panels:
        for t in range(2,len(series)):
            Y.append(series[t]-series[t-1]); Xd.append(series[t-1]-series[t-2]); Z.append(series[t-2])
    # tsls includes constant; demeaned data has ~zero mean
    r=tsls(Y,Xd,Z)
    return {"rho":r["beta"][1],"first_stage_F":r["first_stage_F"],"n_obs":len(Y)}
