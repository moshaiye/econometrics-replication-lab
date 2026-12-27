* Econometrics Replication Lab — clustered SEs, probit, ADF, VAR
clear all
set seed 11

* --- Cluster-robust SEs: 40 villages ---
set obs 800
gen village = ceil(_n/20)
bysort village: gen shock = rnormal(0,0.5) if _n == 1
bysort village: replace shock = shock[1]
gen x = rnormal()
gen y = 1 + 2*x + shock + rnormal(0,0.3)
regress y x, vce(cluster village)

* --- Probit: P(y=1) = Phi(-0.5 + x) ---
clear
set obs 1000
gen x = rnormal()
gen y = runiform() < normal(-0.5 + x)
probit y x
margins, dydx(x)

* --- ADF unit-root test and VAR(1) ---
clear
set obs 300
gen t = _n
tsset t
gen y = 0
forvalues tt = 2/300 {
    replace y = 0.5*L.y + rnormal() if t == `tt'
}
dfuller y, lags(1)          // stationary AR(0.5): reject unit root
gen y2 = 0.3*L.y + rnormal()
var y y2, lags(1)
varstable
