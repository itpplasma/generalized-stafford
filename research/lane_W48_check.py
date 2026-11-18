"""Right-module recovery for a singular mixed tensor in a matrix Weyl algebra."""

from sympy import Function, Matrix, diff, expand, symbols


def matrix_certificate():
    z = symbols('z')
    first, second = (Function(name)(z) for name in ('f', 'g'))
    multiplier = Matrix([z**2/2 + 2*z, z**3/3 - z**2/2])

    # The tail has second column (X, zX) and zero first column, with X=d/dz.
    # H has first column multiplier and zero second column.
    right_cofactor = first + diff(z*first, z) - diff(second, z)
    offset = Matrix([z + 3, z**2]) * right_cofactor
    correction = multiplier * diff(right_cofactor, z)

    left_cofactor = Matrix([-z*first + second, -z**2*first + z*second])
    left_cofactor -= multiplier * right_cofactor
    result = left_cofactor.diff(z) + offset + correction
    assert (result - Matrix([first, second])).applyfunc(expand) == Matrix([0, 0])


def artinian_tail():
    a, b, c, d = symbols('a b c d')
    multiple = Matrix([[a, b], [c, d]]) * Matrix([[0, 1], [0, 0]])
    assert multiple.det() == 0
    assert multiple.rank() == 1


if __name__ == '__main__':
    matrix_certificate()
    artinian_tail()
    print('PASS: mixed singular tail recovered in the matrix Weyl algebra and rank-one Artinian obstruction')
