import csv, math, sys, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / "src"))
from econlab import ols, adf, var1

rows = list(csv.DictReader(open(root / "data" / "us_macro_quarterly.csv")))
gdp = [float(r["realgdp"]) for r in rows]
un = [float(r["unemp"]) for r in rows]
infl = [float(r["infl"]) for r in rows][1:]          # first value is a placeholder 0
growth = [400 * math.log(gdp[i] / gdp[i-1]) for i in range(1, len(gdp))]
du = [un[i] - un[i-1] for i in range(1, len(un))]

print(f"Sample: {rows[0]['year']}Q{rows[0]['quarter']} to {rows[-1]['year']}Q{rows[-1]['quarter']}, n = {len(rows)}")
print(f"Mean real GDP growth (annualised): {sum(growth)/len(growth):.2f}%")
for name, s in [("log real GDP", [math.log(v) for v in gdp]), ("GDP growth", growth),
                ("unemployment", un), ("inflation", infl)]:
    a = adf(s)
    print(f"ADF {name:14s} stat {a['adf_stat']:6.2f}  reject unit root at 5%: {a['reject_unit_root_5pct']}")

okun = ols([[1.0, g] for g in growth], du)
print(f"Okun: d(unemp) = {okun['beta'][0]:.3f} {okun['beta'][1]:+.3f}*growth  R2={okun['r2']:.2f}")

# Inflation starts in 1959Q2 after dropping the first placeholder.
# Pair lagged inflation with unemployment in the outcome quarter (1959Q3 onward).
X = [[1.0, u, lag] for u, lag in zip(un[2:], infl[:-1])]
ph = ols(X, infl[1:])
print(f"Phillips: infl = {ph['beta'][0]:.2f} {ph['beta'][1]:+.3f}*unemp + {ph['beta'][2]:.3f}*infl_lag  R2={ph['r2']:.2f}")

Y = [[growth[i], du[i], infl[i]] for i in range(len(growth))]
v = var1(Y)
print("VAR(1) for [growth, d(unemp), inflation], A matrix:")
for row in v["A"]:
    print("  ", [round(x, 3) for x in row])
