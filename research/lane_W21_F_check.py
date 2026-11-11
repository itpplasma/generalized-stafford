"""W21-F checks (exact, pure Python). Supports, does not replace, the proofs in
docs/lane-W21-F-weakest-toy.md, Section 6 (sidedness, signs and exponents of the
explicit witnesses).

Part A: first Weyl algebra over Q in normal form x^i d^j with d x = x d + 1.
        The right ideal x A_1 is the span of the monomials with i >= 1, so the
        class of an element in A_1/xA_1 is its part with i = 0. The identities
        involve x_1, d_1 only and hold verbatim in A_2 = A_1 (x) A_1.
Part B: the group ring F_p[Gfull] of lane L4, Section 2, with normal forms
        mu^m u^x z^l w^n and the group law printed there. All identities checked
        are polynomial, so no localization is needed.
Part C: the Frobenius model of lane W21-D, Section 3: polynomial identities over F_p.
Part D: the non-simple example of Remark 3.6 (O = F_p[x], f.u = f^p).
"""
import random
from fractions import Fraction
from math import comb

ok = 0


def check(cond, msg):
    global ok
    assert cond, msg
    ok += 1
    print("PASS", msg)


# ---------------------------------------------------------------- Part A
def w_clean(a):
    return {k: v for k, v in a.items() if v != 0}


def w_add(a, b, s=1):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, 0) + s * v
    return w_clean(r)


def w_mul(a, b):
    # (x^i d^j)(x^k d^l) = sum_t C(j,t) k!/(k-t)! x^(i+k-t) d^(j+l-t)
    r = {}
    for (i, j), ca in a.items():
        for (k, l), cb in b.items():
            for t in range(min(j, k) + 1):
                ff = 1
                for q in range(t):
                    ff *= k - q
                key = (i + k - t, j + l - t)
                r[key] = r.get(key, 0) + ca * cb * comb(j, t) * ff
    return w_clean(r)


def w_class(a):
    """Class modulo the right ideal x A_1: the part without x."""
    return w_clean({k: v for k, v in a.items() if k[0] == 0})


ONE = {(0, 0): Fraction(1)}
X = {(1, 0): Fraction(1)}
D = {(0, 1): Fraction(1)}


def w_scal(c):
    return {(0, 0): Fraction(c)} if c else {}


def part_a():
    check(w_add(w_mul(D, X), w_mul(X, D), -1) == ONE, "A1  d x - x d = 1")
    xd = w_mul(X, D)
    for l in range(7):
        dl = {(0, l): Fraction(1)}
        lhs = w_class(w_mul(dl, xd))
        rhs = w_clean({(0, l): Fraction(l)})
        check(lhs == rhs, f"A2  [d^{l}] (x d) = {l} [d^{l}] in A_1/xA_1")
    check(w_class(w_mul(D, w_add(ONE, xd, -1))) == {}, "A3  [d](1 - x d) = 0")
    check(w_class(w_add(ONE, xd, -1)) == ONE, "A4  [1](1 - x d) = [1]")
    check(w_class(w_mul(D, X)) == ONE, "A5  [d] x = [1]  (d x in 1 + xA_1)")
    k = w_mul(D, w_add(w_mul(D, X), w_scal(3), -1))
    check(k == w_add(w_mul(X, w_mul(D, D)), D, -1), "A6  k = d(dx - 3) = x d^2 - d")
    check(w_class(k) == {(0, 1): Fraction(-1)}, "A7  k is not in xA_1 (class -[d])")
    check(w_class(w_mul(k, k)) == {}, "A8  k^2 lies in xA_1")
    one_m_k = w_add(ONE, k, -1)
    one_p_k = w_add(ONE, k)
    check(w_mul(one_m_k, one_p_k) == w_add(ONE, w_mul(k, k), -1), "A9  (1-k)(1+k) = 1 - k^2")
    check(w_class(w_mul(one_m_k, one_p_k)) == ONE, "A10 (1-k)(1+k) lies in 1 + xA_1")
    check(w_class(w_mul(one_m_k, X)) == ONE, "A11 (1-k) x is not in xA_1 (class [1])")
    good = True
    for l in range(6):
        for L in range(6):
            lhs = w_class(w_mul({(0, l): Fraction(1)}, {(L, 0): Fraction(1)}))
            ff = 1
            for q in range(L):
                ff *= l - q
            rhs = w_clean({(0, l - L): Fraction(ff)}) if L <= l else {}
            good = good and lhs == rhs
    check(good, "A12 [d^l] x^L = l!/(l-L)! [d^(l-L)] for l, L <= 5 (zero if L > l)")


# ---------------------------------------------------------------- Part B
P = ((2, 1), (1, 1))
PINV = ((1, -1), (-1, 2))


def mat_vec(M, v):
    return (M[0][0] * v[0] + M[0][1] * v[1], M[1][0] * v[0] + M[1][1] * v[1])


def p_pow(n, v):
    M = P if n >= 0 else PINV
    for _ in range(abs(n)):
        v = mat_vec(M, v)
    return v


def g_mul(g, h):
    # (m,x,l,n)(m',x',l',n') = (m + P^n m' + l P^n x', x + P^n x', l+l', n+n')
    m, x, l, n = g
    m2, x2, l2, n2 = h
    pm, px = p_pow(n, m2), p_pow(n, x2)
    return ((m[0] + pm[0] + l * px[0], m[1] + pm[1] + l * px[1]),
            (x[0] + px[0], x[1] + px[1]), l + l2, n + n2)


class GR:
    """Group ring F_p[Gfull]: dict {normal form: coefficient mod p}."""

    def __init__(self, p):
        self.p = p

    def clean(self, a):
        return {k: v % self.p for k, v in a.items() if v % self.p}

    def add(self, a, b, s=1):
        r = dict(a)
        for k, v in b.items():
            r[k] = r.get(k, 0) + s * v
        return self.clean(r)

    def mul(self, a, b):
        r = {}
        for g, ca in a.items():
            for h, cb in b.items():
                k = g_mul(g, h)
                r[k] = r.get(k, 0) + ca * cb
        return self.clean(r)

    def mono(self, m=(0, 0), x=(0, 0), l=0, n=0, c=1):
        return self.clean({(tuple(m), tuple(x), l, n): c})

    def pi(self, a):
        """R -> T, sum_n w^n t_n -> sum_n t_n; on normal forms t w^n -> alpha^{-n}(t)."""
        r = {}
        for (m, x, l, n), c in a.items():
            k = (p_pow(-n, m), p_pow(-n, x), l, 0)
            r[k] = r.get(k, 0) + c
        return self.clean(r)


def rand_g(rng):
    v = lambda: (rng.randint(-2, 2), rng.randint(-2, 2))
    return (v(), v(), rng.randint(-2, 2), rng.randint(-2, 2))


def part_b(p):
    rng = random.Random(2026 + p)
    R = GR(p)
    check(mat_vec(P, mat_vec(PINV, (3, -5))) == (3, -5), f"B0  p={p}: P P^-1 = 1")
    for _ in range(200):
        a, b, c = rand_g(rng), rand_g(rng), rand_g(rng)
        assert g_mul(g_mul(a, b), c) == g_mul(a, g_mul(b, c))
    check(True, f"B1  p={p}: group law associative on 200 random triples (control)")
    one = R.mono()
    w, z = R.mono(n=1), R.mono(l=1)
    u1, mu1, mu2 = R.mono(x=(1, 0)), R.mono(m=(1, 0)), R.mono(m=(0, 1))
    check(R.mul(z, u1) == R.mul(mu1, R.mul(u1, z)), f"B2  p={p}: z u1 = mu1 u1 z")
    check(R.mul(w, u1) == R.mul(R.mono(x=(2, 1)), w), f"B3  p={p}: w u1 = u^(P e1) w")
    check(R.mul(w, mu1) == R.mul(R.mono(m=(2, 1)), w), f"B4  p={p}: w mu1 = mu^(P e1) w")
    check(R.mul(w, z) == R.mul(z, w), f"B5  p={p}: w z = z w")
    wm1 = R.add(w, one, -1)
    for _ in range(40):
        s = {}
        for _ in range(3):
            s[rand_g(rng)] = rng.randint(1, p - 1)
        s = R.clean(s)
        assert R.pi(R.mul(wm1, s)) == {}
    check(True, f"B6  p={p}: pi kills (w-1)R on 40 random elements")
    # witness 1: constants moved by sigma.  sigma^{-1}(mu1) = mu^(P^-1 e1) = mu1 mu2^-1
    s_inv_mu1 = R.mono(m=p_pow(-1, (1, 0)))
    lhs = R.mul(mu1, wm1)
    rhs = R.add(R.mul(wm1, s_inv_mu1), R.add(s_inv_mu1, mu1, -1))
    check(lhs == rhs, f"B7  p={p}: mu1 (w-1) = (w-1) s^-1(mu1) + (s^-1(mu1) - mu1)")
    check(R.pi(R.mul(mu1, wm1)) == R.add(s_inv_mu1, mu1, -1),
          f"B8  p={p}: class of mu1 times (w-1) is s^-1(mu1) - mu1 (a unit of K)")
    # witness 2: n = u1, n' = u1 z, nu = u^y, nu' = mu^{-y} u^y, y = (1 - P^-1) e1 = (0,1)
    pe = p_pow(-1, (1, 0))
    y = (1 - pe[0], 0 - pe[1])
    check(y == (0, 1), f"B9  p={p}: y = (1 - P^-1) e1 = (0,1)")
    nu = R.mono(x=y)
    nu2 = R.mono(m=(-y[0], -y[1]), x=y)
    a1 = R.add(R.mul(w, nu), one, -1)
    a2 = R.add(R.mul(w, nu2), one, -1)
    check(R.pi(R.mul(u1, a1)) == {}, f"B10 p={p}: u1 (w nu - 1) lies in (w-1)R")
    check(R.pi(R.mul(R.mul(u1, z), a2)) == {}, f"B11 p={p}: u1 z (w nu' - 1) lies in (w-1)R")
    muy = R.mono(m=y)
    diff = R.add(a1, R.mul(a2, muy), -1)
    check(diff == R.add(muy, one, -1), f"B12 p={p}: (w nu - 1) - (w nu' - 1) mu^y = mu^y - 1")
    # general unit n = u^x z^l: ann = (w nu_n - 1) R with nu_n = alpha^{-1}(n)^{-1} n
    for _ in range(20):
        x = (rng.randint(-2, 2), rng.randint(-2, 2))
        l = rng.randint(-2, 2)
        n_el = R.mono(x=x, l=l)
        px = p_pow(-1, x)
        # alpha^{-1}(n)^{-1} n = z^-l u^(x - P^-1 x) z^l
        nu_n = R.mul(R.mul(R.mono(l=-l), R.mono(x=(x[0] - px[0], x[1] - px[1]))), R.mono(l=l))
        assert R.pi(R.mul(n_el, R.add(R.mul(w, nu_n), one, -1))) == {}
    check(True, f"B13 p={p}: n (w nu_n - 1) lies in (w-1)R for 20 monomial units n")
    # 6.4: a = -(w nu' - 1) kappa (kappa - 1)^{-1} kills n' = u1 z and fixes n = u1;
    # denominator-free: n (w nu' - 1) kappa = -n (kappa - 1), n' (w nu' - 1) kappa = 0
    a2k = R.mul(a2, muy)
    check(R.pi(R.mul(u1, a2k)) == R.add(u1, R.mul(u1, muy), -1),
          f"B14 p={p}: class of u1 (w nu' - 1) kappa equals -u1 (kappa - 1)")
    check(R.pi(R.mul(R.mul(u1, z), a2k)) == {}, f"B15 p={p}: u1 z (w nu' - 1) kappa lies in (w-1)R")


# ---------------------------------------------------------------- Part C
def poly_mul(a, b, p):
    r = {}
    for i, ca in a.items():
        for j, cb in b.items():
            r[i + j] = (r.get(i + j, 0) + ca * cb) % p
    return {k: v for k, v in r.items() if v}


def poly_add(a, b, p, s=1):
    r = dict(a)
    for k, v in b.items():
        r[k] = (r.get(k, 0) + s * v) % p
    return {k: v for k, v in r.items() if v}


def poly_pow(a, n, p):
    r = {0: 1}
    for _ in range(n):
        r = poly_mul(r, a, p)
    return r


def part_c(p):
    rng = random.Random(77 + p)
    z = {1: 1}
    prod = {0: 1}
    for lam in range(1, p):
        prod = poly_mul(prod, poly_add(z, {0: lam}, p, -1), p)
    check(prod == poly_add(poly_pow(z, p - 1, p), {0: 1}, p, -1),
          f"C1  p={p}: z^(p-1) - 1 = prod over lambda in F_p^x of (z - lambda)")
    for _ in range(10):
        f = {i: rng.randint(0, p - 1) for i in range(4)}
        g = {i: rng.randint(0, p - 1) for i in range(4)}
        f = {k: v for k, v in f.items() if v}
        g = {k: v for k, v in g.items() if v}
        lhs = poly_add(poly_pow(f, p - 1, p), poly_pow(g, p - 1, p), p, -1)
        rhs = {0: 1}
        for lam in range(1, p):
            rhs = poly_mul(rhs, poly_add(f, {k: (lam * v) % p for k, v in g.items()}, p, -1), p)
        assert lhs == rhs
        # action of u - g^(p-1): f.u = f^p, f.c = f c
        act = poly_add(poly_pow(f, p, p), poly_mul(f, poly_pow(g, p - 1, p), p), p, -1)
        assert act == poly_mul(f, lhs, p)
        assert poly_add(poly_pow(g, p, p), poly_mul(g, poly_pow(g, p - 1, p), p), p, -1) == {}
    check(True, f"C2  p={p}: f^(p-1) - g^(p-1) = prod (f - lambda g); "
                f"g.(u - g^(p-1)) = 0; f.(u - g^(p-1)) = f (f^(p-1) - g^(p-1))")
    # witness (g, g z) with g = z^(p-1) - 1: zeros of g z - lambda g = g (z - lambda) are zeros of g
    g = poly_add(poly_pow(z, p - 1, p), {0: 1}, p, -1)
    for lam in range(1, p):
        fac = poly_add(z, {0: lam}, p, -1)
        assert poly_add(poly_mul(g, z, p), {k: (lam * v) % p for k, v in g.items()}, p, -1) == poly_mul(g, fac, p)
        assert sum(v * pow(lam, k, p) for k, v in g.items()) % p == 0
    check(True, f"C3  p={p}: for g = z^(p-1) - 1, g z - lambda g = g (z - lambda) and g(lambda) = 0")
    # Corollary 6.2 with gamma = 2, h = z + 1: every z^2 - lambda divides z^(2(p-1)) - 1
    q2 = poly_add(poly_pow(z, 2 * (p - 1), p), {0: 1}, p, -1)
    h = {1: 1, 0: 1}
    g2 = poly_mul(h, q2, p)
    f2 = poly_mul(g2, {2: 1}, p)
    good = True
    for lam in range(1, p):
        fac = poly_add({2: 1}, {0: lam}, p, -1)
        good = good and poly_mod(q2, fac, p) == {}
        good = good and poly_add(f2, {k: (lam * v) % p for k, v in g2.items()}, p, -1) == poly_mul(g2, fac, p)
    check(good, f"C4  p={p}: gamma = 2, h = z+1: f - lambda g = g (z^2 - lambda) and z^2 - lambda divides z^(2(p-1)) - 1")


# ---------------------------------------------------------------- Part D
def poly_deg(a):
    return max(a) if a else -1


def poly_mod(a, b, p):
    a = dict(a)
    db = poly_deg(b)
    inv = pow(b[db], p - 2, p)
    while poly_deg(a) >= db:
        da = poly_deg(a)
        c = (a[da] * inv) % p
        for k, v in b.items():
            a[k + da - db] = (a.get(k + da - db, 0) - c * v) % p
        a = {k: v for k, v in a.items() if v}
    return a


def poly_gcd(a, b, p):
    while b:
        a, b = b, poly_mod(a, b, p)
    return a


def part_d(p):
    """Remark 3.6: O = F_p[x], f.u = f^p; ann(g) = (u - g^(p-1))B'."""
    x = {1: 1}
    g = {}
    for a in range(p):
        d_a = poly_add({0: 1}, poly_pow(poly_add(x, {0: a}, p, -1), p - 1, p), p, -1)
        zeros = [b for b in range(p) if sum(v * pow(b, k, p) for k, v in d_a.items()) % p == 0]
        assert zeros == [b for b in range(p) if b != a]
        g = poly_gcd(g, d_a, p) if g else d_a
    check(poly_deg(g) == 0, f"D1  p={p}: the 1 - (x-a)^(p-1), a in F_p, vanish on F_p minus a and have gcd 1")
    if p == 3:
        polys = [{k: v for k, v in zip(range(3), (c0, c1, c2)) if v}
                 for c0 in range(3) for c1 in range(3) for c2 in range(3)]
        bad = 0
        for f in polys:
            for h in polys:
                if f and h:
                    d = poly_add(poly_mul(f, f, 3), poly_mul(h, h, 3), 3, -1)
                    if d and poly_deg(d) == 0:
                        bad += 1
        check(bad == 0, "D2  p=3: f^2 - g^2 is never a nonzero constant for nonzero f, g of degree <= 2 (control)")


if __name__ == "__main__":
    part_a()
    for p in (2, 3, 5):
        part_b(p)
    for p in (3, 5, 7):
        part_c(p)
    for p in (3, 5, 7):
        part_d(p)
    print(f"ALL {ok} CHECKS PASS")
