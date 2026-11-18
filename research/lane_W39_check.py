"""Exact controls for the prescribed-tail transfer and constant separation."""

from itertools import product
from math import factorial

from sympy import Matrix, Poly, cancel, diff, expand, eye, symbols, zeros


def check_prescribed_weyl_tail():
    # Normal symbols have x on the left and derivative powers on the right.
    x, deriv = symbols("x D")
    identity = eye(2)

    def compose(a, b):
        order = max(0, int(Poly(a, deriv).degree())) if a != 0 else 0
        return expand(sum(diff(a, deriv, j) * diff(b, x, j) / factorial(j)
                          for j in range(order + 1)))

    def multiply(a, b):
        return Matrix(2, 2, lambda i, j: sum(compose(a[i, k], b[k, j])
                                              for k in range(2)).expand())

    z = Matrix([[0, 1], [0, 0]])
    change = Matrix([[1, 0], [1, 1]])
    v = x * change
    left = Matrix([[deriv, 0], [deriv**2, 0]])
    right = change.inv() * Matrix([[0, 0], [1 - x * deriv, x / 2]])
    correction = identity - multiply(multiply(left, z * v), right)
    first = (change.inv() * correction / x).applyfunc(cancel)
    assert all(entry.is_polynomial(x, deriv) for entry in first)
    assert multiply(v, first) + multiply(multiply(left, z * v), right) == identity
    assert z * v != v * z

    p = Matrix([[1, 1], [0, 0]])
    inputs = [
        (Matrix([[1, 0], [0, 0]]), Matrix([[1, 2], [0, 1]])),
        (Matrix([[0, 0], [0, 1]]), Matrix([[1, 0], [2, 1]])),
        (Matrix([[2, 1], [0, 1]]), Matrix([[1, -2], [1, -1]])),
    ]
    for tail, base in inputs:
        anchor = x * base
        offset = Matrix([[1, 2], [3, 1]])
        row = (p * tail)[0, :]
        j = next(j for j in range(2) if row[j])
        section = zeros(2)
        section[j, :] = z[0, :] / row[j]
        q = section * change
        e = base.inv() * offset
        h = base.inv() * change
        assert p * tail * x * q == z * v and anchor * h == v
        assert offset * x == anchor * e
        common = multiply(left, p)
        second = multiply(x * q, right)
        u = multiply(h, first) - multiply(e * q, right)
        assert multiply(anchor, u) + multiply(offset + multiply(common, tail), second) == identity
        assert q.rank() == 1 and common[:, 1] == common[:, 0]

    # In the finite extension by 2x2 matrices, the first-coordinate row
    # line is invariant under diagonal Weyl operators. Its projector has a pole.
    projector = Matrix([[1, 0], [1 / x, 0]])
    denominator = x * deriv * identity
    integral_tail = multiply(projector, denominator)
    assert all(entry.is_polynomial(x, deriv) for entry in integral_tail)
    assert not multiply(denominator, projector)[1, 0].is_polynomial(x, deriv)
    witness = Matrix([[deriv, 0], [deriv**2, 0]])
    assert multiply(witness, projector) == witness
    second = Matrix([[1 - x * deriv, x / 4], [0, 0]])
    source = multiply(multiply(witness, integral_tail), x * identity)
    first = ((identity - multiply(source, second)) / x).applyfunc(cancel)
    assert all(entry.is_polynomial(x, deriv) for entry in first)
    assert multiply(x * identity, first) + multiply(source, second) == identity


def check_singular_separation():
    # F_4 = F_2[w]/(w^2+w+1), with a central degree unit g satisfying g^9=w.
    def mul(a, b):
        raw = (a if b & 1 else 0) ^ (a << 1 if b & 2 else 0)
        return raw ^ 7 if raw & 4 else raw

    def images(coefficients):
        rows = [[0] * 9]
        for site, scale in product(range(9), range(1, 4)):
            image = []
            for column in range(9):
                power = (site - column) % 9
                carry = 2 if power + column >= 9 else 1
                image.append(mul(scale, mul(carry, coefficients[power])))
            rows.append(image)
        return rows

    # In M_2(F_4[g]) take the square-zero z=E_12 and scalar mixers.
    # Their action on each surviving dual matrix coordinate is the map below.
    first = images([3, 2, 3, 1, 2, 0, 2, 3, 0])
    second = images([2, 0, 1, 3, 1, 1, 0, 3, 2])
    weights = [sum(a != b for a, b in zip(u, v))
               for i, u in enumerate(first) for j, v in enumerate(second) if i or j]
    assert min(weights) > 1
    assert len(weights) == 783

    # Radical layers for upper triangular 2x2 matrices acting on M_2.
    radical = Matrix([[0, 1], [0, 0]])
    basis = [eye(2)[:, i] * eye(2)[j, :] for i, j in product(range(2), repeat=2)]
    images_j = Matrix.hstack(*[(radical * b).reshape(4, 1) for b in basis])
    assert images_j.rank() == 2 and radical**2 == zeros(2)
    assert all(radical * radical * b == zeros(2) for b in basis)


def check_circle_rank():
    y = symbols("y")
    a, b = (1 - y**2) / (1 + y**2), 2 * y / (1 + y**2)
    half_turn = cancel(-b / (1 - a))
    assert cancel(a**2 + b**2) == 1 and cancel(b / (1 + a)) == y
    assert half_turn == -1 / y and cancel(-y * half_turn) == 1
    # The rational matrix of yJ and the complementary factors of 1-(yJ)^2.
    operator = Matrix([[0, -y], [half_turn, 0]])
    assert operator**2 == eye(2)
    assert (eye(2) - operator).rank() == (eye(2) + operator).rank() == 1


if __name__ == "__main__":
    check_prescribed_weyl_tail()
    check_singular_separation()
    check_circle_rank()
    print("PASS: three ordered Weyl identities, finite-extension projector, 783 sparse pairs, radical layers and circle ranks")
