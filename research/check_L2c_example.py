#!/usr/bin/env python3
"""Exact checker for Example 5.1 of colon-transversality.md (wave 2, L2c).

A_2(Q), elements = dicts {(a1,a2,b1,b2): Fraction} for x1^a1 x2^a2 d1^b1 d2^b2
(x left of d), d_i x_i = x_i d_i + 1. Honest operator products in written order.
Weyl arithmetic copied from research/check_transfinite_merge_obstruction.py.
Run: python3 -I check_L2c_example.py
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

check(mul(D1, X1) == add(mul(X1, D1), ONE), "convention d1 x1 = x1 d1 + 1")
check(mul(D1, X1) != mul(X1, D1), "wrong-order control")
check(mul(X1, X2) == mul(X2, X1), "x1, x2 commute")

d  = mul(X1, add(X1, neg(ONE)))      # x1(x1-1)
dp = mul(X1, X2)                     # x1 x2      I = dR + dp R
f  = add(ONE, neg(X1))               # 1 - x1
g  = add(X2, X1, neg(mul(X1, X2)))   # x2 + x1 - x1 x2
b  = X1

# fb in I
check(mul(f, b) == neg(d), "f b = -d in I")
# J = I + fR = (x1-1)R + x2R
check(add(dp, mul(f, X2)) == X2, "x2 = x1x2 + f x2 in J")
check(neg(f) == add(X1, neg(ONE)), "x1-1 = -f in J")
check(d == mul(add(X1, neg(ONE)), X1) and dp == mul(X2, X1), "I inside (x1-1)R + x2R")
# fR + gbR = R  (a fortiori J + g A_f = R, b = x1 in A_f regular)
u = add(X1, ONE, neg(mul(X1, X2)))
check(add(mul(g, b), mul(f, u)) == ONE, "1 = g x1 + f (x1 + 1 - x1 x2)")
# x1 in I + gbR  (so x1 R inside I + (f+lam g)R for lam != 0, by TD 4.2(a))
check(add(mul(g, b), mul(d, add(X2, neg(ONE)))) == X1, "x1 = g x1 + d (x2 - 1)")
check(d == mul(X1, add(X1, neg(ONE))) and dp == mul(X1, X2), "I inside x1 R")

rng = random.Random(20261101)
def rand_elem(deg=3, terms=6):
    p = {}
    for _ in range(terms):
        m = tuple(rng.randint(0, deg) for _ in range(4))
        p[m] = p.get(m, 0) + Fraction(rng.randint(-5, 5))
    return {m: c for m, c in p.items() if c != 0}

def evalfun(pt):
    def phi(p):
        s = Fraction(0)
        for (a1, a2, b1, b2), c in p.items():
            if b1 == 0 and b2 == 0:
                s += c * pt[0] ** a1 * pt[1] ** a2
        return s
    return phi

for lam in [Fraction(1), Fraction(-2), Fraction(3, 7), Fraction(5), Fraction(-1, 3)]:
    F = add(f, sc(lam, g))
    check(sc(lam, mul(g, b)) == add(mul(F, b), neg(mul(f, b))), "lam g b = F b - f b")
    check(F == add(ONE, sc(lam, X2), mul(X1, add(const(lam - 1), sc(-lam, X2)))),
          "F = (1 + lam x2) + x1 (lam - 1 - lam x2)")
    phi = evalfun((Fraction(0), Fraction(-1) / lam))
    check(phi(ONE) == 1, "phi(1) = 1")
    for _ in range(30):
        r, s, t = rand_elem(), rand_elem(), rand_elem()
        check(phi(add(mul(d, r), mul(dp, s), mul(F, t))) == 0, "phi kills I + F R")
        check(phi(mul(X1, r)) == 0 and phi(mul(add(ONE, sc(lam, X2)), s)) == 0,
              "phi kills x1R + (1+lam x2)R")
phi0 = evalfun((Fraction(1), Fraction(0)))
check(phi0(ONE) == 1, "phi0(1) = 1")
for _ in range(40):
    r, s, t = rand_elem(), rand_elem(), rand_elem()
    check(phi0(add(mul(d, r), mul(dp, s), mul(f, t))) == 0, "phi0 kills J = I + fR")
print(f"PASS L2c example checker: {assertions} assertions")
