#!/usr/bin/env python3
"""Exact finite PBW checks for the affine ordinal-length note.

The normal order is x1^a1 x2^a2 p1^b1 p2^b2, with [pi,xj]=delta_ij.
This checks the displayed identities only, not the universal theorem.
No external dependencies, floating point, or commutative simplification.
"""

from itertools import product
from math import comb, factorial
import json


ZERO_MONOMIAL = (0, 0, 0, 0)
ONE = {ZERO_MONOMIAL: 1}


def clean(p):
    return {m: c for m, c in p.items() if c}


def add(*polynomials):
    out = {}
    for p in polynomials:
        for m, c in p.items():
            out[m] = out.get(m, 0) + c
    return clean(out)


def scale(c, p):
    return clean({m: c * v for m, v in p.items()})


def mul(p, q):
    out = {}
    for (a1, a2, b1, b2), left in p.items():
        for (c1, c2, e1, e2), right in q.items():
            for k1 in range(min(b1, c1) + 1):
                for k2 in range(min(b2, c2) + 1):
                    coefficient = left * right
                    coefficient *= comb(b1, k1) * factorial(c1) // factorial(c1 - k1)
                    coefficient *= comb(b2, k2) * factorial(c2) // factorial(c2 - k2)
                    m = (a1 + c1 - k1, a2 + c2 - k2,
                         b1 + e1 - k1, b2 + e2 - k2)
                    out[m] = out.get(m, 0) + coefficient
    return clean(out)


def generator(index):
    m = [0, 0, 0, 0]
    m[index] = 1
    return {tuple(m): 1}


def mod_x1(p):
    """PBW remainder modulo the right ideal x1 R."""
    return {m: c for m, c in p.items() if m[0] == 0}


def mod_x1_x2(p):
    """PBW remainder modulo the right ideal x1 R+x2 R."""
    return {m: c for m, c in p.items() if m[0] == m[1] == 0}


def main():
    generators = [generator(i) for i in range(4)]
    x1, x2, p1, p2 = generators
    relations_checked = 0
    for i in range(2):
        for j in range(2):
            commutator = add(mul(generators[i + 2], generators[j]),
                             scale(-1, mul(generators[j], generators[i + 2])))
            assert commutator == (ONE if i == j else {})
            relations_checked += 1
    assert mul(x1, x2) == mul(x2, x1)
    assert mul(p1, p2) == mul(p2, p1)
    relations_checked += 2

    # Low-degree internal controls on the multiplication implementation.
    for g, h, k in product(generators, repeat=3):
        assert mul(mul(g, h), k) == mul(g, mul(h, k))

    d = x1
    h_bad = mul(p1, x2)
    h_good = p1
    u_good = scale(-1, p1)
    hd = mul(h_bad, d)

    # Ordered rewrite used for the proper full-length image.
    assert hd == add(mul(mul(x1, p1), x2), x2)
    assert mod_x1(hd) == x2
    assert add(hd, scale(-1, mul(x1, mul(p1, x2)))) == x2

    # The same anchor has a genuine exact scalar solution.
    assert add(mul(d, u_good), mul(h_good, d)) == ONE

    # The displayed proper-ideal generators have zero PBW remainder;
    # the constant has nonzero remainder. The arbitrary-expression claim
    # is the PBW basis argument in the written note, not a finite search.
    assert mod_x1_x2(d) == {}
    assert mod_x1_x2(hd) == {}
    assert mod_x1_x2(ONE) == ONE

    negative_controls = {
        "commuting_p1_past_x1": mul(p1, x1) != mul(x1, p1),
        "reversing_Hd_to_dH": mod_x1(mul(d, h_bad)) != x2,
        "wrong_order_bezout": add(mul(d, u_good), mul(d, h_good)) != ONE,
        "claiming_bad_H_with_good_UV": add(mul(d, u_good), hd) != ONE,
    }
    assert all(negative_controls.values())
    print(json.dumps({
        "status": "passed",
        "arithmetic": "exact integer coefficients in PBW normal form",
        "relations_checked": relations_checked,
        "generator_associativity_checks": 4 ** 3,
        "displayed_identities": "verified",
        "negative_controls_rejected": list(negative_controls),
        "scope": "finite displayed identities only; not a universal proof",
    }, indent=2))


if __name__ == "__main__":
    main()
