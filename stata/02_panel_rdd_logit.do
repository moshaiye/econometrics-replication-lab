* Econometrics Replication Lab v0.2 — panel FE, RDD, logit (Stata)
clear all
set seed 7
* Panel fixed effects
set obs 500
gen unit = ceil(_n/10)
bysort unit: gen alpha = rnormal(0,2) if _n==1
bysort unit: replace alpha = alpha[1]
gen x = rnormal(0,1)
gen y = alpha + 2*x + rnormal(0,0.3)
xtset unit
xtreg y x, fe robust
* Logit
clear
set obs 1000
gen x = rnormal(0,1)
gen p = invlogit(-1 + 2*x)
gen y = runiform() < p
logit y x
