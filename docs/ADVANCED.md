# Further methods

Clear notes on what each method does, when to use it, and what must hold for the result to mean what you want it to mean.

- **GMM** (`gmm.py`): uses moment conditions E[Z'e]=0. Two-step weighting. The J statistic tests over-identifying restrictions; a large J warns that some instruments may be invalid or the model is misspecified.
- **Bayesian regression** (`bayes.py`): Metropolis-Hastings sampling from the posterior. Report the posterior mean and credible interval, and check the acceptance rate and sensitivity to the prior.
- **Kalman filter** (`kalman.py`): separates a moving unobserved state from measurement noise. The likelihood can be used to estimate the variance parameters.
- **Quantile regression** (`quantile.py`): estimates effects at a chosen quantile, not only the mean. Useful when effects differ across the distribution.
- **Double ML** (`dml.py`): cross-fitting removes own-observation bias when flexible learners estimate nuisance functions. Identification still needs unconfoundedness and overlap.
- **Dynamic panel** (`dynamic_panel.py`): first-differencing removes fixed effects; lagged levels instrument the differenced lag. Needs no serial correlation in the level errors.
- **Bootstrap** (`bootstrap.py`): resampling-based uncertainty. Pairs bootstrap keeps heteroskedasticity; it does not fix dependence unless resampling respects clusters/time.
- **Monte Carlo** (`simulation.py`): checks size, power, bias and RMSE under a known data-generating process before trusting a method on real data.

## Local projections (Jorda, 2005)

For each horizon h, run a separate regression of y_{t+h} on the shock
at t and lagged controls. The sequence of shock coefficients is the
impulse response function. A VAR instead estimates one system and
iterates it forward, so misspecification compounds across horizons;
local projections estimate each horizon directly and stay valid under
weaker assumptions, at some cost in efficiency. Errors are serially
correlated by construction because horizons overlap, so use
Newey-West HAC standard errors with lag truncation at least h.
Key assumption: the shock is exogenous given the lagged controls.
