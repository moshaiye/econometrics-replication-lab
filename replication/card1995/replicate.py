import csv, sys, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / "src"))
from econlab import ols, gmm_iv

rows = list(csv.DictReader(open(root / "data" / "card1995.csv")))
controls = ["exper", "expersq", "black", "south", "smsa"]
X = [[1.0, float(r["educ"])] + [float(r[c]) for c in controls] for r in rows]
Z = [[1.0, float(r["nearc4"])] + [float(r[c]) for c in controls] for r in rows]
y = [float(r["lwage"]) for r in rows]

o = ols(X, y)
iv = gmm_iv(X, y, Z)
fs = ols(Z, [float(r["educ"]) for r in rows])
print(f"n = {len(y)}")
print(f"OLS  return to schooling: {o['beta'][1]:.3f} (robust SE {o['se_robust_hc1'][1]:.3f})")
print(f"IV   return to schooling: {iv['beta'][1]:.3f}")
print(f"First stage nearc4:       {fs['beta'][1]:.3f} years")
print("Published (Card 1995, Table 2): OLS about 0.075, IV about 0.132")
