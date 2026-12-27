import random,sys,pathlib,math
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"src"))
from econlab.cluster import ols_cluster
from econlab.probit import probit
from econlab.timeseries import adf,var1
from econlab.causal import synthetic_control,psm_att
random.seed(11)
# Clustered SEs: 40 villages
X,y,cl=[],[],[]
for g in range(40):
    shock=random.gauss(0,0.5)
    for i in range(20):
        x=random.gauss(0,1); X.append([1.0,x]); y.append(1+2*x+shock+random.gauss(0,0.3)); cl.append(g)
r=ols_cluster(X,y,cl); print("Cluster beta",[round(v,2) for v in r["beta"]],"cluster SE",[round(v,3) for v in r["se_cluster"]])
# Probit true [-0.5,1]
Xp,yp=[],[]
for _ in range(1000):
    x=random.gauss(0,1); p=0.5*(1+math.erf((-0.5+x)/math.sqrt(2)))
    Xp.append([1.0,x]); yp.append(1 if random.random()<p else 0)
print("Probit true [-0.5,1] est",[round(v,2) for v in probit(Xp,yp)["beta"]])
# ADF: stationary AR(0.5) vs random walk
ys=[0.0]
for _ in range(300): ys.append(0.5*ys[-1]+random.gauss(0,1))
print("ADF stationary:",adf(ys))
# VAR(1) true A=[[0.5,0.1],[0,0.3]]
Y=[[0.0,0.0]]
for _ in range(500):
    a,b=Y[-1]; Y.append([0.5*a+0.1*b+random.gauss(0,0.3),0.3*b+random.gauss(0,0.3)])
print("VAR A est",[[round(v,2) for v in row] for row in var1(Y)["A"]])
# Synthetic control: treated = 0.6*donor1+0.4*donor2 pre; effect +2 post
d1=[random.gauss(10,1) for _ in range(20)]; d2=[random.gauss(12,1) for _ in range(20)]
treated=[0.6*a+0.4*b for a,b in zip(d1,d2)]
print("Synth control effect true 2.0 est",round(synthetic_control(treated,[d1,d2],0.6*10+0.4*12+2,[10,12])["effect"],2))
