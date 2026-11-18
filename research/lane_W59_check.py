"""Finite calculations for shifted polynomials and paired lattice valuations."""

from sympy import Poly, Rational, expand, resultant, symbols


def shift_polynomial():
    x, a, b = symbols("x a b")
    first = x**5 + a*x + 1
    shifted = (x+b)**5 + a*(x+b) + 1
    difference = b**5 + a*b
    assert Poly(shifted-first-difference, x, a, b, modulus=5).is_zero
    # The resultant of f and f+c is c raised to the degree of f.
    determinant = resultant(first, shifted, x)
    assert Poly(determinant-difference**5, a, b, modulus=5).is_zero


def paired_line_orders():
    sites = [(0, 0), (1, 0), (0, 3), (2, 1)]
    values = symbols("y:4")
    transverse = symbols("z:4")
    base, aux, scale = symbols("base aux scale")

    def order(polynomial, heights):
        indices = [i for i, site in enumerate(sites) if site[1] in heights]
        if not indices:
            return 0
        replacement = {values[i]: base + scale * transverse[i] for i in indices}
        replacement[values[indices[0]]] = base
        expanded = expand(polynomial.xreplace(replacement))
        return min(power[0] for power, _ in Poly(expanded, scale).terms())

    denominator = values[1]-values[0] + aux*(values[2]-values[0])
    numerator = (values[1]-values[0])**3 * (values[3]-values[0])
    for height in range(-12, 13):
        assert order(denominator, {height}) == 0
        larger = {height, height+8}
        meeting = larger & {site[1] for site in sites}
        assert len(meeting) <= 1
        for expression in [numerator, denominator]:
            assert order(expression, larger) == order(expression, meeting)
    assert order(denominator, {0, 3}) == 1
    assert order(numerator, {0, 3}) == 3


def prime_isolation():
    points = [(0, 0), (1, 0), (2, 0), (0, 4)]
    for normal in [(0, 1), (1, 0), (2, 1), (1, -3), (4, 5)]:
        projections = {x*normal[0]+y*normal[1] for x,y in points}
        assert (len(projections) <= 2) == (normal == (0, 1))


def extremal_edge():
    # The maximal-height fibre is a six-cycle. Two tied terms can
    # cancel everywhere only when translation by their gap preserves it.
    first, second, modulus = 2, 4, 6
    successful = []
    for mask in range(1, 1 << modulus):
        weights = {q for q in range(modulus) if mask & (1 << q)}
        for vanishing in range(1 << modulus):
            allowed = {q for q in weights if not vanishing & (1 << q)}
            first_output = {(q-first) % modulus for q in weights}
            second_output = {(q-second) % modulus for q in allowed}
            if first_output == second_output:
                assert allowed == weights
                assert {(q+second-first) % modulus for q in weights} == weights
                successful.append(weights)
    assert len(set(map(frozenset, successful))) == 3
    assert {0, 2, 4} in successful


def surface_contacts():
    x, y = symbols("x y")
    # Equal-height primes on a surface can meet after translation
    # even once the original curves have ceased to share a component.
    first = y - x*x
    for n in [1, 2, 7]:
        second = y - (x-n)**2
        common_x = resultant(first, second, y)
        assert Poly(common_x, x).degree() == 1
        assert common_x.subs(x, Rational(n, 2)) == 0
        assert (first-second).subs(x, 0) != 0


if __name__ == "__main__":
    shift_polynomial()
    paired_line_orders()
    prime_isolation()
    extremal_edge()
    surface_contacts()
    print("PASS: characteristic-five resultant, paired valuations, surface contacts and tied-edge right support")
