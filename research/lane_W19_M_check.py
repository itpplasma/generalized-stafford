#!/usr/bin/env python3
"""Exact checks for docs/lane-W19-M-noncentral-merge.md (p = 2, P = [[2,1],[1,1]]).

Ring: K = F_2(mu1,mu2), C = K[u1^±,u2^±], T = C[z^±;theta], z u_i = mu_i u_i z,
R = T[w^±;alpha], alpha(u^x) = u^(Px), alpha(mu^m) = mu^(Pm), alpha(z) = z.
Module: M = R/(w-1)R = T with m.(w^n t) = alpha^-n(m) t; submodules are the
alpha-stable right ideals of T.

Only elements with coefficients in F_2[mu1^±,mu2^±] occur, so every check is an
identity of finite sums with exact exponent arithmetic.  Elements of T are kept
in the normal form  sum kappa u^y z^l  (u on the left).

Run:  python3 -I research/lane_W19_M_check.py
"""
import random

P = ((2, 1), (1, 1))
PINV = ((1, -1), (-1, 2))
CHECKS = 0


def ok(cond, label):
    global CHECKS
    if not cond:
        raise AssertionError(label)
    CHECKS += 1


def matvec(A, v):
    return (A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1])


# ---- coefficients: finite subsets of Z^2 = Laurent polynomials over F_2 -----
K0 = frozenset()
K1 = frozenset({(0, 0)})


def mu(i, j):
    return frozenset({(i, j)})


def kmul(a, b):
    r = set()
    for (i, j) in a:
        for (k, l) in b:
            r ^= {(i + k, j + l)}
    return frozenset(r)


def ksigma(c, n=1):
    A = P if n > 0 else PINV
    for _ in range(abs(n)):
        c = frozenset(matvec(A, e) for e in c)
    return c


# ---- elements of T: dict (y1, y2, l) -> coefficient -------------------------
def tadd(*xs):
    r = {}
    for x in xs:
        for k, v in x.items():
            c = r.get(k, K0) ^ v
            if c:
                r[k] = c
            else:
                r.pop(k, None)
    return r


def tmul(x, y):
    r = {}
    for (y1, y2, l), c in x.items():
        for (v1, v2, m), d in y.items():
            key = (y1 + v1, y2 + v2, l + m)        # z^l u^v = mu^(l v) u^v z^l
            coef = kmul(kmul(c, d), mu(l * v1, l * v2))
            n = r.get(key, K0) ^ coef
            if n:
                r[key] = n
            else:
                r.pop(key, None)
    return r


def prod(*xs):
    r = ONE
    for x in xs:
        r = tmul(r, x)
    return r


def mono(y1=0, y2=0, l=0, c=K1):
    return {(y1, y2, l): c}


def scal(c):
    return {(0, 0, 0): c} if c else {}


ONE = mono()
U1, U2, Z, ZI = mono(1, 0, 0), mono(0, 1, 0), mono(0, 0, 1), mono(0, 0, -1)
U1I, U2I = mono(-1, 0, 0), mono(0, -1, 0)


def alpha(x, n=1):
    A = P if n > 0 else PINV
    for _ in range(abs(n)):
        x = {matvec(A, (y1, y2)) + (l,): ksigma(c, 1 if n > 0 else -1)
             for (y1, y2, l), c in x.items()}
    return x


def theta(x, n=1):
    """theta^n(x) = z^n x z^-n."""
    return prod(mono(0, 0, n), x, mono(0, 0, -n))


def D(x):
    """x.(w - 1) in M (characteristic 2)."""
    return tadd(alpha(x, -1), x)


def in_C(x):
    return all(l == 0 for (_, _, l) in x)


# ---- the simple quotient Y = T/m_0 T = K[Z^±], m_0 = (u1-1, u2-1) -----------
def s(x):
    """Image of x in T/m_0T: put u = 1 in the normal form with u on the left."""
    r = {}
    for (_, _, l), c in x.items():
        n = r.get(l, K0) ^ c
        if n:
            r[l] = n
        else:
            r.pop(l, None)
    return r


def y_act(v, t):
    """Right action of t in T on v in K[Z^±]:  Z^k . (kappa u^y z^l) = kappa mu^(k y) Z^(k+l)."""
    r = {}
    for k, a in v.items():
        for (y1, y2, l), c in t.items():
            coef = kmul(kmul(a, c), mu(k * y1, k * y2))
            n = r.get(k + l, K0) ^ coef
            if n:
                r[k + l] = n
            else:
                r.pop(k + l, None)
    return r


def left_z_coeffs(x):
    """x = sum_l z^l c_l with c_l in C."""
    r = {}
    for (y1, y2, l), c in x.items():
        r[l] = tadd(r.get(l, {}), {(y1, y2, 0): kmul(c, mu(-l * y1, -l * y2))})
    return r


def poly_z(expo):
    """sum of z^e over the exponents e (an element of F_2[z^±] inside T)."""
    r = {}
    for e in expo:
        r = tadd(r, mono(0, 0, e))
    return r


def divisible(x, g):
    """x in g(z)T for g = sum g_i z^i in F_2[z] monic with g(0) = 1 (list of 0/1).

    With x = sum_l z^l c_l this says that g(Z) divides sum_l c_l Z^l in C[Z^±];
    C is commutative and g has coefficients in F_2, so long division applies.
    """
    co = left_z_coeffs(x)
    if not co:
        return True
    lo, hi = min(co), max(co)
    c = [dict(co.get(l, {})) for l in range(lo, hi + 1)]
    m = len(g) - 1
    for top in range(len(c) - 1, m - 1, -1):
        lead = c[top]
        if lead:
            for i in range(m + 1):
                if g[i]:
                    c[top - m + i] = tadd(c[top - m + i], lead)
    return not any(c)


def rand_T(rng, terms=4, box=2):
    x = {}
    for _ in range(terms):
        x = tadd(x, mono(rng.randint(-box, box), rng.randint(-box, box), rng.randint(-box, box),
                         mu(rng.randint(-box, box), rng.randint(-box, box))))
    return x


def main():
    rng = random.Random(19)

    # -- 0. convention controls ------------------------------------------------
    ok(tmul(Z, U1) == prod(scal(mu(1, 0)), U1, Z), "z u1 = mu1 u1 z")
    ok(tmul(Z, U2) == prod(scal(mu(0, 1)), U2, Z), "z u2 = mu2 u2 z")
    ok(theta(U1) == tmul(scal(mu(1, 0)), U1), "theta(u1) = mu1 u1")
    ok(alpha(U1) == mono(2, 1, 0) and alpha(U2) == mono(1, 1, 0), "alpha(u) = u^P")
    ok(alpha(U1, -1) == mono(1, -1, 0), "alpha^-1(u1) = u1 u2^-1")
    ok(alpha(Z) == Z, "alpha(z) = z")
    for _ in range(20):
        a, b, c = rand_T(rng), rand_T(rng), rand_T(rng)
        ok(tmul(tmul(a, b), c) == tmul(a, tmul(b, c)), "associativity")
        ok(alpha(tmul(a, b)) == tmul(alpha(a), alpha(b)), "alpha multiplicative")
        ok(alpha(alpha(a, -1)) == a, "alpha invertible")
        ok(theta(alpha(a)) == alpha(theta(a)), "alpha theta = theta alpha")
        # Y = T/m_0T is a right R-module quotient of M: s is T-linear and w-equivariant
        ok(s(tmul(a, b)) == y_act(s(a), b), "s(a b) = s(a).b")
        ok(s(alpha(a, -1)) == {l: ksigma(c, -1) for l, c in s(a).items()}, "s(a.w) = sigma^-1 s(a)")
        ok(s(tmul(tadd(U1, ONE), a)) == {} and s(tmul(tadd(U2, ONE), a)) == {}, "s kills m_0 T")

    # -- common data -------------------------------------------------------------
    v1 = D(U1)                                   # germ of f = u1 (w - 1)
    ok(v1 == tadd(mono(1, -1, 0), U1), "v1 = u1 u2^-1 + u1")
    zeta = {j: alpha(v1, j) for j in range(-2, 3)}

    def act_b(m):
        """m.b for b = w v1 - alpha^-1(v1) (a nonzero element of R, R a domain)."""
        return tadd(tmul(alpha(m, -1), v1), tmul(m, zeta[-1]))

    ok(act_b(v1) == {}, "f b in I:  v1.b = 0")
    # v1 R = m_0 T:  1+u2 and 1+u1 lie in the alpha-stable right ideal generated by v1
    ok(prod(v1, U1I, U2) == tadd(ONE, U2), "1+u2 = v1 u1^-1 u2")
    ok(tmul(zeta[1], U1I) == tadd(ONE, tmul(U1, U2)), "1+u1u2 = alpha(v1) u1^-1")
    ok(tadd(tadd(ONE, tmul(U1, U2)), tmul(tadd(ONE, U2), U1)) == tadd(ONE, U1), "1+u1 = (1+u1u2) + (1+u2)u1")
    ok(s(v1) == {}, "v1 in m_0 T")

    d1 = frozenset({(1, -1), (1, 0)})            # delta_1 = D_K(mu1) = ev_{P_1}(v1)
    rho = kmul(d1, d1)                           # rho = D_K(mu1^2) = delta_1^2
    ok(rho == ksigma(mu(2, 0), -1) ^ mu(2, 0), "rho = sigma^-1(mu1^2) + mu1^2")

    # -- Example A: no F_2-combination of f, g works, no unit of End works,
    #    the non-unit endomorphism z + z^2 on the first source works -------------
    kp = ksigma(mu(0, 1), -1) ^ mu(0, 1)         # kappa = D_K(mu2)
    skp = ksigma(kp)
    g2 = [1, 1, 1]                               # 1 + z + z^2
    HA = tadd(tmul(poly_z([0, 1, 2]), U1), tmul(poly_z([0, 3]), scal(mu(0, 1))))
    yA = D(HA)                                   # germ of g = HA (w - 1)
    ok(yA == tadd(tmul(poly_z([0, 1, 2]), v1), tmul(poly_z([0, 3]), scal(kp))),
       "yA = (1+z+z^2) v1 + (1+z^3) kappa")
    ok(act_b(yA) != {} and s(act_b(yA)) != {}, "valid second source: yA.b not in m_0T = z1R")
    ok(not divisible(ONE, [1, 1]) and not divisible(ONE, g2), "(1+z)T and (1+z+z^2)T are proper")
    ok(not divisible(v1, [1, 1]) and not divisible(v1, g2), "v1 in neither")
    ok(divisible(yA, g2), "g alone: yA in (1+z+z^2)T")
    ok(divisible(tadd(v1, yA), [1, 1]), "f+g: v1 + yA in (1+z)T")
    for k in range(-6, 7):
        ok(divisible(tadd(tmul(mono(0, 0, k), v1), yA), [1, 1]), "z^k f + g in (1+z)T")
    for expo in ([0], [1], [0, 1, 2], [-1, 0, 1], [2, 3, 5], [0, 1, 2, 3, 4]):   # odd number of terms
        ok(divisible(tadd(tmul(poly_z(expo), v1), yA), [1, 1]), "lambda(1) = 1: lambda f + g in (1+z)T")
    for expo in ([], [0, 1, 2], [1, 2, 3], [0, 3], [0, 1, 3, 4]):                 # multiples of 1+z+z^2
        ok(divisible(tmul(poly_z(expo), ONE), g2), "multiple of 1+z+z^2")
        ok(divisible(tadd(tmul(poly_z(expo), v1), yA), g2), "(1+z+z^2) | lambda: lambda f + g in (1+z+z^2)T")
    for _ in range(20):
        a, c = rand_T(rng), rand_T(rng)
        for gg, ex in (([1, 1], [0, 1]), (g2, [0, 1, 2])):
            ok(divisible(prod(poly_z(ex), a, c), gg), "g(z)T is a right ideal")
            ok(divisible(alpha(tmul(poly_z(ex), a)), gg), "g(z)T is alpha-stable")
    xA = tadd(tmul(poly_z([1, 2]), v1), yA)      # germ of (z + z^2) f + g
    ok(xA == tadd(v1, scal(kp), tmul(mono(0, 0, 3), scal(kp))), "(z+z^2) v1 + yA = v1 + kappa + z^3 kappa")
    ok(act_b(xA) == act_b(yA), "retention: ((z+z^2) f + g) b = g b mod I")
    ok(not divisible(xA, [1, 1]) and not divisible(xA, g2), "xA avoids both g(z)T")
    eA = tadd(tmul(xA, scal(skp)), tmul(alpha(xA), scal(kp)))
    ok(in_C(eA) and eA != {} and eA == tadd(tmul(v1, scal(skp)), tmul(zeta[1], scal(kp))),
       "eA = xA sigma(kappa) + alpha(xA) kappa = v1 sigma(kappa) + alpha(v1) kappa in C")
    GA = [eA]
    z3i = mono(0, 0, -3)
    for k in range(2):
        nxt = tadd(prod(xA, z3i, theta(GA[k], 3)), prod(GA[k], tadd(v1, scal(kp)), z3i))
        ok(nxt == tmul(scal(kp), theta(GA[k], 3)), "kappa theta^3(G) = xA z^-3 theta^3(G) + G (v1+kappa) z^-3")
        GA.append(nxt)
    lamA = [mu(3, 9), mu(0, 3) ^ mu(3, 6), K1]
    DA = kmul(kmul(skp, K1 ^ mu(0, 3)), K1 ^ mu(3, 6))
    tot = {}
    for k in range(3):
        coef = kmul(kmul(lamA[k], mu(-3 * k, 3 * k)), kmul(kp, kp) if k == 0 else (kp if k == 1 else K1))
        tot = tadd(tot, prod(GA[k], scal(coef), U1I, U2))
    unitA = kmul(kmul(kp, kp), DA)
    ok(unitA != K0 and tot == scal(unitA), "Example A certificate: sum G_k c_k = kappa^2 D_A in K^x")

    # -- Example B: the central unit fails through a C-torsion quotient, the unit z works
    H2 = tadd(tmul(U1, U1), tmul(Z, tadd(U1, scal(mu(2, 0)))))
    y = D(H2)                                    # germ of g = H2 (w - 1)
    ok(y == tadd(tmul(v1, v1), prod(Z, tadd(v1, scal(rho)))), "y' = v1^2 + z(v1 + rho)")
    ok(act_b(y) != {} and s(act_b(y)) != {}, "valid second source: y.b not in m_0T = z1R")

    def xi(m):                                   # R-linear map M -> Y, m |-> s((1+z) m)
        return s(tmul(tadd(ONE, Z), m))

    x1 = tadd(v1, y)                             # germ of f + g
    ok(xi(ONE) != {}, "xi != 0")
    for j in range(-2, 3):
        ok(xi(alpha(x1, j)) == {}, "xi(alpha^j(f+g)) = 0")
    for _ in range(40):
        ok(xi(tmul(alpha(x1, rng.randint(-2, 2)), rand_T(rng))) == {}, "xi kills (f+g)R")
    for _ in range(20):
        a, c = rand_T(rng), rand_T(rng)
        ok(xi(tmul(a, c)) == y_act(xi(a), c), "xi T-linear")
        ok(xi(alpha(a, -1)) == {l: ksigma(v, -1) for l, v in xi(a).items()}, "xi w-equivariant")

    x = tadd(tmul(Z, v1), y)                     # germ of z f + g
    ok(x == tadd(tmul(v1, v1), tmul(Z, scal(rho))), "z v1 + y' = v1^2 + z rho")
    ok(act_b(x) == act_b(y), "retention: (z f + g) b = g b mod I")
    srho = ksigma(rho)
    E0 = tadd(tmul(alpha(x), scal(rho)), tmul(x, scal(srho)))
    ok(in_C(E0) and E0 != {}, "E0 = alpha(x) rho + x sigma(rho) in the right ideal and in C, nonzero")
    F = [E0]
    for k in range(2):
        nxt = tadd(prod(x, ZI, theta(F[k])), prod(F[k], tmul(v1, v1), ZI))
        ok(nxt == tmul(scal(rho), theta(F[k])), "rho theta(F) = x z^-1 theta(F) + F v1^2 z^-1")
        F.append(nxt)
    lam = [mu(1, 3), mu(0, 1) ^ mu(1, 2), K1]
    sd1 = ksigma(d1)
    D1c = kmul(kmul(sd1, K1 ^ mu(0, 1)), K1 ^ mu(1, 2))
    tot = {}
    for k in range(3):
        coef = kmul(kmul(kmul(lam[k], lam[k]), mu(-2 * k, 2 * k)),
                    kmul(rho, rho) if k == 0 else (rho if k == 1 else K1))
        tot = tadd(tot, prod(F[k], scal(coef), U1I, U1I, U2, U2))
    unit1 = kmul(kmul(rho, rho), kmul(D1c, D1c))
    ok(unit1 != K0 and tot == scal(unit1), "Example B certificate: sum F_k c_k = rho^2 D_B^2 in K^x")

    print("lane_W19_M_check: PASS (%d exact checks)" % CHECKS)


if __name__ == "__main__":
    main()
