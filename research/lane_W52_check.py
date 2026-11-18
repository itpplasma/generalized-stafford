"""Polynomial differential quotients and variable transverse degrees, exactly."""

from math import factorial
from sympy import Matrix, Poly, Symbol, diff, expand, hermite


w, y = Symbol("w"), Symbol("y")


def order_at_origin(p):
    return min(degree[0] for degree, _ in Poly(p, w).terms())


def check_ordinary_point_bound():
    # Projection from a polynomial system with e'=(L+1)w^L e_2.
    for degree in range(6):
        coordinates = [w**(degree+1), 1]
        minor = (degree+1)*w**degree
        assert diff(coordinates[0], w) == minor*coordinates[1]
        assert order_at_origin(coordinates[0]) == 1 + order_at_origin(minor)
    # On the Hermite quotient the same rank-two polynomial system has
    # unbounded coordinate degrees. Exhaust the jets until the small
    # fixed span of possible lifts of degree at most two is detected.
    for n in range(3, 13):
        h = hermite(n, w)/2**n
        generators = [diff(h, w), h]
        assert expand(diff(generators[0], w) - 2*w*generators[0] + 2*n*h) == 0
        columns = [Poly(w**a*g, w) for a in range(3) for g in generators]
        bound = 1 + 2*2 + 1
        coefficients = Matrix([[p.nth(j) for p in columns] for j in range(n+3)])
        assert coefficients[:bound+1, :].rank() == coefficients.rank()


def check_fixed_divisor_unbounded_height():
    for n in range(1, 10):
        def action(g):
            return expand(y**2*diff(g, y) - n*y*g.subs(y, y+1))
        columns = [Poly(action(y**j), y) for j in range(n+1)]
        matrix = Matrix([[p.nth(i) for p in columns] for i in range(n+1)])
        assert matrix.row(0).is_zero_matrix
        kernel = matrix.nullspace()
        assert len(kernel) == 1
        g = sum(a*y**j for j, a in enumerate(kernel[0]))/kernel[0][-1]
        assert action(g) == 0
        assert diff(g, y, n) == factorial(n)
        assert diff(g, y, n+1) == 0


if __name__ == "__main__":
    check_ordinary_point_bound()
    check_fixed_divisor_unbounded_height()
    print("PASS: ordinary-point multiplicities, Hermite quotient jet ranks and unbounded height at a fixed divisor")
