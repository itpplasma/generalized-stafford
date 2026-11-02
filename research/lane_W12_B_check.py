"""W12-B checks (illustration of the finite-field trace lemma, Prop 3.1).
(1) Minimum number of proper linear subspaces covering F_q^n is q+1 (n>=2).
(2) The trace pattern of Example 3.2: in S^2 with End(S)=F_q, W=span{(s,0),(0,s)},
    the q+1 kernels of phi in P^1(F_q) cover W.  Model: W=F_q^2, phi=(a,b), ker = {(x,y): ax+by=0}.
"""
import itertools
def vecs(q,n): return list(itertools.product(range(q),repeat=n))
def hyperplanes(q,n):
    hs=set()
    for a in vecs(q,n):
        if any(a):
            hs.add(frozenset(v for v in vecs(q,n) if sum(x*y for x,y in zip(a,v))%q==0))
    return list(hs)
def min_cover(q,n):
    # every proper subspace lies in a hyperplane, so hyperplanes suffice
    H=hyperplanes(q,n); allv=set(vecs(q,n))
    for r in range(1,len(H)+1):
        for c in itertools.combinations(H,r):
            if set().union(*c)==allv: return r
ok=0
for q in (2,3,5):
    for n in (2,3):
        if q==5 and n==3: continue
        m=min_cover(q,n); assert m==q+1,(q,n,m); ok+=1
        # any q subspaces leave a point uncovered (count bound)
        assert q*(q**(n-1)-1)+1 < q**n; ok+=1
for q in (2,3,5):
    kers=hyperplanes(q,2); assert len(kers)==q+1; ok+=1
    assert set().union(*kers)==set(vecs(q,2)); ok+=1
print("W12-B check: %d assertions PASS"%ok)
