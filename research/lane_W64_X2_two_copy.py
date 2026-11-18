"""W64-X2 checks. Supports, does not replace, docs/lane-W64-X2-two-copy-rigidity.md.

Ring: R^(2) over K = F_p(s_i, r_i), p = 2^31 - 1. Elements are sums of
Y1^a X1^b Y2^c X2^d k with k in K on the right. K is evaluated along a Z^2-orbit:
k -> (g -> value of sigma_1^{g1} sigma_2^{g2}(k)) on a periodic window, at a
random point (s_i, r_i) -> F_p. This map is a ring homomorphism compatible with
both shifts, so a linear system over K is solved at one specialization. A
solution at a random point is evidence (Schwartz-Zippel). Full row rank at the
point proves full row rank over K when the coefficients of d are polynomials.

Test: is 1 in dR + F dR, with cofactor of F d of total degree <= D. The system
is reduced modulo dR, where R/dR has the normal form of Y1-degree < N.

Usage: python3 research/lane_W64_X2_two_copy.py [--sparse]
"""
import itertools, sys, time
import numpy as np

P = 2147483647
L = 40
rng = np.random.default_rng(20261118)
A1 = rng.integers(1, P, L)  # values of s_i
A2 = rng.integers(1, P, L)  # values of r_i


def sarr(j):
    return np.repeat(np.roll(A1, -j)[:, None], L, axis=1).astype(np.int64)


def rarr(j):
    return np.repeat(np.roll(A2, -j)[None, :], L, axis=0).astype(np.int64)


def sh(v, n1, n2):  # values of sigma_1^n1 sigma_2^n2 (k)
    return np.roll(v, (-n1, -n2), axis=(0, 1))


ONE = np.ones((L, L), dtype=np.int64)
ZERO = np.zeros((L, L), dtype=np.int64)


def _tail(arr, b):  # sigma^{1-b}(S_b) = s_{1-b} + ... + s_0
    r = ZERO.copy()
    for j in range(1 - b, 1):
        r = (r + arr(j)) % P
    return r


SM = [_tail(sarr, b) for b in range(L)]
RM = [_tail(rarr, b) for b in range(L)]


def addto(r, k, v):
    r[k] = (r[k] + v) % P if k in r else v % P


def add(x, y, c=1):
    r = dict(x)
    for k, v in y.items():
        addto(r, k, c * v)
    return r


def rX1(x):
    return {(a, b + 1, c, d): sh(v, -1, 0) for (a, b, c, d), v in x.items()}


def rX2(x):
    return {(a, b, c, d + 1): sh(v, 0, -1) for (a, b, c, d), v in x.items()}


def rY1(x):  # X1^b Y1 = Y1 X1^b + S_b X1^{b-1}
    r = {}
    for (a, b, c, d), v in x.items():
        w = sh(v, 1, 0)
        addto(r, (a + 1, b, c, d), w)
        if b:
            addto(r, (a, b - 1, c, d), SM[b] * w % P)
    return r


def rY2(x):
    r = {}
    for (a, b, c, d), v in x.items():
        w = sh(v, 0, 1)
        addto(r, (a, b, c + 1, d), w)
        if d:
            addto(r, (a, b, c, d - 1), RM[d] * w % P)
    return r


def rk(x, k):
    return {m: v * k % P for m, v in x.items()}


def rmon(x, m):
    for f, n in zip((rY1, rX1, rY2, rX2), m):
        for _ in range(n):
            x = f(x)
    return x


def mul(x, y):
    r = {}
    for m, k in y.items():
        for mm, v in rk(rmon(x, m), k).items():
            addto(r, mm, v)
    return r


def el(m, k=None):
    return {m: (ONE if k is None else k) % P}


def K(v):
    return el((0, 0, 0, 0), v)


X1, Y1, X2, Y2 = el((0, 1, 0, 0)), el((1, 0, 0, 0)), el((0, 0, 0, 1)), el((0, 0, 1, 0))
B1 = [(0, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
B2 = [m for m in itertools.product(range(3), repeat=4) if m[0] == 0 and sum(m) <= 2]


def iszero(x):
    return all(not v.any() for v in x.values())


def val0(x):
    return {m: int(v[0, 0]) for m, v in x.items() if v[0, 0]}


class Quot:
    """R/dR for d monic of degree N in Y1; normal form has Y1-degree < N."""

    def __init__(self, d, N):
        self.N = N
        lead = (N, 0, 0, 0)
        assert (d[lead] == 1).all()
        self.tail = {m: (-v) % P for m, v in d.items() if m != lead}
        assert all(m[0] < N for m in self.tail)
        self.cache = {}

    def nf(self, x):
        N = self.N
        while True:
            bad = [m for m in x if m[0] >= N]
            if not bad:
                return {m: v for m, v in x.items() if v.any()}
            r = {m: v for m, v in x.items() if m[0] < N}
            for m in bad:
                assert m[0] == N
                key = (0,) + m[1:]
                if key not in self.cache:
                    self.cache[key] = rmon(self.tail, key)
                for mm, v in rk(self.cache[key], x[m]).items():
                    addto(r, mm, v)
            x = r

    def cols(self, base, D):
        xa = self.nf(base)
        for a in range(D + 1):
            xb = xa
            for b in range(D + 1 - a):
                xc = xb
                for c in range(D + 1 - a - b):
                    xd = xc
                    for _ in range(D + 1 - a - b - c):
                        yield xd
                        xd = rX2(xd)
                    xc = rY2(xc)
                xb = rX1(xb)
            xa = self.nf(rY1(xa))


def solve(cols, target):
    rows = sorted(set().union(*[c.keys() for c in cols], target.keys()))
    idx = {m: i for i, m in enumerate(rows)}
    n = len(cols)
    M = np.zeros((len(rows), n + 1), dtype=np.int64)
    for j, c in enumerate(cols):
        for m, v in c.items():
            M[idx[m], j] = v
    for m, v in target.items():
        M[idx[m], n] = v
    r0 = 0
    for c in range(n):
        nz = np.nonzero(M[r0:, c])[0]
        if len(nz) == 0:
            continue
        pr = r0 + nz[0]
        if pr != r0:
            M[[r0, pr]] = M[[pr, r0]]
        M[r0] = M[r0] * pow(int(M[r0, c]), P - 2, P) % P
        f = M[:, c].copy()
        f[r0] = 0
        nzr = np.nonzero(f)[0]
        if len(nzr):
            M[nzr] = (M[nzr] - (f[nzr, None] * M[r0][None, :]) % P) % P
        r0 += 1
        if r0 == len(rows):
            break
    return (not M[r0:, n].any()), r0, len(rows), n


def generates(d, N, D, mult=None):
    """(1 in dR + F dR with cofactor degree <= D, rank, rows, columns)."""
    q = Quot(d, N)
    base = mul(el((0, N, 0, 0)) if mult is None else mult, d)
    return solve([val0(x) for x in q.cols(base, D)], {(0, 0, 0, 0): 1})


def first_degree(d, N, Dmax):
    for D in range(1, Dmax + 1):
        ok, rank, rows, cols = generates(d, N, D)
        if ok:
            return D, rank == rows
    return None, False


def poly(r, nterms=2, nvars=2):  # an element of F_p[s_i, r_i]
    v = ZERO.copy()
    for _ in range(nterms):
        t = ONE * int(r.integers(1, 5))
        for _ in range(int(r.integers(0, nvars + 1))):
            j = int(r.integers(-1, 2))
            t = t * (sarr(j) if r.random() < 0.5 else rarr(j)) % P
        v = (v + t) % P
    return v


def monic2(coef):
    a1 = {m: coef(m) for m in B1}
    a0 = {m: coef(m) for m in B2}
    return add(add(mul(Y1, Y1), mul(Y1, a1)), a0)


def report(name, d, N, Dmax):
    t = time.time()
    D, full = first_degree(d, N, Dmax)
    print("%-44s N=%d  D=%-4s full row rank=%-5s %.1fs" % (name, N, D, full, time.time() - t), flush=True)
    return D


def main():
    r = np.random.default_rng(7)
    rnd = lambda: r.integers(0, P, (L, L)).astype(np.int64)
    # relations and associativity
    assert iszero(add(add(mul(X1, Y1), mul(Y1, X1), -1), K(sarr(0)), -1))
    assert iszero(add(add(mul(X2, Y2), mul(Y2, X2), -1), K(rarr(0)), -1))
    k = rnd()
    assert iszero(add(mul(X1, K(k)), mul(K(sh(k, 1, 0)), X1), -1))
    assert iszero(add(mul(Y2, K(k)), mul(K(sh(k, 0, -1)), Y2), -1))
    assert iszero(add(mul(X1, X2), mul(X2, X1), -1)) and iszero(add(mul(Y1, X2), mul(X2, Y1), -1))
    x, y, z = ({m: rnd() for m in itertools.product(range(2), repeat=4)} for _ in range(3))
    assert iszero(add(mul(mul(x, y), z), mul(x, mul(y, z)), -1))
    print("PASS relations, twists, associativity")
    bad = []

    def run(name, d, N, Dmax):
        if report(name, d, N, Dmax) is None:
            bad.append(name)

    c = lambda: poly(r)
    inv = lambda: (rarr(int(r.integers(-1, 2))) + int(r.integers(0, 3))) % P
    # N = 1
    run("rank one control Y1 - k0 - X1 k1", add(add(Y1, K(c()), -1), mul(X1, K(c())), -1), 1, 8)
    run("Prop 9 family Y1 - k0 - X1k1 - X2k2 - Y2k3",
        add(Y1, {(0, 0, 0, 0): c(), (0, 1, 0, 0): inv(), (0, 0, 0, 1): inv(), (0, 0, 1, 0): inv()}, -1), 1, 8)
    for i in range(3):
        run("N=1, all coefficients in F_p[s,r], #%d" % i, add(Y1, {m: c() for m in B1}, -1), 1, 8)
    # N = 2 with the degree bound
    for i in range(3):
        run("N=2, coefficients in F_p[s,r], #%d" % i, monic2(lambda m: c()), 2, 12)
    for i in range(2):
        run("N=2, coefficients in F_p[r], #%d" % i, monic2(lambda m: inv()), 2, 12)
    for i in range(2):
        run("N=2, coefficients in F_p, #%d" % i, monic2(lambda m: ONE * int(r.integers(0, 3))), 2, 12)
    run("N=2, d = Y1^2 + X2^2", add(mul(Y1, Y1), el((0, 0, 0, 2))), 2, 12)
    run("N=2, d = Y1^2 + Y1 Y2 + X1 X2", add(add(mul(Y1, Y1), mul(Y1, Y2)), el((0, 1, 0, 1))), 2, 12)
    # no degree bound: analogue of DI-96, d = (Y1 - pi)(Y1 - pi + X2), pi = Y2 X2^2
    pi = el((0, 0, 1, 2))
    run("DI-96 analogue (a_0 of degree 6)", mul(add(Y1, pi, -1), add(add(Y1, pi, -1), X2)), 2, 13)
    if "--sparse" in sys.argv:
        a0opts = [()] + [(m,) for m in B2] + list(itertools.combinations(B2, 2))
        for cname, cf in (("1", lambda m: ONE), ("s0", lambda m: sarr(0))):
            hist = {}
            for u in [None] + B1:
                for w in a0opts:
                    d = mul(Y1, Y1)
                    if u is not None:
                        d = add(d, mul(Y1, el(u, cf(u))))
                    for m in w:
                        d = add(d, el(m, cf(m)))
                    D, _ = first_degree(d, 2, 12)
                    hist[D] = hist.get(D, 0) + 1
                    if D is None:
                        bad.append(("sparse", cname, u, w))
            print("sparse scan, coefficient %s: {D: count} = %s" % (cname, dict(sorted(hist.items(), key=str))), flush=True)
    print("FAILURES:", bad)
    assert not bad


if __name__ == "__main__":
    main()
