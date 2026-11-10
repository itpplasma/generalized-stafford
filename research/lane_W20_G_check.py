#!/usr/bin/env python3
"""Exact checks for docs/lane-W20-G-group-algebra-anchors.md.

Ring: K = F_p(mu1,mu2), C = K[u1^±,u2^±], R = C * <z,w>, z c = theta(c) z,
w c = alpha(c) w, zw = wz, theta(u^x) = mu^x u^x, theta|K = id,
alpha(mu^m u^x) = mu^(Pm) u^(Px), P = [[2,1],[1,1]].

Only coefficients in F_p[mu^±] occur.  Elements of C are dicts
{(m1,m2,x1,x2): c mod p}; elements of R are dicts {(i,j): c} meaning
sum z^i w^j c_(i,j) (group element on the LEFT, coefficient on the right), so
(g c)(g' c') = g g' . g'^-1(c) c'.

The checks are convention and sign controls, identities used in the note, and
illustrations on bounded windows.  None of them proves a quantified statement.

Run:  python3 -I research/lane_W20_G_check.py
"""
import itertools
import random

import sympy as sp

P = ((2, 1), (1, 1))
PINV = ((1, -1), (-1, 2))
CHECKS = 0


def ok(cond, label):
    global CHECKS
    if not cond:
        raise AssertionError(label)
    CHECKS += 1


def mv(A, v):
    return (A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1])


def matpow(n):
    A, v = (P if n >= 0 else PINV), ((1, 0), (0, 1))
    for _ in range(abs(n)):
        v = tuple(tuple(sum(v[r][k] * A[k][c] for k in range(2)) for c in range(2))
                  for r in range(2))
    return v


class Ring:
    """Arithmetic in C and in R = C * <z,w> over F_p."""

    def __init__(self, p):
        self.p = p

    # ---- C -------------------------------------------------------------
    def cadd(self, a, b, s=1):
        r = dict(a)
        for k, v in b.items():
            r[k] = (r.get(k, 0) + s * v) % self.p
            if r[k] == 0:
                del r[k]
        return r

    def cmul(self, a, b):
        r = {}
        for (k1, v1), (k2, v2) in itertools.product(a.items(), b.items()):
            k = tuple(x + y for x, y in zip(k1, k2))
            r[k] = (r.get(k, 0) + v1 * v2) % self.p
        return {k: v for k, v in r.items() if v}

    def act(self, i, j, c):
        """theta^i alpha^j on C: (m,x) -> (P^j m + i P^j x, P^j x)."""
        A = matpow(j)
        r = {}
        for (m1, m2, x1, x2), v in c.items():
            m, x = mv(A, (m1, m2)), mv(A, (x1, x2))
            r[(m[0] + i * x[0], m[1] + i * x[1], x[0], x[1])] = v
        return r

    # ---- R -------------------------------------------------------------
    def radd(self, a, b, s=1):
        r = {g: dict(c) for g, c in a.items()}
        for g, c in b.items():
            r[g] = self.cadd(r.get(g, {}), c, s)
            if not r[g]:
                del r[g]
        return r

    def rmul(self, a, b):
        r = {}
        for (g1, c1), (g2, c2) in itertools.product(a.items(), b.items()):
            g = (g1[0] + g2[0], g1[1] + g2[1])
            t = self.cmul(self.act(-g2[0], -g2[1], c1), c2)
            r[g] = self.cadd(r.get(g, {}), t)
            if not r[g]:
                del r[g]
        return r


ONE = {(0, 0, 0, 0): 1}


def mono(m1=0, m2=0, x1=0, x2=0, c=1):
    return {(m1, m2, x1, x2): c}


def grp(i, j, c=None):
    return {(i, j): dict(c if c is not None else ONE)}


def lam(coeffs):
    """Element of Lambda0 = F_p[z^±,w^±] from {(i,j): c}."""
    return {g: {(0, 0, 0, 0): c} for g, c in coeffs.items() if c}


def rand_c(rng, p, n=3):
    c = {}
    for _ in range(n):
        c[tuple(rng.randint(-2, 2) for _ in range(4))] = rng.randint(1, p - 1)
    return c


def rand_r(rng, p, n=3):
    r = {}
    for _ in range(n):
        r[(rng.randint(-2, 2), rng.randint(-2, 2))] = rand_c(rng, p, 2)
    return r


def conventions(p, rng):
    R = Ring(p)
    z, w = grp(1, 0), grp(0, 1)
    ok(R.rmul(z, w) == R.rmul(w, z), "zw = wz")
    for _ in range(20):
        c, c2 = rand_c(rng, p), rand_c(rng, p)
        C1, C2 = grp(0, 0, c), grp(0, 0, c2)
        ok(R.rmul(z, C1) == R.rmul(grp(0, 0, R.act(1, 0, c)), z), "z c = theta(c) z")
        ok(R.rmul(w, C1) == R.rmul(grp(0, 0, R.act(0, 1, c)), w), "w c = alpha(c) w")
        ok(R.act(1, 0, R.act(0, 1, c)) == R.act(0, 1, R.act(1, 0, c)), "theta alpha = alpha theta")
        ok(R.act(0, 1, R.cmul(c, c2)) == R.cmul(R.act(0, 1, c), R.act(0, 1, c2)), "alpha mult")
        ok(R.act(0, -1, R.act(0, 1, c)) == c and R.act(-1, 0, R.act(1, 0, c)) == c, "inverses")
        a, b, e = rand_r(rng, p), rand_r(rng, p), rand_r(rng, p)
        ok(R.rmul(R.rmul(a, b), e) == R.rmul(a, R.rmul(b, e)), "associativity")
        # M = O (x) C: the class of lambda c is lambda (x) c, and
        # (lambda (x) c) z = lambda z (x) theta^-1(c), (lambda (x) c) w = lambda w (x) alpha^-1(c)
        l = lam({(rng.randint(-2, 2), rng.randint(-2, 2)): rng.randint(1, p - 1) for _ in range(3)})
        lc = R.rmul(l, C1)
        ok(R.rmul(lc, z) == R.rmul(R.rmul(l, z), grp(0, 0, R.act(-1, 0, c))), "right action of z")
        ok(R.rmul(lc, w) == R.rmul(R.rmul(l, w), grp(0, 0, R.act(0, -1, c))), "right action of w")
        ok(R.rmul(lc, C2) == R.rmul(l, grp(0, 0, R.cmul(c, c2))), "right action of C")
        # left multiplication by Lambda0 commutes with every element of Lambda0
        l2 = lam({(1, 0): 1, (0, 1): rng.randint(1, p - 1), (0, 0): 1})
        ok(R.rmul(l, l2) == R.rmul(l2, l), "Lambda0 commutative")
        # grading (2.3): (k u^x) z = z mu^-x (k u^x), (k u^x) w = w sigma^-1(k) u^(P^-1 x)
        x = (rng.randint(-2, 2), rng.randint(-2, 2))
        k = mono(rng.randint(-2, 2), rng.randint(-2, 2))
        kux = R.cmul(k, mono(0, 0, *x))
        ok(R.rmul(grp(0, 0, kux), z)
           == R.rmul(z, grp(0, 0, R.cmul(mono(-x[0], -x[1]), kux))), "z on the u^x component")
        y = mv(PINV, x)
        got = R.rmul(grp(0, 0, kux), w)[(0, 1)]
        ok(all(key[2:] == y for key in got), "w maps the u^x component to u^(P^-1 x)")


def stabilisers():
    # the exponent matrix of theta^a alpha^b on (m,x) in Z^4 is [[P^b, a P^b],[0, P^b]];
    # for b != 0 it has characteristic polynomial (t^2 - tr(P^b) t + 1)^2 with |tr| >= 3
    t = sp.symbols("t")
    for a in range(-3, 4):
        for b in [n for n in range(-4, 5) if n]:
            Pb = sp.Matrix(matpow(b))
            M = sp.Matrix(sp.BlockMatrix([[Pb, a * Pb], [sp.zeros(2), Pb]]))
            tr = Pb.trace()
            ok(sp.expand(M.charpoly(t).as_expr() - (t**2 - tr * t + 1) ** 2) == 0, "charpoly")
            ok(abs(tr) >= 3 and Pb.det() == 1, "hyperbolic power")
    # the expanding covector: P^-T e_+ = lambda e_+, lambda = (3 + sqrt 5)/2 > 1
    e = sp.Matrix([1, -(1 + sp.sqrt(5)) / 2])
    l = (3 + sp.sqrt(5)) / 2
    ok(sp.simplify(sp.Matrix(PINV).T * e - l * e) == sp.zeros(2, 1), "eigen-covector")
    ok(sp.simplify(sp.Matrix(P).T * e - e / l) == sp.zeros(2, 1) and l > 1, "eigenvalue")
    ok((sp.Matrix(P) - sp.eye(2)).det() == -1, "det(P - I) = -1")


def anchors():
    z, w = sp.symbols("z w")
    d0 = w**2 + z * w + 1 + z
    dU = w**2 + (1 + z) * w + 1 + z
    dN = (1 + z) * (w**2 + 1) + w
    ok(sp.Poly((w + 1) * (w + 1 + z) - d0, z, w, modulus=2).is_zero, "d0 factors for p = 2")
    # d = A(w) z + B(w) is irreducible in F_p[z^±,w^±] iff gcd(A, B) = 1 in F_p[w^±]
    for d in (d0, dU, dN):
        A, B = sp.Poly(d, z).all_coeffs()
        for p in (2, 3, 5, 7, 11, 13):
            g = sp.gcd(sp.Poly(A, w, modulus=p), sp.Poly(B, w, modulus=p))
            ok((g.degree() == 0) == (not (d == d0 and p == 2)), "gcd(A,B) mod p")
    # written as A(w) z + B(w): coprime coefficients (the proof of irreducibility for every p)
    ok(sp.resultant(w + 1, w**2 + w + 1, w) == 1, "dU: res(A,B) = 1")
    ok(sp.resultant(w**2 + 1, w**2 + w + 1, w) == 1, "dN: res(A,B) = 1")
    ok(sp.resultant(w + 1, w**2 + 1, w) == 2, "d0: res(A,B) = 2")

    def rows(d):
        c = sp.Poly(d, w).all_coeffs()[::-1]
        return ([sp.degree(x, z) for x in c], [min(m[0] for m in sp.Poly(x, z).monoms()) for x in c])

    def dominant(v):
        return any(all(v[e] < v[n] for n in range(len(v)) if n != e) for e in (0, len(v) - 1))

    for d, deg, ordz in ((d0, [1, 1, 0], [0, 1, 0]), (dU, [1, 1, 0], [0, 0, 0]),
                         (dN, [1, 0, 1], [0, 0, 0])):
        dg, od = rows(d)
        ok(dg == deg and od == ordz, "end rows")
        ok(not dominant([-x for x in dg]) and not dominant(od), "not end-dominant")
    for d, yes in ((z**2 + w + w**2, True), (1 + w + z * w**2, True)):
        dg, od = rows(d)
        ok((dominant([-x for x in dg]) or dominant(od)) == yes, "W8-P controls are end-dominant")


def cofinite_ideal(p, rng):
    """Lemma 6.1 at d = dN, c = u1 - 1: e_lambda identity and coprimality."""
    R = Ring(p)
    dN = {(0, 0): 1, (1, 0): 1, (0, 1): 1, (0, 2): 1, (1, 2): 1}
    d = lam(dN)
    c = R.cadd(mono(0, 0, 1, 0), ONE, -1)

    def e_of(supp):
        e = dict(ONE)
        for g in supp:
            e = R.cmul(e, R.act(-g[0], -g[1], c))
        return e

    # c g = g g^-1(c)
    for g in itertools.product(range(-2, 3), repeat=2):
        ok(R.rmul(grp(0, 0, c), grp(*g)) == R.rmul(grp(*g), grp(0, 0, R.act(-g[0], -g[1], c))),
           "c g = g g^-1(c)")
    # lambda' = 1 - d (constant term of d is 1): support avoids the identity
    lp = R.radd(lam({(0, 0): 1}), d, -1)
    ok((0, 0) not in lp and lp, "1 - d has no constant term")
    for l in (lam({(0, 0): 1}), lp, R.radd(lam({(0, 0): 1}), R.rmul(d, lam({(1, 1): 1, (-1, 0): 2})))):
        e = e_of(l.keys())
        tot = {}
        for g, cg in l.items():
            # (c) (lambda_g g) (e / g^-1(c)) = lambda_g g e
            quo = e_of([h for h in l if h != g])
            ok(R.cmul(quo, R.act(-g[0], -g[1], c)) == e, "e / g^-1(c)")
            tot = R.radd(tot, R.rmul(R.rmul(grp(0, 0, c), {g: cg}), grp(0, 0, quo)))
        ok(tot == R.rmul(l, grp(0, 0, e)), "sum_g c lambda_g g (e/g^-1(c)) = lambda e")
    # c = u1 - 1 is prime and divides f iff f(u1 = 1) = 0; it divides no factor of e_(1-d)
    def at_u1_one(f):
        r = {}
        for (m1, m2, x1, x2), v in f.items():
            r[(m1, m2, x2)] = (r.get((m1, m2, x2), 0) + v) % p
        return {k: v for k, v in r.items() if v}

    ok(not at_u1_one(c), "c vanishes at u1 = 1")
    for g in lp:
        ok(at_u1_one(R.act(-g[0], -g[1], c)), "c does not divide g^-1(c), g in supp(1 - d)")


def control_horizontal(p):
    """d = z - 1 is excluded by the theorem: R_F/(z-1)R_F -> F, 1 -> mu1, is R_F-linear
    and injective on O = F_p[w^±] (tested for |j| <= 6), so its kernel is not O-stable."""
    R = Ring(p)
    m1 = mono(1, 0)
    ok(R.act(-1, 0, m1) == m1, "mu1 (z - 1) = 0 in the natural module")
    imgs = [tuple(R.act(0, -j, m1)) for j in range(-6, 7)]
    ok(len(set(imgs)) == 13, "the images of w^j are distinct monomials")


def known_answer(p):
    """Submodule N generated by the class of z - c in M_F at d0 (p odd).
    c = u1: the quotient is 0 (N = M_F); c = -1: the quotient is the fibre at (z+1, w-1)."""
    R = Ring(p)
    for c, zero in ((mono(0, 0, 1, 0), True), ({(0, 0, 0, 0): p - 1}, False)):
        a1c, a2c = R.act(0, -1, c), R.act(0, -2, c)
        onec = R.cadd(ONE, c)
        # relation A0 e + A1 (e w) = 0 from (e w^2) z computed in two ways
        A1 = R.cmul(a1c, R.cadd(R.act(-1, 0, a1c), a2c, -1))
        A0 = R.cadd(R.cmul(c, R.act(-1, 0, onec)), R.cmul(onec, a2c), -1)
        if zero:
            ok(A0 and A1, "c = u1: e w = e rho with rho = -A0/A1")
            # e (c theta^-1(rho) - rho alpha^-1(c)) = 0 with nonzero coefficient
            lhs = R.cmul(R.cmul(c, R.act(-1, 0, A0)), A1)
            rhs = R.cmul(R.cmul(A0, a1c), R.act(-1, 0, A1))
            ok(R.cadd(lhs, rhs, -1), "c = u1: the class of 1 is zero, N = M_F")
        else:
            ok(not A0 and not A1, "c = -1: no relation, the fibre at (z+1, w-1) survives")


def main():
    rng = random.Random(20261110)
    for p in (2, 3, 5):
        conventions(p, rng)
        cofinite_ideal(p, rng)
        control_horizontal(p)
    for p in (3, 5):
        known_answer(p)
    stabilisers()
    anchors()
    print(f"lane_W20_G_check: {CHECKS} checks PASS")


if __name__ == "__main__":
    main()
