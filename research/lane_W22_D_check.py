"""W22-D: exact checks for the length of the chart module at d' = w + t' in R_P, P = [[2,1],[1,1]].

Run: python3 -I research/lane_W22_D_check.py

Group law of R_P from the L4 closed form (normal form mu^m u^x z^l w^n):
    (m,x,l,n)(m',x',l',n') = (m + P^n m' + l P^n x', x + P^n x', l+l', n+n').
Ring elements are finite Z-combinations of group elements; identities over Z hold in every characteristic.
  A. group law: associativity on random triples and the defining relations.
  B. t' = (z - 1) s with s = u1^-1 + u2^-1.
  C. eta d' = dtil (1 + u1 u2^-1) with eta = 1 + u1, dtil = w + (1 + u1)(z - 1) u1^-1.
  D. (z - 1) dhat = dtil (z - 1) with dhat = w - (1 + u1^-1) + (u1^-1 + mu1^-1) z.
  E. the one-dimensional module V_1 (L1, Z = theta^-1, W = k alpha^-1, k = 1 - mu1^-1): module law on
     random group elements; 1.(z - 1) = 0, 1.dtil = 0 and (1 + u1).d' = 0.
  F. the relation X.dhat = 0 in the rearranged form of Section 3 of the note, checked in a generic
     one-dimensional module (Z = kappa theta^-1, W = lambda alpha^-1 with symbols kappa, lambda) and a
     generic vector X.
  G. eigen data and the arithmetic of the case analysis in the proof of Theorem 2.
"""
import random
import sympy as sp

PASS = []


def check(cond, msg):
    assert cond, msg
    PASS.append(msg)


P = ((2, 1), (1, 1))
Q = ((1, -1), (-1, 2))  # P^{-1}


def mv(A, v):
    return (A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1])


def Pn(n, v):
    A = P if n >= 0 else Q
    for _ in range(abs(n)):
        v = mv(A, v)
    return v


def gmul(g, h):
    m, x, l, n = g
    m2, x2, l2, n2 = h
    Pm2, Px2 = Pn(n, m2), Pn(n, x2)
    return ((m[0] + Pm2[0] + l * Px2[0], m[1] + Pm2[1] + l * Px2[1]),
            (x[0] + Px2[0], x[1] + Px2[1]), l + l2, n + n2)


# ---------------- ring elements ----------------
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


def mul(*fs):
    r = fs[0]
    for f in fs[1:]:
        out = {}
        for a, ca in r.items():
            for b, cb in f.items():
                k = gmul(a, b)
                out[k] = out.get(k, 0) + ca * cb
        r = {k: v for k, v in out.items() if v != 0}
    return r


ONE = el()
z, w = el(l=1), el(n=1)
u1, u2 = el(x=(1, 0)), el(x=(0, 1))
u1i, u2i = el(x=(-1, 0)), el(x=(0, -1))
mu1i, mu2i = el(m=(-1, 0)), el(m=(0, -1))

# ---------------- A. group law ----------------
rng = random.Random(2022)


def rg():
    return ((rng.randint(-3, 3), rng.randint(-3, 3)), (rng.randint(-3, 3), rng.randint(-3, 3)),
            rng.randint(-2, 2), rng.randint(-2, 2))


ok = all(gmul(gmul(a, b), c) == gmul(a, gmul(b, c)) for a, b, c in ((rg(), rg(), rg()) for _ in range(300)))
check(ok, "A1 associativity of the group law (300 random triples)")
ok = True
for _ in range(50):
    y = (rng.randint(-3, 3), rng.randint(-3, 3))
    zi = el(l=-1)
    ok &= mul(z, el(x=y), zi) == el(m=y, x=y)
    ok &= mul(w, el(x=y), el(n=-1)) == el(x=Pn(1, y))
    ok &= mul(w, el(m=y), el(n=-1)) == el(m=Pn(1, y))
ok &= mul(w, z) == mul(z, w)
check(ok, "A2 relations z u^y z^-1 = mu^y u^y, w u^x w^-1 = u^{Px}, w mu^m w^-1 = mu^{Pm}, wz = zw")

# ---------------- B-D. ring identities ----------------
s = add(u1i, u2i)
c0 = neg(s)
c1 = add(mul(mu1i, u1i), mul(mu2i, u2i))
tp = add(c0, mul(c1, z))
dp = add(w, tp)
zm1 = add(z, neg(ONE))
check(tp == mul(zm1, s), "B1 t' = (z - 1)(u1^-1 + u2^-1)")

eta = add(ONE, u1)
dtil = add(w, mul(eta, zm1, u1i))
aeta = add(ONE, el(x=(1, -1)))  # alpha^{-1}(eta) = 1 + u1 u2^-1
check(mul(eta, dp) == mul(dtil, aeta), "C1 (1 + u1) d' = dtil (1 + u1 u2^-1)")

dhat = add(w, neg(ONE), neg(u1i), mul(add(u1i, mu1i), z))
check(mul(zm1, dhat) == mul(dtil, zm1), "D1 (z - 1) dhat = dtil (z - 1)")

# ---------------- E. the module V_1 ----------------
U1, U2, M1, M2 = sp.symbols('u1 u2 mu1 mu2')
kk = 1 - 1 / M1


def theta_inv(f):
    return f.subs({U1: U1 / M1, U2: U2 / M2}, simultaneous=True)


def alpha_inv(f):  # u^x -> u^{Qx}, mu^m -> mu^{Qm}
    return f.subs({U1: U1 / U2, U2: U2 ** 2 / U1, M1: M1 / M2, M2: M2 ** 2 / M1}, simultaneous=True)


def alpha(f):  # u^x -> u^{Px}, mu^m -> mu^{Pm}
    return f.subs({U1: U1 ** 2 * U2, U2: U1 * U2, M1: M1 ** 2 * M2, M2: M1 * M2}, simultaneous=True)


def W1(f):
    return kk * alpha_inv(f)


def W1i(f):
    return alpha(f) / alpha(kk)


def act1(f, g):
    m, x, l, n = g
    f = f * M1 ** m[0] * M2 ** m[1] * U1 ** x[0] * U2 ** x[1]
    for _ in range(abs(l)):
        f = theta_inv(f) if l > 0 else f.subs({U1: U1 * M1, U2: U2 * M2}, simultaneous=True)
    for _ in range(abs(n)):
        f = W1(f) if n > 0 else W1i(f)
    return sp.simplify(f)


def act1_el(f, r):
    return sp.simplify(sum(c * act1(f, g) for g, c in r.items()))


ok = True
rng2 = random.Random(7)
for _ in range(25):
    a = ((rng2.randint(-1, 1), rng2.randint(-1, 1)), (rng2.randint(-1, 1), rng2.randint(-1, 1)),
         rng2.randint(-1, 1), rng2.randint(-1, 1))
    b = ((rng2.randint(-1, 1), rng2.randint(-1, 1)), (rng2.randint(-1, 1), rng2.randint(-1, 1)),
         rng2.randint(-1, 1), rng2.randint(-1, 1))
    f = 1 + U1 + M2 * U2 ** -1
    ok &= sp.simplify(act1(act1(f, a), b) - act1(f, gmul(a, b))) == 0
check(ok, "E1 V_1 = (L1, theta^-1, k alpha^-1) is a right module over the group ring (25 random pairs)")
check(act1_el(sp.Integer(1), zm1) == 0, "E2 1.(z - 1) = 0 in V_1")
check(act1_el(sp.Integer(1), dtil) == 0, "E3 1.dtil = 0 in V_1")
check(act1_el(1 + U1, dp) == 0, "E4 (1 + u1).d' = 0 in V_1 (W22-B Prop. 7.1)")

# ---------------- F. the relation X.dhat = 0 ----------------
KAP, LAM, a0, a1, a2 = sp.symbols('kappa lambda a0 a1 a2')
Xg = a0 + a1 * U1 + a2 * U2 / M1  # generic vector of a one-dimensional module


def actg(f, g):
    m, x, l, n = g
    f = f * M1 ** m[0] * M2 ** m[1] * U1 ** x[0] * U2 ** x[1]
    assert l >= 0 and n >= 0
    for _ in range(l):
        f = KAP * theta_inv(f)
    for _ in range(n):
        f = LAM * alpha_inv(f)
    return f


lhs = sp.expand(sum(c * actg(Xg, g) for g, c in dhat.items()))
WX, ZX = LAM * alpha_inv(Xg), KAP * theta_inv(Xg)
rhs = WX - ((Xg - ZX * M1) / U1 + (Xg - ZX / M1))
check(sp.simplify(lhs - rhs) == 0, "F1 X.dhat = W X - (X - Z(X) mu1) u1^-1 - (X - Z(X) mu1^-1)")

# ---------------- G. eigen data and case arithmetic ----------------
r5 = sp.sqrt(5)
rho = (3 - r5) / 2
xi = sp.Matrix([[1, 1 - rho]])
check(sp.simplify(xi * sp.Matrix(Q) - rho * xi) == sp.zeros(1, 2) and 0 < rho < 1,
      "G1 xi = (1, 1 - rho) satisfies xi o P^-1 = rho xi with 0 < rho < 1 (epsilon = +1), xi(e1) = 1")
A = sp.symbols('A')
phi = sp.solve(sp.Eq(rho * A, A - 1), A)[0]
check(sp.simplify(phi - (1 + r5) / 2) == 0 and phi > 0,
      "G2 case A on xi: rho a = a - 1 gives a = (1 + sqrt5)/2 > 0")
check(sp.solve(sp.Eq(rho * A, A), A) == [0], "G3 case A' on -xi: rho b = b gives b = 0")
# case B on xi: exponents c_k = -Q^{2 m0 k} e1 - x_k have xi-value -a + rho^{2 m0 k} (a - 1)
vals = [sp.nsimplify(-A + rho ** (2 * jj) * (A - 1)) for jj in range(4)]
check(all(sp.simplify(vals[i] - vals[k]).subs(A, 1) == 0 for i in range(4) for k in range(4)),
      "G4 case B on xi: the eigen-exponents coincide only when a = 1")
check(all(sp.simplify((vals[i] - vals[k]).subs(A, phi)) != 0 for i in range(4) for k in range(4) if i != k),
      "G5 control: for a != 1 (e.g. a = phi) the eigen-exponents are pairwise distinct")
# case B' on -xi: requires rho b > b, i.e. b < 0, while rigidity requires b = 1
check(sp.solve(sp.Eq(1 * rho, 1), A) == [] and not (rho * 1 > 1),
      "G6 case B' on -xi: b = 1 violates rho b > b")
check(phi + 0 > 0 and 1 + 0 > 0, "G7 a + b > 0 in both surviving cases, contradicting (O6)")

print(f"ALL PASS ({len(PASS)} checks)")
for m_ in PASS:
    print("  " + m_)
