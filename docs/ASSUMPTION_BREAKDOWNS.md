# When assumptions break

### The same method can tell the truth — or invent a result. The difference is one assumption.

Every estimate in econometrics rests on an assumption about the world.
When the assumption holds, the method recovers the truth. When it fails,
the method does not warn you — it quietly returns a confident, wrong
number.

This page shows that happening, four times, in simulation. In each case
we know the true answer, because we built the data. Watch what each
method reports when its key assumption is broken.

![Four assumption breakdowns](assets/assumption-breakdowns.png)

**How to read the chart:** green is the method with its assumption intact.
Red is the same estimator under a modified data-generating process
that violates (or weakens) its key assumption. The weak-instrument
panel shows the standard deviation across samples in this particular
run; the median and quantiles below describe its distribution more
robustly.

---

## 1 · OLS — the missing variable problem

**The question:** how much does education raise wages?

**The assumption:** nothing important is left out. In symbols, the error
term must be uncorrelated with the regressor: `E[u|X] = 0`.

**What breaks it:** ability. Abler people earn more *and* get more
education. If ability is not in the regression, education takes the
credit for it.

| | Estimate |
|---|---|
| True return to education | **0.50** |
| OLS omitting ability | **1.50** — three times too large |
| OLS controlling for ability | **0.52** — back to the truth |

> **The lesson:** omitted variable bias does not shrink with more data.
> A bigger sample only estimates the wrong number more precisely.

---

## 2 · 2SLS — the weak instrument problem

**The question:** what is the causal effect of x on y, when x is
endogenous — tangled up with the error term?

**The assumption:** the instrument must actually move x. This is called
*relevance*, and unlike most assumptions, it can be tested: look at the
first-stage F statistic.

**What breaks it:** an instrument that barely moves x.

| | Median estimate | 10th–90th percentiles | Average first-stage F |
|---|---:|---:|---:|
| Strong instrument | 0.992 | [0.928, 1.055] | 252.2 |
| Weak instrument | 1.310 | **[−0.111, 2.590]** | 1.6 |

The true effect is 1.00. Across 200 samples of 500 observations each,
the weak instrument produces much more dispersed estimates. The interval
above is the empirical 10th–90th percentile range (using inclusive
linear interpolation), summarizing the central 80% of simulated
estimates; it is not a confidence interval.

In this particular run the strong- and weak-instrument means are 0.992
and 0.862, with standard deviations of 0.050 and 3.446 (as illustrated
in the chart). The population OLS slope in the weak-instrument case
is about 1.50: `1 + 1 / (0.05² + 2)`. Extreme 2SLS estimates can dominate the simulated mean
and standard deviation, so the mean of 0.862 is not evidence that
estimates are pulled toward OLS. The median and quantiles describe the
distribution more robustly.

> **The lesson:** always report the first-stage F. Below roughly 10 is
> a classic warning, not a universal cutoff. Relevance can be assessed;
> exclusion — the instrument affecting y *only* through x — cannot
> be established with the first-stage F and must be argued.

---

## 3 · Difference-in-differences — the different-trends problem

**The question:** did the policy change the outcome?

**The assumption:** without the policy, the treated and control groups
would have moved in parallel. This is the *parallel trends* assumption.

**What breaks it:** the treated group would have grown faster even
without the policy. The simulation has only one pre-period and one
post-period; it changes the untreated growth between those periods,
not an observable pre-treatment trend.

| | DiD estimate |
|---|---|
| True effect | **0.00** |
| Parallel trends | +0.01 — correct |
| Non-parallel trends | **+1.05** — an effect invented from nothing |

> **The lesson:** in this two-period design, DiD cannot distinguish a
> treatment effect from a difference in untreated growth. With multiple
> pre-treatment periods, plotting pre-trends is a useful diagnostic,
> but it cannot prove the counterfactual parallel trends assumption.

---

## 4 · Sharp RDD — the sorting-at-the-cutoff problem

**The question:** what happens to people just above a cutoff — a pass
mark, an eligibility threshold — compared with people just below it?

**The assumption:** nobody can precisely sort themselves around the
cutoff, so the two sides are comparable.

**What breaks it:** people just below the cutoff with poor outcomes
push themselves just above it — retaking a test, for example.

| | RDD estimate |
|---|---|
| True effect | **0.00** |
| No manipulation | −0.08 — close to zero |
| Manipulation | **−0.62** — a fake jump at the cutoff |

> **The lesson:** RDD credibility lives at the cutoff. If units can sort
> around it, the two sides are no longer comparable. Checking the density
> of observations at the cutoff is the standard diagnostic.

---

## The one idea behind all four

| Method | Assumption | Testable? |
|---|---|---|
| OLS | Nothing important omitted | No — must be argued |
| 2SLS | Instrument is relevant | **Yes** — first-stage F |
| 2SLS | Instrument satisfies exclusion | No — must be argued |
| DiD | Parallel counterfactual trends | Not directly — pre-trends are a diagnostic when multiple pre-periods are available |
| RDD | No precise manipulation | Partly — density at cutoff |

Methods do not fail because the maths is wrong. They fail because the
world does not cooperate with the assumption. Knowing *which* assumption
your estimate stands on — and how badly it falls when that assumption
breaks — is most of applied econometrics.

## Run it yourself

```bash
python examples/06_assumption_breakdowns.py
```

Every number above comes from that script, with a fixed seed, so you
will get exactly the same results.

*Suggested by a reader of the project announcement: simulated examples
where the assumptions of an estimation method break down, to show why
those assumptions matter.*
