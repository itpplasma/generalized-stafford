#!/usr/bin/env python3
"""W24-E oracle: Möbius frames of the Nagata differential ring T.

Exact arithmetic in the sparse rational function field Q(z1..z14).
T is represented in its normal form sum c theta^j x^l (c in C on the left),
theta c = c theta + delta(c), x c = c x + eps(c), [x, theta] = 0,
delta(z_i) = 1 + z_{i+1}, eps = d/dz1, b = theta' = theta - (1+z2) x.
Checked:
 (1) Lemma 1 for u = (z1-z2)/(z1-z4): [x_u,u] = 1, [b_u,u] = 0, [x_u,b_u] = 0,
     [b_u,c] = delta(c) and [x_u,c] = 0 on tail elements c, [x_u,g(u)] = g'(u),
     [b_u,g(u)] = 0; the slice formula for z1 and the formula for eps(u);
 (2) Corollary 5: x + z3/(z1-z2) + z5/(z1-z4) = eps(u)(x_u + z3/u - (z3+z5)/(u-1))
     as elements of T, and the formulas for z1 and (z1-p_i)^{-1} in u;
 (3) Corollary 6: three poles with zero residue sum equal eps(u)(b1/u + b2/(u-1));
 (4) Lemma 2 unit criterion on instances (membership in E block by block),
     with a control where u(0) is rational and u - u(0) is not a unit;
 (5) control: eta(gamma) at the named anchor has a logarithmic z1-antiderivative,
     so the closed shifts of W18-T4 Corollary 4 do not reach the anchor;
 (6) a certificate of the affine identity at the named anchor (see below).
Finite checks only; they support, and do not replace, the written proofs.
"""
import sys
import time
from math import comb

import sympy as sp
from sympy import QQ
from sympy.polys.fields import field

NV = 14
F, *Z = field(",".join("z%d" % i for i in range(1, NV + 1)), QQ)
z1, z2, z3, z4, z5, z6, z7 = Z[:7]
T0 = time.time()
CHECKS = []


def ok(cond, msg):
    CHECKS.append((msg, bool(cond)))
    print(("PASS " if cond else "FAIL ") + msg, flush=True)


def guard(c):
    assert c.diff(Z[NV - 1]) == 0, "truncation reached"
    return c


def delta(c):
    return guard(sum(((1 + Z[i + 1]) * c.diff(Z[i]) for i in range(NV - 1)), F(0)))


def eps(c):
    return c.diff(z1)


def eta(c):
    return delta(c) - (1 + z2) * eps(c)


def it(f, c, n):
    for _ in range(n):
        c = f(c)
    return c


# ---------- T in normal form {(j, l): c} = sum c theta^j x^l ----------
def tclean(d):
    return {k: v for k, v in d.items() if v != 0}


def tadd(*ds):
    out = {}
    for d in ds:
        for k, v in d.items():
            out[k] = out.get(k, 0) + v
    return tclean(out)


def tscal(c, d):
    return tclean({k: c * v for k, v in d.items()})


def tmul(A, B):
    out = {}
    for (j, l), c in A.items():
        for (j2, l2), c2 in B.items():
            for i in range(l + 1):
                e = it(eps, c2, i)
                if e == 0:
                    break
                for i2 in range(j + 1):
                    dd = it(delta, e, i2)
                    if dd == 0:
                        break
                    key = (j - i2 + j2, l - i + l2)
                    out[key] = out.get(key, 0) + c * comb(l, i) * comb(j, i2) * dd
    return tclean(out)


def el(c, j=0, l=0):
    return {(j, l): F(c)}


def tcomm(A, B):
    return tadd(tmul(A, B), tscal(F(-1), tmul(B, A)))


ONE = el(1)
X = el(1, 0, 1)
TH = el(1, 1, 0)
BB = tadd(TH, tscal(F(-1), tmul(el(1 + z2), X)))   # b = theta'

# ---------- (1) Lemma 1 for u = (z1 - z2)/(z1 - z4) ----------
u = (z1 - z2) / (z1 - z4)
U = el(u)
XU = tmul(el(1 / eps(u)), X)
BU = tadd(BB, tscal(F(-1), tmul(el(eta(u)), XU)))
ok(tcomm(XU, U) == ONE, "Lemma 1: [x_u, u] = 1")
ok(tcomm(BU, U) == {}, "Lemma 1: [b_u, u] = 0")
ok(tcomm(XU, BU) == {}, "Lemma 1: [x_u, b_u] = 0")
for c in [z2, z3 * z5 / (1 + z6), z7 + z2 * z4]:
    ok(tcomm(BU, el(c)) == tclean(el(delta(c))) and tcomm(XU, el(c)) == {},
       "Lemma 1: [b_u, c] = delta(c), [x_u, c] = 0 for c = %s" % c.as_expr())
gs = [(1 / u, -1 / u ** 2), (1 / (u - 1), -1 / (u - 1) ** 2),
      (u ** 2 / (u ** 2 + 1), 2 * u / (u ** 2 + 1) ** 2)]
for g, gp in gs:
    ok(tcomm(XU, el(g)) == tclean(el(gp)) and tcomm(BU, el(g)) == {},
       "Lemma 1: [x_u, g(u)] = g'(u), [b_u, g(u)] = 0 for g = %s" % sp.factor(g.as_expr()))
ok(eps(u) == -(u - 1) ** 2 / (z4 - z2), "Lemma 2(i): eps(u) = -(u-1)^2/(z4-z2)")
ok(z1 == (z4 * u - z2) / (u - 1), "Lemma 2(i): slice z1 = (z4 u - z2)/(u - 1)")

# ---------- (2) Corollary 5 at the named anchor ----------
gam = z3 / (z1 - z2) + z5 / (z1 - z4)
D = tadd(X, el(gam))
gam_u = z3 / u - (z3 + z5) / (u - 1)
ok(D == tmul(el(eps(u)), tadd(XU, el(gam_u))),
   "Cor. 5: x + z3/(z1-z2) + z5/(z1-z4) = eps(u)(x_u + z3/u - (z3+z5)/(u-1)) in T")
ok(1 / (z1 - z4) == (u - 1) / (z4 - z2) and 1 / (z1 - z2) == (u - 1) / (u * (z4 - z2)),
   "Cor. 5: (z1-p_2)^{-1} and (z1-p_1)^{-1} in the frame of u")

# ---------- (3) Corollary 6 ----------
p1, p2, p3 = z2, z4, z7
be1, be2 = z3, z5
kap = (p2 - p3) / (p2 - p1)
u3 = kap * (z1 - p1) / (z1 - p3)
ok(u3 - 1 == (kap - 1) * (z1 - p2) / (z1 - p3), "Cor. 6: u - 1 = (kappa-1)(z1-p2)/(z1-p3)")
ok(be1 / (z1 - p1) + be2 / (z1 - p2) - (be1 + be2) / (z1 - p3)
   == eps(u3) * (be1 / u3 + be2 / (u3 - 1)),
   "Cor. 6: sum beta_i/(z1-p_i) = eps(u)(beta_1/u + beta_2/(u-1)) when the residues sum to 0")

# ---------- (4) unit criterion of Lemma 2 ----------
BLOCKS = []
_s = 1
for _m in range(1, 6):
    BLOCKS.append([i for i in range(_s, _s + _m) if i <= NV])
    _s += _m


def in_E(p):
    """p a polynomial: p lies outside p_m for every block m."""
    if p == 0:
        return False
    for blk in BLOCKS:
        if p.subs([(Z[i - 1].numer, 0) for i in blk]) == 0:
            return False
    return True


def unit_C(f):
    return f != 0 and in_E(f.numer) and in_E(f.denom)


for f, name in [(z1 - z2, "z1 - z2"), (z1 - z4, "z1 - z4"), (z4 - z2, "z4 - z2"),
                (eps(u), "eps(u)"), (u, "u"), (u - 1, "u - 1"), (u + 1, "u + 1"),
                (u - 3, "u - 3"), (2 * u - 1, "2u - 1"), (u ** 2 + 1, "u^2 + 1"),
                (u ** 2 - 2, "u^2 - 2"), (u3, "u (Cor. 6)"), (u3 - 1, "u - 1 (Cor. 6)")]:
    ok(unit_C(f), "Lemma 2(iii): %s is a unit of C (u(0) = z2/z4 not rational)" % name)
ok(not unit_C(z1), "control: z1 is not a unit of C")
uq = (z1 - 2 * (1 + z2)) / (z1 - (1 + z2))      # p_1/p_2 = 2, p_2 - p_1 = -(1+z2) a unit
ok(not unit_C(uq - 2) and unit_C(uq - 3) and unit_C(uq - 1),
   "control: u(0) = 2 rational: u - 2 is not a unit, u - 3 and u - 1 are")

# ---------- (5) closed shifts do not reach the anchor ----------
anti = sp.integrate(sp.apart(eta(gam).as_expr(), sp.Symbol("z1")), sp.Symbol("z1"))
ok(anti.has(sp.log), "control: eta(gamma) has only a logarithmic z1-antiderivative")

# The right identity at a=z1, B=0, H=-1, U=z1, V=1 uses [d,z1]=1.
ok(tadd(tmul(D, el(z1)), tmul(el(-z1), D)) == ONE,
   "named anchor: d z1 - z1 d = 1")
if not all(passed for _, passed in CHECKS):
    sys.exit(1)
