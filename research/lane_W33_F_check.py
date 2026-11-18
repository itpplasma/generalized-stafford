"""Exact checks of ordered factorizations, singular fibres and the quaternion example."""

from itertools import product

from sympy import GF, I, Matrix, Poly, diag, eye, symbols, zeros
from sympy.polys.matrices import DomainMatrix


def independent_rows(matrix, prime):
    over_field = DomainMatrix.from_Matrix(matrix).convert_to(GF(prime))
    return list(over_field.transpose().rref()[1])


def convolution_columns(n, q, dimension):
    groups = [[] for _ in range(n + q - 1)]
    for column, row in product(range(q), range(n)):
        groups[column + row].append(column * n + row)
    basis = []
    for indices in groups:
        for index in indices[1:]:
            v = zeros(n * q, 1)
            v[indices[0]] = -1
            v[index] = 1
            basis.append(v)
    assert len(basis) == (n - 1) * (q - 1)
    assert len(basis) >= dimension
    return Matrix.hstack(*basis[:dimension])


def projector_factorization(n, j, prime):
    q = 1 + (n * j + n - 2) // (n - 1)
    columns = convolution_columns(n, q, n * j)
    unit = eye(n)
    cycle = unit[:, list(range(1, n)) + [0]]
    failed_reversals = 0
    for tail in (0, 1, prime - 1):
        a = Matrix([1] + [tail] * (n - 1))
        b = Matrix([[1 - tail * (n - 1)] + [1] * (n - 1)])
        p = (a * b) % prime
        assert (p * p - p) % prime == zeros(n)
        e = unit - p
        projected = diag(*([e] * q)) * columns
        pivots = independent_rows(projected, prime)
        assert len(pivots) == n * j
        left_inverse = projected[pivots, :].inv_mod(prime) * eye(n * q)[pivots, :]
        right = diag(*([cycle.T * e] * q)) * columns
        reversed_right = diag(*([e * cycle.T] * q)) * columns
        for t in range(prime):
            d = ((e + t * p) * cycle) % prime
            left = left_inverse * diag(*([d] * q))
            assert (left * right) % prime == eye(n * j)
            failed_reversals += (left * reversed_right) % prime != eye(n * j)
            for degree in range(1, 3):
                for coefficients in product(range(prime), repeat=degree):
                    value = unit
                    for coefficient in coefficients:
                        value = (value * d + coefficient * unit) % prime
                    assert len(independent_rows(value, prime)) >= n - 2 * degree
    assert failed_reversals


def quaternion_identity():
    u, v, w = symbols("u v w")
    unit = eye(2)
    i = diag(I, -I)
    j = Matrix([[0, 1], [-1, 0]])
    k = i * j
    d = unit + u * i + v * j + w * k
    c = -u * unit - 2 * i + w * j
    b = -v * unit - w * i - 2 * j
    first = d * (u * i + v * j + 2 * w * k)
    assert (first + i * d * c + j * d * b).expand() == 4 * unit
    assert (first + c * d * i + b * d * j).expand() != 4 * unit
    adjugate = d.adjugate()
    assert (adjugate + d).expand() == 2 * unit
    assert (adjugate * d).expand() == d.det() * unit
    assert (d * adjugate).expand() == d.det() * unit


def quotient_identities():
    t = symbols("t")
    p = 3 * t**2 - 2 * t**3
    error = t**2 - t
    assert (p - t + (2 * t - 1) * error).expand() == 0
    assert (p**2 - p - error**2 * (4 * t**2 - 4 * t - 3)).expand() == 0
    for prime in (2, 3, 5):
        a = Matrix([[prime, 1], [0, 1 + prime]])
        e = a
        for _ in range(3):
            e = (3 * e**2 - 2 * e**3) % prime**6
        assert (e * e - e) % prime**6 == zeros(2)
        assert (a - e) % prime == zeros(2)
    c = Matrix([[0, 1], [0, 0]])
    r = c.T
    h = diag(2, 1)
    x = r * c
    assert x**5 == x**5 * x * h
    assert c * h * r * c == c and c * r * h * c != c


def prime_degree_specialization():
    x, t = symbols("x t")
    cycle = eye(3)[:, [1, 2, 0]]
    point = diag(x, 1, 1) * cycle
    poly = Poly(point.charpoly(t).as_expr(), t, x, modulus=2)
    assert poly == Poly(t**3 + x, t, x, modulus=2)
    assert poly.resultant(poly.diff(t)) == Poly(x**2, x, modulus=2)
    chart = (point * cycle.T).charpoly(t).all_coeffs()[2]
    assert Poly(chart, x, modulus=2).is_one
    assert (t * cycle.T).charpoly().all_coeffs()[2] == 0


if __name__ == "__main__":
    for size, copies, characteristic in [(2, 1, 3), (3, 2, 2), (4, 2, 3), (5, 1, 2)]:
        projector_factorization(size, copies, characteristic)
    print("PASS cyclic permutation, right-factor order and polynomial ranks at split fibres")
    quaternion_identity()
    print("PASS symbolic quaternion identity, both adjugate products and reversed-order controls")
    quotient_identities()
    print("PASS integral idempotent lift, mixed characteristics and ordered rank-one inverse")
    prime_degree_specialization()
    print("PASS separability and an explicit open chart at a prime-degree constant")
