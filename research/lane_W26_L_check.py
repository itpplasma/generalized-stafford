#!/usr/bin/env python3
"""Exact one-sided reductions for mixed anchors in the finite-centre ring R_P."""
from pathlib import Path
from runpy import run_path

normal_form = run_path(str(Path(__file__).with_name("lane_W16_check_lemma1.py")))
Ring = normal_form["Ring"]
coefficients = normal_form["left_coeffs"]
wpow = normal_form["wpow"]
one = normal_form["ONE"]


def reduce_into_lattice(ring, d, width, direction, value):
    cofactor = {}
    residual = value
    while residual:
        coeffs = coefficients(residual)
        assert min(direction * n for n in coeffs) >= 0
        degree = max(direction * n for n in coeffs)
        if degree < width:
            break
        correction = ring.mul(wpow(direction * (degree - width)), coeffs[direction * degree])
        cofactor = ring.add(cofactor, correction)
        residual = ring.add(residual, ring.scale(-1, ring.mul(d, correction)))
    assert ring.add(ring.mul(d, cofactor), residual) == value
    return residual


def main():
    u = {(0, 0, 1, 0, 0, 0): 1}
    z = {(0, 0, 0, 0, 1, 0): 1}
    c = {(1, 0, 0, 0, 0, 0): 1}
    for p in (2, 3):
        ring = Ring(p)
        for direction in (-1, 1):
            w = wpow(direction)
            d = ring.add(wpow(2 * direction), ring.mul(w, ring.add(z, u)), one, ring.mul(u, z))
            value = ring.add(ring.mul(wpow(-2 * direction), u), z, ring.mul(w, c))
            for q in range(2, 7):
                shifted = ring.mul(value, wpow(q * direction))
                reduced = reduce_into_lattice(ring, d, 2, direction, shifted)
                assert reduced and set(coefficients(reduced)).issubset({0, direction})

            # For the binomial, the commutator is a nonzero homogeneous unit over K.
            d = ring.add(wpow(2 * direction), one, ring.mul(u, z))
            commutator = ring.add(ring.mul(d, c), ring.scale(-1, ring.mul(c, d)))
            coeffs = coefficients(commutator)
            assert set(coeffs) == {2 * direction}
            assert len(coeffs[2 * direction]) == 2
            assert all(term[2:] == (0, 0, 0, 0) for term in coeffs[2 * direction])
    print("PASS: width-two noncommutative reductions in both directions at p=2,3")


if __name__ == "__main__":
    main()
