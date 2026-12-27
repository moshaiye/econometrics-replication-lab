import sys,pathlib,random
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"src"))
from econlab import ols,tsls,did_2x2
random.seed(1)
X=[[1.0,float(i)] for i in range(100)]; y=[2+3*i+random.gauss(0,0.1) for i in range(100)]
r=ols(X,y); assert abs(r["beta"][1]-3)<0.05, r["beta"]
d=did_2x2([10,10],[15,15],[10,10],[12,12]); assert d["did"]==3.0
z=[random.gauss(0,1) for _ in range(400)]; x=[1+2*zz+random.gauss(0,0.5) for zz in z]
y2=[1+0.5*xx+random.gauss(0,0.5) for xx in x]
iv=tsls(y2,x,z); assert abs(iv["beta"][1]-0.5)<0.15, iv
print("All tests passed:",r["beta"],d,iv["beta"],"first-stage F=",round(iv["first_stage_F"],1))
