"""Exact bounded sign/specialization controls for the L4c written theorem.

This does not test field-of-definition descent or any universal statement.
"""
import importlib.util
import itertools
import math
from pathlib import Path
from sympy import GF
from sympy.polys.fields import field

spec = importlib.util.spec_from_file_location(
    "rp", Path(__file__).resolve().parent / "lane_L4" / "ring_rp.py"
)
rp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rp)
count = 0

def same(a, b):
    global count
    assert a == b
    count += 1

def var(i, j):
    return ((i, j, 1),)

def extmul(a, b):
    """Monomial g*X^nu, with variables on the RIGHT of the group word."""
    g, va = a
    h, vb = b
    powers = {}
    for i, j, e in va:
        powers[i, j-h[5]] = powers.get((i, j-h[5]), 0) + e
    for i, j, e in vb:
        powers[i, j] = powers.get((i, j), 0) + e
    vv = tuple((i, j, e) for (i, j), e in sorted(powers.items()) if e)
    return rp.gmul(g, h), vv

E = rp.E
for n in range(-3, 4):
    for i in (0, 1):
        for mx in ((0,0), (1,-1), (-2,1)):
            m = (0, 0, mx[0], mx[1], 1, -1)
            w = (0, 0, 0, 0, 0, n)
            t = (1, -1, -1, 2, -1, 0)
            lhs = extmul(extmul((m,var(i,0)), (w,())), (t,()))
            rhs = extmul(extmul((m,()), (w,())), (t,var(i,-n)))
            same(lhs, rhs)

def elpow(a, n):
    out = rp.lift(1, a.p)
    for _ in range(n):
        out = out*a
    return out

def specialize(a, p):
    g, vv = a
    out = rp.El({g:1}, p)
    for i, j, e in vv:
        v = rp.Ppow(j) @ rp.np.array([1,0])
        bj = rp.lift(1,p) + rp.mono(p,m=(int(v[0]),int(v[1])))
        out = out*elpow(bj, (i+1)*e)
    return out

exts = [
    (E,var(0,0)),
    ((0,0,0,0,0,1),()),
    ((0,0,0,0,0,-1),()),
    ((0,0,1,-1,2,0),var(1,-1)),
    ((1,-1,-1,2,-1,2),var(0,1)),
]
for p in (2,3,5):
    for a,b in itertools.product(exts, repeat=2):
        lhs = specialize(extmul(a,b),p)
        rhs = specialize(a,p)*specialize(b,p)
        same(lhs.c,rhs.c)

# Check the binomial exponent controls in a fixed finite window.
exps = []
for j in range(-5,6):
    v = tuple(int(x) for x in rp.Ppow(j) @ rp.np.array([1,0]))
    same(math.gcd(*v),1)
    assert v not in exps and tuple(-x for x in v) not in exps
    count += 1
    exps.append(v)

# Exact Vandermonde identities in rational function fields, in three primes.
for p in (2,3,5):
    F,m1,m2 = field("m1,m2",GF(p))
    bjs=[]
    for j in (-1,0,1):
        v = rp.Ppow(j) @ rp.np.array([1,0])
        bjs.append(1+m1**int(v[0])*m2**int(v[1]))
    nus = ((0,0,0), (1,0,1), (0,2,0))
    lam=[]
    for nu in nus:
        v=F.one
        for b,e in zip(bjs,nu):
            v *= b**e
        lam.append(v)
    assert len(set(lam))==len(lam)
    count += 1
    det=F.zero
    for perm in itertools.permutations(range(3)):
        inv=sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
        term=F.one if inv%2==0 else -F.one
        for n,k in enumerate(perm):
            term *= lam[k]**n
        det += term
    product=F.one
    for i in range(3):
        for j in range(i+1,3):
            product *= lam[j]-lam[i]
    same(det,product)
    assert det != F.zero
    count += 1

# The wrong central-variable treatment must fail already at X_0*w.
wrong = (extmul((E,var(0,0)),((0,0,0,0,0,1),()))[0],var(0,0))
right = extmul((E,var(0,0)),((0,0,0,0,0,1),()))
assert wrong != right
count += 1
print(f"PASS: {count} bounded exact normal-form, specialization, and Vandermonde checks.")
print("No descent, Noetherianity, or quantified source theorem inferred by computation.")
