#!/usr/bin/env python3
"""Ore identities for the two-chart anchor and its complementary denominators."""
from pathlib import Path
from runpy import run_path

normal_form = run_path(str(Path(__file__).with_name("lane_W16_check_lemma1.py")))
Ring = normal_form["Ring"]
alpha = normal_form["alpha_pow"]
one = normal_form["ONE"]
wpow = normal_form["wpow"]


def power(ring, value, degree):
    result = one
    for _ in range(degree):
        result = ring.mul(result, value)
    return result


def main():
    u2 = {(0, 0, 0, 1, 0, 0): 1}
    u1z = {(0, 0, 1, 0, 1, 0): 1}
    z = {(0, 0, 0, 0, 1, 0): 1}
    zinv = {(0, 0, 0, 0, -1, 0): 1}
    for p in (2, 3, 5):
        ring = Ring(p)
        a, b = ring.add(one, u1z), ring.add(one, u2)
        d = ring.add(a, ring.mul(wpow(1), b))
        assert ring.mul(d, wpow(-1)) == ring.add(ring.mul(wpow(-1), alpha(1, a)), alpha(1, b))

        # alpha^(-1)(a) accepts a horizontal denominator on the right through its z term.
        bminus = ring.mul(zinv, ring.mul(b, z))
        bplus = ring.mul(z, ring.mul(b, zinv))
        s = ring.mul(b, bminus)
        shifted_u1z = alpha(-1, u1z)
        r = ring.add(bminus, ring.mul(bplus, shifted_u1z))
        assert ring.mul(alpha(-1, a), s) == ring.mul(b, r)
        positive_denominator = ring.mul(alpha(-1, b), s)
        # d w s - d r = w^2 positive_denominator - a r.
        assert ring.add(ring.mul(d, ring.mul(wpow(1), s)), ring.scale(-1, ring.mul(d, r))) == ring.add(
            ring.mul(wpow(2), positive_denominator), ring.scale(-1, ring.mul(a, r))
        )

        for q in (1, p, p * p):
            first = alpha(2, power(ring, b, q))
            second = alpha(-3, power(ring, a, q))
            commutator = ring.add(ring.mul(first, second), ring.scale(-1, ring.mul(second, first)))
            assert len(commutator) == 2
            # Equal group exponents except in K: a nonzero scalar times a monomial unit.
            assert len({term[2:] for term in commutator}) == 1
            assert len({term[:2] for term in commutator}) == 2
    print("PASS: both shift orders, two forward shifts, and nine complementary right ideals")


if __name__ == "__main__":
    main()
