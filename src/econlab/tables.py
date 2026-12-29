"""Booktabs output: display beta_j and, for OLS, sqrt(V_HC1[j,j]).

Use the fitted values directly: tsls returns coefficients, not second-stage
standard errors, so its table contains no standard error column.
"""

_ESCAPES = str.maketrans({
    **{c: "\\" + c for c in "&%$#_{}"},
    "\\": r"\textbackslash{}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
})


def latex_table(result, terms):
    """Return a LaTeX tabular for ols or tsls. Supply a plain-text label per coefficient."""
    beta = result["beta"]
    errors = result.get("se_robust_hc1")
    if len(terms) != len(beta):
        raise ValueError("Supply one term per coefficient, including the intercept")
    columns = "lr" if errors is None else "lrr"
    header = "Term & Estimate" if errors is None else "Term & Estimate & HC1 SE"
    lines = [r"\begin{tabular}{" + columns + "}", r"\toprule", header + r" \\", r"\midrule"]
    for i, term in enumerate(terms):
        label = " ".join(term.splitlines()).translate(_ESCAPES)
        row = f"{label} & {beta[i]:.3f}"
        if errors is not None:
            row += f" & {errors[i]:.3f}"
        lines.append(row + r" \\")
    lines.extend([r"\bottomrule", r"\end{tabular}"])
    return "\n".join(lines)
