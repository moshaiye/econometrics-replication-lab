# Econometrics Replication Lab

[![CI](https://github.com/moshaiye/econometrics-replication-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/moshaiye/econometrics-replication-lab/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)
[![Release](https://img.shields.io/github/v/release/moshaiye/econometrics-replication-lab)](https://github.com/moshaiye/econometrics-replication-lab/releases)

Open, reproducible econometrics for students and researchers — every estimator shown from first principles, with the formula, the code, and a worked replication.

Maintained by Mohamed Abdullahi Shaiye, MSc Economic and Financial Sciences (LM-56 R), University of Palermo.

## Why this exists
Econometrics is often taught as black-box commands. This lab opens the box: derive the estimator, implement it in Python and Stata, replicate it on public/simulated data, and check it with tests. Built for MSc students who use Stata and LaTeX and want to understand, not just run, a regression.

## What's inside
- **OLS from scratch** (`src/econlab/ols.py`) — coefficients, classical and HC1 robust standard errors, t-stats, R²
- **2SLS / IV** (`src/econlab/iv.py`) — instrumental variables with first-stage F
- **Difference-in-differences** (`src/econlab/did.py`) — 2x2 DiD estimator
- **Panel fixed effects** (`src/econlab/panel.py`) — within estimator
- **Sharp RDD** (`src/econlab/rdd.py`) — local-linear regression discontinuity
- **Logit / Probit** (`src/econlab/logit.py`, `probit.py`) — maximum likelihood
- **Cluster-robust SEs** (`src/econlab/cluster.py`)
- **ADF unit-root test & VAR(1)** (`src/econlab/timeseries.py`)
- **Synthetic control & PSM ATT** (`src/econlab/causal.py`)
- **GMM, Bayesian MCMC, Kalman filter, quantile regression** (`gmm.py`, `bayes.py`, `kalman.py`, `quantile.py`)
- **Double ML, dynamic panel (Arellano-Bond), bootstrap, Monte Carlo** (`dml.py`, `dynamic_panel.py`, `bootstrap.py`, `simulation.py`)
- **Local projections (Jorda 2005)** with Newey-West HAC standard errors (`local_projection.py`)
- **Stata equivalents** (`stata/`) — the same models as `.do` files
- **Worked examples** (`examples/`) — simulated data with known true parameters, so you can verify recovery
- **Tests** (`tests/`) — every estimator checked against known truth

## Quick start
```bash
python examples/01_ols_wage_equation.py
python tests/run_tests.py
python replication/card1995/replicate.py
```

## Formulas
OLS:  β̂ = (X′X)⁻¹X′y
HC1 robust variance:  V = (n/(n-k)) (X′X)⁻¹ (Σ xᵢxᵢ′eᵢ²) (X′X)⁻¹
2SLS: β̂ = (X′P_Z X)⁻¹ X′P_Z y,  P_Z = Z(Z′Z)⁻¹Z′
DiD:  δ = (ȳ_treat,post − ȳ_treat,pre) − (ȳ_control,post − ȳ_control,pre)

## Methods and checks
- CI on Python 3.10–3.12 (GitHub Actions), `pyproject.toml` packaging, `CITATION.cff`, changelog, code of conduct, security policy, issue templates
- Methods and identifying assumptions: `docs/METHODS.md` and `docs/ADVANCED.md`

## Real-data replication
- Card (1995) returns to schooling (`replication/card1995/`) — OLS 0.074, IV 0.132, n = 3,010

## Roadmap
- More replication packs for published papers with public data
- LaTeX-ready tables (Overleaf)

## Contributing
See CONTRIBUTING.md. Issues, replications and translations welcome.

## License
MIT — see LICENSE.
