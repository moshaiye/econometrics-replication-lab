"""Local projections (Jorda, 2005): impulse responses horizon by horizon.

For each horizon h = 0..H, run a separate regression

    y_{t+h} = a_h + b_h * shock_t + controls_t + e_{t,h}

The sequence b_0, b_1, ..., b_H is the impulse response function.
Unlike a VAR, no model is iterated forward, so misspecification at one
horizon does not contaminate the others. The cost is efficiency, and
the errors are serially correlated by construction (overlapping
horizons), so standard errors must be HAC (Newey-West). Here the
Bartlett kernel uses lag truncation = h, the standard choice.
"""
import math
from .ols import ols, _mat_inv, _xtx


def _newey_west_se(X, resid, lag):
    """HAC standard errors, Bartlett kernel, truncation lag."""
    n, k = len(resid), len(X[0])
    XtXi = _mat_inv(_xtx(X))
    # scores s_t = x_t * e_t
    S = [[X[t][i] * resid[t] for i in range(k)] for t in range(n)]
    meat = [[sum(S[t][i] * S[t][j] for t in range(n)) for j in range(k)]
            for i in range(k)]
    for l in range(1, lag + 1):
        w = 1.0 - l / (lag + 1.0)  # Bartlett weight
        for i in range(k):
            for j in range(k):
                g = sum(S[t][i] * S[t - l][j] + S[t - l][i] * S[t][j]
                        for t in range(l, n))
                meat[i][j] += w * g
    tmp = [[sum(XtXi[i][m] * meat[m][j] for m in range(k)) for j in range(k)]
           for i in range(k)]
    V = [[sum(tmp[i][m] * XtXi[m][j] for m in range(k)) for j in range(k)]
         for i in range(k)]
    return [math.sqrt(max(V[i][i], 0.0)) for i in range(k)]


def local_projection(y, shock, horizons=8, lags=2):
    """y, shock: equal-length lists. Controls: lags of y and shock.

    Returns dict with irf (b_h), se_hac, ci95, horizons, n per horizon.
    """
    T = len(y)
    irf, se, ns = [], [], []
    for h in range(horizons + 1):
        X, Y = [], []
        for t in range(lags, T - h):
            row = [1.0, shock[t]]
            row += [y[t - l] for l in range(1, lags + 1)]
            row += [shock[t - l] for l in range(1, lags + 1)]
            X.append(row)
            Y.append(y[t + h])
        r = ols(X, Y)
        s = _newey_west_se(X, r["resid"], lag=max(h, 1))
        irf.append(r["beta"][1])
        se.append(s[1])
        ns.append(r["n"])
    return {"irf": irf, "se_hac": se,
            "ci95": [(b - 1.96 * s, b + 1.96 * s) for b, s in zip(irf, se)],
            "horizons": list(range(horizons + 1)), "n": ns}
