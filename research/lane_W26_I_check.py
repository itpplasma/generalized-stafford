#!/usr/bin/env python3
"""Exact right-action check for the common annihilator in W26-I, equations (1)–(2).

Coefficients are Laurent polynomials in s and r over F_2. The automorphism
alpha sends s to sr and fixes r and z. Its inverse acts on right multiplication
by w. On the orbit module, z acts at position i as a_i = s r^(-i).
"""
from itertools import combinations


def monomial(s_power, r_power):
    return frozenset({(s_power, r_power)})


def multiply(left, right):
    result = set()
    for j, k in left:
        for m, n in right:
            result.symmetric_difference_update({(j + m, k + n)})
    return frozenset(result)


def twist(value, power):
    return frozenset((j, k + power * j) for j, k in value)


def at_z(position):
    return monomial(1, -position)


def annihilator_at(position):
    z = at_z(position)
    return multiply(z ^ at_z(0), z ^ at_z(1))


def plus(left, right):
    vector = dict(left)
    for position, entry in right.items():
        total = vector.get(position, frozenset()) ^ entry
        if total:
            vector[position] = total
        else:
            vector.pop(position, None)
    return vector


def times_w(vector):
    return {i + 1: twist(entry, -1) for i, entry in vector.items()}


def times_diagonal(vector, evaluate):
    result = {}
    for i, entry in vector.items():
        value = multiply(entry, evaluate(i))
        if value:
            result[i] = value
    return result


def times_tail(vector):
    return plus(vector, times_w(vector))


def main():
    one = monomial(0, 0)
    h = {0: one}
    k = {2: one}
    g = times_tail(k)
    m = times_diagonal(g, annihilator_at)
    assert set(m) == {2, 3}
    assert twist(at_z(0), -1) == at_z(1)
    assert times_diagonal(times_w(h), at_z) == times_w(times_diagonal(h, at_z))
    basis = [one, at_z(0), monomial(-1, 2), monomial(2, -3)]
    for size in range(len(basis) + 1):
        for subset in combinations(basis, size):
            c = frozenset().union(*subset)
            hc = times_diagonal(h, lambda i: c)
            hct = times_tail(hc)
            assert hct == ({0: c, 1: twist(c, -1)} if c else {})
            # w c = alpha(c) w on the right.
            assert times_diagonal(times_w(h), lambda i: c) == times_w(
                times_diagonal(h, lambda i: twist(c, 1))
            )
            assert times_diagonal(hct, annihilator_at) == {}
            assert times_diagonal(plus(hct, g), annihilator_at) == m
    assert times_tail(times_diagonal(h, lambda i: at_z(0))) != times_diagonal(
        times_tail(h), lambda i: at_z(0)
    )
    print("PASS: skew right action and fixed nonzero product for all 16 coefficients")


if __name__ == "__main__":
    main()
