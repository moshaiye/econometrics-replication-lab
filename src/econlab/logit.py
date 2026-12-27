"""Logit by maximum likelihood (Newton-Raphson). P(y=1)=1/(1+exp(-x'b))."""
import math
from ._binary import _fit_binary


def _logit_observation(z, y):
    # Evaluate each tail separately: 1-p loses precision when p rounds to 1.
    e = math.exp(-abs(z))
    p, q = (1.0 / (1.0 + e), e / (1.0 + e)) if z >= 0 else (e / (1.0 + e), 1.0 / (1.0 + e))
    signed = (2 * y - 1) * z
    ll = min(0.0, signed) - math.log1p(math.exp(-abs(signed)))
    return ll, q if y else -p, p * q


def logit(X, y, iters=50):
    """Unpenalized logit MLE; raises on separation, collinearity or nonconvergence."""
    return _fit_binary(X, y, iters, _logit_observation, "logit")
