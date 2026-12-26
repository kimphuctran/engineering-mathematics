"""Reproduce the search, streaming and numerical examples in Lessons 16–18."""
from collections import deque
from itertools import combinations_with_replacement
from math import fsum, isclose
from statistics import variance


def lower_bound(values,target):
    """First index i with values[i] >= target, or len(values); input must be sorted."""
    lo,hi=0,len(values)
    trace=[]
    while lo<hi:
        mid=lo+(hi-lo)//2
        trace.append((lo,hi,mid,values[mid]))
        if values[mid]<target:
            lo=mid+1
        else:
            hi=mid
    return lo,trace


def rolling_sums(values,width):
    """Yield full-window sums using at most width stored values."""
    if isinstance(width, bool) or not isinstance(width, int) or width <= 0:
        raise ValueError("Window width must be a positive integer")
    window=deque()
    total=0
    for item in values:
        if len(window)==width:
            total-=window.popleft()
        window.append(item)
        total+=item
        if len(window)==width:
            yield total


def online_variance(values):
    """Welford's sample variance; requires two or more observations."""
    n=0
    centre=m2=0.0
    for x in values:
        n+=1
        delta=x-centre
        centre+=delta/n
        m2+=delta*(x-centre)
    if n<2:
        raise ValueError("Sample variance requires at least two observations")
    return m2/(n-1)


def naive_variance(values):
    n=len(values)
    return (sum(x*x for x in values)-sum(values)**2/n)/(n-1)


if __name__=='__main__':
    source=[4,7,7,13,16,22]
    print("Insertion point and trace for 7:",lower_bound(source,7))
    for n in range(7):
        for xs in combinations_with_replacement(range(4),n):
            for target in range(-1,5):
                assert lower_bound(xs,target)[0]==sum(x<target for x in xs)
    seq=[2,5,-1,4,0,3]
    assert list(rolling_sums(seq,3))==[6,8,3,7]
    print("Three-sample rolling sums:",list(rolling_sums(seq,3)))
    x=[1e9+i for i in [1,2,3]]
    print("Sample variance of three offset readings: naive =",naive_variance(x),
          ", recurrence =",online_variance(x))
    assert isclose(online_variance(x),variance(x))
    amp=2.0**53
    print("Binary64 example:",(amp+1)-amp,"with accurate summation:",fsum([amp,1,-amp]))
