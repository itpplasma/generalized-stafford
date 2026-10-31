#!/usr/bin/env python3
"""Finite exact controls for the corner-transfer proof, not a universal proof.

PBW order is x^i p^j with p*x-x*p=1. Matrices act on columns on the left.
The finite-field tests check sandwich and corner identities, not the
Goldie-torsion hypothesis for nonzero modules over an Artinian ring.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
import json

Z = {}
ONE = {(0, 0): F(1)}
X = {(1, 0): F(1)}
P = {(0, 1): F(1)}
COUNTS = {}


def check(name, condition):
    if not condition:
        raise AssertionError(name)
    COUNTS[name] = COUNTS.get(name, 0) + 1


def clean(a):
    return {k: v for k, v in a.items() if v}


def plus(*args):
    out = {}
    for a in args:
        for k, v in a.items():
            out[k] = out.get(k, F(0)) + v
    return clean(out)


def neg(a):
    return {k: -v for k, v in a.items()}


def times(a, b):
    out = {}
    for (i, j), v in a.items():
        for (k, l), w in b.items():
            for r in range(min(j, k) + 1):
                m = (i + k - r, j + l - r)
                # Use exact rational arithmetic; do not floor a rational.
                c = v * w * comb(j, r) * F(factorial(k), factorial(k-r))
                out[m] = out.get(m, F(0)) + c
    return clean(out)


def power(a, n):
    out = ONE
    for _ in range(n):
        out = times(out, a)
    return out


def ma(a, b):
    return tuple(plus(x, y) for x, y in zip(a, b))


def mn(a):
    return tuple(neg(x) for x in a)


def mm(a, b):
    return tuple(plus(*(times(a[2*i+k], b[2*k+j]) for k in range(2)))
                 for i in range(2) for j in range(2))


MI = (ONE, Z, Z, ONE)
ME = (ONE, Z, Z, Z)
MZ = (Z, Z, Z, Z)


def conjugate(g, a, gi):
    return mm(mm(g, a), gi)


def weyl_checks():
    check('PBW_relation', plus(times(P, X), neg(times(X, P))) == ONE)
    polys = [Z, ONE, X, P, times(X, P), plus(X, P)]
    offsets = [Z, P, plus(times(X, P), times(P, P), ONE)]
    count = 0
    for m, b, u, v in product(range(4), offsets, polys, polys):
        # In R/xR, right multiplication by x is d/dp. Choose h in Q[p]
        # with h^(m+1)=1-(b mod xR)' by repeated exact integration.
        remainder = {j: c for (i, j), c in b.items() if i == 0}
        rhs = {0: F(1)}
        for j, c in remainder.items():
            if j:
                rhs[j-1] = rhs.get(j-1, F(0)) - j*c
        h = {(0, j+m+1): c*F(factorial(j), factorial(j+m+1))
             for j, c in rhs.items() if c}
        a = power(X, m)
        residual = plus(ONE, neg(times(plus(b, times(h, a)), X)))
        check('scalar_remainder', all(i >= 1 for i, j in residual))
        scalar_u = {(i-1, j): c for (i, j), c in residual.items()}
        off = plus(X, times(P, P))
        D = (X, Z, Z, ONE)
        A = (a, Z, Z, Z)
        B = (b, Z, Z, Z)
        H = (h, plus(P, X), off, times(X, P))
        U = (scalar_u, Z, neg(times(times(off, a), X)), ONE)
        V = ME
        check('Weyl_padded_certificate',
              ma(mm(D, U), mm(mm(ma(B, mm(H, A)), D), V)) == MI)
        g1, gi1 = (ONE, u, Z, ONE), (ONE, neg(u), Z, ONE)
        g2, gi2 = (ONE, Z, v, ONE), (ONE, Z, neg(v), ONE)
        g, gi = mm(g1, g2), mm(gi2, gi1)
        check('shear_inverse', mm(g, gi) == MI and mm(gi, g) == MI)
        e = conjugate(g, ME, gi)
        d = conjugate(g, (X, Z, Z, Z), gi)
        DD, AA, BB, HH, UU, VV = [conjugate(g, t, gi)
                                   for t in (D, A, B, H, U, V)]
        check('noncentral_padding', DD == ma(d, ma(MI, mn(e))))
        check('conjugated_certificate',
              ma(mm(DD, UU), mm(mm(ma(BB, mm(HH, AA)), DD), VV)) == MI)
        hu, uu, vv = [mm(mm(e, t), e) for t in (HH, UU, VV)]
        check('exact_corner_certificate',
              ma(mm(d, uu), mm(mm(ma(BB, mm(hu, AA)), d), vv)) == e)
        count += 1
    # These reject the specified false manipulations, not the target theorem.
    E12, E21 = (Z, ONE, Z, Z), (Z, Z, ONE, Z)
    check('negative_arbitrary_corner',
          mm(mm(ME, mm(E12, E21)), ME) == ME and
          mm(mm(mm(ME, E12), ME), mm(mm(ME, E21), ME)) == MZ)
    check('negative_missing_padding', mm((X, Z, Z, Z), (Z, Z, Z, ONE)) == MZ)
    check('negative_commuted_Weyl', plus(times(X, neg(P)), times(X, P)) != ONE)
    check('negative_wrong_tail_order',
          plus(times(X, {(1,2): F(-1,2), (0,1): F(-2)}),
               times(times(X, {(0,2): F(1,2)}), X)) != ONE)
    return count


def fa(a, b, p):
    return tuple((x+y) % p for x, y in zip(a,b))


def fm(a, b, p):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) % p
                 for i in range(2) for j in range(2))


def row(a, b, p):
    return tuple(sum(a[k]*b[2*k+j] for k in range(2)) % p for j in range(2))


def ff_checks():
    unit = (1,0,0,1)
    zero = (0,0,0,0)
    units = [tuple(int(k == l) for k in range(4)) for l in range(4)]
    cases = 0
    for p in (2,3,5):
        mats = list(product(range(p), repeat=4))
        idem = [e for e in mats if e != zero and fm(e,e,p) == e]
        for e in idem:
            complement = tuple((unit[i]-e[i]) % p for i in range(4))
            for lam in range(1,p):
                d = tuple(lam*x % p for x in e)
                padded = fa(d, complement, p)
                inv = fa(tuple(pow(lam,-1,p)*x % p for x in e), complement,p)
                check('finite_padded_inverse', fm(padded,inv,p) == unit
                      and fm(inv,padded,p) == unit)
            for a in mats:
                if a == zero:
                    continue
                witnesses = [(r,s,fm(fm(fm(fm(e,r,p),a,p),s,p),e,p))
                             for r,s in product(units,repeat=2)]
                r,s,c = next(w for w in witnesses if w[2] != zero)
                check('prime_corner_sandwich', c != zero and fm(fm(e,c,p),e,p) == c)
                # Check the source reconstruction on actual row vectors.
                x = (cases % p, (cases // p + 1) % p)
                y = row(((cases+1) % p, (cases+2) % p),e,p)
                h = row(y,r,p)
                z = fa(x,row(h,a,p),p)
                left = row(row(z,s,p),e,p)
                right = fa(row(row(x,s,p),e,p),row(y,c,p),p)
                check('integral_source_reconstruction', left == right)
                cases += 1
    return cases


def order_checks():
    # R = [[Q[z],Q[z]],[z Q[z],Q[z]]], using the x variable and no p.
    # The four displayed matrices form its central Q[z]-basis.
    basis = [ME, (Z,ONE,Z,Z), (Z,Z,X,Z), (Z,Z,Z,ONE)]
    for k in range(5):
        j = (power(X,k), Z, Z, Z)
        products = [mm(mm(a,j),b) for a,b in product(basis,repeat=2)]
        expected = [(power(X,k),Z,Z,Z), (Z,power(X,k),Z,Z),
                    (Z,Z,power(X,k+1),Z), (Z,Z,Z,power(X,k+1))]
        nonzero = [t for t in products if t != MZ]
        check('nonfull_transferred_ideal_generators', nonzero == expected)
        # No enumerated generator or Q[z]-multiple can contribute a constant
        # to the lower-right entry: this witnesses properness of ReR.
        check('nonfull_corner_control', all(all(i >= k+1 and j0 == 0
                  for i,j0 in t[3]) for t in nonzero))
    return 5


def main():
    counts = {'weyl_certificates': weyl_checks(),
              'finite_sandwich_cases': ff_checks(),
              'polynomial_order_ideal_cases': order_checks()}
    print(json.dumps({'status':'passed', 'families':counts,
                      'assertions':sum(COUNTS.values()), 'checks':COUNTS,
                      'scope':'Finite ordered identities and controls only; '
                              'the universal theorem is the written proof.'}, indent=2))


if __name__ == '__main__':
    main()
