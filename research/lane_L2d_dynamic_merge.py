#!/usr/bin/env python3
"""Exact PBW certificates for lane-L2d-dynamic-merge.md.

Arithmetic is in A_3(Q(L)): x,a,b left of y,alpha,beta and [d_i,x_i]=1.
L is a formal central indeterminate; identities containing L are checked
symbolically, not at finitely many parameter values. The mathematical proof,
not this finite checker, supplies module criticality and Krull dimensions.
"""

from fractions import Fraction
from itertools import product
from math import comb, factorial

import sympy as sp


L = sp.Symbol("L", nonzero=True)
A, B = sp.symbols("A B")
ZERO = (0,) * 6
count = 0


def check(condition, message):
    global count
    assert condition, message
    count += 1


def clean(p):
    return {m: sp.expand(c) for m, c in p.items() if sp.expand(c) != 0}


def add(*ps):
    ans = {}
    for p in ps:
        for m, c in p.items():
            ans[m] = ans.get(m, 0) + c
    return clean(ans)


def scale(c, p):
    return clean({m: c * v for m, v in p.items()})


def mul(p, q):
    ans = {}
    for m, c in p.items():
        for n, d in q.items():
            for ks in product(*(range(min(m[i + 3], n[i]) + 1) for i in range(3))):
                factor = 1
                for i, k in enumerate(ks):
                    factor *= comb(m[i + 3], k) * factorial(n[i]) // factorial(n[i] - k)
                key = tuple(m[i] + n[i] - ks[i] for i in range(3)) + tuple(
                    m[i + 3] + n[i + 3] - ks[i] for i in range(3)
                )
                ans[key] = ans.get(key, 0) + c * d * factor
    return clean(ans)


def power(p, n):
    ans = ONE
    for _ in range(n):
        ans = mul(ans, p)
    return ans


def variable(i):
    key = [0] * 6
    key[i] = 1
    return {tuple(key): sp.Integer(1)}


def q(p):
    """Projection to R/xR in the specified PBW order."""
    return {m: c for m, c in p.items() if m[0] == 0}


def in_coordinate_ideal(p, factors):
    """PBW membership in xR + (product factors)R, factors in Q[a,b]."""
    coefficients = {}
    for m, c in q(p).items():
        ds = m[3:]
        coefficients[ds] = coefficients.get(ds, 0) + c * A ** m[1] * B ** m[2]
    divisor = sp.prod(factors)
    return all(sp.div(sp.expand(c), divisor, A, B)[1] == 0 for c in coefficients.values())


def point_coefficients(p, a_value, b_value):
    """Evaluate coordinate coefficients at x=0,a=a_value,b=b_value."""
    ans = {}
    for m, c in q(p).items():
        ds = m[3:]
        ans[ds] = ans.get(ds, 0) + c * a_value ** m[1] * b_value ** m[2]
    return {ds: sp.factor(c) for ds, c in ans.items() if sp.factor(c) != 0}


ONE = {ZERO: sp.Integer(1)}
x, a, b, y, alpha, beta = (variable(i) for i in range(6))
for coord, deriv in ((x, y), (a, alpha), (b, beta)):
    check(mul(deriv, coord) == add(mul(coord, deriv), ONE), "Weyl convention")
    check(mul(deriv, coord) != mul(coord, deriv), "wrong-order control")
check(mul(y, a) == mul(a, y), "different Weyl pairs commute")

half = sp.Rational(1, 2)
h, v = add(ONE, a), add(ONE, b)
hv = mul(h, v)
f = add(a, mul(y, b))
gh = add(mul(h, f), scale(half, mul(hv, power(y, 2))))
gv = add(mul(v, f), scale(half, mul(hv, power(y, 2))))
extract_a = add(ONE, scale(-1, mul(x, y)))

check(q(mul(f, x)) == b, "fx == b")
check(q(mul(f, extract_a)) == a, "f(1-xy) == a")
check(not q(mul(f, power(x, 2))), "x² belongs to A_f")
check(add(hv, scale(-1, mul(a, v)), scale(-1, b)) == ONE, "1 = hv-av-b")
for g in (gh, gv):
    check(q(mul(g, power(x, 2))) == hv, "g x² == hv")
    good_certificate = add(
        mul(g, power(x, 2)), scale(-1, mul(mul(f, extract_a), v)), scale(-1, mul(f, x))
    )
    check(q(good_certificate) == ONE, "good-source certificate")
check(add(gv, scale(-1, gh)) == mul(f, add(v, scale(-1, h))), "exact fibre update")

# P=xR+hvR lies in stage one. These are the stage-two lower-closure witnesses.
u = add(scale(-1, mul(extract_a, v)), scale(-1, x))
check(q(mul(f, u)) == add(ONE, scale(-1, hv)), "fu == 1-hv")
for g, target in ((gh, v), (gv, h)):
    r = mul(u, target)
    check(in_coordinate_ideal(mul(g, r), [1 + A, 1 + B]), "g r in P")
    check(in_coordinate_ideal(add(mul(f, r), scale(-1, target)), [1 + A, 1 + B]),
          "f r-target in P")

# Upper-closure algebra; injectivity of the remaining coordinate is proved by PBW in the note.
check(in_coordinate_ideal(add(gh, scale(-1, mul(h, f))), [1 + B]), "gh == hf mod Qv")
check(in_coordinate_ideal(add(gv, scale(-1, mul(v, f))), [1 + A]), "gv == vf mod Qh")
check(in_coordinate_ideal(add(mul(f, x), ONE), [1 + B]), "f generates modulo Qv")
check(in_coordinate_ideal(add(mul(f, extract_a), ONE), [1 + A]), "f generates modulo Qh")
check(not in_coordinate_ideal(h, [1 + B]), "h outside Qv")
check(not in_coordinate_ideal(v, [1 + A]), "v outside Qh")
check(in_coordinate_ideal(gv, [1 + B]), "new source gv cancels old phi modulo Qv")
check(in_coordinate_ideal(gh, [1 + A]), "new source gh cancels old phi modulo Qh")

# A terminal source in the identical correction fibre.
cstar = add(scale(-1, h), scale(-half, mul(mul(extract_a, v), power(y, 2))),
            scale(-half, mul(x, power(y, 2))))
gstar = add(gh, mul(f, cstar))
check(q(gstar) == scale(half, power(y, 2)), "terminal correction gstar == y²/2")
check(q(mul(gstar, power(x, 2))) == ONE, "terminal closure certificate")

# Formal-parameter decompositions and properness: each coefficient vanishes at
# the indicated support point for every L != 0. Together with the PBW argument
# in the note, these give the all-parameter annihilating functional.
for g, retained, multiplier, avalue, bvalue in (
    (gh, v, h, -1 - 1 / L, -1),
    (gv, h, v, -1, -1 - 1 / L),
):
    pencil = add(f, scale(L, g))
    decomposition = add(mul(add(ONE, scale(L, multiplier)), f),
                        scale(L * half, mul(hv, power(y, 2))))
    check(pencil == decomposition, "symbolic-L pencil decomposition")
    check(not point_coefficients(pencil, avalue, bvalue), "all pencil coefficients vanish at support")
    check(point_coefficients(ONE, avalue, bvalue) == {(0, 0, 0): 1}, "functional of 1 is 1")
    # Order-sensitive controls, including contractions of y² against x².
    for r in (ONE, x, power(x, 2), a, b, y, alpha, beta, mul(x, alpha)):
        constant = point_coefficients(mul(pencil, r), avalue, bvalue).get((0, 0, 0), 0)
        check(constant == 0, "symbolic functional kills order-sensitive right multiple")

print(f"PASS dynamic bilateral cycle: {count} exact checks; central parameter symbolic")
