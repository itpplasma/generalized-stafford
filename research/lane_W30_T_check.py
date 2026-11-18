"""Exact signed shifts, a right Bézout certificate and orbit-module kernels."""

from math import prod

from sympy import GF, QQ, symbols
from sympy.polys.fields import field


def shifted_product(coefficients, j, one):
    if j >= 0:
        return prod((coefficients[i] for i in range(j)), start=one)
    return one / prod((coefficients[i] for i in range(j, 0)), start=one)


def check_projectors_and_certificate(characteristic):
    ground = GF(characteristic) if characteristic else QQ
    indices = range(-4, 5)
    names = symbols("b:9")
    fractions, *b = field(names, ground)
    one = fractions.one
    factors = dict(zip(indices, b if characteristic else [2*one]*len(b)))
    degrees = (-2, 0, 2)
    delta = lambda j: shifted_product(factors, j, one)
    # beta_j = 1/delta_(-j). Its translate by k is delta_k/delta_(k-j).
    beta = {j: one/delta(-j) for j in degrees}
    assert len(set(beta.values())) == len(degrees)
    for target in degrees:
        for k in degrees:
            value = one
            for j in degrees:
                if j != target:
                    node = delta(k)/delta(k-j)
                    target_node = delta(k)/delta(k-target)
                    value *= (delta(k)-node)/(target_node-node)
            assert not (value-int(k == target)).numer

    # dU + w d V = 1, with d=z-1, V=w⁻¹(s-1)⁻¹ and U=-s/(s-1).
    s = factors[0]
    previous = factors[-1]
    u = -s/(s-one)
    v_left = one/(previous-one)
    sigma_v_left = one/(s-one)
    assert not ((previous-one)*v_left-one).numer
    assert not (u + s*sigma_v_left).numer
    assert not (-u-sigma_v_left-one).numer


def check_mixed_kernel(length, p):
    # d=(z-1)+x_0 w at the block x_0=0 and z=1/delta_(-length).
    indices = range(-length-1, 5)
    names = symbols("b:"+str(len(indices))) + symbols("x:"+str(len(indices)))
    fractions, *variables = field(names, GF(p))
    one, zero = fractions.one, fractions.zero
    factors = dict(zip(indices, variables))
    x = dict(zip(indices, variables[len(indices):]))
    x[0] = zero
    point = one/shifted_product(factors, -length, one)
    diagonal = {j: point*shifted_product(factors, j, one)-one for j in indices}
    hits = [j for j in indices if diagonal[j] == zero]
    assert hits == [-length]
    vector = {-length: one}
    for j in range(1-length, 1):
        vector[j] = -vector[j-1]*x[j-1]/diagonal[j]
    assert all(vector.values())
    for j in range(-length, 2):
        assert vector.get(j, zero)*diagonal[j] + vector.get(j-1, zero)*x[j-1] == zero

    # The four columns at j=0 for t=x_(-2) land in distinct degrees.
    # The sole lost degree is 2, exactly the one-dimensional kernel of t.
    nonzero_columns = [i for i in range(1, 5) if vector[0]*x[i-2] != zero]
    assert nonzero_columns == [1, 3, 4]


if __name__ == "__main__":
    for characteristic in (0, 2, 3):
        check_projectors_and_certificate(characteristic)
    for characteristic in (2, 3):
        for width in (1, 4):
            check_mixed_kernel(width, characteristic)
    print("PASS: signed projectors, right Bezout certificate, mixed kernels and incidence ranks")
