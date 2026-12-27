# US macro series: growth, unemployment, inflation

Quarterly US data, 1959Q1–2009Q3 (n = 203), in `data/us_macro_quarterly.csv`.
Source: FRED (Federal Reserve Bank of St. Louis) and BLS unemployment,
compiled in the statsmodels `macrodata` extract, accessed December 2009.
Later data revisions are not included.

## What the checks show
- Mean real GDP growth: **3.10%** annualised.
- **ADF tests:** log real GDP does not reject a unit root (stat -1.82);
  GDP growth (-6.97), unemployment (-3.22) and inflation (-4.29) do reject.
  Work with growth/changes, not the GDP level.
- **Okun's law:** Δunemployment = 0.227 − 0.067 × growth, R² = 0.47.
  Unemployment is roughly flat when growth is about 3.4%.
- **Phillips curve:** inflation = 1.37 + 0.009 × unemployment + 0.644 × lagged
  inflation, R² = 0.42. The model uses contemporaneous unemployment and
  one-quarter-lagged inflation (1959Q3–2009Q3, n = 201).
  Once persistence is included, the unemployment
  slope is small and not significant in this sample — the simple
  inflation–unemployment trade-off is not stable over five decades.
- **VAR(1)** in [growth, Δunemployment, inflation] is in the script output;
  inflation persistence (0.64) and unemployment-change persistence (0.51)
  stand out.

## Run it
```bash
python replication/us_macro/replicate.py
```
Stata: `replication/us_macro/replicate.do`
