"""Exact products for a strong grading without a degree-one unit."""

from math import prod

from sympy import Matrix, Poly, Symbol, cancel, diag, eye, symbols, zeros

x = Symbol("x")
identity = eye(3)
weights = (0, 1, 1)


def entry(i, j):
    matrix = zeros(3)
    matrix[i, j] = 1
    return matrix


def add(*operators):
    result = {}
    for operator in operators:
        for exponent, coefficient in operator.items():
            result[exponent] = result.get(exponent, zeros(3)) + coefficient
    result = {n: m.applyfunc(cancel) for n, m in result.items()}
    return {n: m for n, m in result.items() if m != zeros(3)}


def multiply(left, right):
    return add(*(
        {i + j: a * b.subs(x, x + i)}
        for i, a in left.items()
        for j, b in right.items()
    ))


def degree_support(operator):
    return {
        2 * n + weights[i] - weights[j]
        for n, matrix in operator.items()
        for i in range(3) for j in range(3)
        if matrix[i, j] != 0
    }


def homogeneous_pairs():
    # The third unit of a size-three partition cannot come from a single odd unit.
    for degree in [-5, -1, 1, 7]:
        terms = []
        for i in range(3):
            j = next(j for j in range(3) if weights[j] != weights[i])
            n = (degree - weights[i] + weights[j]) // 2
            a, b = {n: entry(i, j)}, {-n: entry(j, i)}
            assert degree_support(a) == {degree} and degree_support(b) == {-degree}
            terms.append(multiply(a, b))
        assert add(*terms) == {0: identity}
    a, b, c, d = symbols("a b c d")
    odd = Matrix([[0, a, b], [c, 0, 0], [d, 0, 0]])
    assert odd.det() == 0 and odd[:2, :2].det() == -a * c
    print("PASS opposite odd components span the identity although the odd block pattern is singular")


def denominators_and_sources():
    b = {1: entry(0, 1), 0: entry(1, 0)}
    c = {0: diag(x, x + 1, x + 2)}
    s = {0: (x**2 - 1) * identity}
    quotient = {1: (x + 2) * entry(0, 1), 0: (x - 1) * entry(1, 0)}
    assert multiply(b, s) == multiply(c, quotient)
    assert multiply(s, b) != multiply(b, s)

    anchor = {1: entry(0, 0), 0: diag(-1, 1, 1)}
    offset, tail = {0: entry(0, 1)}, {0: entry(2, 0)}
    first = {0: diag(0, 1, 1)}
    for k in [-8, -2, 0, 1, 7]:
        h, v = {k: entry(0, 2)}, {-k: entry(0, 0)}
        assert degree_support(h) == {2 * k - 1}
        g = add(offset, multiply(h, tail))
        assert add(multiply(anchor, first), multiply(g, v)) == {0: identity}
    print("PASS an asymmetric right denominator and affine certificates on either side of zero")


def independent_signs():
    # The relation sX+tY=1 makes (s²,st) generate s after extension.
    s, t, X = symbols("s t X")
    Y = (1 - s * X) / t
    assert cancel(s**2 * X + s * t * Y - s) == 0
    variables = symbols("s0:6")
    product = Poly(1, *variables, modulus=5)
    for j, variable in enumerate(variables):
        product *= Poly(variable, *variables, modulus=5)
        for i in range(j + 1):
            flipped = product.as_expr().subs(variables[i], -variables[i])
            assert Poly(flipped, *variables, modulus=5) == -product != product
    print("PASS the extended coefficient ideal and independent sign obstruction in characteristic five")


def shifted_forcing_identity():
    # Coefficients of a homogeneous cofactor are shifted before multiplication.
    def s(j):
        return Symbol(f"s_{j}")

    def t(j):
        return Symbol(f"t_{j}")

    def shift(value, n):
        replacements = {}
        for term in value.free_symbols:
            family, suffix = term.name.split("_")
            replacements[term] = Symbol(f"{family}_{int(suffix) + n}")
        return value.xreplace(replacements)

    d, X = s(0)**2, Symbol("X_0")
    for n in [-7, -2, -1, 1, 2, 7]:
        if n < 0:
            h = 1
            r = prod(s(j)**2 for j in range(n, 0))
        else:
            h = prod(s(j) * t(j) for j in range(n))
            r = prod(t(j) / s(j) for j in range(n))
        b = cancel(h * s(n)**2 * r)
        assert b.as_poly(s(0)).degree() == 0
        Y = (1 - d * X) / b
        v = shift(r * Y, -n)
        assert cancel(d * X + h * shift(d, n) * shift(v, n)) == 1
        assert cancel(d * X + h * shift(d, n) * shift(r * Y, 2 * n)) != 1
    print("PASS the ordered integral certificate from opposite components in both signs")


if __name__ == "__main__":
    homogeneous_pairs()
    denominators_and_sources()
    independent_signs()
    shifted_forcing_identity()
