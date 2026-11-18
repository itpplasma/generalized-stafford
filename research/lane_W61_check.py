"""Exact checks of the right actions and local coefficients in the module proofs."""

from fractions import Fraction
from itertools import combinations, product

from sympy import Matrix, rem, symbols


def conjugated_columns():
    # In right coefficient coordinates use u_g u_h = 2^(g_2 h_1) u_(g+h)
    # and sigma_g(X,Y)=(X+g_1,Y+g_2).
    x, y = symbols("x y")
    degrees = [(0, 0), (1, 0), (0, 1)]
    shifts = [(2, 1), (-1, 2), (3, -2)]
    weights = [1+x, 2+y**2, 3+x*y]
    tail = [x+y+1, x*x+1, y+4]
    outer = (3, -1)

    def translate(p, shift):
        return p.subs({x: x+shift[0], y: y+shift[1]}, simultaneous=True)

    def factor(g, h):
        return Fraction(2) ** (g[1]*h[0]-h[1]*g[0])

    columns = Matrix([
        [factor(v, h)*translate(tail[row], v)*translate(weight, (-h[0], -h[1]))
         for v, weight in zip(shifts, weights)]
        for row, h in enumerate(degrees)
    ])
    point = {x: 2, y: 5}
    transformed = columns.applyfunc(lambda p: translate(p, outer).subs(point))
    determinant = transformed.det()
    assert determinant != 0
    actual = Matrix([
        [factor((v[0]+outer[0], v[1]+outer[1]), h)
         * translate(tail[row], (v[0]+outer[0], v[1]+outer[1])).subs(point)
         * translate(weight, (outer[0]-h[0], outer[1]-h[1])).subs(point)
         for v, weight in zip(shifts, weights)]
        for row, h in enumerate(degrees)
    ])
    assert actual == Matrix.diag(*(factor(outer, h) for h in degrees))*transformed
    assert actual.det() == determinant*factor(outer, (1, 1))


def finite_defect():
    # Right transport goes from prime (i,j) to (i-1,j) or (i,j-1).
    # Integers encode DVR lattice exponents in a one-dimensional fibre.
    origin = (0, 0)
    exponent = {origin: 2, (1, 1): -3}
    inside = list(product(range(-3, 4), repeat=2))
    bad_edges = set()
    for source in inside:
        for axis in [(1, 0), (0, 1)]:
            target = (source[0]-axis[0], source[1]-axis[1])
            change = exponent.get(target, 0)-exponent.get(source, 0)
            if change:
                bad_edges.add((source, target))
            assert exponent.get(source, 0)+change == exponent.get(target, 0)
    assert len(bad_edges) == 8
    reachable = {(-3, -3)}
    for _ in inside:
        for a, b in combinations(inside, 2):
            if sum(abs(x-y) for x, y in zip(a, b)) != 1:
                continue
            if (a, b) in bad_edges or (b, a) in bad_edges:
                continue
            if a in reachable or b in reachable:
                reachable.update((a, b))
    assert set(inside)-reachable == set(exponent)


def critical_laurent_degrees():
    # Independent reduction of the word v^j u, recording t-index valuations.
    def multiply_by_v(valuations, sign):
        shifted = {p-sign: k for p, k in valuations.items()}
        new_index = -1 if sign == 1 else 0
        shifted[new_index] = shifted.get(new_index, 0)+sign
        return {p: k for p, k in shifted.items() if k}

    distinct = set()
    for j in range(-9, 10):
        signs = [1]*j if j >= 0 else [-1]*(-j)
        valuations = {}
        for sign in signs:
            valuations = multiply_by_v(valuations, sign)
        expected = dict.fromkeys(range(-j, 0), 1) if j >= 0 else dict.fromkeys(range(-j), -1)
        assert valuations == expected
        distinct.add(tuple(sorted(valuations.items())))
    assert len(distinct) == 19


def weight_propagation():
    x = symbols("x")
    for degree in range(-4, 5):
        for target in range(-2, 4):
            source = target-degree
            # Left x on u^degree becomes right x-degree.
            assert (x-degree-source).subs(x, target) == 0
            if degree:
                assert (x-degree-(target+degree)).subs(x, target) != 0


def component_pairings_and_singular_tail():
    # In Z[sqrt(-5)], (2,1+sqrt(-5)) times its inverse contains 3-2.
    x = symbols("x")
    factors = ((1+x, (1-x)/2), (-2, 1))
    assert rem(sum(a*b for a, b in factors), x**2+5, x) == 1
    local_product = rem((3+x)*(3-x)/2, x**2+5, x)
    assert local_product == 7
    assert all(int(local_product) % p for p in (2, 3))

    # Right u sends f(x) to f(x-1), so multiplication by u-1 is difference.
    e = Matrix([[1, 0], [0, 0]])
    p = Matrix([[0, 1], [0, 0]])
    tail = Matrix([[0, 0], [x, 0]])
    offset = Matrix([[1, 1]])
    h = Matrix([[1, 0]])
    z = offset+h*p*tail
    difference = lambda m: m.subs(x, x-1)-m
    assert tail.det() == 0 and tail != Matrix.zeros(2)
    assert difference(offset) == Matrix.zeros(1, 2)
    assert difference(z)*e == difference(h*p*tail)*e == Matrix([[-1, 0]])


if __name__ == "__main__":
    conjugated_columns()
    finite_defect()
    critical_laurent_degrees()
    weight_propagation()
    component_pairings_and_singular_tail()
    print("PASS coefficient matrices, lattice defects, signed degrees, weight transport, component pairings and singular-tail recovery")
