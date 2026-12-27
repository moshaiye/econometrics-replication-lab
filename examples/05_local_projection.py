"""Local projections (Jorda 2005): recover a known impulse response.

DGP: y_t = 0.6 y_{t-1} + shock_t + noise, so the true response at
horizon h is 0.6^h. Local projections estimate it horizon by horizon.
"""
import random, sys
sys.path.insert(0, "src")
from econlab import local_projection

random.seed(7)
T = 800
shock = [random.gauss(0, 1) for _ in range(T)]
y = [0.0] * T
for t in range(1, T):
    y[t] = 0.6 * y[t - 1] + shock[t] + 0.5 * random.gauss(0, 1)

r = local_projection(y, shock, horizons=6, lags=2)
print(" h   estimated   true 0.6^h   HAC se")
for h, b, s in zip(r["horizons"], r["irf"], r["se_hac"]):
    print(f"{h:2d}   {b:9.3f}   {0.6**h:8.3f}   {s:.3f}")
