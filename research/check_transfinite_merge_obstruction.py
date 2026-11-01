#!/usr/bin/env python3
"""Exact checker for the merge obstruction in A_2(Q) (Section 4 of
limit-attainment-analysis.md).

Elements of A_2(Q) are dicts {(a1,a2,b1,b2): Fraction} standing for the
normally ordered monomial x1^a1 x2^a2 d1^b1 d2^b2 (x left of d), with
[d_i, x_i] = 1, i.e. d_i x_i = x_i d_i + 1.  Products are honest operator
products in the written order.  Standard library only.  Run: python3 -I <file>.
"""
from fractions import Fraction
from math import comb, factorial
import random

def mono_mul(m1, m2):
    a1, a2, b1, b2 = m1
    c1, c2, e1, e2 = m2
    out = {}
    # d_i^b x_i^c = sum_k C(b,k) c!/(c-k)! x_i^(c-k) d_i^(b-k)
    for k1 in range(min(b1, c1) + 1):
        f1 = comb(b1, k1) * factorial(c1) // factorial(c1 - k1)
        for k2 in range(min(b2, c2) + 1):
            f2 = comb(b2, k2) * factorial(c2) // factorial(c2 - k2)
            key = (a1 + c1 - k1, a2 + c2 - k2, b1 - k1 + e1, b2 - k2 + e2)
            out[key] = out.get(key, 0) + f1 * f2
    return out

def mul(p, q):
    out = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            for m, c in mono_mul(m1, m2).items():
                out[m] = out.get(m, 0) + c1 * c2 * c
    return {m: c for m, c in out.items() if c != 0}

def add(*ps):
    out = {}
    for p in ps:
        for m, c in p.items():
            out[m] = out.get(m, 0) + c
    return {m: c for m, c in out.items() if c != 0}

def sc(c, p):
    return {m: Fraction(c) * v for m, v in p.items() if Fraction(c) * v != 0}

def const(c):
    return {(0, 0, 0, 0): Fraction(c)} if c != 0 else {}

X1 = {(1, 0, 0, 0): Fraction(1)}
X2 = {(0, 1, 0, 0): Fraction(1)}
D1 = {(0, 0, 1, 0): Fraction(1)}
D2 = {(0, 0, 0, 1): Fraction(1)}
ONE = const(1)
neg = lambda p: sc(-1, p)

assertions = 0
def check(cond, msg):
    global assertions
    assert cond, msg
    assertions += 1

# sanity: convention d1*x1 = x1*d1 + 1, and wrong-order control
check(mul(D1, X1) == add(mul(X1, D1), ONE), "d1 x1 = x1 d1 + 1")
check(mul(D1, X1) != mul(X1, D1), "wrong-order control")

d = mul(X1, add(X1, neg(ONE)))            # anchor d = x1(x1-1), I = dR
f = add(ONE, neg(X1))                     # f = 1 - x1
b = X1                                    # b = x1
g = add(X2, X1, neg(mul(X1, X2)))         # g = x2 + x1 - x1 x2

# (1) f b = d * (-1)  in I
check(mul(f, b) == mul(d, const(-1)), "fb in I")
# (2) g b = x1 * (x1 + x2 - x1 x2)  in x1 R
w = add(X1, X2, neg(mul(X1, X2)))
check(mul(g, b) == mul(X1, w), "gb in x1R")
# (3) x1 = gb*1 + d*(x2-1): x1 in Q = I + gbR, hence Q = x1R
check(add(mul(g, b), mul(d, add(X2, neg(ONE)))) == X1, "x1 in Q")
# (4) d in x1 R  (I subset x1R)
check(d == mul(X1, add(X1, neg(ONE))), "I subset x1R")
# (5) 1 = f + gb + d(x2-1): J + gbR = R, J = I + fR
check(add(f, mul(g, b), mul(d, add(X2, neg(ONE)))) == ONE, "J + gbR = R")
# (6) J = (x1-1)R: d = (x1-1)*x1, f = (x1-1)*(-1)
check(d == mul(add(X1, neg(ONE)), X1) and f == mul(add(X1, neg(ONE)), const(-1)), "J=(x1-1)R")

rng = random.Random(20261101)
def rand_elem(deg=3, terms=6):
    p = {}
    for _ in range(terms):
        m = tuple(rng.randint(0, deg) for _ in range(4))
        p[m] = p.get(m, 0) + Fraction(rng.randint(-5, 5))
    return {m: c for m, c in p.items() if c != 0}

for lam in [Fraction(1), Fraction(-2), Fraction(3, 7), Fraction(5)]:
    F = add(f, sc(lam, g))
    # (7) inclusion: lam*g*b = (f+lam g) b - f b
    check(sc(lam, mul(g, b)) == add(mul(F, b), neg(mul(f, b))), "decisive inclusion")
    # (8) f + lam g = (1 + lam x2) + x1*(lam - 1 - lam x2)
    check(F == add(ONE, sc(lam, X2), mul(X1, add(const(lam - 1), sc(-lam, X2)))), "pencil mod x1R")
    # (9) properness witness: phi(sum p_beta(x) d^beta) = p_0(0, -1/lam)
    pt = (Fraction(0), Fraction(-1) / lam)
    def phi(p):
        s = Fraction(0)
        for (a1, a2, b1, b2), c in p.items():
            if b1 == 0 and b2 == 0:
                s += c * pt[0] ** a1 * pt[1] ** a2
        return s
    check(phi(ONE) == 1, "phi(1)=1")
    c2 = add(ONE, sc(lam, X2))
    for _ in range(40):
        r = rand_elem()
        check(phi(mul(X1, r)) == 0, "phi kills x1 R")
        check(phi(mul(c2, r)) == 0, "phi kills (1+lam x2) R")
    # the ideal I + F R equals x1R + (1+lam x2)R, killed by phi:
    for _ in range(20):
        r, s = rand_elem(), rand_elem()
        check(phi(add(mul(d, r), mul(F, s))) == 0, "phi kills I + (f+lam g)R")

# lambda = 0: I + fR = (x1-1)R, killed by phi0(p) = p_0(1, 0)
def phi0(p):
    return sum((c for (a1, a2, b1, b2), c in p.items() if b1 == 0 and b2 == 0), Fraction(0))
check(phi0(ONE) == 1, "phi0(1)=1")
for _ in range(40):
    r, s = rand_elem(), rand_elem()
    check(phi0(add(mul(d, r), mul(f, s))) == 0, "phi0 kills I + fR")

print(f"PASS merge obstruction checker: {assertions} assertions")
