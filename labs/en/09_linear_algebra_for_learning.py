"""Small exact checks for geometry, regression and run-level validation."""
from fractions import Fraction as F
from math import isclose, sqrt
from statistics import mean


def regression_example():
    x,y=[-1,0,1],[1,2,6]
    intercept=F(sum(y),len(y))
    slope=F(sum(a*b for a,b in zip(x,y)),sum(a*a for a in x))
    residuals=[v-intercept-slope*u for u,v in zip(x,y)]
    assert sum(residuals)==0 and sum(u*r for u,r in zip(x,residuals))==0
    return intercept,slope,residuals,sum(r*r for r in residuals)


def pca_example():
    points=[(2,1),(-2,-1),(1,2),(-1,-2)]
    scores=[(x+y)/sqrt(2) for x,y in points]
    reconstructions=[(s/sqrt(2),s/sqrt(2)) for s in scores]
    lost=sum((x-a)**2+(y-b)**2 for (x,y),(a,b) in zip(points,reconstructions))
    assert isclose(lost,2.0)
    return mean((x+y)**2/2 for x,y in points),mean((x-y)**2/2 for x,y in points),lost


def validation_example():
    """Two nearby measurements per run; class alternates from one run to the next."""
    data=[(run,run+offset,run%2) for run in range(4) for offset in (0,.01)]
    train=[data[i] for i in range(0,len(data),2)]
    test=[data[i] for i in range(1,len(data),2)]

    def predict(rows, x):
        return min(rows,key=lambda row:(abs(row[1]-x),row[0]))[2]

    paired=sum(predict(train,x)==y for _,x,y in test)
    held_out=sum(predict([r for r in data if r[0]!=run],x)==y for run,x,y in data)
    return paired,len(test),held_out,len(data)


if __name__=='__main__':
    print("Intercept, slope, residuals and SSE:",regression_example())
    print("Principal variances and total reconstruction loss:",pca_example())
    scores=validation_example()
    assert scores==(4,4,0,8)
    print("New windows in known runs: %d/%d; leave-one-run-out: %d/%d" % scores)
