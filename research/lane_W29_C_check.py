"""Orbit and conjugation identities in right Frobenius skew Laurent rings."""

from itertools import product
from math import gcd

from sympy import Poly, symbols
from sympy.polys.agca.extensions import MonogenicFiniteExtension


def check_field(p, modulus, h):
    field = MonogenicFiniteExtension(modulus)
    degree = modulus.degree()
    zero, one = field.zero, field.one

    def twist(c, exponent):
        return c ** (p ** (exponent % degree))

    def multiply(left, right):
        result = {}
        for i, a in left.items():
            for j, b in right.items():
                result[i + j] = result.get(i + j, zero) + twist(a, j) * b
        return {j: c for j, c in result.items() if c != zero}

    def add(left, right):
        result = left.copy()
        for j, c in right.items():
            result[j] = result.get(j, zero) + c
        return {j: c for j, c in result.items() if c != zero}

    tested = 0
    for digits in product(range(p), repeat=degree):
        alpha = sum((a * field.generator**j for j, a in enumerate(digits)), zero)
        if alpha == zero:
            continue
        m = next(k for k in range(1, degree + 1) if twist(alpha, k) == alpha)
        if gcd(h, m) != 1:
            continue
        # Coefficients of P(X) over the commutative field at the point.
        coefficients = [one]
        for j in range(m):
            root = twist(alpha, h*j)
            coefficients = [a + root*b for a, b in zip(
                [zero] + coefficients, coefficients + [zero]
            )]
        assert all(twist(c, 1) == c for c in coefficients)
        tail = {h: one, 0: -alpha}
        value = {}
        for c in reversed(coefficients):
            value = multiply(value, tail)
            if c != zero:
                value[0] = value.get(0, zero) + c
                if value[0] == zero:
                    del value[0]
        assert value == {h*m: one}

        M = h*m
        scalar = field.generator
        s = twist(scalar, M) - scalar
        if s != zero:
            def sigma(value):
                return multiply(multiply({-M: one}, value), {M: one})

            left, right = {0: one, 2: alpha}, {-1: alpha}
            right_inverse = {1: twist(alpha, 1)**-1}
            assert multiply(right, right_inverse) == {0: one}
            offset = {-3: one, 1: alpha}
            y = add(multiply(multiply(left, {0: scalar}), right), offset)
            delta = add(sigma(y), {i: -a for i, a in y.items()})
            assert delta == multiply(multiply(left, {0: s}), right)
            z = multiply(multiply(right_inverse, {0: s**(p**M - 1)}), right)
            assert multiply(delta, z) == sigma(delta)
            assert z.keys() == {0} and sigma(z) == {0: z[0]**(p**M)}
        tested += 1
    return tested


if __name__ == "__main__":
    x = symbols("x")
    examples = [(2, x**3 + x + 1, 1), (2, x**3 + x + 1, 2),
                (3, x**2 + 1, 1), (3, x**2 + 1, 2)]
    count = sum(check_field(p, Poly(f, x, modulus=p), h) for p, f, h in examples)
    print(f"PASS: Frobenius orbit polynomial at {count} points and signed skew conjugation identities")
