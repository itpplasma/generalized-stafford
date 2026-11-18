"""Highest transverse coefficient and sharp polynomial degrees for a fixed divisor."""

from math import factorial

from sympy import Poly, Symbol, diff, expand, hermite, interpolate

y, w = Symbol("y"), Symbol("w")


def check_raising_term():
    # Right c=d/dy, Y=y, u=2+c and b=uY have [b,c]=u.
    def b(value):
        return expand(y*(2*value + diff(value, y)))

    for m, n in [(1, 0), (3, 1), (4, 2), (5, 4)]:
        for j in range(7):
            start = y**j + (y**(j-1) if j else 0)
            value = diff(start, y, n)*w
            for _ in range(m):
                value = b(value)
            if j < n:
                assert value == 0
            else:
                assert Poly(value, y).degree() == j+m-n
                assert Poly(value, y).nth(j+m-n) == factorial(j)//factorial(j-n)*2**m*w


def check_top_window():
    # One polynomial vector e for each j, with d=P-w c²b, b=y and P=-d/dw.
    # At the next multiplication use a two-sided fullness certificate for c:
    # b c - c b = 1, so one coefficient of e b c or e c lies within one index of j.
    for j in range(2, 9):
        value = y**j
        coeff = 1
        for r in range(1, j):
            coeff *= (j-r+1)*(j-r)
            value += coeff * (-w**2/2)**r * y**(j-r) / factorial(r)
        transverse = Poly(value, y)
        assert all(Poly(transverse.nth(j-r), w).degree() == 2*r for r in range(j))
        assert expand(diff(value, w) + w*y*diff(value, y, 2)) == 0
        assert expand(diff(y*value, y) - y*diff(value, y) - value) == 0
        top = Poly(diff(y*value, y), y).nth(j)
        assert top == j+1


def check_variable_coefficient_separation():
    order = 3
    degree = 4
    threshold = 11
    support = [[17, 27, 37, 47], [57, 67, 77, 87]]
    # At the selected index all derivative coefficients may depend on w.
    lists = [[w**2+1, -w**3, w**4, 0], [0, 2*w, -w**2, w**3]]
    result = 0
    for coeffs, exponents in zip(lists, support):
        phi = sum(w**n for n in exponents)
        result += sum(g*diff(phi, w, a) for a, g in enumerate(coeffs))
    result = Poly(result, w)
    for coeffs, exponents in zip(lists, support):
        for shift in range(-order, degree+1):
            # Each shift has one coefficient per derivative order, determined by
            # its polynomial in the exponent, via the falling-factorial basis.
            x = Symbol("x")
            recovered = interpolate([(n, result.nth(n+shift)) for n in exponents], x)
            expected = 0
            falling = 1
            for a, g in enumerate(coeffs):
                if a+shift >= 0:
                    expected += Poly(g, w).nth(a+shift)*falling
                falling *= x-a
            assert expand(recovered-expected) == 0
    assert all(power[0] > threshold for power, _ in result.terms())


def check_one_missing_lower_factor():
    for n in range(1, 10):
        h = hermite(n, w) / 2**n
        e = diff(h, w) + h*y
        assert Poly(e, y).degree() == 1 and Poly(Poly(e, y).nth(1), w).degree() == n
        assert diff(e, y, 2) == 0
        first = diff(e, y)*y**2
        second = (2*w*diff(e, y) - e)*y
        shifted = n*diff(e, y).subs(y, y+1)
        assert expand(-diff(e, w) - (first + second + 2*shifted - 2*w*e)) == 0
        probe = y**2 + w
        assert expand(n*(probe*y).subs(y, y+1) - y*n*probe.subs(y, y+1)
                      - n*probe.subs(y, y+1)) == 0


if __name__ == "__main__":
    check_raising_term()
    check_top_window()
    check_variable_coefficient_separation()
    check_one_missing_lower_factor()
    print("PASS: positive transverse shift, sharp top coefficients, sparse derivative recovery and Hermite obstruction")
