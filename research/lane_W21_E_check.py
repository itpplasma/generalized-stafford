#!/usr/bin/env python3
"""Checker for docs/lane-W21-E-window-sieve.md (task W21-E, window sieve).

Run:  python3 -I research/lane_W21_E_check.py

Pure Python, exact arithmetic over F_p, about a second. Four independent parts.

A. First-moment criterion (Theorem 2.1): the identity
   sum_{w != 0} nu(w) = sum_j (|W cap X_j| - 1), the bound and its equality case on
   pseudo-random families of subspaces, and the sharp cover of F_q^2 by q+1 lines.

B. Behavioural test, in the ring R_P itself and without the classification of
   maximal submodules, of the direction "generates" of Theorem 4.1(d) (Remark 4.3).
   R_P is realized as the twisted group algebra with monomials mu^m u^x z^l w^n; the
   class of r in R_P/(w-1)R_P = T is computed by the telescoping map. For t = u1 - 1
   and every element h of the window W_{2,B}, B = {0, e1} (p = 2, 3), with
   F_p-independent coefficients, the script verifies an explicit identity
   (h t) * rho = unit  modulo (w-1)R_P,  so h t R = N. For the other nonzero elements
   of the window it only evaluates what the theorem predicts (the factorization
   h = (z - lambda) h_1, or the vanishing of c t at the point (1,1)); properness of
   the submodules containing them is proved in the note, not tested here. One
   three-term element with F_p-dependent coefficients (h = 1 + z u1 + z^2) is
   certified as a generator in the same way. The cofactors of u1^N - 1 in the
   commutative ring F_p[u^{+-1}] were found once by Groebner lifting; here they are
   only multiplied out.

C. Counting (Theorem 4.1(c),(e),(f),(g)): enumeration of the windows W_{n,B} in the
   commutative model, using the description of the places in Theorem 4.1(a),(b),
   against the closed formulas for the first moment and for the number of
   generators; the closed formulas at Delta = 1; the criterion at Delta = 2; the
   number M_3(n) of tuples by brute force.

D. Orbit counts nu_0 (Lemma 4.2): the number of alpha-orbits of torsion points on
   which (u^beta - eps)(u1 - 1) vanishes, computed inside the proved order bound
   and re-computed inside larger groups of torsion points (up to order 400).
"""
import itertools
import math
import random
import sys

CHECKS = 0


def ok(cond, msg):
    global CHECKS
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)
    CHECKS += 1


# ---------------------------------------------------------------- matrices
P = ((2, 1), (1, 1))
PINV = ((1, -1), (-1, 2))
_PP = {0: ((1, 0), (0, 1))}


def mat_mul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2))
                 for i in range(2))


def ppow(n):
    if n not in _PP:
        _PP[n] = mat_mul(ppow(n - 1), P) if n > 0 else mat_mul(ppow(n + 1), PINV)
    return _PP[n]


def mv(M, x):
    return (M[0][0] * x[0] + M[0][1] * x[1], M[1][0] * x[0] + M[1][1] * x[1])


# ------------------------------------------------- part A: first moment
def span(vectors, p, d):
    S = {tuple([0] * d)}
    for v in vectors:
        S = {tuple((a + c * b) % p for a, b in zip(s, v)) for s in S for c in range(p)}
    return S


def part_A():
    for q in (2, 3, 5, 7):
        lines = [span([(1, a)], q, 2) for a in range(q)] + [span([(0, 1)], q, 2)]
        W = set(itertools.product(range(q), repeat=2))
        ok(set().union(*lines) == W, "q+1 lines cover F_q^2")
        ok(sum(len(L) - 1 for L in lines) == q * q - 1, "equality in the criterion")
        ok(set().union(*lines[:-1]) != W, "q lines do not cover F_q^2")
    rng = random.Random(2111)
    for _ in range(300):
        p = rng.choice((2, 3))
        d = rng.randint(2, 4)
        fam = []
        for _ in range(rng.randint(1, 7)):
            k = rng.randint(1, d - 1)
            fam.append(span([tuple(rng.randrange(p) for _ in range(d)) for _ in range(k)],
                            p, d))
        W = set(itertools.product(range(p), repeat=d))
        zero = tuple([0] * d)
        nu = {w: sum(w in X for X in fam) for w in W if w != zero}
        first_moment = sum(len(X) - 1 for X in fam)
        bad = sum(1 for w in nu if nu[w] > 0)
        ok(sum(nu.values()) == first_moment, "first-moment identity")
        ok(bad <= first_moment, "union bound")
        ok((bad == first_moment) == all(v <= 1 for v in nu.values()), "equality case")
        if first_moment < len(W) - 1:
            ok(any(v == 0 for v in nu.values()), "criterion gives an uncovered vector")


# ------------------------------------- part B: twisted group algebra of R_P
# monomial (m1, m2, x1, x2, l, n) = mu^m u^x z^l w^n with
#   z u^y = mu^y u^y z,   w u^x = u^{Px} w,   w mu^m = mu^{Pm} w,   w z = z w.
def gmul(g, h):
    m1, m2, x1, x2, l, n = g
    a1, a2, y1, y2, l2, n2 = h
    M = ppow(n)
    pa = mv(M, (a1, a2))
    py = mv(M, (y1, y2))
    return (m1 + pa[0] + l * py[0], m2 + pa[1] + l * py[1],
            x1 + py[0], x2 + py[1], l + l2, n + n2)


def clean(a, p):
    return {k: v % p for k, v in a.items() if v % p}


def add(a, b, p, s=1):
    c = dict(a)
    for k, v in b.items():
        c[k] = (c.get(k, 0) + s * v) % p
    return clean(c, p)


def mul(a, b, p):
    c = {}
    for g, x in a.items():
        for h, y in b.items():
            k = gmul(g, h)
            c[k] = (c.get(k, 0) + x * y) % p
    return clean(c, p)


def mono(m=(0, 0), x=(0, 0), l=0, n=0, c=1):
    return {(m[0], m[1], x[0], x[1], l, n): c}


def tele(a, p):
    """Class of a in R/(w-1)R = T: mu^m u^x z^l w^n = w^n alpha^{-n}(mu^m u^x z^l)."""
    c = {}
    for (m1, m2, x1, x2, l, n), v in a.items():
        M = ppow(-n)
        m = mv(M, (m1, m2))
        x = mv(M, (x1, x2))
        k = (m[0], m[1], x[0], x[1], l, 0)
        c[k] = (c.get(k, 0) + v) % p
    return clean(c, p)


# commutative Laurent polynomials in u1, u2 over F_p: {(x1, x2): c}
def lmul(a, b, p):
    c = {}
    for e, x in a.items():
        for f, y in b.items():
            k = (e[0] + f[0], e[1] + f[1])
            c[k] = (c.get(k, 0) + x * y) % p
    return clean(c, p)


def ladd(a, b, p, s=1):
    c = dict(a)
    for k, v in b.items():
        c[k] = (c.get(k, 0) + s * v) % p
    return clean(c, p)


def lalpha(a, j):
    M = ppow(j)
    return {mv(M, e): v for e, v in a.items()}


def ring(a):
    return {(0, 0, e[0], e[1], 0, 0): v for e, v in a.items()}


def theta(a):
    """theta(u^x) = mu^x u^x, as a ring element."""
    return {(e[0], e[1], e[0], e[1], 0, 0): v for e, v in a.items()}


# u1^N - 1 = sum over the pairs (j,k) of eps_jk * cof_jk, eps_jk = (v_j-1)(v_k-1)(v_k-v_j),
# v_j = alpha^j(u1) = u^{P^j e1}; cofactors as lists (x1, x2, coefficient).
CERT = {
    2: dict(N=4, pairs=[(-1, 1), (0, 1), (0, 2)], cof=[
        [(-2, -1, 1), (-1, -1, 1), (0, -1, 1), (0, 0, 1), (1, 0, 1), (2, -1, 1), (2, 0, 1),
         (3, 0, 1)],
        [(-2, -2, 1), (-1, -3, 1), (-1, -1, 1), (1, -3, 1), (2, -3, 1), (2, -2, 1),
         (2, 1, 1), (4, 0, 1), (4, 2, 1), (5, 1, 1), (5, 2, 1), (6, 2, 1), (6, 3, 1),
         (7, 3, 1), (8, 4, 1)],
        [(2, 0, 1)]]),
    3: dict(N=6, pairs=[(-1, 1), (0, 1), (0, 2)], cof=[
        [(-2, -1, 2), (-1, -1, 2), (0, 0, 2), (1, -1, 2), (1, 0, 2), (2, 0, 2), (3, -1, 2),
         (3, 0, 2), (4, -1, 1), (4, 0, 2), (5, 0, 2)],
        [(-2, -2, 1), (-1, -3, 2), (-1, -2, 2), (-1, -1, 1), (0, -3, 1), (0, -2, 1),
         (0, -1, 1), (1, -3, 1), (1, -1, 2), (2, -2, 2), (2, -1, 2), (2, 1, 2), (3, -2, 1),
         (3, 1, 1), (4, -3, 2), (4, -2, 2), (4, 0, 2), (4, 1, 2), (4, 2, 2), (5, 0, 1),
         (5, 1, 2), (6, 0, 2), (6, 1, 1), (6, 2, 2), (6, 3, 2), (7, 1, 2), (8, 2, 2),
         (8, 4, 2), (9, 3, 2), (9, 4, 1), (10, 4, 2)],
        [(2, 0, 1), (3, 0, 2), (4, 0, 1)]]),
}

ONE = {(0, 0): 1}


def cert(p):
    c = CERT[p]
    cof = [{(a, b): v for a, b, v in lst} for lst in c["cof"]]
    return c["N"], c["pairs"], cof


def vj(j):
    return {mv(ppow(j), (1, 0)): 1}


def part_B_commutative(p):
    N, pairs, cof = cert(p)
    total = {}
    for (j, k), c in zip(pairs, cof):
        e = lmul(lmul(ladd(vj(j), ONE, p, -1), ladd(vj(k), ONE, p, -1), p),
                 ladd(vj(k), vj(j), p, -1), p)
        total = ladd(total, lmul(e, c, p), p)
    ok(total == clean({(N, 0): 1, (0, 0): -1}, p), f"commutative certificate p={p}")


def rho_of(r, p):
    """sum_j w^{-j} r_j as an element of R_P."""
    out = {}
    for j, rj in r.items():
        out = add(out, mul(mono(n=-j), rj, p), p)
    return out


def part_B_window(p):
    N, pairs, cof = cert(p)
    t = clean({(1, 0): 1, (0, 0): -1}, p)
    z, zinv = mono(l=1), mono(l=-1)
    good = 0
    for a0, a1, b0, b1 in itertools.product(range(p), repeat=4):
        if (a0, a1, b0, b1) == (0, 0, 0, 0):
            continue
        h0 = clean({(0, 0): a0, (1, 0): a1}, p)
        h1 = clean({(0, 0): b0, (1, 0): b1}, p)
        x = add(mul(ring(h0), ring(t), p), mul(mul(z, ring(h1), p), ring(t), p), p)
        det = (a0 * b1 - a1 * b0) % p
        if det:
            good += 1
            pt, qt = lmul(h0, t, p), lmul(h1, t, p)
            r = {}
            for (j, k), c in zip(pairs, cof):
                pj, pk, qj, qk = lalpha(pt, j), lalpha(pt, k), lalpha(qt, j), lalpha(qt, k)
                r[j] = add(r.get(j, {}), ring(lmul(qk, c, p)), p, -1)
                r[k] = add(r.get(k, {}), ring(lmul(qj, c, p)), p)
                r[k] = add(r.get(k, {}), mul(zinv, theta(lmul(pj, c, p)), p), p)
                r[j] = add(r.get(j, {}), mul(zinv, theta(lmul(pk, c, p)), p), p, -1)
            unit = clean({(N, 0, N, 0, 0, 0): det, (0, 0, N, 0, 0, 0): -det}, p)
            ok(len(unit) == 2, "unit is (mu1^N - 1) u1^N up to a scalar")
            ok(tele(mul(x, rho_of(r, p), p), p) == unit,
               f"generator certificate p={p} h=({a0},{a1},{b0},{b1})")
        elif not h0 or not h1:
            c = h0 or h1
            ok(sum(lmul(c, t, p).values()) % p == 0, "single term: c t vanishes at (1,1)")
        else:
            lam = next(l for l in range(1, p)
                       if h0 == clean({e: -l * v for e, v in h1.items()}, p))
            fac = add(z, mono(c=-lam), p)
            ok(x == mul(fac, ring(lmul(h1, t, p)), p), "h t lies in (z - lambda) T")
    ok(good == p ** 4 - p ** 3 - p ** 2 + p, f"number of generators in W_(2,B), p={p}")


def part_B_three_terms(p):
    """h = 1 + z u1 + z^2 (coefficients 1, u1, 1 are F_p-dependent), t = u1 - 1."""
    N, pairs, cof = cert(p)
    t = clean({(1, 0): 1, (0, 0): -1}, p)
    z, zinv = mono(l=1), mono(l=-1)
    h = add(add(mono(), mul(z, mono(x=(1, 0)), p), p), mono(l=2), p)
    x = mul(h, ring(t), p)
    X = mono(x=(N, 0))
    c1 = add(mul(mono(m=(-N, 0)), X, p), mono(), p, -1)       # mu1^{-N} X - 1
    c2 = add(mul(mono(m=(N, 0)), X, p), mono(), p, -1)        # mu1^{N} X - 1
    a = mono(m=(-2 * N, 0))
    b = clean({(-3 * N, 0, 0, 0, 0, 0): 1, (-2 * N, 0, 0, 0, 0, 0): -1,
               (-N, 0, 0, 0, 0, 0): -1}, p)
    aXb = add(mul(a, X, p), b, p)
    r = {}
    for (j, k), c in zip(pairs, cof):
        tj, tk = lalpha(t, j), lalpha(t, k)
        vtj, vtk = lmul(vj(j), tj, p), lmul(vj(k), tk, p)
        # g_2 = sum B_jk c c1 + sum A_jk c c2 z ;  -g_1 (aX+b) = sum A_jk c z^{-1} (aX+b)
        tail = add(mul(c2, z, p), mul(zinv, aXb, p), p)
        r[j] = add(r.get(j, {}), mul(ring(lmul(vtk, c, p)), c1, p), p)
        r[k] = add(r.get(k, {}), mul(ring(lmul(vtj, c, p)), c1, p), p, -1)
        r[j] = add(r.get(j, {}), mul(ring(lmul(tk, c, p)), tail, p), p)
        r[k] = add(r.get(k, {}), mul(ring(lmul(tj, c, p)), tail, p), p, -1)
    unit = clean({(0, 0, 0, 0, 0, 0): 1, (-3 * N, 0, 0, 0, 0, 0): 1,
                  (-2 * N, 0, 0, 0, 0, 0): -1, (-N, 0, 0, 0, 0, 0): -1}, p)
    ok(len(unit) == 4, "unit (1 - mu1^{-N})(1 - mu1^{-2N}) is nonzero")
    ok(tele(mul(x, rho_of(r, p), p), p) == unit, f"three-term certificate p={p}")


def part_B_selftest(p):
    rng = random.Random(7 * p)

    def rnd():
        return clean({(rng.randint(-2, 2), rng.randint(-2, 2), rng.randint(-2, 2),
                       rng.randint(-2, 2), rng.randint(-2, 2), rng.randint(-2, 2)):
                      rng.randrange(1, p) for _ in range(3)}, p)
    for _ in range(40):
        a, b, c = rnd(), rnd(), rnd()
        ok(mul(mul(a, b, p), c, p) == mul(a, mul(b, c, p), p), "associativity")
        ok(mul(a, add(b, c, p), p) == add(mul(a, b, p), mul(a, c, p), p), "distributivity")
        w = mono(n=1)
        ok(tele(mul(add(w, mono(), p, -1), a, p), p) == {}, "(w-1)R maps to 0")
    u, z, w = mono(x=(1, 0)), mono(l=1), mono(n=1)
    ok(mul(z, u, p) == mul(mul(mono(m=(1, 0)), u, p), z, p), "z u1 = mu1 u1 z")
    ok(mul(w, u, p) == mul(mono(x=(2, 1)), w, p), "w u1 = u^{P e1} w")
    ok(mul(w, z, p) == mul(z, w, p), "w z = z w")


# ------------------------------------------- part D: orbit counts nu_0
def d_beta(b):
    pb = mv(P, b)
    return b[0] * pb[1] - b[1] * pb[0]


def p_free(n, p):
    while n % p == 0:
        n //= p
    return n


def order_bound(p, beta):
    return math.lcm(p_free(math.lcm(3, (p - 1) * abs(d_beta(beta))), p), p - 1)


def nu0_binomial(p, beta, eps, N=None):
    """Number of orbits, under u -> u^P and Frobenius, of torsion points a with
    (a^{P^j beta} - eps)(a^{P^j e1} - 1) = 0 for all j, among points of order dividing N.
    Points are zeta^x, x in (Z/N)^2, zeta a primitive N-th root of unity with
    zeta^{N/(p-1)} a fixed generator g of F_p^*."""
    if N is None:
        N = order_bound(p, beta)
    ok(N % p != 0 and N % (p - 1) == 0, "admissible group of torsion points")
    g = next(c for c in range(1, p)
             if all(pow(c, k, p) != 1 for k in range(1, p - 1))) if p > 2 else 1
    kappa = next(k for k in range(p - 1) if pow(g, k, p) == eps % p) * (N // (p - 1)) % N
    step = lambda x: ((2 * x[0] + x[1]) % N, (x[0] + x[1]) % N)   # P is symmetric
    good = set()
    for x in itertools.product(range(N), repeat=2):
        y, fine = x, True
        while True:
            if y[0] % N and (beta[0] * y[0] + beta[1] * y[1]) % N != kappa:
                fine = False
                break
            y = step(y)
            if y == x:
                break
        if fine:
            good.add(x)
    seen, orbits = set(), 0
    for x in good:
        if x in seen:
            continue
        orbits += 1
        stack = [x]
        seen.add(x)
        while stack:
            y = stack.pop()
            for y2 in (step(y), ((p * y[0]) % N, (p * y[1]) % N)):
                ok(y2 in good, "zero set is stable")
                if y2 not in seen:
                    seen.add(y2)
                    stack.append(y2)
    return orbits


def part_D():
    for p in (2, 3, 5):
        for beta in ((1, 0), (0, 1), (1, -1), (1, 2), (2, -1)):
            for eps in range(1, p):
                base = nu0_binomial(p, beta, eps)
                N0 = order_bound(p, beta)
                for e in (2, 3, 4):
                    N = math.lcm(N0, p ** e - 1)
                    if N <= 400:
                        ok(nu0_binomial(p, beta, eps, N) == base,
                           f"no further orbits p={p} beta={beta} eps={eps} N={N}")
    # values cross-checked once against Groebner bases of the alpha-stable ideals
    ok(nu0_binomial(2, (1, 2), 1) == 3 and nu0_binomial(2, (1, -1), 1) == 2, "p=2 values")
    ok(nu0_binomial(3, (1, 0), 2) == 2 and nu0_binomial(3, (1, 2), 1) == 2, "p=3 values")
    ok(nu0_binomial(5, (1, -1), 1) == 2 and nu0_binomial(3, (1, 1), 2) == 1, "more values")


# ------------------------------------------------- part C: counting
def mobius(n):
    r, d = 1, 2
    while d * d <= n:
        if n % d == 0:
            n //= d
            if n % d == 0:
                return 0
            r = -r
        d += 1
    return -r if n > 1 else r


def n_irr(p, m):
    """Monic irreducible polynomials of degree m over F_p other than z."""
    c = sum(mobius(d) * p ** (m // d) for d in range(1, m + 1) if m % d == 0) // m
    return c - 1 if m == 1 else c


def pmul(a, b, p):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] = (c[i + j] + x * y) % p
    return tuple(c)


def irreducibles(p, maxdeg):
    monic = {d: [c + (1,) for c in itertools.product(range(p), repeat=d)]
             for d in range(1, maxdeg + 1)}
    red = set()
    for d1 in range(1, maxdeg):
        for d2 in range(d1, maxdeg - d1 + 1):
            for a in monic[d1]:
                for b in monic[d2]:
                    red.add(pmul(a, b, p))
    return [f for d in monic for f in monic[d]
            if f not in red and f != (0, 1)]


def divides(g, f, p):
    """g monic; f a coefficient tuple (low degree first), possibly with zero top."""
    f = list(f)
    m = len(g) - 1
    for i in range(len(f) - 1, m - 1, -1):
        c = f[i]
        if c:
            for j in range(m + 1):
                f[i - m + j] = (f[i - m + j] - c * g[j]) % p
    return not any(f)


def n_good(p, D, n):
    """M_D(n) of Theorem 4.1(e): nonzero D-tuples of degree < n with gcd a power of z."""
    return sum(p ** (k * D) - p ** ((k - 1) * D + 1) + p - 1 for k in range(1, n + 1))


def sum_nu0(p, beta):
    """sum over nonzero c in U_B, |B| = 2, b1 - b2 = beta, of nu_0(c t), t = u1 - 1."""
    return 2 * (p - 1) + (p - 1) * sum(nu0_binomial(p, beta, e) for e in range(1, p))


def weighted_sum(p, D, n, point_term):
    return sum(n_irr(p, m) * (p ** ((n - m) * D) - 1) for m in range(1, n)) + n * point_term


def part_C():
    # Delta = 2, t = u1 - 1: brute force over the window against the formulas
    for p, n, beta in ((2, 2, (1, 0)), (2, 3, (1, -1)), (2, 4, (1, 2)), (3, 2, (1, 0)),
                       (3, 3, (1, 2)), (2, 5, (1, 0)), (3, 4, (1, -1))):
        irr = irreducibles(p, n - 1) if n > 1 else []
        total = good = 0
        for f1 in itertools.product(range(p), repeat=n):
            for f2 in itertools.product(range(p), repeat=n):
                if not any(f1) and not any(f2):
                    continue
                nu = sum(1 for g in irr if divides(g, f1, p) and divides(g, f2, p))
                supp = {i for i in range(n) if f1[i] or f2[i]}
                if len(supp) == 1:
                    i = supp.pop()
                    c1, c2 = f1[i], f2[i]
                    if c1 and c2:
                        eps = (-c2 * pow(c1, -1, p)) % p
                        nu += nu0_binomial(p, beta, eps)
                    else:
                        nu += 1
                total += nu
                good += nu == 0
        S = weighted_sum(p, 2, n, sum_nu0(p, beta))
        ok(total == S, f"weighted sum p={p} n={n} beta={beta}")
        ok(good == n_good(p, 2, n) - n * (p * p - 1), f"generator count p={p} n={n}")
        ok(S < p ** (2 * n) - 1, f"criterion holds at Delta=2, p={p} n={n} beta={beta}")
    # Delta = 1, t = u1 - 1: the window is covered, with equality at n = 2
    for p in (2, 3, 5, 7):
        for n in (2, 3, 4):
            S = weighted_sum(p, 1, n, p - 1)
            ok(S >= p ** n - 1, "criterion fails at Delta=1")
            ok(n_good(p, 1, n) - n * (p - 1) == 0, "no generator at Delta=1")
            if n == 2:
                ok(S == p * p - 1, "exact cover by p+1 places of rank one")
    # gcd count M_D(n) by brute force, D = 3
    for p, n in ((2, 2), (2, 3), (3, 2)):
        irr = irreducibles(p, n - 1)
        cnt = sum(1 for fs in itertools.product(itertools.product(range(p), repeat=n),
                                                repeat=3)
                  if any(any(f) for f in fs)
                  and not any(all(divides(g, f, p) for f in fs) for g in irr))
        ok(cnt == n_good(p, 3, n), f"M_3({n}) for p={p}")
    # limit of the weighted density and of the generator density
    for p in (2, 3, 5, 7):
        for D in (2, 3, 4):
            sigma = sum(n_irr(p, m) * p ** (-m * D) for m in range(1, 60))
            ok(sigma <= math.log(1 + 1 / p) + 1e-12 < 1, "sigma_p(Delta) < 1")
            n = 40
            dens = (n_good(p, D, n) - n * (p ** D - 1)) / p ** (n * D)
            ok(abs(dens - (1 - p ** (1 - D)) / (1 - p ** (-D))) < 1e-9, "density limit")


def table():
    print("Delta = 2, t = u1 - 1: first moment S, threshold p^(2n) - 1, generators")
    for p in (2, 3, 5):
        for beta in ((1, 0), (1, -1), (1, 2)):
            for n in (2, 3, 4):
                S = weighted_sum(p, 2, n, sum_nu0(p, beta))
                thr = p ** (2 * n) - 1
                g = n_good(p, 2, n) - n * (p * p - 1)
                print(f"  p={p} beta={beta} n={n}: S={S} threshold={thr} "
                      f"S/threshold={S / thr:.3f} generators={g}/{thr + 1}")


if __name__ == "__main__":
    part_A()
    for p in (2, 3):
        part_B_selftest(p)
        part_B_commutative(p)
        part_B_window(p)
        part_B_three_terms(p)
    part_D()
    part_C()
    table()
    print(f"lane_W21_E_check: {CHECKS} checks passed")
