"""Exact ordered identities used in RC2; these checks do not prove G3.

Rational matrices deliberately do not commute. They check the multiplication
order in the division-ring identities, not the critical-module hypotheses or
the finite fixed-field assertion of the canonical written construction.
"""

from sympy import Matrix, Rational, eye, simplify, symbols, zeros
from fractions import Fraction
from math import comb, factorial


def equal(left, right):
    return all(simplify(x) == 0 for x in left - right)


s = Matrix([[1, 1], [0, 1]])
s_inv = s.inv()


def tau(x):
    return s * x * s_inv


def tau_power(x, n):
    return s**n * x * s_inv**n


g = Matrix([[2, 1], [1, 1]])
c = Matrix([[1, 2], [3, 5]])
h = Matrix([[2, 3], [5, 7]])
d = g.inv() * tau(g) * c
assert equal(tau(g) * c, g * d)
residual = tau(h) * c - h * d
assert equal(residual, (tau(h * g.inv()) - h * g.inv()) * g * d)
wrong_ratio = (tau(g.inv() * h) - g.inv() * h) * g * d
assert not equal(residual, wrong_ratio)
print("PASS: ordered first-order kernel identity; reversed ratio fails.")

for n in range(1, 7):
    positive = [Matrix([[j + 1, j], [2 * j + 1, j * j + 1]])
                for j in range(1, n + 1)]
    a = [-sum(positive, zeros(2))] + positive
    assert sum(a, zeros(2)) == zeros(2)
    f = Matrix([[Rational(1, 2), 2], [3, Rational(2, 3)]])
    delta = tau(f) - f
    original = sum((tau_power(f, j) * a[j] for j in range(n + 1)), zeros(2))
    shortened = sum((tau_power(delta, k) * sum(a[k + 1:], zeros(2))
                     for k in range(n)), zeros(2))
    assert equal(original, shortened)
print("PASS: six noncommutative telescoping instances, widths one through six.")

p = Matrix([[2, 1], [1, 1]])
assert p.inv() == Matrix([[1, -1], [-1, 2]])
u1, u2 = symbols("u1 u2", nonzero=True)
g_coefficient = u1 - 1
tau_g = u1 / u2 - 1
assert simplify(tau_g * g_coefficient - g_coefficient * tau_g) == 0
print("PASS: explicit monomial inverse and first-order annihilator.")

g_row = Matrix([[1, 0]])
y_row = Matrix([[0, 1]])
b = Matrix([[0, 0], [1, 1]])
q = Matrix([[0, 1], [0, 0]])
assert g_row * b == zeros(1, 2)
assert y_row * b * q == y_row
assert (g_row + y_row) * b * q == y_row
assert (g_row + y_row) * (eye(2) - b * q) == g_row
print("PASS: two right-module recovery identities on a noncommuting matrix instance.")


# Normal-ordered Q[c]<x,p>, with [p,x]=1 and c central. A monomial
# (i,j,k) represents x^i p^j c^k. This checks the specific cubic used
# in RC2-P, independently of the general coefficient-jet criterion.
def ore_add(*polynomials):
    result = {}
    for polynomial in polynomials:
        for monomial, coefficient in polynomial.items():
            result[monomial] = result.get(monomial, 0) + coefficient
    return {monomial: coefficient for monomial, coefficient in result.items()
            if coefficient}


def ore_multiply(left, right):
    result = {}
    for (i, j, k), u in left.items():
        for (l, m, n), v in right.items():
            for r in range(min(j, l) + 1):
                monomial = (i + l - r, j + m - r, k + n)
                factor = comb(j, r) * (factorial(l) // factorial(l - r))
                result[monomial] = result.get(monomial, 0) + u * v * factor
    return {monomial: coefficient for monomial, coefficient in result.items()
            if coefficient}


one = {(0, 0, 0): Fraction(1)}
x = {(1, 0, 0): Fraction(1)}
p_op = {(0, 1, 0): Fraction(1)}
euler = ore_multiply(x, p_op)
assert ore_multiply(euler, x) == ore_multiply(x, ore_add(euler, one))
assert ore_multiply(euler, x) != ore_multiply(
    x, ore_add(euler, {(0, 0, 0): Fraction(-1)}))
print("PASS: Euler right-action shift is +1; the opposite sign fails.")

cubic = {(3, 0, 0): Fraction(1), (0, 0, 1): Fraction(1)}
p_cubed = {(0, 3, 0): Fraction(1)}
second = ore_multiply(p_cubed, cubic)
v_certificate = {
    (0, 0, 0): Fraction(1, 6),
    (0, 3, 1): Fraction(-119, 1320),
    (0, 6, 2): Fraction(9, 7040),
    (1, 1, 0): Fraction(-1, 8),
    (1, 4, 1): Fraction(27, 880),
    (2, 2, 0): Fraction(1, 20),
    (2, 5, 1): Fraction(-27, 3520),
    (3, 3, 0): Fraction(-49, 2640),
    (3, 6, 1): Fraction(9, 7040),
}
residual = ore_add(one, {monomial: -coefficient for monomial, coefficient
                        in ore_multiply(second, v_certificate).items()})
u_certificate = {}
while residual:
    (i, j, k), coefficient = max(residual.items())
    assert i >= 3, "Nonzero remainder in division by the cubic"
    term = {(i - 3, j, k): coefficient}
    u_certificate = ore_add(u_certificate, term)
    residual = ore_add(residual, {monomial: -value for monomial, value
                                  in ore_multiply(cubic, term).items()})
assert ore_add(ore_multiply(cubic, u_certificate),
               ore_multiply(second, v_certificate)) == one
print("PASS: exact cubic certificate 1=dU+p^3dV over Q[c], with c central.")
