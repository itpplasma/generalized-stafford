#!/usr/bin/env python3
"""Exact finite checks for the finite-centre specialization note.

Standard library only. Finite identities are not a universal Stafford proof.
The coefficient stage F_4[u,u^-1;Frobenius] used for the skew calculation is
not simple. The full algebraic-closure coefficient ring is simple by the
separate written proof, not by this calculation.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from typing import Mapping


def poly_remainder(a: int, b: int) -> int:
    """Remainder of binary coefficient polynomials, not integer division."""
    if a < 0 or b <= 0:
        raise ValueError("Expected a nonnegative numerator and positive divisor")
    degree_b = b.bit_length() - 1
    while a and a.bit_length() - 1 >= degree_b:
        a ^= b << (a.bit_length() - 1 - degree_b)
    return a


def irreducible(f: int) -> bool:
    degree = f.bit_length() - 1
    if degree < 1:
        return False
    # A reducible monic polynomial has a monic divisor of degree <= degree/2.
    for n in range(1, degree // 2 + 1):
        for g in range(1 << n, 1 << (n + 1)):
            if poly_remainder(f, g) == 0:
                return False
    return True


def first_irreducible(degree: int) -> int:
    if degree < 1:
        raise ValueError("Degree must be positive")
    for f in range((1 << degree) + 1, 1 << (degree + 1), 2):
        if irreducible(f):
            return f
    raise RuntimeError(f"No irreducible polynomial found in degree {degree}")


def field_mul(a: int, b: int, modulus: int) -> int:
    degree = modulus.bit_length() - 1
    if not (0 <= a < (1 << degree) and 0 <= b < (1 << degree)):
        raise ValueError("Field element outside the fixed binary basis")
    product = 0
    while b:
        if b & 1:
            product ^= a
        b >>= 1
        a <<= 1
        if a & (1 << degree):
            a ^= modulus
    return product


def field_pow(a: int, n: int, modulus: int) -> int:
    if n < 0:
        raise ValueError("Exponent must be nonnegative")
    value = 1
    while n:
        if n & 1:
            value = field_mul(value, a, modulus)
        a = field_mul(a, a, modulus)
        n >>= 1
    return value


def field_inverse(a: int, modulus: int) -> int:
    if not a:
        raise ZeroDivisionError("Zero has no field inverse")
    return field_pow(a, (1 << (modulus.bit_length() - 1)) - 2, modulus)


GF4_MODULUS = 0b111  # omega^2 + omega + 1


@dataclass(frozen=True)
class Skew:
    """Finite sum c_(i,j) u^i z^j, c in F_4, z central, u c=c^2 u."""
    terms: Mapping[tuple[int, int], int]

    def __post_init__(self) -> None:
        if any(j < 0 or not 0 <= c < 4 for (i, j), c in self.terms.items()):
            raise ValueError("Invalid parameter degree or coefficient")
        object.__setattr__(self, "terms", {key: c for key, c in self.terms.items() if c})

    def __add__(self, other: Skew) -> Skew:
        result = dict(self.terms)
        for key, value in other.terms.items():
            result[key] = result.get(key, 0) ^ value
        return Skew(result)

    def multiply(self, other: Skew, *, twisted: bool = True) -> Skew:
        result: dict[tuple[int, int], int] = {}
        for (i, j), a in self.terms.items():
            for (k, ell), b in other.terms.items():
                # Frobenius has order two on this finite coefficient stage.
                image_b = field_mul(b, b, GF4_MODULUS) if twisted and i % 2 else b
                key = (i + k, j + ell)
                result[key] = result.get(key, 0) ^ field_mul(a, image_b, GF4_MODULUS)
        return Skew(result)

    def __mul__(self, other: Skew) -> Skew:
        return self.multiply(other)


Matrix = list[list[int]]


def mat_mul(a: Matrix, b: Matrix) -> Matrix:
    if not a or not b or len(a[0]) != len(b):
        raise ValueError("Incompatible matrix dimensions")
    if any(len(row) != len(a[0]) for row in a) or any(len(row) != len(b[0]) for row in b):
        raise ValueError("Ragged matrix")
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) % 2
             for j in range(len(b[0]))] for i in range(len(a))]


def mat_add(a: Matrix, b: Matrix) -> Matrix:
    if len(a) != len(b) or any(len(ar) != len(br) for ar, br in zip(a, b)):
        raise ValueError("Incompatible matrix dimensions")
    return [[x ^ y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def mat_identity(n: int) -> Matrix:
    return [[int(i == j) for j in range(n)] for i in range(n)]


def regular_representation(a: int, modulus: int) -> Matrix:
    degree = modulus.bit_length() - 1
    columns = [field_mul(a, 1 << j, modulus) for j in range(degree)]
    return [[(columns[j] >> i) & 1 for j in range(degree)] for i in range(degree)]


class Checks:
    def __init__(self) -> None:
        self.count = 0
        self.messages: list[str] = []

    def require(self, condition: bool, message: str) -> None:
        self.count += 1
        if not condition:
            raise AssertionError(message)

    def record(self, message: str) -> None:
        self.messages.append(message)


def run() -> dict[str, object]:
    checks = Checks()
    checks.require(irreducible(GF4_MODULUS), "F_4 polynomial is irreducible")
    one = Skew({(0, 0): 1})
    zero = Skew({})
    u = Skew({(1, 0): 1})
    z = Skew({(0, 1): 1})
    omega = Skew({(0, 0): 2})
    omega_squared = omega * omega
    d = u + one  # Characteristic two: u-1=u+1.
    checks.require(omega_squared + omega + one == zero, "omega^2+omega+1=0")
    checks.require(u * omega_squared == omega * u, "Correct Frobenius multiplication order")
    checks.require(d * omega_squared + omega * d == one, "Exact simple-ring input certificate")
    checks.record("PASS: 1=(u-1)omega^2+omega(u-1), with skew multiplication")
    wrong_commutative = d.multiply(omega_squared, twisted=False) + omega.multiply(d, twisted=False)
    checks.require(wrong_commutative != one, "Commutative-multiplication negative control")
    checks.require(d * omega_squared + omega_squared * d != one, "Incorrect source negative control")
    checks.record("PASS: incorrect coefficient ordering and incorrect source rejected")

    # H=omega/f, U=omega^2, V=f. Common denominator f gives
    # H_0=omega, U_0=omega^2*f, V_0=f^2.
    f = z * z + z
    H0, U0, V0 = omega, omega_squared * f, f * f
    checks.require(f * d == d * f and f * omega == omega * f, "Parameter polynomial is central")
    checks.require(f * f == d * U0 * f + H0 * d * V0, "Cleared denominator identity (2)")
    checks.record("PASS: ordered common-denominator identity f^2=dU_0f+H_0dV_0")

    e = [[1, 0], [0, 0]]
    h = [[0, 1], [0, 0]]
    v = [[0, 0], [1, 0]]
    i2 = mat_identity(2)
    full_corner = mat_mul(mat_mul(mat_mul(e, h), v), e)
    compressed = mat_mul(mat_mul(mat_mul(mat_mul(e, h), e), v), e)
    cross = mat_mul(mat_mul(mat_mul(mat_mul(e, h), mat_add(i2, e)), v), e)
    checks.require(full_corner == e, "Full product has nonzero (1,1) corner")
    checks.require(compressed == [[0, 0], [0, 0]], "Product of compressed factors vanishes")
    checks.require(mat_add(compressed, cross) == full_corner, "Exact missing cross term")
    checks.record("PASS: corner compression fails by the explicitly retained cross term")

    field_records: list[dict[str, int]] = []
    for degree in range(1, 9):
        modulus = first_irreducible(degree)
        checks.require(irreducible(modulus), "Field modulus passed irreducibility test")
        size = 1 << degree
        roots, solutions = [], []
        for a in range(size):
            value = field_mul(a, a, modulus) ^ a
            if value == 0:
                roots.append(a)
            else:
                inverse = field_inverse(value, modulus)
                checks.require(field_mul(value, inverse, modulus) == 1, "Finite-field inverse identity")
                solutions.append(a)
        checks.require(roots == [0, 1], "z^2-z has exactly two roots")
        checks.require(len(solutions) == size - 2, "Specialization count")
        if degree == 1:
            checks.require(not solutions, "No base-field solution")
        else:
            alpha = 2  # Residue class of the polynomial variable, degree >=2.
            c = regular_representation(alpha, modulus)
            f_c = mat_add(mat_mul(c, c), c)
            f_alpha = field_mul(alpha, alpha, modulus) ^ alpha
            checks.require(f_alpha != 0, "Degree >=2 generator is not a base-field point")
            inverse_matrix = regular_representation(field_inverse(f_alpha, modulus), modulus)
            checks.require(mat_mul(f_c, inverse_matrix) == mat_identity(degree), "Right companion-matrix inverse")
            checks.require(mat_mul(inverse_matrix, f_c) == mat_identity(degree), "Left companion-matrix inverse")
            checks.require(f_c == regular_representation(f_alpha, modulus), "Polynomial evaluation commutes with representation")
        field_records.append({"degree": degree, "modulus_binary_as_integer": modulus,
                              "number_of_good_specializations": len(solutions)})
    checks.record("PASS: no F_2 point; companion-matrix certificates in every checked degree 2..8")
    return {"status": "PASS", "checks": checks.count, "messages": checks.messages,
            "fields": field_records,
            "scope": "Finite identities and negative controls only; the universal target is not proved."}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Print a structured exact-check report")
    args = parser.parse_args()
    result = run()
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for message in result["messages"]:
            print(message)
        print(f"PASS: {result['checks']} exact checks")
        print(result["scope"])


if __name__ == "__main__":
    main()
