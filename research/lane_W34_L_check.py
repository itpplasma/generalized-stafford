"""Exact negative-degree certificates over a product ring and a Weyl obstruction."""

from fractions import Fraction
from pathlib import Path
import sys

from sympy import Poly, Rational, Symbol, diff, expand

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lane_W32_R_check as weyl

x = Symbol("x")
unit_pair = (1, 1)
zero_pair = (0, 0)


def diagonal(value):
    return (value, value)


def shift(pair, degree):
    entries = pair[::-1] if degree % 2 else pair
    return tuple(Poly(v, x).shift(degree).as_expr() for v in entries)


def add(*operators):
    out = {}
    for operator in operators:
        for degree, pair in operator.items():
            previous = out.get(degree, zero_pair)
            out[degree] = tuple(expand(a + b) for a, b in zip(previous, pair))
    return {k: v for k, v in out.items() if v != zero_pair}


def multiply(left, right):
    terms = []
    for j, a in left.items():
        for k, b in right.items():
            entries = tuple(expand(u * v) for u, v in zip(a, shift(b, j)))
            terms.append({j + k: entries})
    return add(*terms)


def minus(operator):
    return {j: tuple(-v for v in pair) for j, pair in operator.items()}


def divide_by_x(operator):
    result = {}
    for j, pair in operator.items():
        quotients = [Poly(v, x).div(Poly(x, x)) for v in pair]
        assert all(remainder.is_zero for _, remainder in quotients)
        result[j] = tuple(q.as_expr() for q, _ in quotients)
    return result


def simultaneous_certificate():
    d = {0: diagonal(x)}
    identity = {0: unit_pair}
    for shifts in [(-1, -2), (-9, -10)]:
        h = {j: unit_pair for j in shifts}
        v = {}
        for j in shifts:
            polynomial = Rational(1, j)
            for k in set(shifts) | {2, 4}:
                if k != j:
                    polynomial *= (x - k) / (j - k)
            v[-j] = diagonal(polynomial)
        for a, b_degree in [((1, 0), 2), ((0, 1), 4)]:
            mark = {0: a}
            b = {b_degree: unit_pair}
            g = multiply(add(b, multiply(h, mark)), d)
            u = divide_by_x(add(identity, minus(multiply(g, v))))
            assert add(multiply(d, u), multiply(g, v)) == identity
            reversed_g = multiply(add(b, multiply(mark, h)), d)
            assert add(multiply(d, u), multiply(reversed_g, v)) != identity
    print("PASS a common negative-degree multiplier for both singular tails and offsets")


def leading_ideals():
    d = {0: diagonal(x)}
    t = {0: (x, 0)}
    g = multiply(d, {1: unit_pair})
    first = multiply({-1: unit_pair}, t)
    g1 = add(g, first)
    assert g1[1] == g[1]
    assert shift(first[-1], 0) == (0, x - 1)
    v0 = {0: diagonal(x + 1)}
    u0 = minus(divide_by_x(multiply(g1, v0)))
    assert add(multiply(d, u0), multiply(g1, v0)) == {}
    g2 = add(g1, multiply({-2: unit_pair}, t))
    new = add(multiply(d, u0), multiply(g2, v0))
    assert new == {-2: (expand((x - 1) * (x - 2)), 0)}
    print("PASS descending exponents enlarge both leading coefficient components")


def faithful_module():
    for degree in range(9):
        w = (x + 1)**degree
        act_x = lambda v: x * v
        act_y = lambda v: -diff(v, x)
        act_z = lambda v: v.subs(x, x / 2)
        assert expand(act_x(act_y(w)) - act_y(act_x(w)) - w) == 0
        assert expand(act_x(act_z(w)) - 2 * act_z(act_x(w))) == 0
        assert expand(act_y(act_z(w)) - act_z(act_y(w)) / 2) == 0
        g = act_z(w) - w + 2 * act_y(act_z(act_x(w)))
        assert expand(act_z(act_x(act_y(w))) - g - w) == 0
    assert act_y(Poly(1, x).as_expr()) == 0
    assert act_z(Poly(1, x).as_expr()) == 1
    print("PASS faithful torsion action and the multiplier 2xz in the skew Weyl ring")


def simultaneous_rank_one():
    a, p, one, zero = weyl.x, weyl.p, weyl.one, weyl.zero
    prod, plus = weyl.product, weyl.add
    unit = weyl.identity(2)
    first = Fraction(1, 6) * p**2 * (2 * a * p + 5)
    second = Fraction(1, 6) * (3 - 2 * a * p)
    d_star = [[a**2, zero], [zero, one]]
    tail = [[a**2, zero], [zero, zero]]
    left = [[p**2, zero], [zero, zero]]
    u = [[first, zero], [zero, one]]
    v = [[second, zero], [zero, zero]]
    assert plus(prod(d_star, u), prod(prod(left, tail), v)) == unit

    c = [[one, one], [zero, zero]]
    t_list = [[[a, zero], [zero, zero]], [[zero, zero], [zero, one]]]
    offsets = [[[a * p, zero], [p, zero]], [[a**2 * p, one], [zero, p]]]
    for index, (t, f) in enumerate(zip(t_list, offsets), 1):
        d = [[a**index, zero], [zero, one]]
        r = [[a**(2 - index), zero], [zero, one]]
        w = [[a**index, zero], [a**index, zero]]
        e = prod(f, w)
        for _ in range(index):
            e[0] = [entry.left_x_divide() for entry in e[0]]
        assert prod(d, r) == d_star and prod(d, e) == prod(f, w)
        assert prod(prod(c, t), w) == tail
        u_i = plus(prod(r, u), [[-entry for entry in row] for row in prod(e, v)])
        v_i = prod(w, v)
        common_h = prod(left, c)
        assert plus(prod(d, u_i), prod(plus(f, prod(common_h, t)), v_i)) == unit
        if index == 2:
            reversed_h = prod(c, left)
            assert plus(prod(d, u_i), prod(plus(f, prod(reversed_h, t)), v_i)) != unit
    print("PASS one ordered rank-one test for two singular tails with disjoint images")


if __name__ == "__main__":
    simultaneous_certificate()
    leading_ideals()
    faithful_module()
    simultaneous_rank_one()
