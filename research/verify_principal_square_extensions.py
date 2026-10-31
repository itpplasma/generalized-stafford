#!/usr/bin/env python3
"""Exact finite controls for principal-square and extension calculations.

These tests do NOT prove cyclicity over arbitrary simple Noetherian rings.
Only Python's standard library is used. Run: python3 <this-file>
"""
from itertools import product
from math import comb, factorial
import json


def row_mul(v, matrix, p):
    return tuple(sum(v[i] * matrix[i][j] for i in range(len(v))) % p
                 for j in range(len(matrix)))


def rank(rows, p):
    if not rows:
        return 0
    a = [list(row) for row in rows]
    r = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][j] % p), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inv = pow(a[r][j] % p, -1, p)
        a[r] = [(v * inv) % p for v in a[r]]
        for i in range(len(a)):
            if i != r:
                c = a[i][j] % p
                a[i] = [(u - c * v) % p for u, v in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r


def cyclic_rank(v, matrix, p):
    rows = []
    for _ in range(len(v)):
        rows.append(v)
        v = row_mul(v, matrix, p)
    return rank(rows, p)


def matrices(p, n, exhaustive):
    if exhaustive:
        for entries in product(range(p), repeat=n*n):
            yield tuple(tuple(entries[n*i:n*(i+1)]) for i in range(n))
    else:
        # Deterministic nonexhaustive samples, including zero and identity.
        yield tuple(tuple(0 for _ in range(n)) for _ in range(n))
        yield tuple(tuple(int(i == j) for j in range(n)) for i in range(n))
        for seed in range(6):
            yield tuple(tuple(((i+1)*(j+seed+1) + (i == j+1) + seed*i) % p
                              for j in range(n)) for i in range(n))


def check_extensions():
    count = 0
    wrong_sign_rejected = False
    for p, n, exhaustive in [(2, 1, True), (3, 1, True), (5, 1, True),
                             (2, 2, True), (3, 2, True), (2, 3, False)]:
        vectors = list(product(range(p), repeat=n))
        for t in matrices(p, n, exhaustive):
            for m in (1, 2, 3):
                for w in vectors:
                    # K has action t. Adjoin e with e*t^m=w; quotient is F_p[t]/t^m.
                    ext = [[0] * (n+m) for _ in range(n+m)]
                    for i in range(n):
                        ext[i][:n] = t[i]
                    for j in range(m-1):
                        ext[n+j][n+j+1] = 1
                    ext[n+m-1][:n] = w
                    for k in vectors:
                        c = k + (1,) + (0,)*(m-1)
                        recovered = c
                        ktm = k
                        for _ in range(m):
                            recovered = row_mul(recovered, ext, p)
                            ktm = row_mul(ktm, t, p)
                        source = tuple((a+b) % p for a, b in zip(w, ktm))
                        assert recovered == source + (0,)*m
                        assert (cyclic_rank(c, ext, p) == n+m) == (
                            cyclic_rank(source, t, p) == n)
                        if p == 3:
                            wrong = tuple((a-b) % p for a, b in zip(w, ktm))
                            wrong_sign_rejected |= recovered != wrong + (0,)*m
                        count += 1
    assert wrong_sign_rejected
    # Same quotient/kernel: zero extension splits and is noncyclic;
    # nonzero extension is the cyclic Jordan block.
    assert cyclic_rank((0, 1), ((0, 0), (0, 0)), 3) == 1
    assert cyclic_rank((0, 1), ((0, 0), (1, 0)), 3) == 2
    return count


# Weyl normal form: x^i p^j, with p*x-x*p=1, over the integers.
def clean(a):
    return {key: value for key, value in a.items() if value}


def add(a, b, scale=1):
    c = dict(a)
    for key, value in b.items():
        c[key] = c.get(key, 0) + scale * value
    return clean(c)


def mul(a, b):
    c = {}
    for (i, j), av in a.items():
        for (k, ell), bv in b.items():
            for r in range(min(j, k)+1):
                key = (i+k-r, j+ell-r)
                coeff = av*bv*comb(j, r)*factorial(k)//factorial(k-r)
                c[key] = c.get(key, 0) + coeff
    return clean(c)


def act(v, a):
    result = {}
    for degree, coeff in v.items():
        for (i, j), av in a.items():
            if degree >= i:
                key = degree-i+j
                result[key] = result.get(key, 0) + coeff*av*factorial(degree)//factorial(degree-i)
    return clean(result)


def check_weyl():
    one, x, p = {(0, 0): 1}, {(1, 0): 1}, {(0, 1): 1}
    zero = {}
    assert add(mul(p, x), mul(x, p), -1) == one
    assert mul(p, x) != mul(x, p)  # Commutative negative control.
    row = [add(one, mul(x, p), -1), x]
    column = [one, p]
    w = [[p, {(0, 0): -1}], [mul(p, p), {(0, 1): -1}]]
    for i in range(2):
        for j in range(2):
            assert add(mul(x, w[i][j]), mul(column[i], row[j])) == (one if i == j else zero)
    g = [{0: 1}, {1: 1}]
    assert [act(v, x) for v in g] == [{}, {0: 1}]
    assert [act(v, row[0]) for v in g] == [{0: 1}, {}]
    bad = add(mul(x, p), one, -1)
    x2 = mul(x, x)
    assert act({1: 1}, bad) == {}
    assert act({1: 1}, x2) == {}
    assert bad.get((0, 0)) == -1  # bad is not in xR.
    # Verify the action/normal-form annihilator identity on a finite PBW box.
    checks = 0
    for i, j in product(range(5), repeat=2):
        a = {(i, j): 1}
        expected = {j+1: 1} if i == 0 else ({j: 1} if i == 1 else {})
        assert act({1: 1}, a) == expected
        checks += 1
    # Direct multiples of both nonprincipal-ideal generators annihilate p.
    for i, j in product(range(5), repeat=2):
        a = {(i, j): 1}
        assert act({1: 1}, mul(bad, a)) == {}
        assert act({1: 1}, mul(x2, a)) == {}
        checks += 2
    # Central-source negative controls: q*(lambda*x)=0, never generates R/xR.
    for lam in range(-5, 6):
        assert act({0: 1}, {(1, 0): lam}) == {}
        checks += 1
    return checks


def main():
    extensions = check_extensions()
    weyl = check_weyl()
    print(json.dumps({
        "extension_cases": extensions,
        "extension_assertions_per_case": 2,
        "weyl_parameter_cases": weyl,
        "additional_exact_certificates": "2x2 integral matrix, graph recovery, split/nonsplit extension",
        "negative_controls": "wrong extension sign; commuted Weyl factors; central-only sources",
        "scope": "finite algebraic controls only; NOT a universal Stafford verification",
        "status": "PASS"
    }, indent=2))


if __name__ == "__main__":
    main()
