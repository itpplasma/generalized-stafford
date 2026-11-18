"""Exact noncentral balancing, power-rank, and finite-field corner checks."""

from sympy import I, Matrix, Poly, Symbol, diff, eye, expand, kronecker_product, simplify, zeros


def twisted_powers():
    # Rational quaternions; conjugation by h cyclically permutes i, j, ij.
    i = Matrix.diag(I, -I)
    j = Matrix([[0, 1], [-1, 0]])
    h = eye(2) + i + j + i*j
    sigma_i = (h*i*h.inv()).applyfunc(simplify)
    assert sigma_i == j
    left, right = Symbol("L"), Symbol("R")
    x_left, x_right = h*left+j, h*right+j
    delta_i = (x_left*i-sigma_i*x_left).applyfunc(expand)
    assert delta_i != zeros(2) and all(not entry.has(left) for entry in delta_i)
    a, b = i+eye(2)*left**2, j*i+eye(2)*right
    # Twisted tensors map to a(L) h b(R); ordinary tensors to a(L)b(R).
    assert (a*sigma_i*h*b-a*h*i*b).applyfunc(expand) == zeros(2)
    theta = (a*x_right*b-a*x_left*b).applyfunc(expand)
    assert theta == (a*h*b*(right-left)).applyfunc(expand)
    assert (a*h*i*b-a*(h.inv()*i*h)*h*b).applyfunc(expand) != zeros(2)

    for n in (1, 2, 4):
        degree = 2*n
        q = (right**2-1)**n
        difference = Poly(q-(left**2-1)**n, left, right).exquo(Poly(right-left, left, right))
        coefficients = Matrix(degree, degree, lambda u, v: difference.nth(u, v))
        assert coefficients.rank() == degree
        # q=(x-j)^2-h^2 differs from Y^2-1 by an invertible quaternion.
        assert h.det() != 0 and difference.total_degree() < degree


def finite_length_certificate():
    y, t = Symbol("y"), Symbol("T")
    for n in range(1, 7):
        first = Poly(1, t)
        second = Poly(1, t)
        for j in range(n):
            first *= Poly(t+j+1, t)
            second *= Poly(t-j, t)
        assert first.gcd(second).is_one
        for m in range(n+3):
            assert diff(y**(n+m), y, n) == first.eval(m)*y**m
            assert y**n*diff(y**m, y, n) == second.eval(m)*y**m


def twisted_separability():
    # alpha^2=2 over F5, and Frobenius acts by alpha -> -alpha.
    alpha = Matrix([[0, 2], [1, 0]])
    unit = eye(2)
    tensor = kronecker_product
    def reduce(matrix):
        return matrix.applyfunc(lambda entry: int(entry) % 5)
    # 1/2 (1 ⊗ 1 + alpha^(-1) ⊗ alpha), twisted on the first factor.
    section = 3*(tensor(unit, unit)-tensor(alpha.inv(), alpha))
    clear = 2*section
    assert reduce(tensor(-alpha, unit)*clear) == reduce(tensor(unit, alpha)*clear)
    assert reduce(2*3*(unit+alpha.inv()*alpha)) == reduce(2*unit)
    assert reduce(tensor(alpha, unit)*clear) != reduce(tensor(unit, alpha)*clear)


if __name__ == "__main__":
    twisted_powers()
    finite_length_certificate()
    twisted_separability()
    print("PASS: quaternion balancing, ideal-power tensor ranks, Weyl bounds, and the finite-field twist")
