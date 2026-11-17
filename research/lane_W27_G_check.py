#!/usr/bin/env python3
"""Two chart actions, exact block minors, and a one-sided Ore certificate in R_P."""
from pathlib import Path
from runpy import run_path

import sympy as sp

normal = run_path(str(Path(__file__).with_name("lane_W16_check_lemma1.py")))
Ring = normal["Ring"]
group_product = normal["gmul"]
matrix_power = normal["Pn"]
one = normal["ONE"]


def word(u=(0, 0), z=0, w=0):
    return (0, 0, *u, z, w)


def inverse(g):
    m1, m2, x1, x2, l, n = g
    x = matrix_power(-n, (-x1, -x2))
    m = matrix_power(-n, (-m1 + l * x1, -m2 + l * x2))
    result = (*m, *x, -l, -n)
    assert group_product(g, result) == word()
    return result


def evaluate(term):
    values = (sp.Integer(2), sp.Integer(3), sp.Integer(5), sp.Integer(7), sp.Integer(11))
    assert term[-1] == 0
    return sp.prod(x**j for x, j in zip(values, term[:-1]))


def check_rows(groups, v, chart):
    k = groups[0][-1]
    nodes = []
    for g in groups:
        assert g[-1] == k
        transformed = group_product(group_product(inverse(g), v), g)
        if chart == "u":
            expected = (*matrix_power(-k, (-g[-2], 0)), *matrix_power(-k, (1, 0)), 0, 0)
        else:
            expected = (*matrix_power(-k, g[2:4]), 0, 0, 1, 0)
        assert transformed == expected
        nodes.append(evaluate(transformed))
    block = sp.Matrix([[node**i for i in range(len(nodes))] for node in nodes])
    determinant = sp.prod(y - x for j, y in enumerate(nodes) for x in nodes[:j])
    assert determinant and block.det() == determinant
    return block


def main():
    for chart in ("u", "z"):
        blocks = []
        for k in (-1, 2):
            if chart == "u":
                group = [word(z=j, w=k) for j in (-2, 0, 3)]
                v = word(u=(1, 0))
            else:
                group = [word(u=a, w=k) for a in ((0, 0), (1, -1), (2, 1))]
                v = word(z=1)
            blocks.append(check_rows(group, v, chart))
        assert sp.diag(*blocks).rank() == 6

    u1, u2, z = {word(u=(1, 0)): 1}, {word(u=(0, 1)): 1}, {word(z=1): 1}
    mu2inv = {(0, -1, 0, 0, 0, 0): 1}
    for p in (2, 3, 5):
        ring = Ring(p)
        a = ring.add(one, u2)
        b = ring.add(one, ring.mul(ring.add(one, u1), z))
        theta_inverse_a = ring.add(one, ring.mul(mu2inv, u2))
        correction = ring.add(mu2inv, ring.mul(ring.add(one, u1), z))
        certificate = ring.add(ring.mul(b, theta_inverse_a), ring.scale(-1, ring.mul(a, correction)))
        assert certificate == ring.add(one, ring.scale(-1, mu2inv))
    print("PASS: both six-row chart matrices and one-unit-end coefficient certificates at p=2,3,5")


if __name__ == "__main__":
    main()
