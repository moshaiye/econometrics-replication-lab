# Methods

Each estimator: formula in module docstring, Python implementation from first principles, Stata equivalent, test against known true parameters (simulated DGP). Standard errors: classical, HC1 robust, cluster-robust where stated. Causal modules state identifying assumptions: DiD parallel trends; RDD continuity at cutoff; IV relevance+exclusion; synthetic control convex-hull/no interference; PSM conditional independence + overlap.

## Panel fixed effects

The within estimator removes one intercept for each of G units. With n observations and k slope coefficients, the residual degrees of freedom are n − G − k. The HC1 covariance therefore uses n/(n − G − k), equivalent to OLS with a full set of unit dummies. These HC1 standard errors are not clustered by unit; panel dependence requires an appropriate cluster-robust method.

## Synthetic control

Donor weights minimize mean squared pre-treatment prediction error subject to nonnegative weights summing to one. The solver uses Euclidean projection onto the simplex and a safely bounded gradient step after centering and rescaling the donor outcomes. The effect equals the treated post-treatment outcome minus the weighted donor post-treatment outcome. Inspect pre-treatment fit and the identifying assumptions before interpreting a causal effect.
