#!/usr/bin/env python3
"""Exact controls for W38, not a universal existence verifier.

Compute in Z[lambda^+-1,y^+-1][x; lambda*y*d/dy], with coefficients
on the left. Each monomial is (lambda exponent, y exponent, x degree).
The certificate therefore specializes to every prime characteristic with
lambda and y invertible. Also check one integral Chern-class obstruction.
"""
from collections import defaultdict
from fractions import Fraction
from math import comb


def mon(l=0, y=0, x=0, c=1):
    return {(l, y, x): c} if c else {}


def add(*ps):
    result = defaultdict(int)
    for p in ps:
        for key, value in p.items():
            result[key] += value
    return {key: value for key, value in result.items() if value}


def neg(p):
    return {key: -value for key, value in p.items()}


def mul(p, q):
    result = defaultdict(int)
    for (la, ya, xa), ca in p.items():
        for (lb, yb, xb), cb in q.items():
            for j in range(xa + 1):
                result[(la + lb + j, ya + yb, xa + xb - j)] += (
                    ca * cb * comb(xa, j) * yb**j
                )
    return {key: value for key, value in result.items() if value}


def mm(a, b):
    return [[add(*(mul(a[i][k], b[k][j]) for k in range(2)))
             for j in range(2)] for i in range(2)]


def ma(a, b):
    return [[add(a[i][j], b[i][j]) for j in range(2)] for i in range(2)]


zero, one = {}, mon()
x, y, lam = mon(x=1), mon(y=1), mon(l=1)
invlam, invq = mon(l=-1), mon(l=-1, y=-1)
identity = [[one, zero], [zero, one]]
d = [[x, zero], [zero, x]]
t = [[one, zero], [zero, zero]]
h = [[one, zero], [y, zero]]
u = [[neg(invlam), invq], [neg(mul(y, invlam)), invlam]]
v = [[add(one, mul(x, invlam)), neg(mul(x, invq))], [zero, zero]]

assert add(mul(x, y), neg(mul(y, x))) == mul(lam, y)
assert ma(mm(d, u), mm(mm(h, t), v)) == identity
wrong_v = [[v[0][0], neg(mul(invq, x))], [zero, zero]]
assert ma(mm(d, u), mm(mm(h, t), wrong_v)) != identity
assert ma(mm(d, u), mm(mm(t, h), v)) != identity

# In Z[h1,h2,h3]/(h1^2,h2^2,h3^2), the degree-three term of
# product_i (1-hi)^(-2) is 8*h1*h2*h3. A complement of rank two
# cannot have that Chern class. This tests n=8,r=3,e=3,C=1.
chern = {0: 1}
for bit in (1, 2, 4):
    result = defaultdict(int)
    for mask, value in chern.items():
        result[mask] += value
        if not mask & bit:
            result[mask | bit] += 2 * value
    chern = dict(result)
assert chern[7] == 8
n, defect, degree, bound = 8, 3, 3, 1
assert n - 2 * defect < degree <= bound * defect
assert Fraction(n - defect, n) < Fraction(bound + 1, bound + 2)

print('PASS: ordered Ore certificate; two wrong-order controls; integral Chern/rank control')
