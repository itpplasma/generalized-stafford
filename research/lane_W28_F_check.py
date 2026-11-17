#!/usr/bin/env python3
"""Exact Weyl certificates at three distinct simple summands and two isomorphic ones."""

import sympy as sp

x, y = sp.symbols("x y")


def right_polynomial(poly, operator, point):
    total = sp.Integer(0)
    derivative = poly
    # The right action is the Taylor expansion of the operator at point.
    for j in range(sp.degree(operator, x) + 1):
        coefficient = sp.diff(operator, x, j).subs(x, point) / sp.factorial(j)
        total += coefficient * derivative
        derivative = sp.diff(derivative, y)
    return sp.expand(total)


def check_distinct():
    points = (0, 1, 2)
    d = x * (x - 1) * (x - 2)
    for survivor in range(4):
        losses = [j for j in range(4) if j != survivor]
        coefficient = sp.interpolate(list(zip(points, losses)), x)
        offset = -coefficient * y
        for j, c in zip(losses, points):
            assert right_polynomial(offset.subs(x, c) + j * y, d, c) == 0
        residues = [right_polynomial(offset.subs(x, c) + survivor * y, d, c) for c in points]
        assert all(residue != 0 for residue in residues)
        witness = sp.interpolate([(c, 1 / residue) for c, residue in zip(points, residues)], x)
        assert all(right_polynomial(residue, witness, c) == 1 for c, residue in zip(points, residues))


def lift_pair(first, second):
    # For d=x², e maps to (1,y), and e(F(y)+xG(y))=(F,yF+G).
    f = sp.integrate(sp.integrate(first, y), y)
    g = sp.integrate(sp.integrate(second, y), y) - y * f
    return f, sp.expand(g)


def after_anchor(f, g):
    return sp.diff(f, y, 2).expand(), sp.diff(y * f + g, y, 2).expand()


def check_repeated():
    offset = lift_pair(-1, -y**3)
    candidates = [lift_pair(y ** (2 * j), y ** (2 * j + 1)) for j in range(3)]
    images = [after_anchor(offset[0] + h[0], offset[1] + h[1]) for h in candidates]
    assert images[0][0] == images[1][1] == 0
    p, q = images[2]
    assert (p, q) == (y**4 - 1, y**5 - y**3)
    # V=x^4/24 - x^5 y/30 sends the surviving pair to e.
    assert [sp.diff(v, y, 4) / 24 - sp.diff(v, y, 5) * y / 30 for v in (p, q)] == [1, y]


def check_finite_quotients():
    z = sp.Symbol("z")
    multiplier = sp.Poly(z**5 + z**3 + z**2, z, modulus=2)
    places = (z + 1, z**2 + z + 1, z**3 + z + 1)
    residues = [multiplier.rem(sp.Poly(place, z, modulus=2)).as_expr() for place in places]
    assert residues == [1, 1, 0]


if __name__ == "__main__":
    check_distinct()
    check_repeated()
    check_finite_quotients()
    print("PASS: three distinct simples, two isomorphic simples, and a nongenerator passing two specified places")
