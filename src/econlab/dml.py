"""Double/debiased machine learning, partially linear model y=theta*d+g(x)+e, d=m(x)+v.
Cross-fitting with OLS nuisance learners; theta from residual-on-residual regression."""
from .ols import ols
def dml_plr(X,d,y,folds=5):
    n=len(y); idx=list(range(n)); theta_num=0.0; theta_den=0.0
    for f in range(folds):
        test=[i for i in idx if i%folds==f]; train=[i for i in idx if i%folds!=f]
        Xtr=[[1.0]+X[i] for i in train]
        by=ols(Xtr,[y[i] for i in train])["beta"]; bd=ols(Xtr,[d[i] for i in train])["beta"]
        for i in test:
            row=[1.0]+X[i]
            ry=y[i]-sum(row[j]*by[j] for j in range(len(row)))
            rd=d[i]-sum(row[j]*bd[j] for j in range(len(row)))
            theta_num+=rd*ry; theta_den+=rd*rd
    return {"theta":theta_num/theta_den,"n":n,"folds":folds}
