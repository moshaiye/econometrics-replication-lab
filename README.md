# Econometrics Replication Lab

[![CI](https://github.com/moshaiye/econometrics-replication-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/moshaiye/econometrics-replication-lab/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/econometrics-replication-lab)](https://pypi.org/project/econometrics-replication-lab/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/moshaiye/econometrics-replication-lab/blob/main/LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://github.com/moshaiye/econometrics-replication-lab/blob/main/pyproject.toml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25777037.svg)](https://doi.org/10.5281/zenodo.25777037)
[![Release](https://img.shields.io/github/v/release/moshaiye/econometrics-replication-lab)](https://github.com/moshaiye/econometrics-replication-lab/releases)

**Open, reproducible econometrics for students and researchers.** Explore estimators from first principles, see the assumptions behind them, and reproduce results using Python and Stata.

Maintained by Mohamed Abdullahi Shaiye, MSc Economic and Financial Sciences (LM-56 R), University of Palermo.

[Quick start](#quick-start) · [Methods](#whats-inside) · [Real-data replications](#real-data-replications) · [Contributing](#contributing)

## Quick start

### 1. Install

The Python package requires **Python 3.10 or later** and has no third-party runtime dependencies. You do not need to clone the repository to use its estimators.

In a terminal, preferably in a virtual environment:

```bash
python -m pip install econometrics-replication-lab
```

Check the installation:

```bash
python -c "import econlab; print(econlab.__version__)"
```

This prints the installed version. To upgrade to the latest published release later, use `python -m pip install --upgrade econometrics-replication-lab`.

### 2. Run your first regression

Suppose we want to examine the association between study hours and exam scores. The eight observations below are **fictional teaching data**. Save the code as `first_regression.py`:

```python
from econlab import ols

hours = [1, 2, 3, 4, 5, 6, 7, 8]
scores = [52, 55, 61, 65, 66, 73, 76, 80]

# Each row contains an intercept column (1.0) and one predictor.
X = [[1.0, x] for x in hours]
result = ols(X, scores)

print(f"Intercept: {result['beta'][0]:.3f}")
print(f"Slope: {result['beta'][1]:.3f}")
print(f"Robust SE (slope): {result['se_robust_hc1'][1]:.3f}")
print(f"R²: {result['r2']:.3f}")
```

Run it with `python first_regression.py`. Expected output, verified with v0.5.1:

```text
Intercept: 47.893
Slope: 4.024
Robust SE (slope): 0.093
R²: 0.988
```

**Read the result:**

- The fitted equation is score = 47.893 + 4.024 × hours. Each additional study hour is associated with about 4 points in this example.
- HC1 robust standard errors quantify sampling uncertainty while allowing heteroskedasticity under the usual independence and other OLS assumptions.
- R² describes the share of variation in scores explained by this regression. It is not proof of a causal relationship.

The input `X` is a list of rows; include the intercept column yourself when needed. The output also includes classical standard errors, robust t-statistics, residuals, and sample size. The example is deliberately small; do not treat it as empirical evidence.

### 3. Work from source and reproduce the research examples

The repository includes material beyond the installed Python package: scripts, datasets, Stata do-files and method notes. Clone it to explore these:

```bash
git clone https://github.com/moshaiye/econometrics-replication-lab.git
cd econometrics-replication-lab

# Run the test suite
python tests/run_tests.py

# Simulated OLS example with known coefficients
python examples/01_ols_wage_equation.py

# Real-data replications
python replication/card1995/replicate.py
python replication/us_macro/replicate.py
```

Run the commands from the repository root. To reproduce the **exact v0.6.1 release** rather than the current development branch, clone with `git clone --branch v0.6.1 https://github.com/moshaiye/econometrics-replication-lab.git`.

**Using Stata?** Open Stata, set the working directory to the cloned repository, and run:

```stata
do "stata/01_ols_wage_equation.do"
do "replication/card1995/replicate.do"
```

Save any unsaved data first: these do-files use `clear all`. Stata is separate software and is not installed with the Python package.

## Why this exists

Econometrics is often taught as a set of black-box commands. This lab opens the box: derive an estimator, implement it in code, check it against known or public data, and understand when the result is credible. It is built for students who use Python, Stata and LaTeX and want to understand, not just run, a regression.

## When assumptions break

The same method can tell the truth — or invent a result. The difference
is one assumption. Four simulations show OLS, 2SLS, difference-in-
differences and sharp RDD each working, then failing when their key
assumption breaks: an omitted variable triples the OLS estimate, a weak
instrument makes 2SLS scatter wildly, non-parallel trends invent a DiD
effect from nothing, and sorting at the cutoff creates a fake RDD jump.

![Four assumption breakdowns](https://raw.githubusercontent.com/moshaiye/econometrics-replication-lab/main/docs/assets/assumption-breakdowns.png)

Green is the method with its assumption intact; red is the identical
method with the assumption broken. Full explanation, in plain language:
[docs/ASSUMPTION_BREAKDOWNS.md](https://github.com/moshaiye/econometrics-replication-lab/blob/main/docs/ASSUMPTION_BREAKDOWNS.md). From the source checkout, run:
`python examples/06_assumption_breakdowns.py`

## What's inside

| Topic | Implementations |
| --- | --- |
| Linear regression and inference | [OLS and HC1 robust SEs](https://github.com/moshaiye/econometrics-replication-lab/blob/main/src/econlab/ols.py), [cluster-robust SEs](https://github.com/moshaiye/econometrics-replication-lab/blob/main/src/econlab/cluster.py), [quantile regression](https://github.com/moshaiye/econometrics-replication-lab/blob/main/src/econlab/quantile.py) |
| Causal inference | [2SLS/IV](https://github.com/moshaiye/econometrics-replication-lab/blob/main/src/econlab/iv.py), [difference-in-differences](https://github.com/moshaiye/econometrics-replication-lab/blob/main/src/econlab/did.py), [sharp RDD](https://github.com/moshaiye/econometrics-replication-lab/blob/main/src/econlab/rdd.py), [synthetic control and PSM](https://github.com/moshaiye/econometrics-replication-lab/blob/main/src/econlab/causal.py), [double ML](https://github.com/moshaiye/econometrics-replication-lab/blob/main/src/econlab/dml.py) |
| Panel models | [Fixed effects](https://github.com/moshaiye/econometrics-replication-lab/blob/main/src/econlab/panel.py), [simplified dynamic panel IV](https://github.com/moshaiye/econometrics-replication-lab/blob/main/src/econlab/dynamic_panel.py) |
| Binary-response models | [Logit](https://github.com/moshaiye/econometrics-replication-lab/blob/main/src/econlab/logit.py), [Probit](https://github.com/moshaiye/econometrics-replication-lab/blob/main/src/econlab/probit.py) |
| Time series | [ADF and VAR(1)](https://github.com/moshaiye/econometrics-replication-lab/blob/main/src/econlab/timeseries.py), [Kalman filter](https://github.com/moshaiye/econometrics-replication-lab/blob/main/src/econlab/kalman.py), [local projections with HAC SEs](https://github.com/moshaiye/econometrics-replication-lab/blob/main/src/econlab/local_projection.py) |
| Other estimation and simulations | [GMM](https://github.com/moshaiye/econometrics-replication-lab/blob/main/src/econlab/gmm.py), [Bayesian MCMC](https://github.com/moshaiye/econometrics-replication-lab/blob/main/src/econlab/bayes.py), [bootstrap](https://github.com/moshaiye/econometrics-replication-lab/blob/main/src/econlab/bootstrap.py), [Monte Carlo](https://github.com/moshaiye/econometrics-replication-lab/blob/main/src/econlab/simulation.py) |

See [worked Python examples](https://github.com/moshaiye/econometrics-replication-lab/tree/main/examples), [Stata do-files](https://github.com/moshaiye/econometrics-replication-lab/tree/main/stata), [method assumptions](https://github.com/moshaiye/econometrics-replication-lab/blob/main/docs/METHODS.md) and [advanced methods](https://github.com/moshaiye/econometrics-replication-lab/blob/main/docs/ADVANCED.md), and [what happens when assumptions break](https://github.com/moshaiye/econometrics-replication-lab/blob/main/docs/ASSUMPTION_BREAKDOWNS.md). Python implementations are intentionally educational; not all methods provide the full set of diagnostics or inference offered by specialised econometric software.

## Formulas

- OLS: β̂ = (X′X)⁻¹X′y
- HC1 robust variance: V = (n/(n−k)) (X′X)⁻¹ (Σ xᵢxᵢ′eᵢ²) (X′X)⁻¹
- 2SLS: β̂ = (X′P_Z X)⁻¹ X′P_Z y, where P_Z = Z(Z′Z)⁻¹Z′
- Difference-in-differences: δ = (ȳ_treat,post − ȳ_treat,pre) − (ȳ_control,post − ȳ_control,pre)

## Real-data replications

| Replication | Example result | Run |
| --- | --- | --- |
| [Card (1995): returns to schooling](https://github.com/moshaiye/econometrics-replication-lab/tree/main/replication/card1995) | OLS schooling coefficient 0.074 (robust SE 0.004); IV coefficient 0.132; n = 3,010 | `python replication/card1995/replicate.py` |
| [US macro data, 1959–2009](https://github.com/moshaiye/econometrics-replication-lab/tree/main/replication/us_macro) | Annualised mean real GDP growth 3.10%; Okun's law slope −0.067; contemporaneous unemployment coefficient in the persistent Phillips curve 0.009 | `python replication/us_macro/replicate.py` |

These are reproducible estimates under specified models, not unconditional causal claims. Read each replication's assumptions, data notes and interpretation before drawing conclusions. See [data sources](https://github.com/moshaiye/econometrics-replication-lab/blob/main/data/README.md).

## Methods and checks

- The [test suite](https://github.com/moshaiye/econometrics-replication-lab/blob/main/tests/run_tests.py) checks known simulated estimates, real-data replication results, and regression cases for bugs.
- [GitHub CI](https://github.com/moshaiye/econometrics-replication-lab/actions/workflows/ci.yml) runs the Python tests, six examples and both real-data replication scripts on Python 3.10, 3.11 and 3.12. Stata scripts are supplied as companion examples, not covered by this Python CI.
- Review the [changelog](https://github.com/moshaiye/econometrics-replication-lab/blob/main/CHANGELOG.md) for fixes and changes, and use [published releases](https://github.com/moshaiye/econometrics-replication-lab/releases) for reproducibility.

## Roadmap

- More replication packs for published papers with public data.
- LaTeX-ready tables (Overleaf).
- Broader validation and inference diagnostics.

## Contributing

Issues, replications and translations are welcome. See [CONTRIBUTING.md](https://github.com/moshaiye/econometrics-replication-lab/blob/main/CONTRIBUTING.md). To report a numerical discrepancy, include the package version, a minimal reproducible example, expected result and actual result.

## Citation

If you use this project in teaching or research, cite the release you actually used. GitHub's **Cite this repository** feature uses [CITATION.cff](https://github.com/moshaiye/econometrics-replication-lab/blob/main/CITATION.cff).

## Riepilogo in italiano
Econometria aperta e riproducibile per studenti e ricercatori: ogni stimatore è presentato dai principi primi con formula, codice Python e Stata, esempio simulato e verifica tramite test.

- **Obiettivo:** rendere trasparenti i modelli econometrici invece di usarli come "scatole nere", con attenzione alle ipotesi identificative (`docs/METHODS.md` e `docs/ADVANCED.md`).
- **Contenuti principali:** OLS (con errori standard classici e robusti HC1), 2SLS / IV (variabili strumentali con statistica F del primo stadio), Difference-in-Differences (DiD 2×2), effetti fissi per dati panel (`within`), Sharp RDD, Logit/Probit (massima verosimiglianza), errori standard clustered, test ADF e VAR(1), controllo sintetico e PSM, GMM, MCMC bayesiano, filtro di Kalman, regressione quantile, Double ML, panel dinamico (Arellano-Bond), bootstrap e Monte Carlo.
- **Replica su dati reali:** Card (1995) sui rendimenti dell'istruzione (`replication/card1995/`, n = 3.010, OLS 0,074, IV 0,132).
- **Avvio rapido:** eseguire `python examples/01_ols_wage_equation.py`, `python tests/run_tests.py` e `python replication/card1995/replicate.py`.

## License

MIT — see [LICENSE](https://github.com/moshaiye/econometrics-replication-lab/blob/main/LICENSE).
