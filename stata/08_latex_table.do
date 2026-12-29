* Same data-generating process as examples/06_latex_table.py.
* Copy each tabular block into a LaTeX document with the booktabs package.
clear all
set seed 42
set obs 500
generate double z = rnormal()
generate double u = rnormal()
generate double x = z + u
generate double y = 1 + 2*x + u

quietly regress y x, vce(robust)
display "\begin{tabular}{lrr}"
display "\toprule"
display "Term & Estimate & HC1 SE " char(92) char(92)
display "\midrule"
display "Intercept & " %9.3f _b[_cons] " & " %9.3f _se[_cons] " " char(92) char(92)
display "x & " %9.3f _b[x] " & " %9.3f _se[x] " " char(92) char(92)
display "\bottomrule"
display "\end{tabular}"

quietly ivregress 2sls y (x = z)
display "\begin{tabular}{lr}"
display "\toprule"
display "Term & Estimate " char(92) char(92)
display "\midrule"
display "Intercept & " %9.3f _b[_cons] " " char(92) char(92)
display "x & " %9.3f _b[x] " " char(92) char(92)
display "\bottomrule"
display "\end{tabular}"
