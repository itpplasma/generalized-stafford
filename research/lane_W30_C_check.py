"""Exact leading relations and residue matrices for the Frobenius subring theorem."""

import sympy as sp

U, x, y, z = sp.symbols("U x y z")


def leading_column(p, h, support, variables, k, j):
    column = sp.zeros(h, 1)
    for i, variable in zip(support, variables):
        power, row = divmod(i + k, h)
        column[row] += U**power * variable**(p**(k + h*j))
    return column


def check_negative_laurent_index():
    # Over F₂(U), these columns come from r = u⁻¹c + d and U = u².
    cols = [leading_column(2, 2, (-1, 0), (x, y), k, j)
            for k, j in ((0, 0), (1, 0), (0, 1))]
    assert cols == [sp.Matrix([y, x/U]), sp.Matrix([x**2, y**2]),
                    sp.Matrix([y**4, x**4/U])]
    first = cols[0].row_join(cols[1]).det()
    second = cols[2].row_join(cols[1]).det()
    domain = sp.GF(2).frac_field(U)
    normal = lambda f: sp.Poly(f, x, y, domain=domain)
    # The two minors generate powers of both variables.
    sixth_x = (second - first**2) / (1/U - 1/U**2)
    assert normal(sixth_x - x**6).is_zero
    assert normal(second + sixth_x/U - y**6).is_zero


def check_moore_elimination():
    # For h=1 the three leading forms have coefficients U^(-1), 1 and U^2.
    p, support = 3, (-1, 0, 2)
    variables = (x, y, z)
    forms = [leading_column(p, 1, support, variables, 0, j)[0] for j in range(3)]
    coefficients = sp.Matrix([[U**(i * p**(2-j)) for i in support] for j in range(3)])
    expected = coefficients * sp.Matrix([v**9 for v in variables])
    domain = sp.GF(p).frac_field(U)
    for j, form in enumerate(forms):
        assert sp.Poly(form**(p**(2-j)) - expected[j], *variables, domain=domain).is_zero
    determinant = sp.expand(coefficients.det() * U**9)
    assert not sp.Poly(determinant, U, modulus=p).is_zero


def check_eigenvalue_orbits(p):
    eigenvalues = [z, z**p, z**(p**2)]
    z_operator = sp.diag(*eigenvalues)
    edges = sp.Matrix(3, 3, lambda i, j: int(eigenvalues[i]**p == eigenvalues[j]))
    assert edges * z_operator == z_operator**p * edges
    assert [int((edges**j).rank()) for j in range(4)] == [3, 2, 1, 0]

    # A fixed line survives exactly when this example has an algebraic eigenvalue.
    extended_z, extended_g = sp.diag(z_operator, 1), sp.diag(edges, 1)
    assert extended_g * extended_z == extended_z**p * extended_g
    assert (extended_g**4).rank() == 1
    assert (extended_z - sp.eye(4)).det() == 0


if __name__ == "__main__":
    check_negative_laurent_index()
    check_moore_elimination()
    for characteristic in (2, 3):
        check_eigenvalue_orbits(characteristic)
    print("PASS: signed Laurent columns, exact zero-dimensional minors and both residue orbits")
