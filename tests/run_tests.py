import sys,pathlib,random
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"src"))
from econlab import ols,tsls,did_2x2,fixed_effects,rdd_sharp,logit,ols_cluster,probit,adf,var1,synthetic_control,gmm_iv,kalman_local_level,dml_plr,monte_carlo_t,local_projection
import math
from econlab import latex_table
random.seed(1)
X=[[1.0,float(i)] for i in range(100)]; y=[2+3*i+random.gauss(0,0.1) for i in range(100)]
r=ols(X,y); assert abs(r["beta"][1]-3)<0.05, r["beta"]
d=did_2x2([10,10],[15,15],[10,10],[12,12]); assert d["did"]==3.0
z=[random.gauss(0,1) for _ in range(400)]; x=[1+2*zz+random.gauss(0,0.5) for zz in z]
y2=[1+0.5*xx+random.gauss(0,0.5) for xx in x]
iv=tsls(y2,x,z); assert abs(iv["beta"][1]-0.5)<0.15, iv

table = latex_table(r, ["Intercept", "x_1 & 10%"])
assert table.startswith("\\begin{tabular}{lrr}\n\\toprule\n")
assert table.endswith("\\bottomrule\n\\end{tabular}")
assert "HC1 SE" in table
assert (r"x\_1 \& 10\% & " + f"{r['beta'][1]:.3f} & {r['se_robust_hc1'][1]:.3f}" + r" \\") in table
iv_table = latex_table(iv, ["Intercept", "x"])
assert "\\begin{tabular}{lr}" in iv_table and "HC1 SE" not in iv_table
assert f"x & {iv['beta'][1]:.3f}" + r" \\" in iv_table
try:
    latex_table(iv, ["x"])
except ValueError:
    pass
else:
    raise AssertionError("Mismatched labels must not silently drop a coefficient")

units=[];yp=[];Xp=[]
for i in range(30):
    a=i*0.5
    for tt in range(8):
        xx=random.gauss(0,1);units.append(i);Xp.append([xx]);yp.append(a+2*xx+random.gauss(0,0.2))
assert abs(fixed_effects(units,yp,Xp)["beta"][0]-2)<0.1
xr=[random.uniform(-1,1) for _ in range(2000)];yr=[1+0.5*xx+(1.5 if xx>=0 else 0)+random.gauss(0,0.3) for xx in xr]
assert abs(rdd_sharp(xr,yr,0,0.5)["tau"]-1.5)<0.2
Xl=[];yl=[]
for _ in range(800):
    xx=random.gauss(0,1);p=1/(1+math.exp(-(-1+2*xx)));Xl.append([1.0,xx]);yl.append(1 if random.random()<p else 0)
assert abs(logit(Xl,yl)["beta"][1]-2)<0.4
Xc=[];yc=[];clc=[]
for g in range(30):
    sh=random.gauss(0,0.5)
    for i in range(15):
        xx=random.gauss(0,1);Xc.append([1.0,xx]);yc.append(1+2*xx+sh+random.gauss(0,0.3));clc.append(g)
assert abs(ols_cluster(Xc,yc,clc)["beta"][1]-2)<0.2
ys=[0.0]
for _ in range(300): ys.append(0.5*ys[-1]+random.gauss(0,1))
assert adf(ys)["reject_unit_root_5pct"]
Xg=[];yg=[];Zg=[]
for _ in range(600):
    z1,z2=random.gauss(0,1),random.gauss(0,1);e=random.gauss(0,1);x=0.8*z1+0.6*z2+0.7*e
    Xg.append([1.0,x]);Zg.append([1.0,z1,z2]);yg.append(1+2*x+e)
assert abs(gmm_iv(Xg,yg,Zg)["beta"][1]-2)<0.25
assert monte_carlo_t(0.0,reps=200)["rejection_rate_5pct"]<0.12
shock=[random.gauss(0,1) for _ in range(800)];ylp=[0.0]*800
for t in range(1,800): ylp[t]=0.6*ylp[t-1]+shock[t]+0.5*random.gauss(0,1)
lp=local_projection(ylp,shock,horizons=4,lags=2)
assert abs(lp["irf"][0]-1)<0.15 and abs(lp["irf"][2]-0.36)<0.2
# FE HC1 must equal OLS with a full set of unit dummy intercepts.
fe_units=[1,1,1,2,2,2,2,3,3,3]
fe_X=[[0.,1.],[1.,0.],[2.,2.],[0.,0.],[2.,2.],[4.,1.],[5.,3.],[1.,2.],[3.,1.],[5.,4.]]
fe_y=[1.,3.,4.,0.,4.,6.,8.,2.,6.,11.]
fe=fixed_effects(fe_units,fe_y,fe_X)
dummy_X=[[float(u==g) for g in (1,2,3)]+row for u,row in zip(fe_units,fe_X)]
dummy=ols(dummy_X,fe_y)
for b, expected in zip(fe['beta'],dummy['beta'][-2:]):
    assert math.isclose(b,expected,rel_tol=1e-10,abs_tol=1e-10)
for se, expected in zip(fe['se_robust_hc1'],dummy['se_robust_hc1'][-2:]):
    assert math.isclose(se,expected,rel_tol=1e-10,abs_tol=1e-10), (se,expected)
try:
    fixed_effects([1,1,2],[1.,2.,3.],[[0.],[1.],[0.]])
except ValueError as exc:
    assert 'residual degrees of freedom' in str(exc)
else:
    raise AssertionError('FE must reject nonpositive residual degrees of freedom')

# Real-data Phillips curve uses contemporaneous unemployment.
import io, runpy
from contextlib import redirect_stdout
with redirect_stdout(io.StringIO()):
    macro=runpy.run_path(str(pathlib.Path(__file__).resolve().parents[1] / 'replication' / 'us_macro' / 'replicate.py'))
assert macro['ph']['n']==201
assert math.isclose(macro['ph']['beta'][1],0.009334472003995342,abs_tol=1e-8), macro['ph']['beta']

# Synthetic control: scaled donors, known simplex weights and effects.
for scale in (1e-8, 1.0, 1e8):
    sc=synthetic_control([80*scale]*2, [[100*scale]*2, [0.0]*2],
                         120*scale, [100*scale,0.0])
    assert all(w>=0 for w in sc["weights"]) and abs(sum(sc["weights"])-1)<1e-12
    assert abs(sc["weights"][0]-0.8)<1e-7, sc
    assert math.isclose(sc["effect"],40*scale,rel_tol=1e-7), sc
sc_boundary=synthetic_control([10.0,10.0],[[100.0,100.0],[10.0,10.0]],120.0,[100.0,0.0])
assert abs(sc_boundary["weights"][1]-1.0)<1e-7, sc_boundary
sc_three=synthetic_control([6.0,3.0],[[10.,0.],[0.,10.],[0.,0.]],12.0,[10.,0.,0.])
assert all(abs(a-b)<1e-7 for a,b in zip(sc_three["weights"],[.6,.3,.1])), sc_three
assert math.isclose(sc_three["effect"],6.0,rel_tol=1e-7), sc_three
sc_shifted=synthetic_control([1080.0,2080.0],[[1100.0,2100.0],[1000.0,2000.0]],1120.0,[1100.0,1000.0])
assert abs(sc_shifted["weights"][0]-0.8)<1e-7 and abs(sc_shifted["effect"]-40)<1e-5, sc_shifted
sc_identical=synthetic_control([6.,6.],[[5.,5.],[5.,5.]],8.,[7.,7.])
assert sc_identical["weights"]==[.5,.5] and sc_identical["effect"]==1.0, sc_identical

# Single-cluster SEs and perfect separation must raise clear errors.
try:
    ols_cluster([[1.0,float(i)] for i in range(10)],[float(i) for i in range(10)],[0]*10)
    raise AssertionError('ols_cluster must reject a single cluster')
except ValueError as exc:
    assert 'at least 2 clusters' in str(exc)
for _f in (logit,probit):
    try:
        _f([[1.0,float(x)] for x in range(-5,6)],[0]*5+[1]*6)
        raise AssertionError('separated data must raise')
    except ValueError as exc:
        assert 'perfect separation' in str(exc)
# Binary-response MLEs must be invariant to the units of a predictor.
# Both outcomes occur at each predictor value, so there is no separation.
binary_y=[0,0,0,1,0,1,1,1]
binary_X=[[1.,0.]]*4+[[1.,1.]]*4
for binary_fit in (logit,probit):
    baseline=binary_fit(binary_X,binary_y)
    for scale in (1e-8,1e-4,1e8):
        scaled=binary_fit([[row[0],scale*row[1]] for row in binary_X],binary_y)
        assert math.isclose(scaled['beta'][0],baseline['beta'][0],rel_tol=1e-8,abs_tol=1e-8)
        assert math.isclose(scaled['beta'][1]*scale,baseline['beta'][1],rel_tol=1e-8), scaled
        assert math.isclose(scaled['se'][1]*scale,baseline['se'][1],rel_tol=1e-7), scaled
        try:
            binary_fit([[1.,scale*x] for x in (-2.,-1.,1.,2.)],[0,0,1,1])
        except ValueError as exc:
            assert 'separation' in str(exc)
        else:
            raise AssertionError('rescaled separated data must raise')
    try:
        # The third column duplicates the second, but outcomes overlap.
        binary_fit([row+[row[1]] for row in binary_X],binary_y)
    except ValueError as exc:
        assert 'collinear' in str(exc) and 'separation' not in str(exc), exc
    else:
        raise AssertionError('rank-deficient data must raise a collinearity error')
    try:
        # Quasi-separation: outcomes overlap at x=0, but not elsewhere.
        binary_fit([[1.,x] for x in (-1.,0.,0.,1.)],[0,0,1,1])
    except ValueError as exc:
        assert 'separation' in str(exc), exc
    else:
        raise AssertionError('quasi-separated data must not return a finite MLE')
    try:
        binary_fit(binary_X,binary_y,iters=1)
    except ValueError as exc:
        assert 'did not converge' in str(exc)
    else:
        raise AssertionError('an exhausted iteration budget must not imply convergence')
assert math.isclose(logit(binary_X,binary_y)['beta'][1],2*math.log(3),rel_tol=1e-8)
assert math.isclose(probit(binary_X,binary_y)['beta'][1],1.3489795003921634,rel_tol=1e-8)
print("All tests passed:",r["beta"],d,iv["beta"],"first-stage F=",round(iv["first_stage_F"],1))
