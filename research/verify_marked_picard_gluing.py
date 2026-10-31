"""Exact certificates for the local-two/global-three marked-width example.

Python 3.10+ and SymPy. The coefficient ring is
Q[u,v,z,t]/(uv-z(1-z)); operators satisfy p*t-t*p=1.
The universal generation and Picard obstruction are written proofs in
docs/marked-picard-obstruction-2026-10-31.md, not inferred from these tests.
"""
from __future__ import annotations

from math import comb
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

K, u, v, z, t = ring('u,v,z,t', QQ)
one, zero = K.one, K.zero
relation = u*v-z+z*z


def normal(a):
    return K(a).rem(relation)


def trim(a):
    values = [normal(q) for q in a]
    while len(values) > 1 and not values[-1]:
        values.pop()
    return tuple(values)


def op(a):
    return a if isinstance(a, tuple) else (normal(a),)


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
    a, b = op(a), op(b)
    result = [zero]*(len(a)+len(b)-1)
    for i, left in enumerate(a):
        if not left:
            continue
        for j, right in enumerate(b):
            derivative = right
            for k in range(i+1):
                if not derivative:
                    break
                result[i+j-k] += comb(i, k)*left*derivative
                derivative = derivative.diff(t)
    return trim(result)


def mat(a):
    return [[op(q) for q in row] for row in a]


def eye():
    return mat([[1, 0], [0, 1]])


def mm(a, b):
    result = mat([[0]*len(b[0]) for _ in a])
    for i in range(len(a)):
        for j in range(len(b[0])):
            for k in range(len(b)):
                result[i][j] = add(result[i][j], mul(a[i][k], b[k][j]))
    return result


def ma(a, b):
    return [[add(x, y) for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def scale(a, scalar):
    return [[mul(scalar, q) for q in row] for row in a]


def equal(a, b):
    return all(not any(sub(x, y))
               for ar, br in zip(a, b) for x, y in zip(ar, br))


def check(a, b, label):
    assert equal(a, b), label
    print('PASS:', label, flush=True)


def coefficient(poly, degree):
    result = zero
    for powers, value in poly.items():
        if powers[3] == degree:
            result += K.term_new(powers[:3]+(0,), value)
    return normal(result)


def ppower(n):
    return (zero,)*n+(one,)


def main():
    p = ppower(1)
    check([[sub(mul(p, t), mul(t, p))]], mat([[1]]), 'Weyl relation')
    e = mat([[1-z, u], [v, z]])
    f = mat([[z, -u], [-v, 1-z]])
    e11 = mat([[1, 0], [0, 0]])
    e12 = mat([[0, 1], [0, 0]])
    e21 = mat([[0, 0], [1, 0]])
    check(mm(e, e), e, 'rank-one idempotent')
    check(ma(e, f), eye(), 'complement')

    charts = [
        ('D(1-z)', mat([[1-z, -u], [v, 1-z]]),
         mat([[1-z, u], [-v, 1-z]]), 1-z),
        ('D(z)', mat([[u, z], [z, -v]]),
         mat([[-v, -z], [-z, u]]), -z),
    ]
    for name, s, adj, determinant in charts:
        check(mm(s, adj), scale(eye(), determinant), name+' right inverse numerator')
        check(mm(adj, s), scale(eye(), determinant), name+' left inverse numerator')
        check(mm(e, s), mm(s, e11), name+' marked diagonalization')
        h_num = mm(mm(s, e21), adj)
        v_num = mm(mm(s, e12), adj)
        certificate = ma(scale(e, determinant**2), mm(mm(h_num, e), v_num))
        check(certificate, scale(eye(), determinant**2), name+' two-term certificate')

    w = u*u+u*z*t+z*z*t*t
    q = ((1-z)**2+v*(1-z)*t+v*v*t*t
         +2*u*(1-z)*t**3+2*z*(1-z)*t**4+2*z*v*t**5
         +u*u*t**6+u*z*t**7+z*z*t**8)
    assert q.degree(t) == 8
    check([[coefficient(q, 0)+coefficient(q, 4)+coefficient(q, 8)]],
          mat([[1]]), 'primitive coefficient witness')
    generators = [u*u, u*z, z*z]
    theta_values = [
        (1-z)**2+2*u*(1-z)*t**3+u*u*t**6,
        v*(1-z)+2*z*(1-z)*t**3+u*z*t**6,
        v*v+2*z*v*t**3+z*z*t**6,
    ]
    for index, (generator, value) in enumerate(zip(generators, theta_values)):
        check([[mul(w, value)]], [[mul(generator, q)]],
              'polynomial anchor for coefficient generator '+str(index))

    basis_maps = [
        mat([[u*(1-z), u*u], [-(1-z)**2, -u*(1-z)]]),
        mat([[z*(1-z), u*z], [-v*(1-z), -z*(1-z)]]),
        mat([[z*v, z*z], [-v*v, -z*v]]),
    ]
    hw = ma(ma(basis_maps[0], scale(basis_maps[1], t)), scale(basis_maps[2], t*t))
    hh = ma(ma(basis_maps[0], scale(basis_maps[1], ppower(8))),
            scale(basis_maps[2], ppower(16)))
    for label, h in [('order-zero source', hw), ('order-sixteen source', hh)]:
        check(mm(h, e), h, label+' retains input line')
        check(mm(f, h), h, label+' lands in complement')
    assert max(len(q)-1 for row in hw for q in row) == 0
    assert max(len(q)-1 for row in hh for q in row) == 16
    print('PASS: exact source orders 0 and 16', flush=True)

    corrupted_e = mat([[2-z, u], [v, z]])
    assert not equal(mm(corrupted_e, corrupted_e), corrupted_e)
    assert any(sub(mul(w, theta_values[0]), mul(generators[0], q+1)))
    corrupted_h = mat([[z*(1-z), u*z], [v*(1-z), -z*(1-z)]])
    assert not equal(mm(f, corrupted_h), corrupted_h)
    print('PASS: corrupted projector, anchor and correction rejected', flush=True)


if __name__ == '__main__':
    main()
