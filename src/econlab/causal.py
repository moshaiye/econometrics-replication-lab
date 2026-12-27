"""Synthetic control (simplex weights by projected gradient) and PSM ATT (nearest neighbour on logit propensity)."""
import math
from .logit import logit
def _project_simplex(values):
    """Euclidean projection onto nonnegative weights summing to one."""
    # The projection is invariant to adding a common scalar. Shifting
    # avoids cancellation when the trial gradient produces large values.
    largest = max(values)
    shifted = [v - largest for v in values]
    total = 0.0
    threshold = 0.0
    for i, v in enumerate(sorted(shifted, reverse=True), 1):
        total += v
        candidate = (total - 1.0) / i
        if v <= candidate:
            break
        threshold = candidate
    weights = [max(v - threshold, 0.0) for v in shifted]
    total = math.fsum(weights)
    return [v / total for v in weights]


def synthetic_control(treated_pre, donors_pre, treated_post, donors_post,
                      iters=2000, lr=0.01):
    """Minimize pre-treatment MSE over nonnegative donor weights summing to one.

    Donors are aligned pre-treatment series; each has one post-treatment
    value. lr is the initial fraction of a safe gradient step, and iters
    sets the maximum number of projected-gradient iterations.
    """
    m, n = len(donors_pre), len(treated_pre)
    if not m or not n or len(donors_post) != m:
        raise ValueError("synthetic control requires matching, nonempty series")
    if any(len(d) != n for d in donors_pre):
        raise ValueError("all donor and treated pre-treatment series must align")
    if iters < 0 or not math.isfinite(lr) or lr <= 0:
        raise ValueError("iters must be nonnegative and lr must be positive")
    w = [1.0 / m] * m

    # A common offset at each period cancels because weights sum to one.
    # Center on the first donor and rescale to keep the optimization
    # insensitive to the units in which outcomes are measured.
    center = donors_pre[0]
    D = [[d[t] - center[t] for t in range(n)] for d in donors_pre]
    scale = max(abs(v) for d in D for v in d)
    if scale:
        D = [[v / scale for v in d] for d in D]
        y = [(treated_pre[t] - center[t]) / scale for t in range(n)]
        # 2*trace(D'D)/n bounds the Hessian's largest eigenvalue.
        cap = n / (2 * math.fsum(v * v for d in D for v in d))
        step = min(lr, 1.0) * cap

        def loss_and_gradient(weights):
            e = [math.fsum(weights[j] * D[j][t] for j in range(m)) - y[t]
                 for t in range(n)]
            loss = math.fsum(v * v for v in e) / n
            grad = [2 * math.fsum(d[t] * e[t] for t in range(n)) / n
                    for d in D]
            return loss, grad

        loss, grad = loss_and_gradient(w)
        accelerated = w[:]
        momentum = 1.0
        for _ in range(iters):
            # The projected-gradient fixed-point criterion checks the
            # simplex KKT conditions, including boundary optima.
            check = _project_simplex([v - cap * g for v, g in zip(w, grad)])
            if max(abs(a - b) for a, b in zip(w, check)) < 1e-10:
                break
            _, accelerated_grad = loss_and_gradient(accelerated)
            candidate = _project_simplex([v - step * g
                for v, g in zip(accelerated, accelerated_grad)])
            candidate_loss, candidate_grad = loss_and_gradient(candidate)
            if candidate_loss > loss:
                # Restart acceleration if it overshoots; the safe
                # gradient step from the current iterate is monotone.
                momentum = 1.0
                candidate = _project_simplex([v - step * g
                    for v, g in zip(w, grad)])
                candidate_loss, candidate_grad = loss_and_gradient(candidate)
            if candidate_loss > loss:
                break
            next_momentum = (1 + math.sqrt(1 + 4 * momentum * momentum)) / 2
            accelerated = [a + ((momentum - 1) / next_momentum) * (a - b)
                           for a, b in zip(candidate, w)]
            w, loss, grad = candidate, candidate_loss, candidate_grad
            momentum = next_momentum
            step = min(2 * step, cap)

    synth_post = math.fsum(w[j] * donors_post[j] for j in range(m))
    return {"weights": w, "effect": treated_post - synth_post,
            "synthetic_post": synth_post}


def psm_att(X,treat,y):
    Xc=[[1.0]+row for row in X]; ps_model=logit(Xc,treat); b=ps_model["beta"]
    ps=[1/(1+math.exp(-sum(r[j]*b[j] for j in range(len(b))))) for r in Xc]
    diffs=[]
    for i in range(len(y)):
        if treat[i]==1:
            j=min((abs(ps[i]-ps[t]),t) for t in range(len(y)) if treat[t]==0)[1]
            diffs.append(y[i]-y[j])
    return {"att":sum(diffs)/len(diffs),"n_treated":len(diffs)}
