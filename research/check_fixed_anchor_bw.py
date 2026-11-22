#!/usr/bin/env python3
"""Exact finite PBW checks for fixed-anchor-unbounded-bw.md.

This checks signs, orders and indices only. The filtered cancellation and
ultraproduct arguments are written proofs, not consequences of these tests.
"""

from fractions import Fraction
from math import comb, factorial


def clean(a):
    return {ij: Fraction(c) for ij, c in a.items() if c}


def add(a, b):
    c = dict(a)
    for ij, value in b.items():
        c[ij] = c.get(ij, 0) + value
    return clean(c)


def scale(a, value):
    return clean({ij: value * c for ij, c in a.items()})


def sub(a, b):
    return add(a, scale(b, -1))


def mul(a, b):
    c = {}
    for (i, j), left in a.items():
        for (k, ell), right in b.items():
            for r in range(min(j, k) + 1):
                coefficient = comb(j, r) * factorial(k) // factorial(k - r)
                ij = (i + k - r, j + ell - r)
                c[ij] = c.get(ij, 0) + left * right * coefficient
    return clean(c)


ONE = {(0, 0): Fraction(1)}
X = {(1, 0): Fraction(1)}
Y = {(0, 1): Fraction(1)}


def power(a, n):
    result = ONE
    for _ in range(n):
        result = mul(result, a)
    return result


def polynomial_product(linear_constants):
    """Ascending coefficients of product (z + c)."""
    result = [Fraction(1)]
    for constant in linear_constants:
        output = [Fraction(0)] * (len(result) + 1)
        for j, coefficient in enumerate(result):
            output[j] += constant * coefficient
            output[j + 1] += coefficient
        result = output
    return result


def evaluate(coefficients, a):
    result = {}
    for coefficient in reversed(coefficients):
        result = add(mul(result, a), scale(ONE, coefficient))
    return result


def degree(a):
    return max((sum(ij) for ij in a), default=-1)


def mod_p(a, p):
    return {
        ij: residue
        for ij, coefficient in a.items()
        if (residue := coefficient.numerator * pow(coefficient.denominator, -1, p) % p)
    }


def rho(a):
    # rho(x^i y^j) = x^j y^i, since rho reverses multiplication.
    return {(j, i): coefficient for (i, j), coefficient in a.items()}


def certificates(m, n):
    d = sub(mul(X, Y), scale(ONE, m))
    polynomial = polynomial_product(m - j for j in range(n))
    c = polynomial[0]
    q = evaluate(polynomial[1:], d)
    xy = mul(power(X, n), power(Y, n))
    assert evaluate(polynomial, d) == xy
    u = scale(sub(scale(xy, Fraction(1, n)), q), Fraction(1, c))
    v = scale(power(Y, n), -Fraction(1, n * c))
    w = scale(power(X, n), -Fraction(1, n * c))
    return d, u, v, w


def run():
    assert sub(mul(Y, X), mul(X, Y)) == ONE
    split_checks = 0
    certificate_checks = 0
    reduction_checks = 0

    for m in range(1, 13):
        a = power(Y, m + 1)
        d = sub(mul(X, Y), scale(ONE, m))
        assert mul(X, a) == mul(power(Y, m), d)
        c = {}
        for j in range(1, m + 1):
            c = add(c, scale(mul(power(X, j - 1), power(Y, j)),
                             Fraction(comb(m, j), factorial(j))))
        e = scale(power(X, m), Fraction(1, factorial(m)))
        assert sub(mul(power(Y, m), e), mul(X, c)) == ONE
        split_checks += 1

    for m in range(1, 19):
        for n in range(1, min(m, 8) + 1):
            d, u, v, w = certificates(m, n)
            assert add(mul(d, u), mul(mul(power(X, n), d), v)) == ONE
            assert add(mul(u, d), mul(mul(w, d), power(Y, n))) == ONE
            assert rho(d) == d and rho(u) == u and rho(v) == w
            assert degree(u) <= 2 * n and degree(v) <= n and degree(w) <= n
            certificate_checks += 1

    # m = -1 gives the fixed formulas in characteristic zero whose reductions
    # equal the m = p - 1 formulas. This use does not assert projectivity for m=-1.
    for p in [2, 3, 5, 7, 11, 13, 17, 19, 23]:
        m = p - 1
        a = power(Y, p)
        d = mul(Y, X)
        assert mod_p(sub(mul(X, a), mul(power(Y, m), d)), p) == {}
        c = {}
        for j in range(1, m + 1):
            c = add(c, scale(mul(power(X, j - 1), power(Y, j)),
                             Fraction(comb(m, j), factorial(j))))
        e = scale(power(X, m), Fraction(1, factorial(m)))
        assert mod_p(sub(mul(power(Y, m), e), mul(X, c)), p) == mod_p(ONE, p)
        for n in [n for n in [1, 2, 3, 5, 8, 16] if n < p]:
            dc, u, v, w = certificates(m, n)
            fixed_d, fixed_u, fixed_v, fixed_w = certificates(-1, n)
            assert mod_p(dc, p) == mod_p(d, p) == mod_p(fixed_d, p)
            assert mod_p(u, p) == mod_p(fixed_u, p)
            assert mod_p(v, p) == mod_p(fixed_v, p)
            assert mod_p(w, p) == mod_p(fixed_w, p)
            assert mod_p(add(mul(d, fixed_u),
                             mul(mul(power(X, n), d), fixed_v)), p) == mod_p(ONE, p)
            assert mod_p(add(mul(fixed_u, d),
                             mul(mul(fixed_w, d), power(Y, n))), p) == mod_p(ONE, p)
            reduction_checks += 1

    d = mul(Y, X)
    assert add(mul(d, sub(ONE, mul(X, Y))), mul(mul(X, d), Y)) == ONE
    print(f"PASS: {split_checks} exact split presentations, "
          f"{certificate_checks} rational power certificates, "
          f"{reduction_checks} prime reductions, and the integral N=1 identity.")
    print("Ranges: m=1..12 for splitting; m=1..18 and N<=min(m,8) for "
          "rational certificates; p in {2,3,5,7,11,13,17,19,23}, "
          "N in {1,2,3,5,8,16} with N<p for prime reductions.")
    print("No computational claim about all m, all p, filtered strictness, "
          "or ultraproducts is made.")


if __name__ == "__main__":
    run()
