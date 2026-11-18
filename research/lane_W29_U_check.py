"""Two exact matrix certificates in the first Weyl algebra over the rationals."""

import sympy as sp

x, y = sp.symbols("x y")


def compose(left, right):
    """Normal order x before y using yx = xy + 1."""
    if left == 0:
        return sp.S.Zero
    return sp.expand(sum(
        sp.diff(left, y, j) * sp.diff(right, x, j) / sp.factorial(j)
        for j in range(sp.degree(left, y) + 1)
    ))


def multiply(left, right):
    return sp.Matrix(left.rows, right.cols, lambda i, j: sum(
        compose(left[i, k], right[k, j]) for k in range(left.cols)
    ))


def check_scalar_anchor():
    identity = sp.eye(2)
    shear = sp.Matrix([[-y, 1], [-y**2, y]])
    h = identity + shear
    anchor = x * identity
    v = sp.Matrix([[-1, 0], [-2*y, 1]])
    u = -multiply(h, v)
    assert multiply(shear, shear) == sp.zeros(2)
    assert multiply(h, anchor) - multiply(anchor, h) == v
    assert multiply(anchor, u) + multiply(multiply(h, anchor), v) == identity


def check_shared_simple_type():
    # Coutinho's transposed operator s satisfies sx - xs = -1.
    s = -y
    f = x * (x - 1)
    p = -(compose(f, s) + sp.diff(f, x)) / 2
    q = compose(s, s) / 2
    assert compose(s, p) + compose(f, q) == 1
    anchor = sp.diag(x, s)
    tail = sp.diag(x - 1, s)
    h = sp.Matrix([[1, 0], [1, 1]])
    u2 = sp.Matrix([-compose(x - 1, q), p])
    v2 = sp.Matrix([compose(x, q), 0])
    e1 = sp.Matrix([1, 0])
    u1 = e1 + u2.applyfunc(lambda a: compose(a, x - 1))
    v1 = -e1 + v2.applyfunc(lambda a: compose(a, x - 1))
    u, v = u1.row_join(u2), v1.row_join(v2)
    assert (multiply(anchor, u) + multiply(multiply(h, tail), v)).applyfunc(sp.expand) == sp.eye(2)


def check_critical_quotient():
    v, w = sp.symbols("v w")
    for i in range(5):
        for j in range(5):
            monomial = v**i * w**j
            # On the point module, ∂₁ multiplies by v, then x₂ and x₁ differentiate.
            tail = sp.diff(v * monomial, w, v)
            assert tail == (i + 1) * sp.diff(monomial, w)
            assert (tail == 0) == (j == 0)
            assert (sp.diff(monomial, v) == 0) == (i == 0)


if __name__ == "__main__":
    assert compose(y, x) - compose(x, y) == 1
    check_scalar_anchor()
    check_shared_simple_type()
    check_critical_quotient()
    print("PASS: two exact matrix Weyl certificates and both annihilators at the point module")
