"""Bayesian linear regression by random-walk Metropolis-Hastings.
Prior beta~N(0,10^2 I), sigma known. Posterior mean, sd, 95% credible interval."""
import random,math
def bayes_ols_mh(X,y,sigma=1.0,draws=4000,burn=1000,step=0.08,seed=3):
    random.seed(seed); k=len(X[0]); b=[0.0]*k
    def logpost(b):
        ll=-0.5*sum((y[t]-sum(X[t][j]*b[j] for j in range(k)))**2 for t in range(len(y)))/sigma**2
        return ll-0.5*sum(v*v for v in b)/100.0
    cur=logpost(b); samples=[]; acc=0
    for it in range(draws+burn):
        prop=[v+random.gauss(0,step) for v in b]; lp=logpost(prop)
        if math.log(random.random())<lp-cur: b,cur=prop,lp; acc+=1
        if it>=burn: samples.append(b[:])
    mean=[sum(s[j] for s in samples)/len(samples) for j in range(k)]
    sd=[math.sqrt(sum((s[j]-mean[j])**2 for s in samples)/len(samples)) for j in range(k)]
    ci=[]
    for j in range(k):
        vals=sorted(s[j] for s in samples); ci.append((vals[int(.025*len(vals))],vals[int(.975*len(vals))]))
    return {"posterior_mean":mean,"posterior_sd":sd,"ci95":ci,"accept_rate":acc/(draws+burn)}
