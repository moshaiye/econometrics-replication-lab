"""Synthetic control (simplex weights by projected gradient) and PSM ATT (nearest neighbour on logit propensity)."""
import math
from .logit import logit
def synthetic_control(treated_pre,donors_pre,treated_post,donors_post,iters=2000,lr=0.01):
    # donors_pre: list of donor series (pre), donors_post: list of donor post values
    m=len(donors_pre); w=[1/m]*m
    for _ in range(iters):
        grad=[0.0]*m
        for t in range(len(treated_pre)):
            pred=sum(w[j]*donors_pre[j][t] for j in range(m)); err=pred-treated_pre[t]
            for j in range(m): grad[j]+=2*err*donors_pre[j][t]/len(treated_pre)
        w=[max(0.0,w[j]-lr*grad[j]) for j in range(m)]; s=sum(w) or 1; w=[v/s for v in w]
    synth_post=sum(w[j]*donors_post[j] for j in range(m))
    return {"weights":w,"effect":treated_post-synth_post,"synthetic_post":synth_post}
def psm_att(X,treat,y):
    Xc=[[1.0]+row for row in X]; ps_model=logit(Xc,treat); b=ps_model["beta"]
    ps=[1/(1+math.exp(-sum(r[j]*b[j] for j in range(len(b))))) for r in Xc]
    diffs=[]
    for i in range(len(y)):
        if treat[i]==1:
            j=min((abs(ps[i]-ps[t]),t) for t in range(len(y)) if treat[t]==0)[1]
            diffs.append(y[i]-y[j])
    return {"att":sum(diffs)/len(diffs),"n_treated":len(diffs)}
