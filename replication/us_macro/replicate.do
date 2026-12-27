* US macro series: growth, unemployment, inflation (1959Q1-2009Q3)
clear all
import delimited "data/us_macro_quarterly.csv", clear
gen tq = yq(year, quarter)
format tq %tq
tsset tq
gen lgdp = ln(realgdp)
gen growth = 400 * D.lgdp
gen dunemp = D.unemp
replace infl = . if _n == 1
dfuller lgdp, lags(1)
dfuller growth, lags(1)
dfuller unemp, lags(1)
dfuller infl, lags(1)
regress dunemp growth, robust          // Okun's law
regress infl unemp L.infl, robust      // Phillips curve with persistence
var growth dunemp infl, lags(1)
varstable
