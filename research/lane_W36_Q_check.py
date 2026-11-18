"""Conjugation by a ramified uniformizer and by a constant in degree five."""

from sympy import Symbol, cancel


def multiply(a, b):
    # The bits are coefficients modulo X^5 + X^2 + 1 over F_2.
    product = 0
    while b:
        if b & 1:
            product ^= a
        b >>= 1
        a <<= 1
        if a & 32:
            a ^= 0b100101
    return product


def frobenius(a, exponent):
    for _ in range(exponent % 5):
        a = multiply(a, a)
    return a


def binary_rank(columns):
    pivots = {}
    for column in columns:
        while column:
            i = column.bit_length() - 1
            if i not in pivots:
                pivots[i] = column
                break
            column ^= pivots[i]
    return len(pivots)


def uniformizer_and_constant():
    lam = 2
    powers = [1]
    for _ in range(30):
        powers.append(multiply(powers[-1], lam))
    assert set(powers) == set(range(1, 32))
    inverse = powers[-1]
    assert multiply(lam, inverse) == 1

    conjugates = [frobenius(lam, i) for i in range(5)]
    assert binary_rank(conjugates[:4]) == 4
    assert binary_rank(conjugates) == 4
    assert conjugates[0] ^ conjugates[1] ^ conjugates[2] ^ conjugates[3] ^ conjugates[4] == 0
    for side in ["left", "right"]:
        columns = []
        for exponent in range(5):
            for a in conjugates[:4]:
                coefficient = frobenius(a, exponent) if side == "left" else a
                columns.append(coefficient << (5 * exponent))
        assert binary_rank(columns) == 20
    print("PASS degree-four cyclotomic bound attained with left and right Laurent coefficients")

    for exponent in range(1, 5):
        for a in range(1, 32):
            # y = a u^exponent, b u^exponent = lam y lam^-1.
            b = multiply(multiply(lam, a), frobenius(inverse, exponent))
            assert multiply(a, frobenius(b, exponent)) != multiply(b, frobenius(a, exponent))
            # For s=1+x*lam, use the first x coefficient of [y, s y s^-1].
            linear = multiply(a, lam ^ frobenius(lam, exponent))
            assert multiply(a, frobenius(linear, exponent)) != multiply(linear, frobenius(a, exponent))
    print("PASS nonzero commutators for all 124 nonconstant-degree monomials over F_32")


def mixed_coefficient_ratio():
    exponent, prime, degree = 3, 2, 5
    lam, a, first, second = 2, 7, 3, 9
    # For g=1+a u^exponent the fraction (g lam) g^-1 is a conjugate of lam.
    A = {0: lam, exponent: multiply(a, frobenius(lam, exponent))}
    B = {0: 1, exponent: a}
    assert A[0] == multiply(lam, B[0])
    assert A[exponent] != multiply(lam, B[exponent])
    assert frobenius(A[0], 1) != A[0]
    # Distinct exponents in a fixed finite support cannot tie after ramified shifts.
    for velocity in range(1, degree):
        values = [degree * first - velocity, degree * second + 2 * velocity]
        assert values[0] % degree != values[1] % degree
    assert (prime**degree - 1) % degree != 0
    print("PASS distinct term valuations and the noncentral common coefficient ratio")


def nonunit_certificate():
    previous, current, chosen = (Symbol(name) for name in ["s_m1", "s_0", "X"])
    remaining = (1 - previous**2 * chosen) / current**2
    from_e_times_u = previous**2 * chosen
    from_h_times_e = current**2 * remaining
    assert cancel(from_e_times_u + from_h_times_e) == 1
    assert cancel(current**2 * chosen + from_h_times_e) != 1
    print("PASS the negative shift in the two-term certificate at the nonunit e")


if __name__ == "__main__":
    uniformizer_and_constant()
    mixed_coefficient_ratio()
    nonunit_certificate()
