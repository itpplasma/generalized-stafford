"""Exact controls for coefficient recovery and words at a generic divisor."""

from itertools import product

from sympy import Matrix, Rational, diag, eye, symbols, zeros


def quaternion_projection():
    i = Matrix([[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]])
    j = Matrix([[0, 0, -1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, -1, 0, 0]])
    basis = [eye(4), i, j, i * j]
    coords = symbols('a b c e')
    d = sum((x * u for x, u in zip(coords, basis)), zeros(4))
    projection = d + i * d * (-i)
    assert projection == 2 * (coords[0] * eye(4) + coords[1] * i)
    projected_basis = Matrix.hstack(*[(u + i * u * (-i))[:, 0] for u in basis])
    assert projected_basis.rank() == 2
    assert d + i * d * i != projection

    z = eye(4) + i + j
    pivot = Matrix.vstack(Matrix.hstack(eye(4), i), Matrix.hstack(zeros(4), eye(4)))
    extra_column = Matrix.vstack(j, i * j)
    extra_row = Matrix.hstack(eye(4), -j)
    top = diag(z.inv(), z.inv()) * pivot.inv() * (eye(8) - extra_column * z * extra_row)
    p = Matrix.hstack(pivot, extra_column)
    q = Matrix.vstack(top, extra_row)
    assert p * diag(z, z, z) * q == eye(8)
    v = Matrix.vstack(j, eye(4))
    assert extra_row * v == zeros(4)
    u = (top * v)[:4, :]
    w = (pivot.inv() * v)[:4, :]
    assert w * u.inv() == z
    assert u.inv() * w != z


def independent_words():
    size = 28
    half = size // 2
    basis = eye(size)
    coeff = diag(*([1] * half + [-1] * half))

    def row(index):
        return basis[index, :] + basis[index + half, :]

    divisor = zeros(size)
    for parent in range(3):
        left, right = row(2 * parent + 1), row(2 * parent + 2)
        divisor[parent, :] = (left + right) * Rational(1, 2)
        divisor[parent + half, :] = (left - right) * Rational(1, 2)

    outputs = []
    for degree in range(3):
        for letters in product((0, 1), repeat=degree + 1):
            value = row(0)
            index = 0
            for letter in letters[:-1]:
                if letter:
                    value = value * coeff
                value = value * divisor
                index = 2 * index + 1 + letter
            if letters[-1]:
                value = value * coeff
            expected = row(index) * coeff if letters[-1] else row(index)
            assert value == expected
            outputs.append(value)
    assert Matrix.vstack(*outputs).rank() == len(outputs) == 14
    assert (coeff - basis).rank() == size // 2


def peeled_denominator():
    size = 8
    divisor = diag(zeros(4), zeros(4))
    for base in (0, 4):
        for i in range(base, base + 3):
            divisor[i, i + 1] = 1
    assert size - divisor.rank() == 2
    for power in (1, 2, 3):
        columns = (divisor**power).nullspace()
        denominator = Matrix.hstack(*columns)
        assert denominator.rank() == 2 * power
        assert divisor**power * denominator == zeros(size, 2 * power)


if __name__ == '__main__':
    quaternion_projection()
    independent_words()
    peeled_denominator()
    print('PASS: right quotient extraction, sharp quaternion bound, independent words and denominator ranks')
