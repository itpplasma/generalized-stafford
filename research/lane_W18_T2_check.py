#!/usr/bin/env python3
"""W18-T2 oracle: right division by an x-monic d in C[x; epsilon] keeps
coefficients of an epsilon-stable ideal I = (tail element) C.

Elements of C[x; epsilon] are dicts {j: c_j} meaning sum c_j x^j with the
coefficient on the LEFT; x c = c x + epsilon(c), epsilon = d/dz1.
Checked on samples: (1) the product rule; (2) for t in I T (all coefficients
in I) the remainder of right division by d (t = d s + r, deg r < n) has all
coefficients in I; negative control: with I = (z1) C (not epsilon-stable)
the remainder leaves I.  Finite checks only.
"""
import sympy as sp
from math import comb

z1, z2, z3, z4 = sp.symbols('z1 z2 z3 z4')


def eps(c, k=1):
    return sp.diff(c, z1, k)


def mul(f, g):
    out = {}
    for i, a in f.items():
        for j, b in g.items():
            # x^i b = sum_l C(i,l) eps^l(b) x^(i-l)
            for l in range(i + 1):
                term = sp.expand(a * comb(i, l) * eps(b, l))
                if term != 0:
                    out[i - l + j] = sp.expand(out.get(i - l + j, 0) + term)
    return {k: v for k, v in out.items() if v != 0}


def sub(f, g):
    out = dict(f)
    for k, v in g.items():
        out[k] = sp.expand(out.get(k, 0) - v)
    return {k: v for k, v in out.items() if v != 0}


def rdiv(t, d):
    n = max(d)
    lead = d[n]
    r = dict(t)
    while r and max(r) >= n:
        k = max(r)
        s = {k - n: sp.expand(r[k] / lead)}
        r = sub(r, mul(d, s))
    return r


def in_ideal(c, gen):
    q, rem = sp.reduced(sp.expand(c), [gen], z1, z2, z3, z4)
    return rem == 0


checks = []
# product rule control: x * z1 = z1 x + 1
checks.append(("x z1 = z1 x + 1", mul({1: 1}, {0: z1}) == {1: z1, 0: 1}))
d = {1: 1, 0: z1**2 + z2 * z3}          # x + gamma, gamma involves z1 and the tail
d2 = {2: 1, 1: z2, 0: z1 * z3 + 1}      # x^2 + z2 x + z1 z3 + 1
for name, dd in (("x+gamma", d), ("x^2+...", d2)):
    for gen in (z3, z2 * z4 + z3):
        t = mul({0: gen}, {3: z1 + z2, 1: z1**2 * z4, 0: z2})
        r = rdiv(t, dd)
        checks.append((f"{name}: remainder in ({gen})", all(in_ideal(c, gen) for c in r.values())))
# negative control: I = (z1) is not epsilon-stable
t = mul({0: z1}, {3: 1})
r = rdiv(t, d)
neg = all(in_ideal(c, z1) for c in r.values())

bad = [n for n, ok in checks if not ok] + (["control (z1) must leave I"] if neg else [])
for n, ok in checks:
    print(("PASS " if ok else "FAIL ") + n)
print(("FAIL " if neg else "PASS ") + "control: remainder leaves (z1) rejected")
print("RESULT:", "PASS" if not bad else "FAIL " + ", ".join(bad), f"({len(checks)} checks, 1 control)")
raise SystemExit(1 if bad else 0)
