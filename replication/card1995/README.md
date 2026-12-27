# Replication: Card (1995), returns to schooling

**Question.** What is the return to one more year of schooling?
**Idea.** People who grew up near a four-year college (`nearc4`) face a lower cost of schooling. Card uses that proximity as an instrument for education.
**Data.** NLS Young Men, 1976 cross-section, n = 3,010. Modelling variables in `data/card1995.csv` (see `data/README.md` for source).
**Model.** `lwage = b0 + b1*educ + b2*exper + b3*expersq + b4*black + b5*south + b6*smsa + e`

## Results (this replication)

| Estimator | Return to schooling (b1) |
|---|---|
| OLS | 0.074 (robust SE 0.004) |
| IV / GMM, instrument `nearc4` | 0.132 |
| First stage: `nearc4` on `educ` | 0.337 years |

These match Card's published Table 2 values (OLS about 0.075, IV about 0.132).

## Reading the result
IV is larger than OLS. Possible reasons: measurement error in schooling attenuates OLS; the instrument estimates a local effect for people whose schooling responds to college proximity, who may have higher returns; or proximity is correlated with other wage determinants, which would break the exclusion restriction. The estimate is only as credible as that assumption.

## Run it
```bash
python replication/card1995/replicate.py
```
Stata: `replication/card1995/replicate.do`
