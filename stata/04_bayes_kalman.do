* Econometrics Replication Lab — Bayesian regression, Kalman filter
clear all
set seed 21

* --- Bayesian linear regression (Metropolis-Hastings) ---
set obs 200
gen x = rnormal()
gen y = 1 + 2*x + rnormal()
bayesmh y x, likelihood(normal(1)) prior({y:x}, normal(0,10)) ///
    prior({y:_cons}, normal(0,10)) mcmcsize(4000) burnin(1000)
* Posterior mean should be near constant 1, x 2

* --- Kalman filter, local-level model ---
clear
set obs 100
gen t = _n
tsset t
gen mu = sum(rnormal(0,0.3))
gen y  = mu + rnormal()
sspace (mu L.mu, state noconstant) (y mu, noconstant), ///
    covstate(diagonal) vce(robust)
predict mu_filt, state
* mu_filt tracks the unobserved state mu
