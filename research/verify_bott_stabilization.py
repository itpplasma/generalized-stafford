"""Exact finite certificates for a quadratic Stafford identity and Bott splitting.

Requires Python 3.10+ and SymPy. All computations are over rational
polynomials (and Gaussian rationals for the 4-by-4 projector). No sampling
and no unproved universal Stafford theorem is used by these checks.
The final order-six projector identities follow from the primitives
checked here and the explicit algebraic proof in the accompanying note.
"""
from __future__ import annotations
from math import comb
from itertools import permutations
import sympy as s


def ore_mul(a: list[s.Expr], b: list[s.Expr], t: s.Symbol) -> list[s.Expr]:
    """Normal-order product: coefficients on the left, partial*t-t*partial=1."""
    out = [s.S.Zero] * (len(a) + len(b) - 1)
    for i, aa in enumerate(a):
        for j, bb in enumerate(b):
            for k in range(i + 1):
                out[i + j - k] += aa * comb(i, k) * s.diff(bb, t, k)
    return [s.expand(v) for v in out]


def universal_quadratic() -> None:
    b, c, t = s.symbols('b c t')
    d = 1-b+c*t+b*t*t
    w = 1+t*t
    dp = s.diff(d, t)
    U = [
        -6*(d+4*t*dp+b*t*t),
        -2*(12*t*d+(13*t*t+4)*dp+2*b*t*w),
        -((31*t*t+10)*d+14*t*w*dp+b*w*w)/2,
        -w*(6*t*d+w*dp)/2,
        -w*w*d/6,
    ]
    V = [
        ((7*t*t+2)*d-2*t*w*dp+b*w*w)/2,
        w*(10*t*d-w*dp)/6,
        w*w*d/6,
    ]
    left = ore_mul([d], U, t)
    right = ore_mul(ore_mul([0, 0, 1], [d], t), V, t)
    assert len(left) == len(right)
    residual = [s.expand(a+bb-int(i == 0)) for i, (a, bb) in enumerate(zip(left, right))]
    assert all(v == 0 for v in residual), residual
    assert len(U)-1 == 4 and len(V)-1 == 2
    print('PASS: universal quadratic identity 1=d*U+partial^2*d*V; orders 4 and 2')


def bott_projector() -> None:
    x = s.symbols('x0:5')
    t = s.symbols('t')
    x0, x1, x2, x3, z = x
    eye = s.eye(2)
    pauli = [s.Matrix([[0, 1], [1, 0]]), s.Matrix([[0, -s.I], [s.I, 0]]), s.diag(1, -1)]
    quat = x0*eye+s.I*sum((x[i+1]*pauli[i] for i in range(3)), s.zeros(2))
    quat_star = x0*eye-s.I*sum((x[i+1]*pauli[i] for i in range(3)), s.zeros(2))
    e = ((1+z)*eye).row_join(quat).col_join(quat_star.row_join((1-z)*eye))/2
    sphere = sum(xx*xx for xx in x)-1
    assert s.simplify(e*e-e-sphere*s.eye(4)/4) == s.zeros(4)
    assert s.trace(e) == 2
    V = eye.col_join(t*eye)
    W = V.T
    b = (1-z)/2
    d = 1-b+x0*t+b*t*t
    assert s.simplify(W*e*V-d*eye) == s.zeros(2)
    remainder = e*V*W*e-d*e
    for a in remainder:
        assert s.rem(s.Poly(s.expand(a), z), s.Poly(sphere, z)).as_expr() == 0
    assert s.expand(d).coeff(t, 0)+s.expand(d).coeff(t, 2) == 1
    gamma = [2*e.diff(xx) for xx in x]
    for i in range(5):
        assert gamma[i]*gamma[i] == s.eye(4)
        assert s.trace(gamma[i]) == 0
        for j in range(i):
            assert gamma[i]*gamma[j]+gamma[j]*gamma[i] == s.zeros(4)
    prod = s.eye(4)
    for g in gamma:
        prod = prod*g
    assert prod in (s.eye(4), -s.eye(4))
    sign = s.trace(prod)/4
    assert sign in (-1, 1)
    # Verify every coefficient of the global four-form, not only one point.
    # omega = sum_a (-1)^a x_a dx_0 ... omit(dx_a) ... dx_4.
    for omitted in range(5):
        active = [i for i in range(5) if i != omitted]
        total = s.S.Zero
        for perm in permutations(active):
            inversions = sum(perm[i] > perm[j] for i in range(4) for j in range(i+1, 4))
            q = e
            for i in perm:
                q = q*gamma[i]/2
            total += (-1)**inversions*s.trace(q)
        assert s.simplify(total-3*sign*(-1)**omitted*x[omitted]) == 0
    for i in range(5):
        for j in range(i):
            assert s.trace(gamma[i]*gamma[j]) == 0
            for k in range(5):
                assert s.trace(gamma[k]*gamma[i]*gamma[j]) == 0
    print('PASS: Bott projector, scalar quadratic frame, and ambient reconstruction')
    print(f'PASS: Clifford Chern trace; c2 integral with this orientation is {sign}')


def finite_field_activation() -> None:
    for p in (2, 3, 5, 7, 11):
        # A=diag(-j), B=I, L=projection onto the j=0 coordinate.
        A = [(-j) % p for j in range(p)]
        L = [int(j == 0) for j in range(p)]
        assert all(a*l % p == 0 for a, l in zip(A, L))
        assert all(a or l for a, l in zip(A, L))
        assert all(any((a+lam) % p == 0 for a in A) for lam in range(p))
        assert all((a+l) % p != 0 for a, l in zip(A, L))
    print('PASS: all-scalar failure and projection success over F_2,F_3,F_5,F_7,F_11')
    print('This is a linear-algebra obstruction to scalar selection, NOT a counterexample to TA.')


if __name__ == '__main__':
    universal_quadratic()
    bott_projector()
    finite_field_activation()
