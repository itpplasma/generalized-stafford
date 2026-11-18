"""Exact checks for coefficient selection and the right factor at the Nagata anchor."""

from math import factorial

import sympy as sp


def quaternion_rows():
    t = sp.symbols("T")
    one = sp.eye(2)
    a = sp.diag(sp.I, -sp.I)
    b = sp.Matrix([[0, 1], [-1, 0]])
    zero = sp.zeros(2)
    upper = sp.BlockMatrix([[t * one, a, zero], [zero, t**2 * one, b]]).as_explicit()
    kernel = sp.Matrix.vstack(one, -t * a.inv(), t**3 * b.inv() * a.inv())
    assert upper * kernel == sp.zeros(4, 2)
    for weight in (3, 4):
        row = sp.Matrix.hstack(-t**weight * one, zero, a * b)
        assert (row * kernel).expand() == (t**3 - t**weight) * one
        square = sp.Matrix.vstack(upper, row)
        assert square.subs(t, 2).rank() == (4 if weight == 3 else 6)

    old = sp.BlockMatrix([[one, a], [b, b * a]]).as_explicit()
    relation = sp.Matrix.vstack(-a, one)
    annihilator = sp.Matrix.hstack(-b, one)
    assert old * relation == sp.zeros(4, 2)
    assert annihilator * old == sp.zeros(2, 4)
    for n in (1, 2, 5):
        new_a, new_b = a + t**n * b, b + t**n * a
        perturbed = sp.BlockMatrix([[one, new_a], [new_b, new_b * new_a]]).as_explicit()
        lift = sp.Matrix.vstack(-new_a, one)
        assert (perturbed * lift).expand() == sp.zeros(4, 2)
        error = annihilator * (perturbed - old) * relation
        assert error.expand() == t ** (2 * n) * a * b
        assert a * b != b * a
    print("PASS quaternion row weights 3 and 4 and valuation error of exact order 2N")


def common_positive_element():
    t = sp.symbols("t")

    def positive_part(x):
        return x / (x**2 + 2)

    pi = positive_part(t) * positive_part(t - 2) * positive_part(1 / t)
    numerator, denominator = [
        sp.Poly(f, t, modulus=5) for f in sp.fraction(sp.together(pi))
    ]

    def order_at(poly, point):
        factor = sp.Poly(t - point, t, modulus=5)
        order = 0
        while poly.eval(point) == 0:
            poly = poly.exquo(factor)
            order += 1
        return order

    orders = [order_at(numerator, x) - order_at(denominator, x) for x in (0, 2)]
    orders.append(denominator.degree() - numerator.degree())
    assert orders == [2, 1, 3]
    print("PASS common element at 0, 2 and infinity over F5 with values 2, 1, 3")


def noncentral_certificate():
    w = sp.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    d = w - sp.eye(3)
    c = sp.diag(1, 3, 4)
    previous = w.inv() * c * w
    difference = previous - c
    assert c * d - d * previous == difference
    inverse = difference.inv_mod(5)
    certificate = d * (-previous * inverse) + c * d * inverse
    assert certificate.applyfunc(lambda x: x % 5) == sp.eye(3)
    for scalar in range(5):
        assert sp.ones(1, 3) * d.row_join(scalar * d) == sp.zeros(1, 6)
    print("PASS right certificate and failure of all five central choices in the test matrices")


def kernel_grading():
    flip = sp.Matrix([[0, 1], [1, 0]])
    sign = sp.diag(1, -1)
    basis = [sp.eye(2), flip, sign, flip * sign]
    assert sp.Matrix.hstack(*(entry.reshape(4, 1) for entry in basis)).det() % 5
    for i, left in enumerate(basis):
        for j, right in enumerate(basis):
            factor = -1 if i & 2 and j & 1 else 1
            assert left * right == factor * basis[i ^ j]
    def character(i, j):
        return (-1) ** bin(int(i) & int(j)).count("1")

    characters = sp.Matrix(8, 8, character)
    assert characters * characters.T == 8 * sp.eye(8)
    print("PASS four matrix degrees and eight independent sign characters")


def right_factor_order():
    z = sp.symbols("z")
    for m in range(1, 16):
        value = z**m
        for j in range(m):
            value = -sp.diff(value, z)
            expected = (-1) ** (j + 1) * factorial(m) // factorial(m - j - 1)
            assert value == expected * z ** (m - j - 1)
            if j < m - 1:
                assert value.subs(z, 0) == 0
        assert value * (-1) ** m / factorial(m) == 1
    print("PASS exact Nagata right-factor orders 0 through 14")


if __name__ == "__main__":
    quaternion_rows()
    common_positive_element()
    noncentral_certificate()
    kernel_grading()
    right_factor_order()
