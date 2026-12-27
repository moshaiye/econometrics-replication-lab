"""Probit MLE (Fisher scoring): P(y=1)=Phi(x'b)."""
import math
from ._binary import _fit_binary

_LOG_ROOT_2PI = 0.5 * math.log(2 * math.pi)
_ROOT_2 = math.sqrt(2.0)


def _phi(z):
    return math.exp(-0.5 * z * z - _LOG_ROOT_2PI)


def _Phi(z):
    return 0.5 * math.erfc(-z / _ROOT_2)


def _logcdf(z):
    # erfc avoids cancellation in the negative tail. Beyond its floating-
    # point range, use the asymptotic normal-tail expansion.
    if z >= -35:
        return math.log(_Phi(z))
    a = -z
    inv2 = 1.0 / (a * a)
    return (-0.5 * z * z - _LOG_ROOT_2PI - math.log(a)
            + math.log1p(-inv2 + 3 * inv2**2 - 15 * inv2**3 + 105 * inv2**4))


def _probit_observation(z, y):
    signed = (2 * y - 1) * z
    lp, lq = _logcdf(z), _logcdf(-z)
    ll = lp if y else lq
    logphi = -0.5 * z * z - _LOG_ROOT_2PI
    # Use the inverse Mills ratio without subtracting probabilities from 1.
    derivative = (2 * y - 1) * math.exp(logphi - ll)
    weight = math.exp(2 * logphi - lp - lq)
    return ll, derivative, weight


def probit(X, y, iters=50):
    """Unpenalized probit MLE; raises on separation, collinearity or nonconvergence."""
    result = _fit_binary(X, y, iters, _probit_observation, "probit")
    return {"beta": result["beta"], "se": result["se"], "n": result["n"]}
