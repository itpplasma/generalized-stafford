#!/usr/bin/env python3
"""Exact right operators on Q[x]/(x^2+1)[y] for the transverse coefficient."""

import sympy as sp

y = sp.Symbol("y")
i = sp.I


def right_x(poly):
    return sp.expand(i * poly + sp.diff(poly, y))


def right_d(poly):
    return sp.expand(right_x(right_x(poly)) + poly)


def right_inverse(poly):
    # With b=-x/2 the error 1-b(2x) is d, which lowers the degree.
    term = -right_x(poly) / 2
    result = sp.Integer(0)
    while term != 0:
        result += term
        term = right_d(term)
    return sp.expand(result)


def right_v(poly):
    return sp.expand(y * right_inverse(poly))


def euler(poly):
    return right_v(right_d(poly))


def project(poly, keep, degrees):
    result = sp.Integer(0)
    for target in keep:
        component = poly
        for degree in sorted(degrees - {target}):
            component = sp.expand((euler(component) - degree * component) / (target - degree))
        result += component
    return sp.expand(result)


if __name__ == "__main__":
    coordinates = [sp.Integer(1)]
    for j in range(1, 7):
        coordinates.append(right_v(coordinates[-1]))
        vj = coordinates[j]
        assert sp.expand(2 * right_x(right_inverse(vj)) - vj) == 0
        assert sp.expand(right_d(vj) - j * coordinates[j - 1]) == 0
        assert sp.expand(euler(vj) - j * vj) == 0
        assert sp.Poly(vj, y).LC() == (1 / (2 * i))**j
    old = coordinates[1] + (2 + i) * coordinates[4]
    correction = coordinates[2] - coordinates[5]
    total = sp.expand(old + correction)
    assert sp.expand(project(total, {1, 4}, {1, 2, 4, 5}) - old) == 0
    assert sp.expand(project(total, {2, 5}, {1, 2, 4, 5}) - correction) == 0
    print("PASS: quadratic separant inverse and signed right Euler action through degree six, both disjoint projections recovered")
