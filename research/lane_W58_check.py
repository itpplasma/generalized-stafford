"""Exact checks for right support transport, common parameters and Laurent actions."""


from sympy import I, Matrix, Poly, Symbol, cancel, eye, simplify, symbols, zeros


def binary_rank(rows):
    pivots = {}
    for value in rows:
        while value:
            pivot = value.bit_length()
            if pivot not in pivots:
                pivots[pivot] = value
                break
            value ^= pivots[pivot]
    return len(pivots)


def common_parameters():
    # Two coordinates use the same ten-bit parameter and different protected spaces.
    def rotate(value):
        return ((value << 1) & 1023) | (value >> 9)

    passed = []
    for v in range(1024):
        first = binary_rank([1, 2, v, rotate(v)]) == 4
        second = binary_rank([84, rotate(rotate(v))]) == 2
        passed.append((first, second))
    assert any(x and y for x, y in passed)
    assert (True, False) in passed and (False, True) in passed


def primary_separation():
    x = Symbol("x")
    unit = Poly(1, x, modulus=3)
    offset = Poly((x - 1)**2, x, modulus=3)
    for coefficient in (1, -1):
        correction = Poly((x**2 + coefficient*x - 1)**2, x, modulus=3)
        assert len(correction.factor_list()[1]) == 1
        assert correction.factor_list()[1][0][0].degree() == 2
        recovery = offset * offset.invert(correction)
        assert recovery.rem(offset).is_zero and (recovery - unit).rem(correction).is_zero


def right_laurent_relation():
    # Quaternions embedded in complex matrices give noncentral c and noncommuting twists.
    i, j = Matrix.diag(I, -I), Matrix([[0, 1], [-1, 0]])
    p, q = eye(2) + i, eye(2) + j
    c = q*p*q.inv()*p.inv()

    def tau_inverse(v):
        return (p.inv()*v*p).applyfunc(simplify)

    def eta_inverse(v):
        return (q.inv()*v*q).applyfunc(simplify)

    scalar = eta_inverse(tau_inverse(c))
    left = p*tau_inverse(q)
    right = q*eta_inverse(p)*scalar
    assert (left-right).applyfunc(simplify) == zeros(2)
    assert (left-scalar*q*eta_inverse(p)).applyfunc(simplify) != zeros(2)
    for v in (i, j, i*j, eye(2)+i+2*j):
        assert (v*q*p - v*c*p*q).applyfunc(simplify) == zeros(2)


def localized_top():
    # On Q[t], translation t -> t+a shifts right support from r to r+a.
    # A unit at the maximizing source is essential, even with a nonconstant coefficient.
    t = Symbol("t")
    inputs = {-2: 3, 0: 2, 4: 1}
    operator = [(-1, t+7), (1, 2*t+1), (3, t-1)]
    def apply(terms):
        out = {}
        for root, value in inputs.items():
            for shift, coefficient in terms:
                key = root + shift
                out[key] = out.get(key, 0) + value*coefficient.subs(t, root)
        return out

    assert apply(operator)[7] == 3
    assert apply(operator[:-1]+[(3, t-4)])[7] == 0


def paired_actions():
    t0, t1, v0, v1, v2, z = symbols("t0 t1 v0 v1 v2 z")
    # A mixed shift moves a candidate prime fixed by each individual axis.
    coefficient_action = {t0: t1, v0: v0/t0, v1: v1/t0, z: z/t0}
    index_shift = {v0: v1, v1: v2}
    for p in (z - 1, z - v0, (z - v0)*(z + v1), (z + t0)/(v0 + v1)):
        left = p.xreplace(coefficient_action).xreplace(index_shift)
        # The variable v2 only enters after the index shift.
        right = p.xreplace(index_shift).xreplace({**coefficient_action, v2: v2/t0})
        assert cancel(left-right) == 0
    assert cancel((z-v0).xreplace(coefficient_action)/(z-v0)) == 1/t0
    assert (z-v0).xreplace(index_shift).subs(z, v0) != 0
    assert (z-1).xreplace(index_shift) == z-1
    assert (z-1).xreplace(coefficient_action).subs(z, 1) != 0


if __name__ == "__main__":
    common_parameters()
    primary_separation()
    right_laurent_relation()
    localized_top()
    paired_actions()
    print("PASS: shared ranks, nonsplit primary recovery, noncentral crossed relation and extremal right support")
