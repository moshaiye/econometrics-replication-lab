* Local projections (Jorda 2005)
* For each horizon h: regress y_{t+h} on shock_t and lags.
* Newey-West HAC standard errors with lag = h (overlapping horizons).
clear all
set seed 7
set obs 800
gen t = _n
tsset t
gen shock = rnormal()
gen y = 0
forvalues i = 2/800 {
    replace y = 0.6*y[_n-1] + shock + 0.5*rnormal() in `i'
}
* True impulse response: 0.6^h
forvalues h = 0/6 {
    gen yh = F`h'.y
    local lag = max(`h', 1)
    newey yh shock L1.y L2.y L1.shock L2.shock, lag(`lag')
    display "horizon `h': b = " _b[shock] "  true = " 0.6^`h'
    drop yh
}
