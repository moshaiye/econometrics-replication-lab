"""Compare two estimators of y = 1 + 2*x + error using simulated data."""
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from econlab import latex_table, ols, tsls

rng = random.Random(42)
z = [rng.gauss(0, 1) for _ in range(500)]
u = [rng.gauss(0, 1) for _ in z]
x = [instrument + error for instrument, error in zip(z, u)]
y = [1 + 2 * value + error for value, error in zip(x, u)]
terms = ["Intercept", "x"]
print(latex_table(ols([[1, value] for value in x], y), terms))
print(latex_table(tsls(y, x, z), terms))
