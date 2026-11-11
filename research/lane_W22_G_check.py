"""W22-G: exact checks for the peeling family and the worked example of the class U in R_P.

Run: python3 -I research/lane_W22_G_check.py

Group law of R_P (normal form mu^m u^x z^l w^n, L4 closed form):
    (m,x,l,n)(m',x',l',n') = (m + P^n m' + l P^n x', x + P^n x', l+l', n+n').
Ring identities are over Z, hence valid in every characteristic.
  A. group law: associativity on random triples, defining relations, for each P.
  B. family t_q = (z-1) u^-q (1 + u^{Qq}): eta d = dtil alpha^-1(eta), (z-1) dhat = dtil (z-1), and
     eta.d = 0 in V_q (L1, Z = theta^-1, W = (1 - mu^-q) alpha^-1), for six P (det +1 and -1) and five q.
  C. example t = (u1+u2) + (u1-u2) z, P = [[2,1],[1,1]]: u1^-1.d = 0 in V (Z = -theta^-1,
     W = -(1 + mu1 mu2^-1) alpha^-1), module law, and (z + mu1)(w + that) = (w + t)(z + mu1 mu2^-1).
  D. the sets A_xi, A_-xi of Theorem 3 (floating point, Newton polygons) for d_*, t', the family kernels
     dhat_q, the example t and its kernel that: resonant / non-resonant as stated in the note.
"""
import itertools
import math
import random
import sympy as sp

PASS = []


def check(cond, msg):
    assert cond, msg
    PASS.append(msg)


def mv(A, v):
    return (A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1])


def inv(P):
    d = P[0][0] * P[1][1] - P[0][1] * P[1][0]
    assert d in (1, -1)
    return ((P[1][1] * d, -P[0][1] * d), (-P[1][0] * d, P[0][0] * d))


class Ring:
    def __init__(self, P):
        self.P, self.Q = P, inv(P)

    def Pn(self, n, v):
        A = self.P if n >= 0 else self.Q
        for _ in range(abs(n)):
            v = mv(A, v)
        return v

    def gmul(self, g, h):
        m, x, l, n = g
        m2, x2, l2, n2 = h
        Pm2, Px2 = self.Pn(n, m2), self.Pn(n, x2)
        return ((m[0] + Pm2[0] + l * Px2[0], m[1] + Pm2[1] + l * Px2[1]),
                (x[0] + Px2[0], x[1] + Px2[1]), l + l2, n + n2)

    def mul(self, *fs):
        r = fs[0]
        for f in fs[1:]:
            out = {}
            for a, ca in r.items():
                for b, cb in f.items():
                    k = self.gmul(a, b)
                    out[k] = out.get(k, 0) + ca * cb
            r = {k: v for k, v in out.items() if v != 0}
        return r


def el(m=(0, 0), x=(0, 0), l=0, n=0, c=1):
    return {(tuple(m), tuple(x), l, n): c}


def add(*fs):
    r = {}
    for f in fs:
        for k, v in f.items():
            r[k] = r.get(k, 0) + v
    return {k: v for k, v in r.items() if v != 0}


def neg(f):
    return {k: -v for k, v in f.items()}


ONE, Z, W = el(), el(l=1), el(n=1)


def U(x):
    return el(x=x)


def MU(m):
    return el(m=m)


PS = [((2, 1), (1, 1)), ((1, 1), (1, 0)), ((3, 1), (2, 1)), ((0, 1), (1, 3)), ((5, 2), (2, 1)),
      ((1, 2), (1, 1))]
QS = [(1, 0), (0, 1), (1, 1), (2, -1), (-1, 3)]

# ---------------- A. group law ----------------
random.seed(7)
for P in PS:
    R = Ring(P)
    rg = lambda: ((random.randint(-2, 2), random.randint(-2, 2)), (random.randint(-2, 2), random.randint(-2, 2)),
                  random.randint(-2, 2), random.randint(-2, 2))
    ok = all(R.gmul(R.gmul(a, b), c) == R.gmul(a, R.gmul(b, c)) for a, b, c in ((rg(), rg(), rg()) for _ in range(300)))
    check(ok, f"A1 associativity P={P}")
    y = (1, 2)
    check(R.mul(Z, U(y)) == R.mul(MU(y), U(y), Z), f"A2 z u^y = mu^y u^y z, P={P}")
    check(R.mul(W, U(y)) == R.mul(U(mv(P, y)), W), f"A3 w u^y = u^(Py) w, P={P}")
    check(R.mul(W, MU(y)) == R.mul(MU(mv(P, y)), W) and R.mul(W, Z) == R.mul(Z, W), f"A4 w mu, wz, P={P}")

# ---------------- one-dimensional modules (sympy) ----------------
u1, u2, m1, m2 = sp.symbols('u1 u2 mu1 mu2')


def mono(sym1, sym2, e):
    return sym1 ** e[0] * sym2 ** e[1]


def act(R, f, elt, c, gam):
    """f . elt in V = L1 with Z = c theta^-1, W = gam alpha^-1 (c, gam in K)."""
    Q = R.Q
    tot = 0
    for (m, x, l, n), co in elt.items():
        g = f * mono(m1, m2, m) * mono(u1, u2, x) * co
        for _ in range(abs(l)):
            if l > 0:
                g = c * g.subs({u1: u1 / m1, u2: u2 / m2}, simultaneous=True)
            else:
                g = (g / c).subs({u1: u1 * m1, u2: u2 * m2}, simultaneous=True)
        for _ in range(abs(n)):
            if n > 0:
                sub = {u1: mono(u1, u2, mv(Q, (1, 0))), u2: mono(u1, u2, mv(Q, (0, 1))),
                       m1: mono(m1, m2, mv(Q, (1, 0))), m2: mono(m1, m2, mv(Q, (0, 1)))}
                g = gam * g.subs(sub, simultaneous=True)
            else:
                Pm = R.P
                sub = {u1: mono(u1, u2, mv(Pm, (1, 0))), u2: mono(u1, u2, mv(Pm, (0, 1))),
                       m1: mono(m1, m2, mv(Pm, (1, 0))), m2: mono(m1, m2, mv(Pm, (0, 1)))}
                g = g.subs(sub, simultaneous=True) / gam.subs(sub, simultaneous=True)
        tot += g
    return sp.simplify(tot)


# ---------------- B. the family t_q ----------------
for P in PS:
    R = Ring(P)
    for q in QS:
        Qq = mv(R.Q, q)
        mq = (-q[0], -q[1])
        zm1 = add(Z, neg(ONE))
        s = add(U(mq), U((Qq[0] - q[0], Qq[1] - q[1])))
        t = R.mul(zm1, s)
        d = add(W, t)
        eta, aeta = add(ONE, U(q)), add(ONE, U(Qq))
        dtil = add(W, R.mul(eta, zm1, U(mq)))
        dhat = add(W, neg(ONE), neg(U(mq)), R.mul(add(U(mq), MU(mq)), Z))
        check(R.mul(eta, d) == R.mul(dtil, aeta), f"B1 eta d = dtil alpha^-1(eta), P={P}, q={q}")
        check(R.mul(zm1, dhat) == R.mul(dtil, zm1), f"B2 (z-1) dhat = dtil (z-1), P={P}, q={q}")
        k = 1 - mono(m1, m2, mq)
        check(act(R, 1 + mono(u1, u2, q), d, 1, k) == 0, f"B3 eta.d = 0 in V_q, P={P}, q={q}")

# ---------------- C. the worked example ----------------
P0 = ((2, 1), (1, 1))
R = Ring(P0)
t = add(U((1, 0)), U((0, 1)), R.mul(add(U((1, 0)), neg(U((0, 1)))), Z))
d = add(W, t)
gam = -(1 + m1 / m2)
check(act(R, 1 / u1, d, -1, gam) == 0, "C1 u1^-1 . d = 0 in V (Z = -theta^-1, W = -(1 + mu1/mu2) alpha^-1)")
rnd = lambda: ((random.randint(-1, 1), random.randint(-1, 1)), (random.randint(-1, 1), random.randint(-1, 1)),
               random.randint(-1, 1), random.randint(-1, 1))
okm = True
for _ in range(12):
    a, b = rnd(), rnd()
    f0 = 1 + u1
    lhs = act(R, f0, el(*a), -1, gam)
    lhs = act(R, lhs, el(*b), -1, gam)
    rhs = act(R, f0, R.mul(el(*a), el(*b)), -1, gam)
    okm &= sp.simplify(lhs - rhs) == 0
check(okm, "C2 module law of V on random pairs of group elements")
that = add(R.mul(MU((0, -1)), U((1, 0))), R.mul(MU((0, -1)), U((0, 1))),
           R.mul(add(R.mul(MU((-1, 0)), U((1, 0))), neg(R.mul(MU((0, -1)), U((0, 1))))), Z))
lhs = R.mul(add(Z, MU((1, 0))), add(W, that))
rhs = R.mul(d, add(Z, MU((1, -1))))
check(lhs == rhs, "C3 (z + mu1)(w + that) = (w + t)(z + mu1 mu2^-1)")
check(act(R, 1 / u1, add(Z, MU((1, 0))), -1, gam) == 0, "C4 u1^-1 . (z + mu1) = 0 in V (h = z + mu1)")


# ---------------- D. the sets of Theorem 3 ----------------
def eigen(P):
    Q = inv(P)
    tr, det = Q[0][0] + Q[1][1], Q[0][0] * Q[1][1] - Q[0][1] * Q[1][0]
    disc = math.sqrt(tr * tr - 4 * det)
    rho = min(((tr + disc) / 2, (tr - disc) / 2), key=abs)
    # left eigenvector: xi Q = rho xi
    a, b = Q[1][0], rho - Q[0][0]
    xi = (a, b) if abs(a) + abs(b) > 1e-12 else (rho - Q[1][1], Q[0][1])
    if xi[0] < 0:  # sign convention of the note: xi(e_1) > 0
        xi = (-xi[0], -xi[1])
    return Q, rho, xi


def zparts(R, t):
    """t (n = 0 part of a ring element) -> {x: {l: {m: c}}} with t = sum_x u^x s_x(z)."""
    out = {}
    for (m, x, l, n), c in t.items():
        assert n == 0
        out.setdefault(x, {}).setdefault(l, {})
        out[x][l][m] = out[x][l].get(m, 0) + c
    return {x: {l: {m: c for m, c in d.items() if c} for l, d in sp_.items()} for x, sp_ in out.items()}


def lin(f, x):
    return f[0] * x[0] + f[1] * x[1]


def val_roots(pts):
    """root valuations (with multiplicity) from points (l, nu_l): negated slopes of the lower hull."""
    pts = sorted(pts)
    hull = []
    for p_ in pts:
        while len(hull) >= 2 and (hull[-1][1] - hull[-2][1]) * (p_[0] - hull[-1][0]) >= \
                (p_[1] - hull[-1][1]) * (hull[-1][0] - hull[-2][0]) - 1e-12:
            hull.pop()
        hull.append(p_)
    res = []
    for (l0, v0), (l1, v1) in zip(hull, hull[1:]):
        res += [-(v1 - v0) / (l1 - l0)] * (l1 - l0)
    return res


def extreme(R, t, f):
    zp = zparts(R, t)
    x = min(zp, key=lambda y: lin(f, y))
    pts = []
    for l, coef in zp[x].items():
        if coef:
            # coefficient of T^l in g(T) = s_x(mu^-x T): s_{x,l} mu^{-l x}
            pts.append((l, min(lin(f, m) for m in coef) - l * lin(f, x)))
    return x, lin(f, x), val_roots(pts)


def sets(P, t):
    R = Ring(P)
    Q, rho, xi = eigen(P)
    eps = 1 if rho > 0 else -1
    nxi = (-xi[0], -xi[1])
    t2 = R.mul(t, R.mul(el(n=-1), t, el(n=1)))  # t alpha^-1(t), alpha^-1(s) = w^-1 s w
    out = {}
    for f in (xi, nxi):
        fe = f if eps == 1 else (-f[0], -f[1])
        x1, m1_, V1 = extreme(R, t, f)
        x2, m2_, V2 = extreme(R, t, fe)
        mt2 = m1_ + abs(rho) * m2_
        vals = V1 + [m1_ + abs(rho) * v for v in V2]          # formula (i)
        xd, md, Vd = extreme(R, t2, f)                          # direct, over Z
        check(abs(md - mt2) < 1e-9 and sorted(round(v, 9) for v in Vd) == sorted(round(v, 9) for v in vals),
              f"D0 formula (i) agrees with direct t alpha^-1(t), P={P}")
        A = -mt2 / (1 - rho * rho)
        out[f] = sorted({round(A, 12)} | {round(-v, 12) for v in vals if -v < A - 1e-12})
    a_set, b_set = out[xi], out[nxi]
    adm = [(a, b) for a in a_set for b in b_set if a + b <= 1e-12]
    return rho, xi, a_set, b_set, adm


def T_(*terms):
    return add(*[el(m=m, x=x, l=l, c=c) for (m, x, l, c) in terms])


# d_*: simple for all P
tstar = T_(((0, 0), (0, 0), 0, -1), ((0, 0), (0, 0), 1, 1), ((0, 0), (1, 0), 1, -1))
for P in PS:
    rho, xi, A_, B_, adm = sets(P, tstar)
    check(adm == [], f"D1 d_* non-resonant (simple), P={P}, rho={rho:.3f}")
# t' (P0): resonant, (0,-1) admissible
tp = T_(((0, 0), (-1, 0), 0, -1), ((0, 0), (0, -1), 0, -1), ((-1, 0), (-1, 0), 1, 1), ((0, -1), (0, -1), 1, 1))
rho, xi, A_, B_, adm = sets(P0, tp)
check(any(abs(a) < 1e-9 and abs(b + 1) < 1e-9 for a, b in adm), f"D2 t' resonant, admissible (0,-1): {adm}")
# family kernels dhat_q: simple for all P, q
for P in PS:
    for q in QS:
        mq = (-q[0], -q[1])
        th = T_(((0, 0), (0, 0), 0, -1), ((0, 0), mq, 0, -1), ((0, 0), mq, 1, 1), (mq, (0, 0), 1, 1))
        rho, xi, A_, B_, adm = sets(P, th)
        check(adm == [], f"D3 dhat_q non-resonant, P={P}, q={q}")
# example t (P0): resonant; kernel that: non-resonant
rho, xi, A_, B_, adm = sets(P0, t)
check(len(adm) > 0, f"D4 example t resonant: a-set {A_}, b-set {B_}, admissible {adm}")
rho, xi, A_, B_, adm = sets(P0, that)
check(adm == [], f"D5 example kernel that non-resonant: a-set {A_}, b-set {B_}")
# Corollary 3.1 example w - 1 + (u1 + u2^-1) z: simple for all P
tc = T_(((0, 0), (0, 0), 0, -1), ((0, 0), (1, 0), 1, 1), ((0, 0), (0, -1), 1, 1))
for P in PS:
    check(sets(P, tc)[4] == [], f"D6 w - 1 + (u1 + u2^-1) z non-resonant, P={P}")

for msg in PASS:
    print("PASS", msg)
print(f"ALL PASS ({len(PASS)} checks)")
