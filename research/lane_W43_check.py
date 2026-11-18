"""Exact matrix controls for right denominators and kernel lifting."""

from itertools import product

from sympy import GF, Matrix, diag, eye, zeros
from sympy.polys.matrices import DomainMatrix


def rank(matrix, prime):
    return DomainMatrix.from_Matrix(matrix).convert_to(GF(prime)).rank()


def row_shift(size, step=1):
    shift = zeros(size)
    for row in range(size):
        shift[row, (row + step) % size] = 1
    return shift


def check_denominator():
    size = 7
    basis = eye(size)
    h = row_shift(size)
    g = row_shift(size, 3)
    g[4, :] += g[5, :]
    projection = eye(size)
    projection[0, :] = zeros(1, size)
    projection[1, :] = -basis[3, :]
    d = projection * g
    e = basis[0, :]

    def word(x, y):
        return x * y * x + y.inv() * x * y + y

    assert e * d == zeros(1, size)
    assert e * g * projection != zeros(1, size)
    assert e * word(d, h) == basis[1, :] + basis[3, :]
    for prime in (2, 3, 5):
        assert rank(d, prime) == size - 2
        assert rank(Matrix.hstack(d, h * d, h**2 * d), prime) == size
    for row in range(size):
        change = zeros(size)
        change[3, row] = 1
        lifted_d = Matrix.vstack(Matrix.hstack(d, change), Matrix.hstack(zeros(size), d))
        lifted_h = diag(h, h)
        value = word(lifted_d, lifted_h) * lifted_d
        assert e * value[:size, :size] == zeros(1, size)
        assert e * value[:size, size:] == basis[row, :]


def check_projector_variation():
    k = 3
    size = 2 * k + 1
    shift = row_shift(size)
    for prime in (2, 3, 5):
        for s, s_prime in product(range(prime), repeat=2):
            if s or s_prime:
                assert rank((s * shift - s_prime * eye(size))[:k, :], prime) == k

    basis = eye(5)
    h = basis.elementary_col_op(op='n<->m', col1=0, col2=2)
    tangent = zeros(5)
    tangent[0, 1] = 1
    ell = basis[0, :]
    eta = ell * tangent
    y = basis[:, 1]
    variation = h * tangent - tangent * h
    assert (eta * h * y)[0] == 1
    assert (ell * variation * y)[0] == -1


def check_middle_homology():
    for size in (3, 5, 7):
        a = eye(size)
        a[-1, -1] = 0
        p = row_shift(size)
        b = Matrix.vstack(-p, eye(size))
        c = Matrix.hstack(a, a * p)
        assert c * b == zeros(size)
        assert Matrix.hstack(a, p * a) * b != zeros(size)
        for prime in (2, 3, 5):
            assert c.cols - rank(c, prime) - rank(b, prime) == size - rank(a, prime) == 1


if __name__ == '__main__':
    check_denominator()
    check_projector_variation()
    check_middle_homology()
    print('PASS: rational-word first variations, projector signs and middle homology in characteristics 2, 3, 5')
