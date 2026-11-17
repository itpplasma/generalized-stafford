"""Exact jet, ordering and Stafford certificate checks for the Nagata ring."""

from math import comb

import sympy as sp


def check_jet_rank():
    # The two coordinates use different derivatives of the same polynomial.
    y = sp.Symbol("y")
    parameters = sp.symbols("a:5")
    p = sum(coefficient * y**i for i, coefficient in enumerate(parameters))
    vector = sp.Matrix([p + y * p.diff(y), p.diff(y, 2)])
    columns = [vector.diff(y, order).subs(y, 0) for order in (0, 1)]
    minor = sp.Matrix.hstack(*columns).det()
    assert sp.expand(minor - (6 * parameters[0] * parameters[3]
                              - 4 * parameters[1] * parameters[2])) == 0
    assert minor.subs(dict(zip(parameters, [1, 1, 1, 1, 0]))) == 2


def check_commutator_expansion():
    # Right-normal form of p(z) x^n has coefficients (-1)^j binom(n,j) p^(j).
    z = sp.Symbol("z")
    p = z**5 + 2*z**2 - 1
    for n in range(1, 6):
        # Move every coefficient back to the left using x c = c x + c'.
        for k in range(n + 1):
            coefficient = sum((-1)**j * comb(n, j) * comb(n - j, k)
                              for j in range(n - k + 1)) * p.diff(z, n - k)
            assert sp.expand(coefficient - (p if k == n else 0)) == 0


def check_three_poles():
    # d = x + gamma, H = 1, a = b, B = 0. Work in (d,b) to keep the PBW orders small.
    z = sp.symbols("z1:10")
    u = z[0]
    poles = [z[1], z[3], z[6]]
    residues = [z[2], z[4], z[7]]
    gamma = sum(r / (u - c) for r, c in zip(residues, poles))
    q = sp.prod((u - c)**2 for c in poles)
    eta_gamma = sum((1 + z[i+1]) * gamma.diff(z[i]) for i in range(1, len(z)-1))
    polynomial = sp.Poly(sp.cancel(eta_gamma * q), u)
    unit = 120 * (3 + z[3] + z[5] + z[8])
    assert polynomial.degree() == 5 and polynomial.diff((u, 5)).as_expr() == unit
    assert unit.subs(dict.fromkeys(z, 0)) == 360  # Nonzero constant term avoids every block.

    # U*unit = b q d^5 + sum_k (-1)^k P^(k) d^(4-k), V*unit = -q d^5.
    # Since [b,d] = eta(gamma), dU*unit + bdV*unit reduces to d times
    # the displayed sum minus P d^5. Compare every coefficient in left normal form.
    coefficients = [sp.Poly(0, u) for _ in range(6)]
    coefficients[5] -= polynomial
    for k in range(5):
        term = (-1)**k * polynomial.diff((u, k))
        coefficients[5-k] += term
        coefficients[4-k] += term.diff()
    assert coefficients[0].as_expr() == unit
    assert all(c.is_zero for c in coefficients[1:])


def check_mixed_anchor():
    # In this subring b commutes with z=z1 and x. Record left coefficients in x.
    z, b = sp.symbols("z b")

    def multiply(left, right):
        result = [0] * (len(left) + len(right) - 1)
        for i, a in enumerate(left):
            for j, c in enumerate(right):
                for k in range(i + 1):
                    result[i+j-k] += a * comb(i, k) * sp.diff(c, z, k)
        return [sp.expand(c) for c in result]

    # d = bx - 1, a = b, B = 0, H = z, U = zb x^2 - bx - 1, V = -x^2.
    d = [-1, b]
    initial = multiply(d, [-1, -b, z*b])
    correction = multiply(multiply([z*b], d), [0, 0, -1])
    assert [sp.expand(c + e) for c, e in zip(initial, correction)] == [1, 0, 0, 0]


def check_mixed_reduction():
    # On 1 the shifted derivations return the exact left normal symbol.
    z = sp.symbols("z1:10")
    z1, z2, z3, z4 = z[:4]
    xi, beta = sp.symbols("xi beta")
    c = z1 * z2

    def x(v):
        return xi*v + sp.diff(v, z1)

    def b(v):
        return beta*v + sum((1 + z[i+1]) * sp.diff(v, z[i])
                            for i in range(1, len(z) - 1))

    def u2(v):
        return c*x(x(v)) + (z1 + z2)*x(v) + z3*v

    def u1(v):
        return z3*x(v) + z1*v

    def u0(v):
        return c*x(v) + v

    def d(v):
        return b(b(u2(v))) + b(u1(v)) + u0(v)

    # c vanishes on blocks 1 and 2. After cancelling b^4 u2,
    # the leading coefficient in d b^2 is u1 - 2 eta(u2).
    residual = sp.Poly(d(b(b(1))) - b(b(b(b(u2(1))))), beta)
    leading = -2*z1*(1 + z3)*xi**2 - (z3 + 2)*xi + z1 - 2*(1 + z4)
    assert residual.degree() == 3 and sp.expand(residual.LC() - leading) == 0

    # Recover b^2 modulo dT and the two lowest b-degrees from w = b^2 x.
    recovered = d(1) - b(u1(1)) - u0(1) - b(b(x(c*xi + z1)))
    assert sp.expand(recovered - b(b(z3 - 1))) == 0


if __name__ == "__main__":
    check_jet_rank()
    check_commutator_expansion()
    check_three_poles()
    check_mixed_anchor()
    check_mixed_reduction()
    print("PASS: jet minor, right ordering through degree five, three-pole "
          "and mixed certificates, mixed reduction at a nonunit leading coefficient")
