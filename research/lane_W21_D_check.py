"""W21-D checks (exact, pure Python). Supports, does not replace, the proofs in
docs/lane-W21-D-independence.md, Section 3.

Model: O = K[z^(+-1/p^infinity)], phi(f) = f^p, B = sum_n u^n O with c u = u phi(c),
right B-module N = O with f.c = f c and f.u = phi(f), tail t = u - z.
Here K is replaced by GF(p^2), which suffices for the identities checked:
sidedness of the module action, the action of t, the fullness identity,
compatibility with the evaluations, and the non-unit property on monomials.
"""
import random
from fractions import Fraction

ok = 0


def check(cond, msg):
    global ok
    assert cond, msg
    ok += 1
    print("PASS", msg)


class Model:
    def __init__(self, p):
        self.p = p
        # GF(p^2) = F_p[theta], theta^2 = al + be*theta
        if p == 2:
            self.al, self.be = 1, 1
        else:
            nr = next(a for a in range(2, p) if pow(a, (p - 1) // 2, p) == p - 1)
            self.al, self.be = nr, 0
        self.zero, self.one, self.theta = (0, 0), (1, 0), (0, 1)

    # ---- GF(p^2)
    def kadd(self, x, y):
        return ((x[0] + y[0]) % self.p, (x[1] + y[1]) % self.p)

    def kneg(self, x):
        return ((-x[0]) % self.p, (-x[1]) % self.p)

    def kmul(self, x, y):
        a, b = x
        c, d = y
        return ((a * c + b * d * self.al) % self.p, (a * d + b * c + b * d * self.be) % self.p)

    def kpow(self, x, n):
        r = self.one
        for _ in range(n):
            r = self.kmul(r, x)
        return r

    def kfrob(self, x, n=1):
        # x -> x^(p^n), n any integer; Frobenius has order 2 on GF(p^2)
        return self.kpow(x, self.p) if n % 2 else x

    def kelts(self):
        return [(a, b) for a in range(self.p) for b in range(self.p)]

    # ---- O: dict {exponent Fraction: coefficient}
    def oclean(self, f):
        return {g: c for g, c in f.items() if c != self.zero}

    def oadd(self, f, g):
        h = dict(f)
        for e, c in g.items():
            h[e] = self.kadd(h.get(e, self.zero), c)
        return self.oclean(h)

    def oneg(self, f):
        return {e: self.kneg(c) for e, c in f.items()}

    def omul(self, f, g):
        h = {}
        for e1, c1 in f.items():
            for e2, c2 in g.items():
                h[e1 + e2] = self.kadd(h.get(e1 + e2, self.zero), self.kmul(c1, c2))
        return self.oclean(h)

    def ophi(self, f, n=1):
        # phi^n, n any integer: exponents times p^n, coefficients to the p^n
        s = Fraction(self.p) ** n
        return {e * s: self.kfrob(c, n) for e, c in f.items()}

    def opow(self, f, n):
        r = {Fraction(0): self.one}
        for _ in range(n):
            r = self.omul(r, f)
        return r

    # ---- B: dict {n: element of O}, meaning sum_n u^n c_n, with c u = u phi(c)
    def bclean(self, b):
        return {n: c for n, c in ((n, self.oclean(c)) for n, c in b.items()) if c}

    def badd(self, a, b):
        h = dict(a)
        for n, c in b.items():
            h[n] = self.oadd(h.get(n, {}), c)
        return self.bclean(h)

    def bneg(self, a):
        return {n: self.oneg(c) for n, c in a.items()}

    def bmul(self, a, b):
        # (u^n c)(u^m d) = u^(n+m) phi^m(c) d
        h = {}
        for n, c in a.items():
            for m, d in b.items():
                h[n + m] = self.oadd(h.get(n + m, {}), self.omul(self.ophi(c, m), d))
        return self.bclean(h)

    def act(self, f, b):
        # right action of B on N = O: f.(u^n c) = phi^n(f) c
        h = {}
        for n, c in b.items():
            h = self.oadd(h, self.omul(self.ophi(f, n), c))
        return h

    # ---- evaluation at a in GF(p^2)^x: z^(i/p^j) -> (a^(1/p^j))^i
    def ev(self, f, a):
        r = self.zero
        for e, c in f.items():
            j = 0
            d = e.denominator
            while d > 1:
                assert d % self.p == 0
                d //= self.p
                j += 1
            root = self.kfrob(a, j)  # a^(1/p^j) = a^(p^j) in GF(p^2)
            i = e.numerator
            term = self.kpow(root, i) if i >= 0 else self.kpow(self.kpow(root, self.p * self.p - 2), -i)
            r = self.kadd(r, self.kmul(c, term))
        return r

    def actK(self, k, b, a):
        # action of ev_a(b) on the residue field: k.(u^n c) = k^(p^n) c(a)
        r = self.zero
        for n, c in b.items():
            r = self.kadd(r, self.kmul(self.kfrob(k, n), self.ev(c, a)))
        return r

    # ---- random elements
    def rk(self, rng, nonzero=False):
        while True:
            x = (rng.randrange(self.p), rng.randrange(self.p))
            if x != self.zero or not nonzero:
                return x

    def ro(self, rng, terms=3):
        f = {}
        for _ in range(terms):
            e = Fraction(rng.randrange(-4, 5), self.p ** rng.randrange(0, 3))
            f[e] = self.rk(rng, nonzero=True)
        return self.oclean(f)

    def rb(self, rng, terms=2):
        b = {}
        for _ in range(terms):
            b[rng.randrange(-2, 3)] = self.ro(rng, 2)
        return self.bclean(b)


def run(p, seed):
    rng = random.Random(seed)
    M = Model(p)
    z = {Fraction(1): M.one}
    one = {Fraction(0): M.one}
    u = {1: one}
    t = M.badd(u, M.bneg({0: z}))  # t = u - z

    # 1. implementation and sidedness: B associative, N a right B-module
    for _ in range(25):
        a, b, c = M.rb(rng), M.rb(rng), M.rb(rng)
        assert M.bmul(M.bmul(a, b), c) == M.bmul(a, M.bmul(b, c))
        f = M.ro(rng)
        assert M.act(M.act(f, a), b) == M.act(f, M.bmul(a, b))
    check(True, f"p={p}: B is associative and (f.a).b = f.(ab) on 25 random triples")

    # 2. 1.(u-1)b = 0, so N = B/(u-1)B with f = class of u^0 f
    um1 = M.badd(u, M.bneg({0: one}))
    check(all(M.act(one, M.bmul(um1, M.rb(rng))) == {} for _ in range(25)),
          f"p={p}: (u-1)B kills the generator 1 of N")

    # 3. f.t = f^p - f z
    for _ in range(25):
        f = M.ro(rng)
        assert M.act(f, t) == M.oadd(M.opow(f, p), M.oneg(M.omul(f, z)))
    check(True, f"p={p}: f.t = f^p - f z on 25 random f")

    # 4. fullness: c t - t phi(c) = (phi(c) - c) z, a unit of B for c outside F_p
    for c in M.kelts():
        cO = {Fraction(0): c}
        lhs = M.badd(M.bmul({0: cO}, t), M.bneg(M.bmul(t, {0: M.ophi(cO)})))
        rhs = {0: M.oclean({Fraction(1): M.kadd(M.kfrob(c), M.kneg(c))})}
        assert lhs == M.bclean(rhs)
    check(True, f"p={p}: c t - t phi(c) = (phi(c) - c) z for all c in GF(p^2)")

    # 5. evaluations: ev_a(f.b) = ev_a(f).ev_a(b), so every m_a is a submodule
    for _ in range(25):
        f, b = M.ro(rng), M.rb(rng)
        a = M.rk(rng, nonzero=True)
        assert M.ev(M.act(f, b), a) == M.actK(M.ev(f, a), b, a)
    check(True, f"p={p}: ev_a(f.b) = ev_a(f).ev_a(b) on 25 random (f, b, a)")

    # 6. units c z^gamma never go to units under t (p >= 3); p = 2 control
    mons = [{Fraction(i, p ** j): c} for i in range(-6, 7) for j in range(0, 3)
            for c in M.kelts() if c != M.zero]
    if p >= 3:
        check(all(len(M.act(f, t)) == 2 for f in mons),
              f"p={p}: (c z^gamma).t has exactly two terms for {len(mons)} monomials")
    else:
        f = {Fraction(1): M.theta}
        check(M.act(f, t) == {Fraction(2): M.one},
              "p=2: (theta z).(u - z) = z^2 is a unit, so u - z needs p >= 3")
        t2 = M.badd({2: one}, M.bneg({0: z}))  # u^2 - z
        check(all(len(M.act(f, t2)) == 2 for f in mons),
              f"p=2: (c z^gamma).(u^2 - z) has exactly two terms for {len(mons)} monomials")

    # 7. non-monomial f: f.t = f (f^(p-1) - z) is again not a monomial
    cnt = 0
    for _ in range(40):
        f = M.ro(rng)
        if len(f) >= 2:
            g = M.act(f, t)
            assert g == M.omul(f, M.oadd(M.opow(f, p - 1), M.oneg(z)))
            assert len(g) >= 2
            cnt += 1
    check(cnt > 0, f"p={p}: f.t = f (f^(p-1) - z) is not a monomial for {cnt} random non-monomial f")


if __name__ == "__main__":
    for p, seed in ((3, 1), (5, 2), (2, 3)):
        run(p, seed)
    print(f"{ok} checks passed")
