"""Exact spot checks for lane W24-A (docs/lane-W24-A-difference-generic.md).

Run: python3 -I research/lane_W24_A_check.py

The checks are evidence for identities and finite instances used in the note; the
proofs are in the note, and no finite check proves a universal statement.
  1. Lucas: binom(m, l) = 0 mod p for all 0 < l < m iff m is a power of p (m <= 400).
  2. Lemma 2.1 on finite instances: over GF(q), every vanishing polynomial of least
     degree on an additive subgroup Gamma of GF(q)^N is additive (orbit groups of
     Frobenius powers and random F_p-spans). Negative control: on sets that are not
     groups, a non-additive least-degree vanishing polynomial occurs.
  3. Theorem 2.2(c) at the test rings: the maps Fr^j sigma^i (0 <= i <= 12,
     0 <= j <= 6) are pairwise distinct on mu_1, for sigma(mu^m) = mu^(P m) with the
     R_P and FA-20 matrix P and the tensor-class matrix Q, p in {2, 3, 5, 7}.
     Negative control: Frobenius on GF(9) and GF(16) gives coinciding maps and the
     orbit identities X_1 - X_0^p.
  4. Proposition 5.1: commuting sigma_g, sigma_h in the family of W23-F Example 2.5
     force c_x = 1, c_y = c/sigma(c), and the point (1, 1/c) is fixed by both, for
     arbitrary sigma (Frobenius or not).
"""
import random
from itertools import combinations_with_replacement, product
from math import comb

import sympy as sp

ok = 0


def check(cond, msg):
    global ok
    assert cond, msg
    ok += 1
    print("PASS", msg)


# ------------------------------------------------------------------ 1. Lucas
def is_power(m, p):
    while m % p == 0:
        m //= p
    return m == 1


for p in (2, 3, 5, 7):
    good = all(
        (all(comb(m, l) % p == 0 for l in range(1, m)) == is_power(m, p))
        for m in range(1, 401)
    )
    check(good, f"Lucas characterization of p-powers, p = {p}, m <= 400")


# --------------------------------------------------------------- 2. GF(q)
class GF:
    """GF(p^r) with elements encoded as integers in base p (polynomial basis)."""

    def __init__(self, p, r, modulus):
        # modulus: monic irreducible polynomial, coefficient list low -> high, length r+1
        self.p, self.r, self.q = p, r, p ** r
        self.mod = modulus
        self.mul_table = [[self._mul(a, b) for b in range(self.q)] for a in range(self.q)]
        self.inv = [0] * self.q
        for a in range(1, self.q):
            for b in range(1, self.q):
                if self.mul_table[a][b] == 1:
                    self.inv[a] = b

    def digits(self, a):
        d = []
        for _ in range(self.r):
            d.append(a % self.p)
            a //= self.p
        return d

    def enc(self, d):
        return sum(c * self.p ** i for i, c in enumerate(d))

    def add(self, a, b):
        return self.enc([(x + y) % self.p for x, y in zip(self.digits(a), self.digits(b))])

    def neg(self, a):
        return self.enc([(-x) % self.p for x in self.digits(a)])

    def _mul(self, a, b):
        da, db = self.digits(a), self.digits(b)
        prod = [0] * (2 * self.r - 1)
        for i, x in enumerate(da):
            for j, y in enumerate(db):
                prod[i + j] = (prod[i + j] + x * y) % self.p
        for k in range(len(prod) - 1, self.r - 1, -1):
            c = prod[k]
            if c:
                for i in range(self.r + 1):
                    prod[k - self.r + i] = (prod[k - self.r + i] - c * self.mod[i]) % self.p
        return self.enc(prod[: self.r])

    def mul(self, a, b):
        return self.mul_table[a][b]

    def pow(self, a, e):
        res = 1
        for _ in range(e):
            res = self.mul(res, a)
        return res

    def frob(self, a, k=1):
        return self.pow(a, self.p ** k)


def nullspace(F, rows, ncols):
    """Basis of {v : M v = 0} over F for the matrix with the given rows."""
    M = [list(r) for r in rows]
    piv_cols = []
    rk = 0
    for c in range(ncols):
        piv = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        iv = F.inv[M[rk][c]]
        M[rk] = [F.mul(iv, x) for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c]
                M[i] = [F.add(x, F.neg(F.mul(f, y))) for x, y in zip(M[i], M[rk])]
        piv_cols.append(c)
        rk += 1
    free = [c for c in range(ncols) if c not in piv_cols]
    basis = []
    for fc in free:
        v = [0] * ncols
        v[fc] = 1
        for i, pc in enumerate(piv_cols):
            v[pc] = F.neg(M[i][fc])
        basis.append(v)
    return basis


def monomials(N, d):
    out = []
    for deg in range(d + 1):
        for combo in combinations_with_replacement(range(N), deg):
            e = [0] * N
            for i in combo:
                e[i] += 1
            out.append(tuple(e))
    return out


def eval_mono(F, e, pt):
    v = 1
    for x, k in zip(pt, e):
        v = F.mul(v, F.pow(x, k))
    return v


def least_vanishing(F, pts, N, dmax):
    for d in range(1, dmax + 1):
        mons = monomials(N, d)
        rows = [[eval_mono(F, e, pt) for e in mons] for pt in pts]
        ker = nullspace(F, rows, len(mons))
        if ker:
            return d, mons, ker
    return None, None, None


def additive_mono(e, p):
    nz = [k for k in e if k]
    return len(nz) == 1 and is_power(nz[0], p)


def all_additive(F, mons, ker):
    return all(v[i] == 0 or additive_mono(mons[i], F.p) for v in ker for i in range(len(mons)))


fields = {
    4: GF(2, 2, [1, 1, 1]),        # x^2 + x + 1
    8: GF(2, 3, [1, 1, 0, 1]),     # x^3 + x + 1
    9: GF(3, 2, [1, 0, 1]),        # x^2 + 1
    16: GF(2, 4, [1, 1, 0, 0, 1]),  # x^4 + x + 1
    25: GF(5, 2, [2, 0, 1]),       # x^2 + 2
}
for q, F in fields.items():
    # sanity: field axioms on a sample (every nonzero element invertible)
    check(all(F.mul(a, F.inv[a]) == 1 for a in range(1, q)), f"GF({q}) is a field")

# orbit groups Gamma_n = {(c, s c, ..., s^n c)} for s = Fr^a
for q, F in fields.items():
    for a in range(1, F.r + 1):
        for n in (1, 2):
            pts = []
            for c in range(q):
                pt, x = [], c
                for _ in range(n + 1):
                    pt.append(x)
                    x = F.frob(x, a)
                pts.append(tuple(pt))
            d, mons, ker = least_vanishing(F, pts, n + 1, F.p ** F.r)
            check(d is not None and all_additive(F, mons, ker),
                  f"GF({q}), sigma = Fr^{a}, n = {n}: least-degree identities (degree {d}) are additive")

# random additive subgroups (F_p-spans) of GF(q)^N
random.seed(20261111)
for (q, N, k, trials) in ((4, 2, 3, 6), (8, 2, 2, 6), (9, 2, 2, 6), (4, 3, 3, 4)):
    F = fields[q]
    for t in range(trials):
        gens = [tuple(random.randrange(q) for _ in range(N)) for _ in range(k)]
        pts = set()
        for coeffs in product(range(F.p), repeat=k):
            v = [0] * N
            for cf, g in zip(coeffs, gens):
                for i in range(N):
                    v[i] = F.add(v[i], F.mul(cf, g[i]))
            pts.add(tuple(v))
        d, mons, ker = least_vanishing(F, sorted(pts), N, 9)
        check(d is not None and all_additive(F, mons, ker),
              f"GF({q})^{N}, F_p-span of {k} random vectors (trial {t}): least-degree vanishing polynomials additive (degree {d})")

# negative control: sets that are not additive groups
found = False
F = fields[4]
for t in range(40):
    pts = {(0, 0)}
    while len(pts) < 5:
        pts.add((random.randrange(4), random.randrange(4)))
    d, mons, ker = least_vanishing(F, sorted(pts), 2, 6)
    if d is not None and not all_additive(F, mons, ker):
        found = True
        break
check(found, "negative control: a 5-point non-group set has a non-additive least-degree vanishing polynomial")

# ------------------------------------------------- 3. Theorem 2.2(c) at test rings
def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def matvec(A, v):
    return [sum(A[i][k] * v[k] for k in range(len(v))) for i in range(len(A))]


for name, P in (("R_P / FA-20, P = [[2,1],[1,1]]", [[2, 1], [1, 1]]),
                ("tensor class, Q = [[1,1],[1,2]]", [[1, 1], [1, 2]]),
                ("hyperbolic [[3,1],[2,1]]", [[3, 1], [2, 1]])):
    for p in (2, 3, 5, 7):
        vecs = {}
        v = [1, 0]
        for i in range(13):
            for j in range(7):
                vecs[(i, j)] = tuple(p ** j * x for x in v)
            v = matvec(P, v)
        distinct = len(set(vecs.values())) == len(vecs)
        check(distinct, f"{name}, p = {p}: Fr^j sigma^i (i <= 12, j <= 6) distinct on mu_1")

# negative control: Frobenius on a finite field
for q in (9, 16):
    F = fields[q]
    coincide = all(F.frob(F.frob(c, 0), 1) == F.frob(c, 1) for c in range(q))
    ident = all(F.add(F.frob(c, 1), F.neg(F.pow(c, F.p))) == 0 for c in range(q))
    check(coincide and ident, f"negative control GF({q}), sigma = Fr: Fr^0 sigma^1 = Fr^1 sigma^0 and X_1 - X_0^p vanishes on orbits")

# ------------------------------------------------------------ 4. Proposition 5.1
x, y, c, sc, cx, cy = sp.symbols("x y c sc cx cy", nonzero=True)


def sigma_h(f):
    # K-linear: x -> c x^2 y, y -> x y (coefficients in K untouched)
    return sp.expand(f.subs({x: sp.Symbol("X"), y: sp.Symbol("Y")}, simultaneous=True)
                     .subs({sp.Symbol("X"): c * x ** 2 * y, sp.Symbol("Y"): x * y}, simultaneous=True))


def sigma_g(f, cxv, cyv):
    # acts on K by sigma (here only the coefficient c occurs: c -> sc), x -> cx x, y -> cy y
    return sp.expand(f.subs({x: sp.Symbol("X"), y: sp.Symbol("Y"), c: sp.Symbol("C")}, simultaneous=True)
                     .subs({sp.Symbol("X"): cxv * x, sp.Symbol("Y"): cyv * y, sp.Symbol("C"): sc}, simultaneous=True))


# commutation on generators
eqx = sp.expand(sigma_g(sigma_h(x), cx, cy) - sigma_h(sigma_g(x, cx, cy)))
eqy = sp.expand(sigma_g(sigma_h(y), cx, cy) - sigma_h(sigma_g(y, cx, cy)))
sol = sp.solve([sp.Poly(eqx, x, y).coeffs()[0], sp.Poly(eqy, x, y).coeffs()[0]], [cx, cy], dict=True)
check(sol == [{cx: 1, cy: c / sc}], f"Prop 5.1: commutation forces c_x = 1, c_y = c/sigma(c) (solutions {sol})")

cxv, cyv = sp.Integer(1), c / sc
pt = {x: 1, y: 1 / c}
gens = [x - 1, c * y - 1]
check(all(sp.simplify(sigma_h(g).subs(pt)) == 0 for g in gens),
      "Prop 5.1: sigma_h maps the generators of (x - 1, c y - 1) into it")
check(all(sp.simplify(sigma_g(g, cxv, cyv).subs(pt)) == 0 for g in gens),
      "Prop 5.1: sigma_g maps the generators of (x - 1, c y - 1) into it, for arbitrary sigma(c)")
check(sp.simplify(sigma_g(sigma_h(x), cxv, cyv) - sigma_h(sigma_g(x, cxv, cyv))) == 0
      and sp.simplify(sigma_g(sigma_h(y), cxv, cyv) - sigma_h(sigma_g(y, cxv, cyv))) == 0,
      "Prop 5.1: with these values sigma_g and sigma_h commute")
s, pp = sp.symbols("s p", positive=True)
check(sp.simplify((c / sc).subs({c: s, sc: s ** pp}) - s ** (1 - pp)) == 0,
      "Prop 5.1 at W23-F Example 2.5 (sigma = Fr, c = s): c_y = s^(1-p)")

print(f"\nAll {ok} checks passed.")
