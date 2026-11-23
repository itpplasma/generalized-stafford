#!/usr/bin/env python3
"""Exact finite controls for affine recovery, not a universal proof.

The main model is R=(product_{s<r} M_r(F_q)) x F_q, with M one copy
of each simple row module.  In block s, u_j=e_j for j!=s and u_s=0;
all u_j have zero last component.  The block of b is E_ss, with last
component 1.  The vector y has e_1 in block 0, zero in the other matrix
blocks, and last component 1.  Thus yb is nonzero, every u_j b=0,
and each source u_j and y is nongenerating.  U=M^r/uR has multiplicity
one at each type of V=M/(yb)R, plus r copies of the omitted last type.
"""

from fractions import Fraction
from itertools import product
import json


def rank_mod(rows, prime):
    a = [list(row) for row in rows]
    rank = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(rank, len(a)) if a[i][col] % prime), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, prime)
        a[rank] = [(v * inv) % prime for v in a[rank]]
        for i in range(len(a)):
            if i != rank:
                c = a[i][col]
                a[i] = [(v - c * w) % prime for v, w in zip(a[i], a[rank])]
        rank += 1
    return rank


def several_types(q, r):
    units = [tuple(int(i == j) for j in range(r)) for i in range(r)]
    zero = (0,) * r
    u = [[zero if j == s else units[j] for s in range(r)] for j in range(r)]
    y = [units[1] if s == 0 else zero for s in range(r)]
    for j in range(r):
        assert all(u[j][s][s] == 0 for s in range(r))
        assert not all(any(block) for block in u[j])
    assert all(y[s][s] == 0 for s in range(r))
    assert not all(any(block) for block in y)
    e = [r - rank_mod([u[j][s] for j in range(r)], q) for s in range(r)]
    assert e == [1] * r
    bad_by_type = [0] * r
    bad_union = 0
    images = [set() for _ in range(r)]
    for coeff in product(range(q), repeat=r):
        z = [tuple((y[s][c] + sum(coeff[j] * u[j][s][c] for j in range(r))) % q
                   for c in range(r)) for s in range(r)]
        # z has last component 1; its b-value is precisely yb in every block.
        assert all(z[s][s] == 0 for s in range(r))
        for s in range(r):
            images[s].add(tuple((z[s][c] - y[s][c]) % q for c in range(r)))
            bad_by_type[s] += not any(z[s])
        bad_union += not all(any(block) for block in z)
        if not any(z[0]):
            assert coeff[1] == q - 1  # Checks the minus sign in the affine fiber.
    assert all(len(im) == q ** (r - 1) for im in images)
    assert bad_by_type == [q] * r
    assert bad_union == 1 + r * (q - 1)
    bound = Fraction(r, q ** (r - 1))
    assert Fraction(bad_union, q ** r) <= bound < 1
    return {"q": q, "r": r, "parameters": q ** r,
            "generators": q ** r - bad_union,
            "bad_fraction": str(Fraction(bad_union, q ** r)),
            "union_bound": str(bound), "overlapping_multiplicity": max(e)}


def repeated_type(schur_size):
    # R=M_2(D), M=S^2, u1=(e1,0), u2=(0,e2), y=b=0, k=F_2.
    # D is F_2 or F_4; values 0..3 encode F_4 with w^2+w+1=0.
    lines = [(1, a) for a in range(schur_size)] + [(0, 1)]
    counts = [0] * len(lines)
    bad = 0
    for a, c in product(range(2), repeat=2):
        failures = []
        for i, (h0, h1) in enumerate(lines):
            value = (h0 if a else 0, h1 if c else 0)
            fails = value == (0, 0)
            counts[i] += fails
            failures.append(fails)
        assert any(failures) == (a == 0 or c == 0)
        bad += any(failures)
    expected = [2 if h0 == 0 or h1 == 0 else 1 for h0, h1 in lines]
    assert counts == expected
    assert bad == 3
    return {"Schur_size": schur_size, "parameters": 4,
            "projective_tests": len(lines), "bad_fraction": "3/4",
            "exact_union_bound": str(Fraction(sum(counts), 4))}


def main():
    controls = [several_types(2, 4), several_types(3, 3)]
    repeated = [repeated_type(2), repeated_type(4)]
    # k=F_2, R=M=F_4, u=(1,w), y=b=0. D-rank=1, k-rank=2.
    image = {a ^ (2 if c else 0) for a, c in product(range(2), repeat=2)}
    assert image == {0, 1, 2, 3}
    assert Fraction(1, len(image)) <= Fraction(1, 2)
    print(json.dumps({"affine_controls": controls,
                      "repeated_type_controls": repeated,
                      "F4_rank_control": {"parameters": 4, "D_rank": 1,
                                           "k_rank": 2, "bad_fraction": "1/4"},
                      "total_parameter_checks": sum(c["parameters"] for c in controls) + 12,
                      "scope": "finite algebra controls only"}, indent=2))


if __name__ == "__main__":
    main()
