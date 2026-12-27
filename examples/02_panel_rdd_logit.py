import random,sys,pathlib,math
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"src"))
from econlab.panel import fixed_effects
from econlab.rdd import rdd_sharp
from econlab.logit import logit
random.seed(7)
# Panel: y_it = alpha_i + 2*x_it + e
units,y,X=[],[],[]
for i in range(50):
    a=random.gauss(0,2)
    for t in range(10):
        x=random.gauss(0,1); units.append(i); X.append([x]); y.append(a+2*x+random.gauss(0,0.3))
print("FE true 2.0, estimated",round(fixed_effects(units,y,X)["beta"][0],3))
# RDD: jump of 1.5 at cutoff 0
x=[random.uniform(-1,1) for _ in range(2000)]
y2=[1+0.5*xx+(1.5 if xx>=0 else 0)+random.gauss(0,0.3) for xx in x]
print("RDD true tau 1.5, estimated",round(rdd_sharp(x,y2,0,0.5)["tau"],3))
# Logit: true beta [-1, 2]
X3,y3=[],[]
for _ in range(1000):
    xx=random.gauss(0,1); p=1/(1+math.exp(-(-1+2*xx)))
    X3.append([1.0,xx]); y3.append(1 if random.random()<p else 0)
print("Logit true [-1,2], estimated",[round(b,2) for b in logit(X3,y3)["beta"]])
