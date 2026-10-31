"""Check the three-shear differential frame on the two-sphere exactly.

Python 3.10+ and SymPy. Arithmetic is in
Q[x,y,z,t]/(x^2+y^2+z^2-1)<p>, with p*t-t*p=1.
There is no numerical sampling. The separate written proof establishes
all sphere dimensions and arbitrary central coefficient rings.
"""
from __future__ import annotations

from math import comb
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

K, x, y, z, t = ring('x,y,z,t', QQ)
one, zero = K.one, K.zero


def reduce_poly(a):
    """Reduce by the monic sphere relation, keeping z-degree at most one."""
    result = zero
    for powers, coefficient in K(a).items():
        exponent = powers[2]
        base = powers[:2] + (0,) + powers[3:]
        result += (K.term_new(base, coefficient)
                   * (1-x*x-y*y)**(exponent//2)
                   * (z if exponent % 2 else one))
    return result


def op(a):
    return a if isinstance(a, tuple) else (reduce_poly(a),)


def trim(a):
    values = list(a)
    while len(values) > 1 and not values[-1]:
        values.pop()
    return tuple(values)


def add(a, b):
    a, b = op(a), op(b)
    return trim([(a[i] if i < len(a) else zero)
                 + (b[i] if i < len(b) else zero)
                 for i in range(max(len(a), len(b)))])


def neg(a):
    return tuple(-q for q in op(a))


def sub(a, b):
    return add(a, neg(b))


def mul(a, b):
    """Exact left-normal-ordered product; p*f=f*p+df/dt."""
    a, b = op(a), op(b)
    result = [zero] * (len(a)+len(b)-1)
    for i, coefficient in enumerate(a):
        if not coefficient:
            continue
        for j, right_coefficient in enumerate(b):
            derivative = right_coefficient
            for k in range(i+1):
                if not derivative:
                    break
                result[i+j-k] += comb(i, k)*coefficient*derivative
                derivative = derivative.diff(t)
    return trim([reduce_poly(q) for q in result])


def mat(a):
    return [[op(q) for q in row] for row in a]


def eye(n: int):
    return mat([[int(i == j) for j in range(n)] for i in range(n)])


def mm(a, b):
    if not a or not b or len(a[0]) != len(b):
        raise ValueError('Incompatible matrix dimensions')
    result = mat([[0] * len(b[0]) for _ in a])
    for i in range(len(a)):
        for j in range(len(b[0])):
            for k in range(len(b)):
                result[i][j] = add(result[i][j], mul(a[i][k], b[k][j]))
    return result


def check(a, b, label: str):
    if len(a) != len(b) or len(a[0]) != len(b[0]):
        raise AssertionError((label, 'matrix dimensions'))
    for i in range(len(a)):
        for j in range(len(a[0])):
            if any(sub(a[i][j], b[i][j])):
                raise AssertionError((label, i, j))
    print('PASS:', label, flush=True)


def order(a) -> int:
    return max(len(q)-1 for row in a for q in row)


def inverse_shear(s):
    identity = eye(len(s))
    return [[sub(mul(2, identity[i][j]), s[i][j])
             for j in range(len(s))] for i in range(len(s))]


def main():
    derivative = (zero, one)
    b1 = op(x+z*t)
    b2 = add(y, mul(z, derivative))
    w = add(1+t*t, mul(derivative, derivative))
    u1 = sub(x-z*t, mul(b2, w))
    u2 = add(sub(y, mul(z, derivative)), mul(b1, w))
    check([[sub(mul(b2, b1), mul(b1, b2))]], mat([[z*z]]),
          'one commutator equals z^2')
    check([[add(mul(b1, u1), mul(b2, u2))]], mat([[1]]),
          'two-entry Bezout identity')

    s1, s2, s3 = eye(3), eye(3), eye(3)
    s1[2][0], s1[2][1] = op(t), derivative
    s2[0][2], s2[1][2] = mul(u1, 1-z), mul(u2, 1-z)
    s3[2][0], s3[2][1] = neg(b1), neg(b2)
    e = mm(mm(s1, s2), s3)
    f = mm(mm(inverse_shear(s3), inverse_shear(s2)), inverse_shear(s1))
    check(mm(e, f), eye(3), 'E F=1')
    check(mm(f, e), eye(3), 'F E=1')
    row, normal = mat([[x, y, z]]), mat([[x], [y], [z]])
    check(mm(row, e), mat([[0, 0, 1]]), 'central sphere row is completed')
    identity, nn = eye(3), mm(normal, row)
    tangent = [[sub(identity[i][j], nn[i][j]) for j in range(3)]
               for i in range(3)]
    a, b = [r[:2] for r in e], mm(f[:2], tangent)
    check(mm(b, a), eye(2), 'inverse after reconstruction')
    check(mm(a, b), tangent, 'reconstruction equals tangent projector')
    check(mm(row, a), mat([[0, 0]]), 'tangency')
    orders = tuple(order(m) for m in (e, f, a, b))
    if orders != (4, 4, 4, 4):
        raise AssertionError(('orders', orders))
    print('PASS: both completion matrices and frame maps have order four')

    bad = [list(r) for r in e]
    bad[0][0] = add(bad[0][0], 1)
    residual = mm(bad, f)
    if not any(any(sub(residual[i][j], identity[i][j]))
               for i in range(3) for j in range(3)):
        raise AssertionError('Corrupted completion was not rejected')
    print('PASS: adding 1 to E[0,0] is rejected')
    print('These are exact S^2 checks, not a sampled proof of the universal theorem.')


if __name__ == '__main__':
    main()
