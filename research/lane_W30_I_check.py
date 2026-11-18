"""Right actions and normalized traces at the degree-six level of the two towers."""

from sympy import GF, Matrix, Poly, symbols
from sympy.polys.matrices import DomainMatrix


def check_finite_level():
    x = symbols("x")
    modulus = Poly(x**6+x**3+1, x, modulus=5)
    assert modulus.is_irreducible
    columns = [Poly(x**(5*j), x, modulus=5).rem(modulus) for j in range(6)]
    frobenius = DomainMatrix.from_Matrix(
        Matrix(6, 6, lambda i, j: columns[j].nth(i))
    ).convert_to(GF(5))
    identity = frobenius**0
    # The two right actions are inverse Frobenius on their respective towers.
    right_u, right_w = frobenius**3, frobenius**2
    assert right_u**2 == right_w**3 == identity
    assert right_u*right_w*frobenius == identity
    assert (right_u-identity).rank() == 3
    assert (right_w-identity).rank() == 4
    assert (right_u-identity).vstack(right_w-identity).rank() == 5
    trace = sum((frobenius**j for j in range(6)), identity-identity)
    assert trace.rank() == 1 and trace*right_u == trace*right_w == trace
    # Six equals one in F_5, so the ordinary trace here is already normalized.
    assert trace.to_Matrix()[:, 0] == Matrix([1, 0, 0, 0, 0, 0])


if __name__ == "__main__":
    check_finite_level()
    print("PASS: inverse tower actions, operator kernel, common fixed field and trace at degree six")
