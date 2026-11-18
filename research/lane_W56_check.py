"""Exact checks for common polynomial factors and Laurent coefficient recovery."""

from sympy import GF, Matrix, Poly, QQ, Symbol, cancel, eye, gcdex, zeros


def common_factors():
    x = Symbol("x")
    q = Poly((x**2 + 1)**3 * (x - 2), x, domain=QQ)
    p = Poly((x**2 + 1)**2 * (x + 1), x, domain=QQ)
    common = q.gcd(p)
    u, w = q.exquo(common), p.exquo(common)
    alpha, beta, one = gcdex(w, u)
    assert one.is_one and alpha*w + beta*u == one
    assert cancel(alpha.as_expr()*p.as_expr()/q.as_expr() + beta.as_expr()
                  - 1/u.as_expr()) == 0
    size = q.degree()
    action = zeros(size)
    for j in range(size - 1):
        action[j+1, j] = 1
    action[:, size-1] = Matrix([-q.nth(j) for j in range(size)])
    v = eye(size)[:, 0]
    coefficients = (x*eye(size) - action).inv()*v
    assert cancel(q.as_expr()*coefficients[-1]) == 1
    assert p.rem(q) != 0 and common.rem(q) != 0 and (common*u).rem(q).is_zero


def inseparable_fibre():
    # Over F_2(y) the irreducible polynomial T^4-s splits at s=y^4.
    # In the basis of powers of T-y, multiplication by the divided
    # difference (T-y)^3 kills exactly the ideal (T-y).
    t, y = Symbol("T"), Symbol("y")
    field = GF(2).frac_field(y)
    modulus = Poly(t**4-y**4, t, domain=field)
    linear = Poly(t-y, t, domain=field)
    difference = modulus.exquo(linear)
    assert difference == linear**3
    for degree in range(4):
        value = difference*(linear**degree)
        assert value.rem(modulus).is_zero == (degree >= 1)


def laurent_tail():
    # x and the common denominator s act on the right on row vectors.
    x = Matrix([[1, 1, 0], [0, 1, 1], [0, 0, 1]])
    s = Matrix([[2, 0, 0], [1, 1, 0], [0, 2, 1]])
    v = Matrix([[1, 0, 1]])
    assert x*s != s*x
    t = Symbol("T")
    series = v*(t*eye(3)-x).inv()*s
    numerator = (t-1)**3*series
    assert all(cancel(value).is_polynomial(t) for value in numerator)
    assert v*(x-eye(3))**2*s != zeros(1, 3)
    for n in (0, 1, 2, 5, 9):
        truncation = zeros(1, 3)
        for j in range(n):
            truncation += v*x**j*s*t**(n-1-j)
        tail = (t**n*series-truncation).applyfunc(cancel)
        expected = v*x**n*(t*eye(3)-x).inv()*s
        assert (tail-expected).applyfunc(cancel) == zeros(1, 3)
        for value in tail:
            if value:
                top, bottom = value.as_numer_denom()
                assert Poly(top, t).degree() < Poly(bottom, t).degree()


if __name__ == "__main__":
    common_factors()
    inseparable_fibre()
    laurent_tail()
    print("PASS: repeated and inseparable factors, right multiplication, and shifted Laurent tails")
