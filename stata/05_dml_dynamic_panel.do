* Econometrics Replication Lab — double ML idea, dynamic panel
clear all
set seed 21

* --- Partially linear model: y = 1.5*d + x^2 + e, d = 0.5*x + v ---
* Cross-fitting: split sample, fit nuisance functions out-of-fold,
* then regress residual y on residual d. (Manual 2-fold version.)
set obs 1000
gen x  = rnormal()
gen x2 = x^2
gen d  = 0.5*x + rnormal()
gen y  = 1.5*d + x2 + rnormal(0,0.5)
gen fold = mod(_n,2)
gen ry = .
gen rd = .
forvalues f = 0/1 {
    quietly regress y x x2 if fold != `f'
    quietly predict yhat if fold == `f'
    quietly regress d x x2 if fold != `f'
    quietly predict dhat if fold == `f'
    quietly replace ry = y - yhat if fold == `f'
    quietly replace rd = d - dhat if fold == `f'
    drop yhat dhat
}
regress ry rd, noconstant robust
* True theta: 1.5

* --- Dynamic panel: y_it = 0.6*y_i,t-1 + alpha_i + e_it ---
clear
set obs 2000
gen unit = ceil(_n/10)
bysort unit: gen t = _n
xtset unit t
bysort unit: gen alpha = rnormal() if _n == 1
bysort unit: replace alpha = alpha[1]
gen y = alpha
forvalues tt = 2/10 {
    bysort unit: replace y = 0.6*L.y + alpha + rnormal(0,0.5) if t == `tt'
}
xtabond y, lags(1) twostep robust
* True rho: 0.6. Check: estat abond (AR2), estat sargan
estat abond
