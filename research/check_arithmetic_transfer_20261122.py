"""Exact spot checks for the arithmetic-transfer note; not a universal proof."""
from itertools import product
from math import factorial

import sympy as sp


def coordinate_check(n):
    w = sp.Matrix(list(range(1, 2 * n + 1)))
    u, v = list(w[:n]), list(w[n:])
    rows = [v + [-a for a in u]]
    for a in range(1, n):
        row = [0] * (2 * n)
        row[a], row[0] = 1, -u[a]
        rows.append(row)
    rows.append([1] + [0] * (2 * n - 1))
    for a in range(1, n):
        row = [0] * (2 * n)
        row[n + a], row[0] = 1, -v[a]
        rows.append(row)
    transform = sp.Matrix(rows)
    commutator = sp.zeros(2 * n)
    for a in range(n):
        commutator[a, n + a] = -1
        commutator[n + a, a] = 1
    assert transform * commutator * transform.T == commutator
    axis = sp.zeros(2 * n, 1)
    axis[n] = 1
    assert transform.inv() * axis == w
    assert all(c.q == 1 for c in transform.inv())


def modular_matrix(matrix, p):
    return matrix.applyfunc(lambda x: int(x) % p)


def mod_power(matrix, exponent, p):
    answer = sp.eye(matrix.rows)
    for _ in range(exponent):
        answer = modular_matrix(answer * matrix, p)
    return answer


def polynomial_representation(n, p):
    basis = list(product(range(p), repeat=n))
    indexes = {a: i for i, a in enumerate(basis)}
    x, derivative = [], []
    for axis in range(n):
        xa, da = sp.zeros(len(basis)), sp.zeros(len(basis))
        for column, monomial in enumerate(basis):
            if monomial[axis] < p - 1:
                target = list(monomial)
                target[axis] += 1
                xa[indexes[tuple(target)], column] = 1
            if monomial[axis] > 0:
                target = list(monomial)
                target[axis] -= 1
                da[indexes[tuple(target)], column] = monomial[axis]
        x.append(xa)
        derivative.append(da)
    for a in range(n):
        for b in range(n):
            assert modular_matrix(derivative[a] * x[b] - x[b] * derivative[a], p) == (
                sp.eye(len(basis)) if a == b else sp.zeros(len(basis))
            )
    return x, derivative


for n in [1, 2, 3]:
    coordinate_check(n)

for n, p in [(1, 3), (2, 3), (2, 5), (1, 7)]:
    x, derivative = polynomial_representation(n, p)
    ell = sp.zeros(p**n)
    for axis in range(n):
        ell += (axis + 2) * x[axis] + (2 * axis + 1) * derivative[axis]
    assert mod_power(ell, p, p) == sp.zeros(p**n)
    assert mod_power(ell, p + 2, p) * x[0] == sp.zeros(p**n)
    assert x[0].rank() == (p - 1) * p ** (n - 1)
    for a in range(p + 1):
        for b in range(p + 1):
            for r in range(p // 2 + 1):
                if a + b + 2 * r == p:
                    denominator = factorial(a) * factorial(b) * factorial(r) * 2**r
                    assert factorial(p) % denominator == 0
                    coefficient = factorial(p) // denominator
                    if (a, b, r) not in [(p, 0, 0), (0, p, 0)]:
                        assert coefficient % p == 0

# The odd-characteristic restriction in the nilpotence argument matters.
x, derivative = polynomial_representation(1, 2)
assert mod_power(x[0] + derivative[0], 2, 2) == sp.eye(2)

print("PASS: integral symplectic coordinates n=1,2,3; truncated Weyl modules")
print("PASS: odd-prime nilpotence at (n,p)=(1,3),(2,3),(2,5),(1,7)")
print("PASS: normal-ordering coefficients; characteristic-two exception")
