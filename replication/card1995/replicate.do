* Replication: Card (1995), returns to schooling
clear all
import delimited "data/card1995.csv", clear
regress lwage educ exper expersq black south smsa, robust
ivregress 2sls lwage exper expersq black south smsa (educ = nearc4), robust first
ivregress gmm  lwage exper expersq black south smsa (educ = nearc4), wmatrix(robust)
* Expected: OLS educ about 0.074, IV educ about 0.132, first stage about 0.34
