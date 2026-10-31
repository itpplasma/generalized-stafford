#!/usr/bin/env python3
"""Exact witnesses for the polynomial-matrix branch.

Standard library only. This checks ordered PBW certificates, the failure of
noncommutative coefficient content, the sharp matrix-capacity witnesses, and
the finite-characteristic Weyl representation. It does not prove the Azumaya
theorem, the primitive-polynomial theorem, or a novelty claim.
"""
from __future__ import annotations

from fractions import Fraction

from check_relative_full_ore import PBW, power_certificate


def multiply(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def add(a, b):
    return [[x + y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def eye(n, one=1, zero=0):
    return [[one if i == j else zero for j in range(n)] for i in range(n)]


def matrix_unit(n, i, j):
    a = [[0 for _ in range(n)] for _ in range(n)]
    a[i][j] = 1
    return a


def scalar_right(a, u):
    return [[x * u for x in row] for row in a]


def scalar_left(u, a):
    return [[u * x for x in row] for row in a]


def require_equal(a, b, label):
    if a != b:
        raise AssertionError(label)
    print("PASS:", label)


def main():
    ring = PBW(1, 0)
    t, p = ring.variable("x", 0), ring.variable("p", 0)
    zero, one = ring.scalar(0), ring.scalar(1)
    ident = eye(2, one, zero)
    nil = [[zero, zero], [zero, zero]]

    # A noncommuting matrix polynomial with primitive determinant t^2.
    b = [[t, one], [zero, t]]
    adj = [[t, -one], [zero, t]]
    q = t**2
    require_equal(multiply(b, adj), scalar_left(q, ident), "b adj(b)=t^2 I")
    require_equal(multiply(adj, b), scalar_left(q, ident), "adj(b) b=t^2 I")
    source, scalar_u, scalar_v = power_certificate(t, p, 2)
    u, v = scalar_right(adj, scalar_u), scalar_right(adj, scalar_v)
    value = add(multiply(b, u), scalar_left(source, multiply(b, v)))
    require_equal(value, ident, "I=b U+p^2 b V in the displayed order")
    wrong = add(multiply(b, u), scalar_left(source, multiply(b, scalar_left(scalar_v, adj))))
    if wrong == ident:
        raise AssertionError("Reversed cofactor order was not detected")
    print("PASS: reversing the adjugate/cofactor order is rejected")

    e11, e21, e12, e22 = (matrix_unit(2, i, j)
                          for i, j in [(0, 0), (1, 0), (0, 1), (1, 1)])
    require_equal(add(multiply(e11, e11), multiply(e21, e12)), eye(2),
                  "right-unimodular coefficient witness")
    bad_anchor = [[one, zero], [t, zero]]
    require_equal(multiply(bad_anchor, e22), nil, "right-unimodular coefficients do not imply regularity")
    lower = [[one, zero], [-t, one]]
    require_equal(multiply(lower, bad_anchor), e11, "bad anchor has exact rank-one normal form")

    # The displayed maps identify (e_ss R)^s with R, and hence prove sharpness
    # at every multiple ms. Their matrix-unit identities work over any ring.
    for s in [2, 3, 5]:
        es = matrix_unit(s, s - 1, s - 1)
        a = [matrix_unit(s, i, s - 1) for i in range(s)]
        c = [matrix_unit(s, s - 1, i) for i in range(s)]
        total = [[0 for _ in range(s)] for _ in range(s)]
        for i in range(s):
            total = add(total, multiply(a[i], c[i]))
            for j in range(s):
                expected = es if i == j else [[0] * s for _ in range(s)]
                if multiply(c[i], a[j]) != expected:
                    raise AssertionError(("corner inverse", s, i, j))
        require_equal(total, eye(s), f"{s} copies of the rank-one corner module give R")
        for m in [1, 2, 4]:
            if Fraction(m * s + 1, s) <= m:
                raise AssertionError(("capacity", s, m))
    print("PASS: ms+1 exceeds m-generator matrix capacity in every checked sharp case")

    # Ordinary Weyl matrices exist in characteristic dividing m.
    for m in [2, 3, 4, 5, 6]:
        tmat = [[0 for _ in range(m)] for _ in range(m)]
        dmat = [[0 for _ in range(m)] for _ in range(m)]
        for j in range(m - 1):
            tmat[j + 1][j] = 1
            dmat[j][j + 1] = j + 1
        dt, td = multiply(dmat, tmat), multiply(tmat, dmat)
        comm = [[(dt[i][j] - td[i][j]) % m for j in range(m)] for i in range(m)]
        require_equal(comm, eye(m), f"[D,T]=I over Z/{m}Z on truncated polynomials")
        if [[dt[i][j] - td[i][j] for j in range(m)] for i in range(m)] == eye(m):
            raise AssertionError("Characteristic-zero negative control failed")
    print("PASS: the same finite matrices fail the Weyl identity in characteristic zero")
    print("Finite exact witnesses only; universal conclusions use the written proofs.")


if __name__ == "__main__":
    main()
