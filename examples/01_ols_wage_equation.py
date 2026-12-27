import random,sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"src"))
from econlab import ols
random.seed(42)
# True model: log wage = 1.0 + 0.08*education + 0.03*experience + e
X,y=[],[]
for _ in range(500):
    edu=random.gauss(12,2); exp=max(0,random.gauss(10,5))
    X.append([1.0,edu,exp]); y.append(1.0+0.08*edu+0.03*exp+random.gauss(0,0.3))
r=ols(X,y)
print("True beta:      [1.000, 0.080, 0.030]")
print("Estimated beta:",[round(b,3) for b in r["beta"]])
print("Robust SEs:    ",[round(s,3) for s in r["se_robust_hc1"]])
print(f"R2={r['r2']:.3f}  n={r['n']}")
