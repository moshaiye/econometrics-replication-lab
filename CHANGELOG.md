# Changelog

## 0.6.1 — 2027-01-01
- Clarify weak-instrument dispersion with medians and empirical percentiles instead of directional-bias claims from the simulation mean.
- Explain unequal untreated growth in the two-period DiD example without implying observable pre-trends.
- Update README links for PyPI, CI example count, and citation metadata. Estimator implementations are unchanged.

## 0.6.0 — 2026-12-30
- Add assumption-breakdown simulations (`examples/06_assumption_breakdowns.py`, `docs/ASSUMPTION_BREAKDOWNS.md`): OLS omitted variable bias, weak-instrument 2SLS, non-parallel-trends DiD, and manipulation at an RDD cutoff, each shown next to the working case. Suggested by a reader of the project announcement.

## 0.5.1 — 2026-12-28
- Make binary-response MLEs invariant to predictor units; distinguish collinearity, separation and nonconvergence, with regression tests.
- Fix simplex-constrained synthetic-control weights and improve numerical stability.
- Align unemployment with the current inflation quarter in the US macro Phillips curve.
- Correct HC1 finite-sample degrees of freedom for absorbed panel unit effects.
- Cluster-robust SEs now raise an error with a single cluster instead of returning near-zero values; logit/probit raise a clear perfect-separation error instead of crashing.
- Add regression tests for all five fixes and run both real-data replications in CI.

## 0.5.0 — 2026-12-27
- Add local projections with Newey-West HAC standard errors.

## 0.4.0 — 2026-12-27
- GMM, Bayesian MCMC, Kalman filter, quantile regression, double ML, dynamic panel, bootstrap, Monte Carlo size/power
- Clearer description and method notes


## 0.3.0 — 2026-12-27
- Clustered standard errors, probit, ADF unit-root test, VAR(1), synthetic control, propensity-score matching (ATT)
-  packaging: pyproject.toml, CITATION.cff, CI workflow, issue templates, CODE_OF_CONDUCT, SECURITY

## 0.2.0 — 2026-12-27
- Panel fixed effects, sharp RDD, logit

## 0.1.0 — 2026-12-27
- OLS + HC1, 2SLS, DiD
