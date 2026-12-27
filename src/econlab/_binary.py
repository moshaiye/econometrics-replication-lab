"""Shared numerical helpers for unpenalized binary-response MLEs."""
import math
from .ols import _mat_inv


def _dot(x, y):
    return math.fsum(a * b for a, b in zip(x, y))


def _scaled_design(X, y, iters):
    if not X or not X[0] or len(X) != len(y):
        raise ValueError("X and y must be nonempty and have the same number of observations")
    n, k = len(X), len(X[0])
    if any(len(row) != k for row in X):
        raise ValueError("all rows of X must have the same length")
    if any(v not in (0, 1) for v in y):
        raise ValueError("binary outcomes must be 0 or 1")
    if any(not math.isfinite(v) for row in X for v in row):
        raise ValueError("X must contain finite values")
    if not isinstance(iters, int) or iters < 1:
        raise ValueError("iters must be a positive integer")

    # Rescale instead of imposing a cutoff on coefficients in original units.
    # No centering: callers must still supply an intercept if they want one.
    scales = [max(abs(row[j]) for row in X) for j in range(k)]
    if not all(scales):
        raise ValueError("collinear design: X contains a zero column")
    Z = [[row[j] / scales[j] for j in range(k)] for row in X]

    # Reorthogonalized Gram-Schmidt detects rank deficiency before fitting.
    basis = []
    for j in range(k):
        v = [row[j] for row in Z]
        norm0 = math.sqrt(_dot(v, v))
        for _ in range(2):
            for q in basis:
                a = _dot(v, q)
                v = [a0 - a * q0 for a0, q0 in zip(v, q)]
        norm = math.sqrt(_dot(v, v))
        if norm <= 1e-12 * norm0:
            raise ValueError("collinear design: X is rank deficient")
        basis.append([a / norm for a in v])
    return Z, scales


def _separates(Z, y, direction):
    """A separating direction increases likelihood without a finite maximum."""
    margins = [(2 * yy - 1) * _dot(row, direction) for row, yy in zip(Z, y)]
    # Strictly positive margins for every observation imply complete
    # separation. Nonnegative margins with some positive imply quasi-separation.
    # Do not use a positive tolerance that would turn overlap into separation.
    return min(margins) >= 0.0 and max(margins) > 0.0


def _statistics(Z, y, b, observation):
    k = len(b)
    score = [0.0] * k
    info = [[0.0] * k for _ in range(k)]
    ll = 0.0
    for row, yy in zip(Z, y):
        value, derivative, weight = observation(_dot(row, b), yy)
        ll += value
        for i in range(k):
            score[i] += row[i] * derivative
            for j in range(k):
                info[i][j] += row[i] * row[j] * weight
    return ll, score, info


def _fit_binary(X, y, iters, observation, model):
    Z, scales = _scaled_design(X, y, iters)
    k = len(scales)
    b = [0.0] * k
    separation = f"perfect separation or quasi-separation: the {model} MLE is not finite"
    failure = f"{model} did not converge; check the data for separation or numerical instability"
    for _ in range(iters):
        ll, score, info = _statistics(Z, y, b, observation)
        try:
            inverse = _mat_inv(info)
        except (ZeroDivisionError, OverflowError) as exc:
            raise ValueError(failure) from exc
        step = [_dot(row, score) for row in inverse]
        if any(not math.isfinite(v) for v in step):
            raise ValueError(failure)
        if _separates(Z, y, step):
            raise ValueError(separation)

        # Backtrack if the Fisher/Newton step decreases log likelihood.
        factor = 1.0
        for _ in range(50):
            candidate = [v + factor * d for v, d in zip(b, step)]
            next_ll = math.fsum(observation(_dot(row, candidate), yy)[0]
                               for row, yy in zip(Z, y))
            if math.isfinite(next_ll) and next_ll >= ll - 1e-12 * max(1.0, abs(ll)):
                break
            factor *= 0.5
        else:
            raise ValueError(failure)
        if _separates(Z, y, candidate):
            raise ValueError(separation)

        # Test change in fitted indices, invariant to feature units, and
        # require a small score on the normalized design.
        change = max(abs(factor * _dot(row, step)) for row in Z)
        b = candidate
        if change < 1e-8:
            ll, score, info = _statistics(Z, y, b, observation)
            if max(abs(v) for v in score) > 1e-8 * len(y):
                continue
            try:
                inverse = _mat_inv(info)
                se = [math.sqrt(inverse[j][j]) / scales[j] for j in range(k)]
            except (ZeroDivisionError, OverflowError, ValueError) as exc:
                raise ValueError(failure) from exc
            beta = [b[j] / scales[j] for j in range(k)]
            if not all(math.isfinite(v) for v in beta + se):
                raise ValueError(failure)
            return {"beta": beta, "se": se, "loglik": ll, "n": len(y)}
    raise ValueError(failure)
