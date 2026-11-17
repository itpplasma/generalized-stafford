#!/usr/bin/env python3
"""Thin source rectangles, signed row actions and a coordinate in the mixed image."""

from itertools import product
from pathlib import Path
from random import Random
from runpy import run_path

here = Path(__file__).parent
normal = run_path(str(here / "lane_W16_check_lemma1.py"))
rank = run_path(str(here / "lane_W22_F_check.py"))["rank"]
power = normal["Pn"]
prime = 1009
ring = normal["Ring"](prime)
one = normal["ONE"]


def word(mu=(0, 0), u=(0, 0), z=0, w=0):
    return {(*mu, *u, z, w): 1}


def support(element):
    return {term[-2:] for term in element}


def coefficient(term):
    m, n, a, b, j, k = term
    exponents = (*power(-k, (m - j * a, n - j * b)), *power(-k, (a, b)))
    value = 1
    for base, exponent in zip((2, 3, 5, 7), exponents):
        value = value * pow(base, exponent, prime) % prime
    return value


def column(element, degree, row_number):
    j, k = degree
    vector = [0] * len(row_number)
    for term, scalar in ring.mul(element, word(z=j, w=k)).items():
        i = row_number[term[-2:]]
        vector[i] = (vector[i] + scalar * coefficient(term)) % prime
    return vector


def check(offset_degree):
    u1, u2, z, w = word(u=(1, 0)), word(u=(0, 1)), word(z=1), word(w=1)
    low = ring.add(one, u1, ring.mul(z, ring.add(one, word(mu=(0, 1), u=(1, 0)))))
    high = ring.add(one, u2, ring.mul(z, ring.add(one, word(mu=(1, 0), u=(0, 1)))))
    d = ring.add(low, ring.mul(w, high))
    t = ring.add(one, ring.mul(z, u1))
    offset = ring.add(word(u=(0, 1)), ring.mul(word(z=offset_degree), t))

    delta, narrow, m = 1, 2, 3
    z_degrees = [0, *(j for el in (t, offset) for j, k in support(el))]
    left, right = min(z_degrees), max(z_degrees) + narrow - 1
    broad = right - left + 1
    height = broad + delta + 1
    d0 = list(product(range(left, right + 1), range(height)))
    d1 = list(product(range(narrow), range(height)))
    rows = list(product(range(left, right + delta + 1), range(height + 1)))
    row_number = {g: i for i, g in enumerate(rows)}
    active = {(a + j, b + k) for a, b in support(t) for j, k in d1}
    assert len(d0) + len(d1) - len(rows) == 1
    assert all(sum(k == b for j, k in active) == m for b in range(height))

    rng = Random(108)
    variables = {(i, -k): rng.randrange(prime) for i in range(m) for k in range(height + 1)}
    diagonal = []
    for j, k in rows:
        node = coefficient((0, 0, 1, 0, j, k))
        diagonal.append(sum(variables[i, -k] * pow(node, i, prime) for i in range(m)) % prime)
    for k in range(height):
        nodes = [coefficient((0, 0, 1, 0, j, k)) for j, l in active if l == k]
        assert rank([[pow(x, i, prime) for i in range(m)] for x in nodes], prime) == m

    dcols = [column(d, g, row_number) for g in d0]
    tcols = [column(t, g, row_number) for g in d1]
    assert rank(dcols, prime) == len(d0)
    assert rank(tcols, prime) == len(d1)
    mixed = list(dcols)
    for g, tail in zip(d1, tcols):
        base = column(offset, g, row_number)
        mixed.append([(x + h * y) % prime for x, h, y in zip(base, diagonal, tail)])
    image_rank = rank(mixed, prime)
    for g in sorted(active):
        target = [int(row == g) for row in rows]
        if rank([*mixed, target], prime) == image_rank:
            return len(rows), image_rank, g
    raise AssertionError("No coordinate in the specialized image")


if __name__ == "__main__":
    results = [check(j) for j in (-3, 5)]
    print(f"PASS: width 2 and three interpolation rows per shift for both signed offsets, (rows, rank, coordinate) = {results}")
