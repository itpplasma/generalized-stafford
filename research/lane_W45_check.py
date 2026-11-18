"""Exact right-action, affine identity and rectangular transfer checks."""

from sympy import Function, Matrix, diag, eye, kronecker_product, symbols, zeros


def finite_string():
    # Row vectors in the three positions evaluate coefficients at 1, 2, 3.
    z = symbols('z')
    b = z * (z - 3)
    coeff = Matrix([[z, 1], [z + 2, z**2]])

    def action(c):
        return diag(*(c.subs(z, point) for point in (1, 2, 3)))

    x = kronecker_product(Matrix([[0, 0, 0], [-2, 0, 0], [0, -2, 0]]), eye(2))
    y = kronecker_product(Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]]), eye(2))
    assert x * action(coeff) == action(coeff.subs(z, z - 1)) * x
    assert y * action(coeff) == action(coeff.subs(z, z + 1)) * y
    assert y * x == action(b * eye(2))
    assert x * y == action(b.subs(z, z - 1) * eye(2))
    assert x**2 != zeros(6) and x**3 == zeros(6)
    assert x * action(coeff) != action(coeff.subs(z, z + 1)) * x


def heights():
    # The right actions X=-d/dz and Y=z have [X,Y]=1.
    z = symbols('z')
    for h in range(1, 7):
        v = sum((i + 1) * z**i for i in range(h))
        for m in range(5):
            leading = z**m * v
            assert leading.diff(z, h + m) == 0
            assert leading.diff(z, h + m - 1) != 0
            # The degree-zero coefficient YX acts before each power of X or Y.
            vc = -(z * v).diff(z)
            for k in range(1 - m, h + 2):
                correction = (-1)**k * vc.diff(z, k) if k >= 0 else vc * z**(-k)
                assert correction.diff(z, h + m - 1) == 0


def singular_weyl_identity():
    # On left columns X=d/dz, Y=z. Use two arbitrary function entries.
    z = symbols('z')
    f, g = [Function(name)(z) for name in ('f', 'g')]
    u1 = z * (z * f).diff(z) + (g - z * g.diff(z)) / 2
    u2 = z**2 * ((z * f).diff(z) - f) + z * g - z**2 * g.diff(z) / 2
    v2 = -f - (z * f).diff(z) + g.diff(z) / 2
    du = Matrix([u1.diff(z), u2.diff(z)])
    tail_term = Matrix([z * v2.diff(z), z**2 * v2.diff(z)])
    assert (du + tail_term - Matrix([f, g])).applyfunc(lambda e: e.expand()) == zeros(2, 1)
    # Interchanging the square-zero tail E12 and the rank-one H kills this term.
    assert (du - Matrix([f, g])).applyfunc(lambda e: e.expand()) != zeros(2, 1)


def rectangular_products():
    i = Matrix([[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]])
    j = Matrix([[0, 0, -1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, -1, 0, 0]])
    unit = eye(4)
    p = Matrix.vstack(unit, i)
    q = Matrix.hstack(-i, unit)
    e11, e21, e22 = [
        kronecker_product(Matrix(2, 2, values), unit)
        for values in ([1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1])
    ]
    assert q * p == zeros(4)
    assert (p * j * q).rank() == 4 and (p * j * q)**2 == zeros(8)
    assert q * e21 * p == unit
    assert (e11 * p) * (q * e21) + (e21 * p) * (q * e22) == eye(8)
    # Two terms at an element outside Q(i) attain the threshold q=2j at j=1.
    z = unit + j
    assert (z + i * z * (-i)) / 2 == unit and z * i != i * z


if __name__ == '__main__':
    finite_string()
    heights()
    singular_weyl_identity()
    rectangular_products()
    print('PASS: finite strings, right heights, singular Weyl identity and rectangular products')
