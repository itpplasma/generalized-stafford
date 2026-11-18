#!/usr/bin/env python3
"""Exact ordered controls for divisible nilpotent source compression.

These checks verify finite identities, not the Noetherian maximal-submodule
argument or any universal ring hypothesis.
"""

from fractions import Fraction
from math import comb, factorial

import sympy as sp


Q = Fraction
ZERO = (0, 0, 0, 0)
ONE = {ZERO: Q(1)}
S = {(1, 0, 0, 0): Q(1)}
P = {(0, 1, 0, 0): Q(1)}
X = {(0, 0, 1, 0): Q(1)}
D = {(0, 0, 0, 1): Q(1)}


def clean(a):
    return {m: Q(c) for m, c in a.items() if c}


def add(*terms):
    out = {}
    for term in terms:
        for m, c in term.items():
            out[m] = out.get(m, Q(0)) + c
    return clean(out)


def scale(a, c):
    return clean({m: v * Q(c) for m, v in a.items()})


def multiply(a, b):
    """PBW order s^i p^j x^k d^l; [p,s]=[d,x]=1."""
    out = {}
    for (i, j, k, l), u in a.items():
        for (a0, b0, c0, d0), v in b.items():
            for r in range(min(j, a0) + 1):
                first = comb(j, r) * factorial(a0) // factorial(a0 - r)
                for t in range(min(l, c0) + 1):
                    second = comb(l, t) * factorial(c0) // factorial(c0 - t)
                    monomial = (i + a0 - r, j + b0 - r,
                                k + c0 - t, l + d0 - t)
                    out[monomial] = out.get(monomial, Q(0)) + u * v * first * second
    return clean(out)


def power(a, n):
    out = ONE
    for _ in range(n):
        out = multiply(out, a)
    return out


def residue(a):
    """Image in the right module A_2(Q)/s A_2(Q)."""
    return {m: c for m, c in a.items() if m[0] == 0}


def action(m, a):
    return residue(multiply(m, a))


def polynomial_at(poly, variable, a):
    out = {}
    for c in sp.Poly(poly, variable).all_coeffs():
        rational = Q(int(sp.numer(c)), int(sp.denom(c)))
        out = add(multiply(out, a), scale(ONE, rational))
    return out


def power_bezout(j, k):
    """Return a,b with 1=a s^k+s^j b, preserving both sides."""
    e = sp.symbols("e")
    left = sp.prod(e - i for i in range(j))
    right = sp.prod(e + i for i in range(1, k + 1))
    u, v, gcd = sp.gcdex(left, right, e)
    assert gcd == 1
    e_operator = multiply(S, P)
    a = multiply(polynomial_at(v, e, e_operator), power(P, k))
    b = multiply(power(P, j), polynomial_at(u, e, e_operator))
    assert add(multiply(a, power(S, k)), multiply(power(S, j), b)) == ONE
    return a, b


def check_power_recovery():
    for j in range(1, 5):
        for k in range(1, 5):
            power_bezout(j, k)

    inner_e = multiply(X, D)
    f = add(ONE, inner_e, multiply(P, add(X, D)),
            multiply(power(P, 2), multiply(D, X)))
    g = add(X, multiply(P, D), multiply(power(P, 2), add(ONE, inner_e)))
    j = k = 3
    a, _ = power_bezout(j, k)
    assert action(f, power(S, k)) == {}
    assert action(g, power(S, j)) == {}
    y = action(g, a)
    z = add(f, y)
    assert action(z, power(S, k)) == g
    recover_first = add(ONE, scale(multiply(power(S, k), a), -1))
    assert action(z, recover_first) == f
    wrong_order = add(ONE, scale(multiply(a, power(S, k)), -1))
    assert action(z, wrong_order) != f
    print("PASS: 16 ordered power-Bezout identities and both generator recoveries")


def check_marked_source():
    inner_e = multiply(X, D)
    tail = add(inner_e, S)
    assert multiply(S, tail) == multiply(tail, S)
    offset = add(ONE, inner_e, multiply(P, add(X, D)),
                 multiply(power(P, 2), multiply(D, X)))
    h = power(P, 5)
    source = add(offset, multiply(h, tail))
    recovery = scale(multiply(power(S, 4),
                              add(ONE, scale(multiply(S, P), -1))), Q(1, 120))
    product = multiply(source, recovery)
    assert residue(product) == ONE

    remainder = add(ONE, scale(product, -1))
    assert all(m[0] >= 1 for m in remainder)
    u = {(i - 1, j, k, l): c for (i, j, k, l), c in remainder.items()}
    assert add(multiply(S, u), product) == ONE

    wrong = scale(multiply(power(S, 4),
                          add(ONE, scale(multiply(P, S), -1))), Q(1, 120))
    assert residue(multiply(source, wrong)) != ONE
    print("PASS: marked commuting-tail certificate with mixed Weyl offset; reversed order rejected")


def mm(a, b, p):
    n = len(a)
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(n)) % p
                       for j in range(n)) for i in range(n))


def ma(a, b, p):
    return tuple(tuple((x + y) % p for x, y in zip(row, other))
                 for row, other in zip(a, b))


def mn(a, p):
    return tuple(tuple(-x % p for x in row) for row in a)


def mp(a, n, p):
    d = len(a)
    out = tuple(tuple(int(i == j) for j in range(d)) for i in range(d))
    for _ in range(n):
        out = mm(out, a, p)
    return out


def commutator(a, b, p):
    return ma(mm(a, b, p), mn(mm(b, a, p), p), p)


def check_characteristic_p():
    s = ((0, 1, 1, 0), (0, 0, 1, 1), (0, 0, 0, 1), (0, 0, 0, 0))
    r = ((1, 2, 0, 1), (1, 0, 1, 2), (0, 1, 2, 1), (2, 1, 1, 0))
    for p in (2, 3, 5):
        for exponent in (p, p * p):
            delta = tuple(tuple(x % p for x in row) for row in r)
            for _ in range(exponent):
                delta = commutator(s, delta, p)
            assert delta == commutator(mp(s, exponent, p), r, p)
    print("PASS: characteristic-p iterated commutator identity for p=2,3,5")


def check_additive_hypothesis():
    e12 = ((0, 1), (0, 0))
    e21 = ((0, 0), (1, 0))
    identity = ((1, 0), (0, 1))
    assert ma(mm(e21, e12, 2), mm(e12, e21, 2), 2) == identity
    matrices = [((a, b), (c, d)) for a in (0, 1) for b in (0, 1)
                for c in (0, 1) for d in (0, 1)]
    subgroup = {ma(mm(a, e12, 2), mm(e12, b, 2), 2)
                for a in matrices for b in matrices}
    assert identity in subgroup and e21 not in subgroup
    assert len(subgroup) == 8 < len(matrices)
    print("PASS: 1 lies in Rs+sR in M2(F2), but the additive subgroup is proper")


if __name__ == "__main__":
    assert add(multiply(P, S), scale(multiply(S, P), -1)) == ONE
    assert add(multiply(D, X), scale(multiply(X, D), -1)) == ONE
    check_power_recovery()
    check_marked_source()
    check_characteristic_p()
    check_additive_hypothesis()
