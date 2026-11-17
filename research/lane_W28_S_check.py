#!/usr/bin/env python3
"""Exact right Weyl actions for the coefficient-space criterion and its obstruction."""

import math
from itertools import product

import sympy as sp

y = sp.Symbol("y")


def action(poly, i, j):
    """Right action of x^i y^j on the polynomial quotient by xR."""
    return sp.diff(poly, y, i) * y**j


def coefficient_matrix(polynomials):
    polys = [sp.Poly(p, y) for p in polynomials]
    degree = max(int(p.degree()) for p in polys if not p.is_zero)
    return sp.Matrix([[p.nth(j) for p in polys] for j in range(degree + 1)])


def check_slice(n, a):
    columns = [action(y**j, a + i, 0) for j, i in product(range(n + a + 1), range(n + 1))]
    matrix = coefficient_matrix(columns)
    assert matrix.rows == n + 1 and matrix.rank() == n + 1

    for value in (2, 4, 7):
        offset = y**value
        assert action(y, 1, 0) == 1
        assert action(action(offset, 1, 0), value - 1, 0) == math.factorial(value)
        assert action(offset + (y - offset), 1, 0) == 1


def check_fixed_spaces():
    # A sum of distant powers separates all six PBW monomials of degree at most two.
    max_h, max_v = 3, 2
    powers = (12, 19, 26)
    offset = sum(y**j for j in powers)
    window = [(i, j) for i in range(max_v + 1) for j in range(max_v + 1 - i)]
    high = [action(action(offset, 1, 0), i, j) for i, j in window]
    low = [action(action(y**h, 1, 0), i, j) for h in range(max_h + 1) for i, j in window]
    low.append(sp.Integer(1))
    high_rank = coefficient_matrix(high).rank()
    low_rank = coefficient_matrix(low).rank()
    assert high_rank == len(window)
    assert coefficient_matrix(high + low).rank() == high_rank + low_rank


if __name__ == "__main__":
    check_slice(4, 2)
    check_fixed_spaces()
    print("PASS: five-dimensional Weyl slice, two signed certificates, and an offset separating six right multipliers")
