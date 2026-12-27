import random,sys,pathlib,math
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"src"))
from econlab.gmm import gmm_iv
from econlab.bayes import bayes_ols_mh
from econlab.kalman import kalman_local_level
from econlab.quantile import quantile_regression
from econlab.dml import dml_plr
from econlab.dynamic_panel import arellano_bond
from econlab.bootstrap import bootstrap_ols
from econlab.simulation import monte_carlo_t
random.seed(21)
# GMM-IV: y=1+2x+e, x correlated with e, instruments z1,z2
X,y,Z=[],[],[]
for _ in range(800):
    z1,z2=random.gauss(0,1),random.gauss(0,1); e=random.gauss(0,1)
    x=0.8*z1+0.6*z2+0.7*e+random.gauss(0,0.5)
    X.append([1.0,x]); Z.append([1.0,z1,z2]); y.append(1+2*x+e)
print("GMM true [1,2] est",[round(v,2) for v in gmm_iv(X,y,Z)["beta"]],"J",round(gmm_iv(X,y,Z)["J_stat"],2))
# Bayes
Xb=[[1.0,random.gauss(0,1)] for _ in range(200)]; yb=[1+2*r[1]+random.gauss(0,1) for r in Xb]
print("Bayes posterior mean",[round(v,2) for v in bayes_ols_mh(Xb,yb,draws=2000)["posterior_mean"]])
# Kalman
mu=0; obs=[]
for _ in range(100): mu+=random.gauss(0,0.3); obs.append(mu+random.gauss(0,1))
print("Kalman final state",round(kalman_local_level(obs)["final_state"],2),"true mu",round(mu,2))
# Quantile median, true slope 2
Xq=[[1.0,random.gauss(0,1)] for _ in range(600)]; yq=[1+2*r[1]+random.gauss(0,1) for r in Xq]
print("Quantile(0.5) est",[round(v,2) for v in quantile_regression(Xq,yq,0.5)["beta"]])
# DML theta=1.5, confounding g(x)=x^2
Xd=[];dd=[];yd=[]
for _ in range(1000):
    x=random.gauss(0,1); d=0.5*x+random.gauss(0,1)
    Xd.append([x,x*x]); dd.append(d); yd.append(1.5*d+x*x+random.gauss(0,0.5))
print("DML theta true 1.5 est",round(dml_plr(Xd,dd,yd)["theta"],2))
# Dynamic panel rho=0.6
panels=[]
for i in range(200):
    a=random.gauss(0,1); s=[a]
    for t in range(9): s.append(0.6*s[-1]+a+random.gauss(0,0.5))
    panels.append(s)
print("Arellano-Bond rho true 0.6 est",round(arellano_bond(panels)["rho"],2))
print("Bootstrap CI slope",bootstrap_ols(Xb,yb,reps=200)["ci95_percentile"][1])
print("Monte Carlo size (true 0):",monte_carlo_t(0.0,reps=300))
print("Monte Carlo power (true 0.3):",monte_carlo_t(0.3,reps=300)["rejection_rate_5pct"])
