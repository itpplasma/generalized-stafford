#!/usr/bin/env python3
"""Exact finite oracle for source recovery and marked-source controls.

Coefficient ring: M_2(Q).
Right Weyl action: p multiplies the polynomial variable and x differentiates.
The tail is p^2*x*E12 + x^2*E21 + p*E22.

The first case reproduces the initially executed four-block calculation.
The second case replaces the first block coefficient by I_2 so that the
additional tail coefficients also contribute, checking mixed output blocks.

These calculations verify displayed finite formulas and factor orders.
They do not verify the abstract tensor theorem over all rings, simplicity,
Noetherianity, arbitrary ordinal dimension, or a universal Stafford claim.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import factorial

Matrix = tuple[Fraction, Fraction, Fraction, Fraction]
Polynomial = dict[int, Matrix]
Operator = dict[tuple[int, int], Matrix]  # x^i p^j times a matrix on the right


def matrix(a: int, b: int, c: int, d: int) -> Matrix:
    return tuple(Fraction(x) for x in (a, b, c, d))


ZERO = matrix(0, 0, 0, 0)
IDENTITY = matrix(1, 0, 0, 1)
E11 = matrix(1, 0, 0, 0)
E12 = matrix(0, 1, 0, 0)
E21 = matrix(0, 0, 1, 0)
E22 = matrix(0, 0, 0, 1)


def add_matrix(a: Matrix, b: Matrix) -> Matrix:
    return tuple(x + y for x, y in zip(a, b))


def scale_matrix(c: Fraction | int, a: Matrix) -> Matrix:
    return tuple(c * x for x in a)


def multiply_matrix(a: Matrix, b: Matrix) -> Matrix:
    return (
        a[0] * b[0] + a[1] * b[2],
        a[0] * b[1] + a[1] * b[3],
        a[2] * b[0] + a[3] * b[2],
        a[2] * b[1] + a[3] * b[3],
    )


def falling(n: int, i: int) -> int:
    return factorial(n) // factorial(n - i) if n >= i else 0


def add_coefficient(poly: Polynomial, degree: int, value: Matrix) -> None:
    new = add_matrix(poly.get(degree, ZERO), value)
    if new == ZERO:
        poly.pop(degree, None)
    else:
        poly[degree] = new


def act_tail(
    v: Polynomial, tail: list[tuple[int, int, Matrix]]
) -> Polynomial:
    """Apply p^j x^i a in exactly that right-action order."""
    out: Polynomial = {}
    for n, u in v.items():
        for j, i, a in tail:
            if n + j >= i:
                add_coefficient(
                    out,
                    n + j - i,
                    scale_matrix(falling(n + j, i), multiply_matrix(u, a)),
                )
    return out


def act_operator(
    v: Polynomial, op: Operator, *, wrong_matrix_order: bool = False
) -> Polynomial:
    """Apply x^i p^j a; the optional wrong order is a negative control."""
    out: Polynomial = {}
    for n, u in v.items():
        for (i, j), a in op.items():
            if n < i:
                continue
            product = (
                multiply_matrix(a, u)
                if wrong_matrix_order
                else multiply_matrix(u, a)
            )
            add_coefficient(
                out, n - i + j, scale_matrix(falling(n, i), product)
            )
    return out


def extraction_operator(n: int, degree_bound: int) -> Operator:
    """E_(n,D) = sum_r (-1)^r/(n! r!) x^(n+r) p^r."""
    return {
        (n + r, r): scale_matrix(
            Fraction((-1) ** r, factorial(n) * factorial(r)), IDENTITY
        )
        for r in range(degree_bound - n + 1)
    }


def append_right_scaled_operator(
    target: Operator, source: Operator, scalar: Fraction, right: Matrix
) -> None:
    """Append scalar * source * right, retaining the right matrix factor."""
    for key, value in source.items():
        term = scale_matrix(scalar, multiply_matrix(value, right))
        combined = add_matrix(target.get(key, ZERO), term)
        if combined == ZERO:
            target.pop(key, None)
        else:
            target[key] = combined


def check_case(label: str, first_coefficient: Matrix) -> dict[str, object]:
    tail = [(2, 1, E12), (0, 2, E21), (1, 0, E22)]
    h = {10: first_coefficient, 20: first_coefficient, 30: E21, 40: E21}
    y = act_tail(h, tail)

    # A fixed arbitrary offset lies below every source-output block.
    y[0] = matrix(2, 3, 5, 7)
    y[3] = matrix(11, 13, 17, 19)

    assert multiply_matrix(E11, E12) != multiply_matrix(E12, E11)
    c1 = scale_matrix(
        Fraction(1, 10), add_matrix(y[21], scale_matrix(-1, y[11]))
    )
    c2 = scale_matrix(
        Fraction(1, 10), add_matrix(y[41], scale_matrix(-1, y[31]))
    )
    assert c1 == multiply_matrix(first_coefficient, E12)
    assert c2 == multiply_matrix(E21, E12)
    assert add_matrix(
        multiply_matrix(c1, E21), multiply_matrix(c2, E22)
    ) == IDENTITY

    degree_bound = max(y)
    assert degree_bound == 41
    extractions = {
        n: extraction_operator(n, degree_bound)
        for n in range(degree_bound + 1)
    }
    for n, op in extractions.items():
        expected = {} if y.get(n, ZERO) == ZERO else {0: y[n]}
        assert act_operator(y, op) == expected, (label, n)

    # Build the actual recovery operator, rather than only checking the
    # coefficient combination after extraction:
    # V = (E_21-E_11)E21/10 + (E_41-E_31)E22/10.
    recovery: Operator = {}
    for n, sign, right in (
        (21, 1, E21),
        (11, -1, E21),
        (41, 1, E22),
        (31, -1, E22),
    ):
        append_right_scaled_operator(
            recovery, extractions[n], Fraction(sign, 10), right
        )

    assert act_operator(y, recovery) == {0: IDENTITY}
    assert act_operator(y, recovery, wrong_matrix_order=True) != {0: IDENTITY}

    if first_coefficient == IDENTITY:
        # This case tests the extra negative-shift term and the constant
        # term in the leading-shift polynomial c_1(N).
        assert y[8] == scale_matrix(falling(10, 2), E21)
        assert y[11] == add_matrix(scale_matrix(12, E12), E22)

    return {
        "case": label,
        "coefficient_extraction_operators_checked": len(extractions),
        "ordered_fullness_coefficients_recovered": 2,
        "explicit_identity_recovery_operator_checked": True,
        "wrong_matrix_order_rejected": True,
        "source_polynomial_degree": max(h),
        "output_polynomial_degree": degree_bound,
        "result": "PASS",
    }


def operator_add(*operators: Operator) -> Operator:
    result: Operator = {}
    for op in operators:
        for key, value in op.items():
            result[key] = add_matrix(result.get(key, ZERO), value)
    return {key: value for key, value in result.items() if value != ZERO}


def operator_scale(coefficient: int, op: Operator) -> Operator:
    return {
        key: scale_matrix(coefficient, value)
        for key, value in op.items()
        if scale_matrix(coefficient, value) != ZERO
    }


def operator_mul(a: Operator, b: Operator) -> Operator:
    """PBW multiplication over M_2(Q), with every matrix factor ordered."""
    from math import comb

    result: Operator = {}
    for (i, j), ca in a.items():
        for (k, l), cb in b.items():
            product = multiply_matrix(ca, cb)
            for r in range(min(j, k) + 1):
                key = (i + k - r, j + l - r)
                coefficient = scale_matrix(comb(j, r) * falling(k, r), product)
                result[key] = add_matrix(result.get(key, ZERO), coefficient)
    return {key: value for key, value in result.items() if value != ZERO}


def check_full_scalar_reconstruction() -> dict[str, object]:
    """Construct H,U,V for a true repeated-divisor input, not just its residue."""
    one = {(0, 0): IDENTITY}
    d = {(1, 0): IDENTITY}
    a = {(0, 2): E12, (0, 1): E21, (0, 0): IDENTITY}
    offset = {(0, 1): matrix(2, 3, 5, 7)}
    h = {(0, 2): E11, (0, 6): E21}
    f = operator_add(offset, operator_mul(h, a))
    fd = operator_mul(f, d)

    # y=q(B+Ha)d has coefficient 4E12 at degree 3 and 8E22 at degree 7.
    y = act_operator({0: IDENTITY}, fd)
    assert max(y) == 7
    assert y[3] == scale_matrix(4, E12)
    assert y[7] == scale_matrix(8, E22)
    v: Operator = {}
    append_right_scaled_operator(v, extraction_operator(3, 7), Fraction(1, 4), E21)
    append_right_scaled_operator(v, extraction_operator(7, 7), Fraction(1, 8), E22)
    assert act_operator(y, v) == {0: IDENTITY}

    residual = operator_add(one, operator_scale(-1, operator_mul(fd, v)))
    assert residual
    assert all(i >= 1 for i, _ in residual)
    u = {(i - 1, j): coefficient for (i, j), coefficient in residual.items()}
    assert operator_add(operator_mul(d, u), operator_mul(fd, v)) == one
    return {
        "ring": "A_1(M_2(Q))",
        "anchor": "d=x",
        "tail": "a=p^2 E12+p E21+I_2",
        "source": "H=p^2 E11+p^6 E21",
        "actual_H_U_V_identity": "PASS",
        "nonzero_offset": True,
        "U_normal_monomials": len(u),
        "V_normal_monomials": len(v),
        "scope": "Full finite PBW certificate 1=dU+(B+Ha)dV with matrix coefficients.",
    }


def gf16_mul(a: int, b: int) -> int:
    """F_16 = F_2[g]/(g^4+g+1), in a polynomial basis."""
    result = 0
    while b:
        if b & 1:
            result ^= a
        b >>= 1
        a <<= 1
        if a & 16:
            a ^= 0b10011
    return result


def gf16_pow(a: int, exponent: int) -> int:
    result = 1
    while exponent:
        if exponent & 1:
            result = gf16_mul(result, a)
        a = gf16_mul(a, a)
        exponent >>= 1
    return result


def inverse_frobenius(a: int, power: int) -> int:
    return gf16_pow(a, 2 ** ((-power) % 4))


def skew_add(*polynomials: dict[int, int]) -> dict[int, int]:
    result: dict[int, int] = {}
    for poly in polynomials:
        for exponent, coefficient in poly.items():
            result[exponent] = result.get(exponent, 0) ^ coefficient
    return {exponent: c for exponent, c in result.items() if c}


def skew_mul(a: dict[int, int], b: dict[int, int]) -> dict[int, int]:
    """(t^i c)(t^j e) = t^(i+j) theta^j(c)e, right-normal form."""
    result: dict[int, int] = {}
    for i, c in a.items():
        for j, e in b.items():
            value = gf16_mul(inverse_frobenius(c, j), e)
            result[i + j] = result.get(i + j, 0) ^ value
    return {exponent: c for exponent, c in result.items() if c}


def skew_action(z: int, poly: dict[int, int]) -> int:
    result = 0
    for exponent, c in poly.items():
        result ^= gf16_mul(inverse_frobenius(z, exponent), c)
    return result


def check_norm_fold() -> dict[str, object]:
    s, u = 6, 4
    s2 = gf16_mul(s, s)
    su = gf16_mul(s, u)
    s2u = gf16_mul(s2, u)
    assert s2 ^ s ^ 1 == 0
    assert gf16_mul(u, u) ^ u == s2
    assert inverse_frobenius(s, 1) == s2
    assert inverse_frobenius(u, 1) == u ^ s

    d = {1: 1, 0: 1}
    h = {1: su, 0: s2u}
    left_cofactor = {1: su ^ s2, 0: 1 ^ su}
    right_cofactor = {0: s2}
    b = skew_mul(h, d)
    b_square = skew_mul(b, b)
    assert b == {2: s2u ^ 1, 1: s2, 0: s2u}
    assert skew_add(skew_mul(d, left_cofactor), skew_mul(b, right_cofactor)) == {0: 1}
    assert skew_action(1, b) == s
    assert skew_action(s, b) == 0
    assert b_square
    assert skew_action(1, b_square) == 0
    assert b_square == skew_mul(skew_mul(skew_mul(h, d), h), d)
    assert skew_mul(d, h) != b  # the factor order matters

    return {
        "field": "F_2[g]/(g^4+g+1)",
        "ordered_scalar_identity": "PASS",
        "good_source_action": "1*b=s != 0",
        "source_square_action": "1*b^2=0",
        "nonzero_source_square": True,
        "same_right_tail_shape": True,
        "scope": "Explicit coefficient arithmetic; the full simple ring is proved in the note.",
    }


Weyl = dict[tuple[int, int], Fraction]  # x^i p^j


def weyl_add(*polynomials: Weyl) -> Weyl:
    result: Weyl = {}
    for poly in polynomials:
        for key, value in poly.items():
            result[key] = result.get(key, Fraction(0)) + value
    return {key: value for key, value in result.items() if value}


def weyl_scale(coefficient: int, poly: Weyl) -> Weyl:
    return {key: coefficient * value for key, value in poly.items() if coefficient * value}


def weyl_mul(a: Weyl, b: Weyl) -> Weyl:
    """Exact PBW product for px-xp=1, without degree truncation."""
    from math import comb

    result: Weyl = {}
    for (i, j), ca in a.items():
        for (k, l), cb in b.items():
            for r in range(min(j, k) + 1):
                key = (i + k - r, j + l - r)
                coefficient = ca * cb * comb(j, r) * falling(k, r)
                result[key] = result.get(key, Fraction(0)) + coefficient
    return {key: value for key, value in result.items() if value}


def check_marked_matrix() -> dict[str, object]:
    one = {(0, 0): Fraction(1)}
    x = {(1, 0): Fraction(1)}
    p = {(0, 1): Fraction(1)}
    zero: Weyl = {}
    assert weyl_add(weyl_mul(p, x), weyl_scale(-1, weyl_mul(x, p))) == one
    assert weyl_add(weyl_mul(x, weyl_scale(-1, p)), weyl_mul(p, x)) == one
    assert weyl_add(weyl_mul(x, p), weyl_mul(p, x)) != one

    marked = [[x, zero, one], [zero, x, p]]
    recovery = [
        [p, weyl_scale(-1, one)],
        [weyl_mul(p, p), weyl_scale(-1, p)],
        [weyl_add(one, weyl_scale(-1, weyl_mul(x, p))), x],
    ]
    product = [
        [weyl_add(*(weyl_mul(marked[i][k], recovery[k][j]) for k in range(3)))
         for j in range(2)]
        for i in range(2)
    ]
    assert product == [[one, zero], [zero, one]]
    return {
        "coefficient_ring": "A_1(Q), px-xp=1",
        "scalar_certificate": "PASS",
        "marked_matrix_right_inverse": "PASS",
        "wrong_sign_rejected": True,
        "scope": "Exact displayed identities; non-surjectivity at H=0 uses PBW in the note.",
    }


def main() -> None:
    print(json.dumps({
        "polynomial_reconstruction": {
            "coefficient_ring": "M_2(Q)",
            "cases": [
                check_case("original_four_blocks", E11),
                check_case("mixed_tail_coefficients", IDENTITY),
            ],
        },
        "finite_centre_norm_control": check_norm_fold(),
        "full_scalar_reconstruction": check_full_scalar_reconstruction(),
        "marked_matrix_control": check_marked_matrix(),
        "scope": "Finite exact formulas and factor orders; no universal or formal theorem verification.",
    }, indent=2))


if __name__ == "__main__":
    main()


