"""Exact controls for one-multiplier generation and the right Weyl action."""

from sympy import Matrix, eye, symbols, zeros


def check_permutation_orbit(n):
    shift = zeros(n)
    for col in range(n):
        shift[(col + 1) % n, col] = 1
    last = eye(n)[:, -1]
    tests = Matrix.hstack(*(shift**j * last for j in range(n)))
    assert tests.rank() == n
    witness = tests[:, :-1].T.nullspace()[0].T
    assert witness * tests[:, :-1] == zeros(1, n - 1)
    assert (witness * tests[:, -1])[0] != 0

    x = symbols('x')
    multiplier = Matrix(n, n, lambda i, j: (i + 1) ** (j + 1) + (i - j) * x)
    constant_action = multiplier.subs(x, 0)
    forbidden = Matrix.hstack(last, constant_action * last)
    assert forbidden.rank() == 2
    for row in forbidden.T.nullspace():
        assert row.T * last == zeros(1)
        assert row.T * constant_action * last == zeros(1)


def check_weyl_order(n):
    y = symbols('y')
    row = Matrix([[y**j + (j + 1) * y + 1 for j in range(n)]])
    projection = eye(n)
    projection[-1, -1] = 0
    complement = eye(n) - projection

    def anchor(v):
        return v.diff(y) * projection + v * complement

    # On right rows, x differentiates and the derivative generator multiplies by y.
    first = -y * anchor(row) * projection + anchor(row) * complement
    second = anchor(y * row) * projection
    assert (first + second - row).applyfunc(lambda f: f.expand()) == zeros(1, n)
    reversed_second = y * anchor(row) * projection
    assert (first + reversed_second - row).applyfunc(lambda f: f.expand()) != zeros(1, n)


if __name__ == '__main__':
    for size in range(3, 9):
        check_permutation_orbit(size)
        check_weyl_order(size)
    print('PASS: orbit lengths 2–7, constant row obstructions and ordered Weyl certificates')
