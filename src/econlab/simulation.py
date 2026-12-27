"""Monte Carlo: empirical size/power of OLS t-test under a known DGP."""
import random
from .ols import ols
def monte_carlo_t(true_beta=0.0,n=100,reps=500,seed=9):
    random.seed(seed); reject=0; estimates=[]
    for _ in range(reps):
        X=[];y=[]
        for i in range(n):
            x=random.gauss(0,1); X.append([1.0,x]); y.append(1+true_beta*x+random.gauss(0,1))
        r=ols(X,y); estimates.append(r["beta"][1])
        if abs(r["t_robust"][1])>1.96: reject+=1
    m=sum(estimates)/len(estimates)
    bias=m-true_beta; rmse=(sum((e-true_beta)**2 for e in estimates)/len(estimates))**0.5
    return {"true_beta":true_beta,"mean_estimate":m,"bias":bias,"rmse":rmse,"rejection_rate_5pct":reject/reps,"reps":reps}
