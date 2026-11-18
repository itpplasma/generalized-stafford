"""Exact controls for paired faces, quantum products and finite-group descent."""

from fractions import Fraction
from itertools import product

from sympy import Matrix, Poly, diff, eye, expand, symbols, zeros


def protected_faces():
    a, b, x, y = symbols("a b x y", nonzero=True)
    divisor = 1 + x * (1 + y)
    tail = y**-2 + x**2 * y * (1 + 2*y)
    offset = b**-3
    first, second = 2/x, -b**3 / (x**2*y)
    base = expand(divisor*first + offset*tail*second)
    assert base == 1 + 2/x - 1/(x**2 * y**3)

    def top(expression, slope):
        terms = expand(expression).as_ordered_terms()
        weights = []
        for term in terms:
            degrees = term.as_powers_dict()
            weights.append(degrees[b] + slope*degrees[x] + 3*degrees[y])
        largest = max(weights)
        return sum(term for term, weight in zip(terms, weights) if weight == largest)

    for displacement, slope in product((-10**6, 0, 10**6), (1, 5, 23)):
        for depth in (6, 7, 13):
            correction = a**displacement * b**-depth
            lead = top(base + correction*tail*second, slope)
            tie = -2 * a**displacement * b**-3 * y
            assert lead == (1 + tie if depth == 6 else 1)


def quantum_product(left, right):
    # Ordered basis X,Y,Z,W with YX=-XY, ZX=2XZ and WY=3YW.
    result = {}
    for g, c in left.items():
        for h, e in right.items():
            degree = tuple(a+b for a, b in zip(g, h))
            scale = ((-1 if g[1]*h[0] % 2 else 1)
                     * Fraction(2)**(g[2]*h[0]) * Fraction(3)**(g[3]*h[1]))
            result[degree] = result.get(degree, 0) + c*e*scale
    return {g: c for g, c in result.items() if c}


def isotropic_and_order():
    x, z = (1, 0, 0, 0), (0, 0, 1, 0)
    d, cofactor = {x: 1, z: 1}, {x: 1, z: -2}
    right = {(2, 0, 0, 0): 1, (0, 0, 2, 0): -2}
    assert quantum_product(d, cofactor) == right
    assert quantum_product(cofactor, d) == {**right, (1, 0, 1, 0): -3}
    generators = [{(2, 0, 0, 0): 1}, {(0, 1, 0, 0): 1}]
    for i, j, k, l in product(range(-2, 3), repeat=4):
        term = {(i, j, k, l): 1}
        commutes = all(quantum_product(term, h) == quantum_product(h, term)
                       for h in generators)
        assert commutes == (i % 2 == 0 and k == l == 0)


def modular_fixed_field():
    # Multiplication by x in F_3[x]/(x^3-x-1) and the action x -> x+1.
    x = Matrix([[0, 0, 1], [1, 0, 1], [0, 1, 0]])
    shift = Matrix([[1, 1, 1], [0, 1, 2], [0, 0, 1]])
    one = Matrix([1, 0, 0])
    assert (x**3 - x - eye(3)) % 3 == zeros(3)
    assert shift**3 % 3 == eye(3)
    assert shift*x % 3 == (x+eye(3))*shift % 3
    operators = [x**i * shift**j for i, j in product(range(3), repeat=2)]
    assert Matrix.hstack(*(m.reshape(9, 1) for m in operators)).det() % 3 != 0
    trace = eye(3) + shift + shift**2
    for coeffs in product(range(3), repeat=3):
        v = Matrix(coeffs)
        # The tensor 1 - (1 ⊗ x - x ⊗ 1)^2 selects the identity.
        recovered = trace*v - trace*x**2*v + 2*x*trace*x*v - x**2*trace*v
        assert recovered % 3 == v
    for j in range(3):
        difference = (shift**j - eye(3)) * x * one
        assert difference % 3 == j*one


def diagonal_nonunit():
    # Use the X,Z subalgebra, where ZX=2XZ.
    unit = (0, 0, 0, 0)
    diagonal = {unit: 1, (1, 0, 1, 0): 1}
    x_den = {unit: -1, (2, 0, 0, 0): 1}
    z_den = {(0, 0, -2, 0): 3, (0, 0, 2, 0): 1}

    def leading(poly):
        highest = max(g[0]-g[2] for g in poly)
        return {g for g in poly if g[0]-g[2] == highest}

    for word in product((x_den, z_den), repeat=4):
        denominator = {unit: 1}
        for factor in word:
            denominator = quantum_product(denominator, factor)
        assert len(leading(denominator)) == 1
    for a, b in product(range(-2, 3), repeat=2):
        factor = {(a, 0, b, 0): 1, (a+1, 0, b+1, 0): -Fraction(2)**a}
        assert len(leading(quantum_product(diagonal, factor))) == 2


def weyl_difference_and_strong_grading():
    exponent, euler, x = symbols("exponent euler x")

    def operate(polynomial, f):
        # Horner evaluation at E=x∂ in the polynomial representation.
        result = 0
        for coefficient in Poly(polynomial, euler).all_coeffs():
            result = x*diff(result, x) + coefficient*f
        return result

    for polynomial in (euler, euler**2, euler**5 - 2*euler + 7):
        for f in (x, x**3 - 2*x, x**7 + x + 1):
            assert expand(x*operate(polynomial, f)
                          - operate(polynomial.subs(euler, euler-1), x*f)) == 0
            assert expand(diff(operate(polynomial, f), x)
                          - operate(polynomial.subs(euler, euler+1), diff(f, x))) == 0
    # The opposite homogeneous products have the different roots 0 and -1.
    for k in range(1, 7):
        lower, upper = 1, 1
        for j in range(k):
            lower *= exponent-j
            upper *= exponent+j+1
        assert lower.subs(exponent, 0) == upper.subs(exponent, -1) == 0
        assert expand(upper - lower.subs(exponent, exponent+k)) == 0
    # Degree-zero symbols (X/Y)^k remain independent for arbitrarily large k.
    assert Matrix([[i**j for j in range(8)] for i in range(8)]).det() != 0


if __name__ == "__main__":
    protected_faces()
    isotropic_and_order()
    modular_fixed_field()
    diagonal_nonunit()
    weyl_difference_and_strong_grading()
    print("Paired leading faces, quantum products, modular descent, the nonunit and Weyl products passed.")
