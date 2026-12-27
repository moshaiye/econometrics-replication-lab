* Econometrics Replication Lab — OLS wage equation (Stata equivalent)
clear all
set seed 42
set obs 500
gen education = rnormal(12,2)
gen experience = max(0, rnormal(10,5))
gen logwage = 1 + 0.08*education + 0.03*experience + rnormal(0,0.3)
regress logwage education experience, robust
* True: constant 1.00, education 0.08, experience 0.03
