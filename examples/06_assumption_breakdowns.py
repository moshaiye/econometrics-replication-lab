"""When assumptions break: four simulated failures, one per method.

Each block first shows the method working when its key assumption holds,
then breaks that assumption and shows what goes wrong. The point is not
that these methods are bad - it is that each estimate is only as credible
as the assumption behind it.

1. OLS        - omitted variable bias (exogeneity fails)
2. 2SLS       - weak instrument (weak relevance)
3. DiD        - non-parallel trends (parallel trends fails)
4. Sharp RDD  - manipulation at the cutoff (no precise manipulation fails)

Run:  python examples/06_assumption_breakdowns.py
"""
import random
import sys
from statistics import median, quantiles
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from econlab import ols, tsls, did_2x2, rdd_sharp

random.seed(7)


def gauss():
    return random.gauss(0.0, 1.0)


print("=" * 68)
print("1. OLS and omitted variable bias")
print("=" * 68)
# True model: wage = 1 + 0.5*education + 2*ability + noise.
# Ability is unobserved and correlated with education.
n = 2000
educ, ability, wage = [], [], []
for _ in range(n):
    a = gauss()
    e = 0.8 * a + gauss()          # abler people get more education
    ability.append(a)
    educ.append(e)
    wage.append(1.0 + 0.5 * e + 2.0 * a + gauss())

short = ols([[1.0, e] for e in educ], wage)                 # ability omitted
long = ols([[1.0, e, a] for e, a in zip(educ, ability)], wage)
print(f"True return to education:        0.500")
print(f"OLS omitting ability:            {short['beta'][1]:.3f}  <- biased up")
print(f"OLS controlling for ability:     {long['beta'][1]:.3f}  <- recovers truth")
print("Lesson: OLS needs E[u|X] = 0. If an omitted cause of y also moves x,")
print("the coefficient absorbs its effect. The bias here is roughly")
print("2 * Cov(educ, ability)/Var(educ), and no sample size fixes it.\n")

print("=" * 68)
print("2. 2SLS and weak instruments")
print("=" * 68)
# True model: y = 1 + 1.0*x + u, with x endogenous (correlated with u).
# z is a valid instrument; only its strength changes.
def run_iv(strength, reps=200):
    estimates, fs = [], []
    for _ in range(reps):
        y, x, z = [], [], []
        for _ in range(500):
            zi, u, v = gauss(), gauss(), gauss()
            xi = strength * zi + u + v     # u in x makes x endogenous
            x.append(xi)
            z.append(zi)
            y.append(1.0 + 1.0 * xi + u)
        fit = tsls(y, x, z)
        estimates.append(fit["beta"][1])
        fs.append(fit["first_stage_F"])
    mean = sum(estimates) / reps
    sd = (sum((e - mean) ** 2 for e in estimates) / reps) ** 0.5
    # Inclusive deciles describe the central 80% of these simulated estimates.
    deciles = quantiles(estimates, n=10, method="inclusive")
    return mean, sd, median(estimates), deciles[0], deciles[8], sum(fs) / reps

for label, strength in [("Strong instrument", 1.0), ("Weak instrument  ", 0.05)]:
    mean, sd, med, p10, p90, f = run_iv(strength)
    print(f"{label}: median {med:.3f}, 10th-90th percentiles "
          f"[{p10:.3f}, {p90:.3f}], average first-stage F {f:.1f}")
    print(f"  This run only: mean {mean:.3f}, sd across samples {sd:.3f}")
print(f"Population OLS slope in the weak case: {1 + 1 / (0.05**2 + 2):.3f}")
print("True effect: 1.000. With a weak instrument the estimates are much")
print("more dispersed. Extreme estimates can dominate the simulated mean")
print("and standard deviation; do not infer a direction of bias from them.")
print("The median and quantiles describe the distribution more robustly.")
print("Lesson: assess instrument relevance - report the first-stage F.")
print("F below roughly 10 is a classic warning, not a universal cutoff.\n")

print("=" * 68)
print("3. Difference-in-differences and non-parallel trends")
print("=" * 68)
# True treatment effect is ZERO in both cases. Only the trend differs.
def did_case(treat_trend, control_trend, label):
    tp = [10 + gauss() for _ in range(400)]
    cp = [8 + gauss() for _ in range(400)]
    tpost = [v + treat_trend + gauss() for v in tp]
    cpost = [v + control_trend + gauss() for v in cp]
    est = did_2x2(tp, tpost, cp, cpost)["did"]
    print(f"{label}: DiD estimate {est:+.3f}  (true effect 0.000)")

did_case(2.0, 2.0, "Parallel trends     ")
did_case(3.0, 2.0, "Non-parallel trends ")
print("Lesson: DiD attributes the difference in untreated growth to")
print("treatment. Here the treated group would have grown faster even")
print("without the policy. There is only one pre-period, so we cannot")
print("observe pre-trends here. With more pre-periods, pre-trend plots")
print("are a useful but imperfect check of parallel trends.\n")

print("=" * 68)
print("4. Sharp RDD and manipulation at the cutoff")
print("=" * 68)
# True effect at the cutoff is ZERO: y is a smooth function of x.
# In the manipulation case, units just below the cutoff who would have
# low outcomes sort themselves just above it (e.g. retaking a test).
def rdd_case(manipulate, label):
    xs, ys = [], []
    for _ in range(8000):
        x = random.uniform(-1, 1)
        y = 1.0 + 0.5 * x + gauss()
        if manipulate and -0.1 < x < 0 and y < 1.0:
            x = random.uniform(0, 0.05)   # low-y units jump above cutoff
        xs.append(x)
        ys.append(y)
    fit = rdd_sharp(xs, ys, cutoff=0.0, bandwidth=0.5)
    print(f"{label}: RDD estimate {fit['tau']:+.3f}  (true effect 0.000)")

rdd_case(False, "No manipulation   ")
rdd_case(True, "Manipulation      ")
print("Lesson: RDD needs units just above and below the cutoff to be")
print("comparable. Precise sorting breaks that and creates a fake jump -")
print("which is why density (McCrary-style) checks at the cutoff matter.")
