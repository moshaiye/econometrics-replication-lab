* Econometrics Replication Lab — GMM, quantile regression, bootstrap
clear all
set seed 21

* --- GMM-IV: y = 1 + 2x + e, x endogenous, instruments z1 z2 ---
set obs 800
gen z1 = rnormal()
gen z2 = rnormal()
gen e  = rnormal()
gen x  = 0.8*z1 + 0.6*z2 + 0.7*e + rnormal(0,0.5)
gen y  = 1 + 2*x + e
ivregress gmm y (x = z1 z2), wmatrix(robust)
estat overid          // Hansen J test of over-identifying restrictions
* True: constant 1, x 2

* --- Quantile regression (median and quartiles) ---
clear
set obs 600
gen x = rnormal()
gen y = 1 + 2*x + rnormal()
qreg y x, quantile(0.5)
sqreg y x, quantile(0.25 0.5 0.75) reps(200)
* True slope at every quantile: 2 (homoskedastic DGP)

* --- Pairs bootstrap OLS ---
bootstrap _b, reps(500) seed(5): regress y x
estat bootstrap, percentile
