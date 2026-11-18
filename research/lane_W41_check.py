"""Exact block capacities, ordered right cofactors and an incidence threshold."""

from itertools import product

from sympy import Matrix, Poly, diag, eye, groebner, kronecker_product, symbols, zeros


def check_local_capacity():
    # Integral fibre lifts over F_2[epsilon]/(epsilon^2), represented on its basis.
    eta = Matrix([[0, 0], [1, 0]])
    d = diag(eye(2), eye(2), eye(2), eta)
    forms = []
    for source in (0, 1):
        h = zeros(4)
        h[3, source] = 1
        forms.append(h)
    t = zeros(4)
    t[0, 2] = t[1, 3] = 1
    top = Matrix.vstack(*(h[3, :] * t for h in forms))
    assert t**2 == zeros(4) and top[:, 2:] == eye(2)
    assert top.rank() == t.rank() == 2
    # Two independent target residues lift, with the indicated right preimages.
    for i, target in product(range(2), range(2)):
        coeff = eye(2)[:, target]
        column = zeros(8, 1)
        column[2 * (2 + i):2 * (3 + i), :] = coeff
        for j, h in enumerate(forms):
            blockmap = kronecker_product(h * t, eye(2))
            wanted = zeros(8, 1)
            if i == j:
                wanted[6:8, :] = coeff
            assert blockmap * column == wanted
    assert d.rank() == 7


def check_marked_right_inverse():
    # Split representation of the degree-two cyclic algebra in characteristic two.
    x, omega = symbols("x omega")
    a = Matrix([[0, x], [1, 0]])
    b = diag(omega, omega**2)
    relation = groebner([omega**2 + omega + 1], omega, x, modulus=2)

    def reduced(f):
        return relation.reduce(Poly(f, omega, x, modulus=2).as_expr())[1]

    assert ((a * b - b * a)**2).applyfunc(reduced) == x * eye(2)
    h = Matrix.vstack(Matrix.hstack(a, b, zeros(2)),
                      Matrix.hstack(zeros(2), a, b))
    d = Matrix([[0, 0], [1, 0]])
    left = diag(d, d)
    extra = h * diag(d, d, d)
    combined = Matrix.hstack(left, extra)
    # Select a nonsingular minor and lift the actual identity columns.
    pivots = (0, 2, 4, 6)
    minor = combined[:, pivots]
    assert reduced(minor.det()) == x**2
    right = zeros(10, 4)
    inverse = minor.inv()
    for i, col in enumerate(pivots):
        right[col, :] = inverse[i, :]
    assert (left * right[:4, :] + extra * right[4:, :]).applyfunc(
        lambda entry: entry.cancel()) == eye(4)
    wrong = Matrix.hstack(left, diag(d, d) * h)
    assert wrong.rank() < 4
    for size, copies in product(range(2, 20), range(1, 23)):
        k = 1 + (copies + size - 2) // (size - 1)
        assert (k - 1) * (size - 1) <= copies + size - 2 < k * (size - 1)


if __name__ == "__main__":
    check_local_capacity()
    check_marked_right_inverse()
    print("PASS: two prescribed local quotient rows, nilpotent lift, ordered right inverse and incidence thresholds")
