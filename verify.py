from fractions import Fraction as F
from math import sqrt, isclose

def solve(rows):
    # rows are bitmasks; solve M x = 1 exactly
    n = len(rows)
    a = [[F((m >> j) & 1) for j in range(n)] + [F(1)] for m in rows]
    for j in range(n):
        i = next((i for i in range(j,n) if a[i][j]), None)
        if i is None:
            return None
        a[j], a[i] = a[i], a[j]
        a[j] = [v/a[j][j] for v in a[j]]
        for i in range(n):
            if i != j and a[i][j]:
                a[i] = [x-a[i][j]*y for x,y in zip(a[i],a[j])]
    x = [r[-1] for r in a]
    return x if min(x)>0 else None

def antichains(pool, k):
    if not k:
        yield ()
        return
    for i in range(len(pool)-k+1):
        x = pool[i]
        rest = [y for y in pool[i+1:] if x & y != x]
        for tail in antichains(rest, k-1):
            yield (x,)+tail

def spectrum(d):
    for n in range(2,d+1):
        for rows in antichains(list(range(1,2**n-1)), n):
            x = solve(rows)
            if not x or sum(x)<2:
                continue
            cols = [sum(((m>>j)&1)<<i for i,m in enumerate(rows))
                    for j in range(n)]
            if solve(cols):
                yield 1/sum(x)

expected = {
    2: "1/2",
    3: "1/3 1/2",
    4: "1/4 1/3 2/5 1/2",
    5: "1/5 1/4 2/7 1/3 3/8 2/5 3/7 4/9 1/2",
}

for d in range(2,6):
    T = sorted(set(spectrum(d)))
    assert T == list(map(F,expected[d].split()))
    K = max((1-2*t+sqrt(t))/sqrt(1-t) for t in T)
    print(d, " ".join(map(str,T)), sqrt(1+K*K))

    # Geometric cross-check: d axis reports and d-2 copies of f=(1,...,1).
    # The cost at f only gives a comparison, not an optimality certificate.
    axis = 1 + sqrt(d-1)/K
    median_cost = d*axis + (d-2)*sqrt(d)
    comparison_cost = d*sqrt((axis-1)**2+d-1)
    assert isclose(median_cost/comparison_cost, sqrt(1+K*K), rel_tol=1e-12)
