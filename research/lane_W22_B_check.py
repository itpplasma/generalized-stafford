"""W22-B: exact checks for the simplicity of the chart module at d_* = w - 1 + (1 - u1) z in R_P.

Run: python3 -I research/lane_W22_B_check.py

Group law of R_P implemented from the L4 closed form (normal form mu^m u^x z^l w^n):
    (m,x,l,n)(m',x',l',n') = (m + P^n m' + l P^n x', x + P^n x', l+l', n+n').
Coefficients in Z (so every characteristic is covered by reduction).
  A. associativity on random triples; the defining relations z u^y z^-1 = mu^y u^y,
     w u^x w^-1 = u^{Px}, w mu^m w^-1 = mu^{Pm}, wz = zw.
  B. c z = z theta^{-1}(c) and c w = w alpha^{-1}(c) for random c in C1 (integer coefficients);
     d_* = w - 1 + z (1 - mu1^{-1} u1), hence v.d_* = W v - v + Z(v)(1 - mu1^{-1} u1).
  C. Lemma 1 transport: alpha^{-1}(P_L) = P_{L-1} t for t = -1 + (1 - u1) z, L = 1..4.
  D. eigen data for several hyperbolic P (positive, negative eigenvalues, det -1): the eigenform xi
     with xi o P^{-1} = rho xi, 0 < |rho| < 1, is injective on Z^2, and the case analysis of Steps 2-4
     of Section 5 of the note forces a = Ohat_xi(v) < 0 and excludes the equality branch.
  E. control (not part of the proof): for P = [[2,1],[1,1]] the one-dimensional module
     V = L1 (Z = theta^{-1}, W = k alpha^{-1}, k = 1 - mu1^{-1}) has eta = 1 + u1 with
     eta.(w + t') = 0 for t' = -(u1^-1 + u2^-1) + (mu1^-1 u1^-1 + mu2^-1 u2^-1) z.
"""
import random
import sympy as sp

PASS = []


def check(cond, msg):
    assert cond, msg
    PASS.append(msg)


# ---------------- A. group law ----------------
def mv(A, v):
    return (A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1])


def make(P):
    Pinv = [[P[1][1] * (1 if det(P) == 1 else -1), -P[0][1] * (1 if det(P) == 1 else -1)],
            [-P[1][0] * (1 if det(P) == 1 else -1), P[0][0] * (1 if det(P) == 1 else -1)]]

    def Pn(n, v):
        A = P if n >= 0 else Pinv
        for _ in range(abs(n)):
            v = mv(A, v)
        return v

    def gmul(g, h):
        m, x, l, n = g
        m2, x2, l2, n2 = h
        Pm2, Px2 = Pn(n, m2), Pn(n, x2)
        return ((m[0] + Pm2[0] + l * Px2[0], m[1] + Pm2[1] + l * Px2[1]),
                (x[0] + Px2[0], x[1] + Px2[1]), l + l2, n + n2)
    return Pn, gmul


def det(P):
    return P[0][0] * P[1][1] - P[0][1] * P[1][0]


P = [[2, 1], [1, 1]]
Pn, gmul = make(P)
E = ((0, 0), (0, 0), 0, 0)


def g(m=(0, 0), x=(0, 0), l=0, n=0):
    return (tuple(m), tuple(x), l, n)


def ginv(a):
    m, x, l, n = a
    # solve a * b = E: b = (m', x', l', n') with n' = -n, l' = -l, x' = -P^{-n} x, m' = -P^{-n}(m + l P^n x')
    xp = Pn(-n, (-x[0], -x[1]))
    t = Pn(n, xp)
    mp = Pn(-n, (-(m[0] + l * t[0]), -(m[1] + l * t[1])))
    b = (mp, xp, -l, -n)
    assert gmul(a, b) == E and gmul(b, a) == E
    return b


rng = random.Random(22)


def rg():
    r = lambda: rng.randint(-3, 3)
    return g((r(), r()), (r(), r()), r(), rng.randint(-2, 2))


for _ in range(300):
    a, b, c = rg(), rg(), rg()
    assert gmul(gmul(a, b), c) == gmul(a, gmul(b, c))
check(True, "A1 associativity on 300 random triples")
z, w = g(l=1), g(n=1)
u1, u2 = g(x=(1, 0)), g(x=(0, 1))
mu1, mu2 = g(m=(1, 0)), g(m=(0, 1))
for y in [(1, 0), (0, 1), (2, -3)]:
    lhs = gmul(gmul(z, g(x=y)), ginv(z))
    check(lhs == g(m=y, x=y), f"A2 z u^{y} z^-1 = mu^y u^y")
    check(gmul(gmul(w, g(x=y)), ginv(w)) == g(x=Pn(1, y)), f"A3 w u^{y} w^-1 = u^(P y)")
    check(gmul(gmul(w, g(m=y)), ginv(w)) == g(m=Pn(1, y)), f"A4 w mu^{y} w^-1 = mu^(P y)")
check(gmul(w, z) == gmul(z, w), "A5 wz = zw")


# ---------------- group ring over Z ----------------
def rmul(A, B):
    out = {}
    for ga, ca in A.items():
        for gb, cb in B.items():
            h = gmul(ga, gb)
            out[h] = out.get(h, 0) + ca * cb
    return {k: v for k, v in out.items() if v}


def radd(*Xs, signs=None):
    out = {}
    for i, X in enumerate(Xs):
        s = 1 if signs is None else signs[i]
        for k, v in X.items():
            out[k] = out.get(k, 0) + s * v
    return {k: v for k, v in out.items() if v}


ONE = {E: 1}
Z_, W_, U1 = {z: 1}, {w: 1}, {u1: 1}


def theta_inv(c):  # c in K[mu^+-1][u^+-1]: u^x -> mu^-x u^x
    return {g((m[0] - x[0], m[1] - x[1]), x): v for (m, x, l, n), v in c.items()}


def alpha_pow(k, c):  # alpha^k: mu^m u^x -> mu^{P^k m} u^{P^k x}, fixes z
    return {g(Pn(k, m), Pn(k, x), l, n): v for (m, x, l, n), v in c.items()}


def rand_C1():
    return {g((rng.randint(-2, 2), rng.randint(-2, 2)), (rng.randint(-2, 2), rng.randint(-2, 2))): rng.randint(-3, 3) or 1
            for _ in range(4)}


for _ in range(50):
    c = rand_C1()
    check(rmul(c, Z_) == rmul(Z_, theta_inv(c)), "B1 c z = z theta^-1(c)")
    check(rmul(c, W_) == rmul(W_, alpha_pow(-1, c)), "B2 c w = w alpha^-1(c)")
d_star = radd(W_, ONE, Z_, rmul(U1, Z_), signs=[1, -1, 1, -1])
d_alt = radd(W_, ONE, Z_, rmul(Z_, {g((-1, 0), (1, 0)): 1}), signs=[1, -1, 1, -1])
check(d_star == d_alt, "B3 d_* = w - 1 + z(1 - mu1^-1 u1)")

# ---------------- C. Lemma 1 transport ----------------
t = radd(Z_, rmul(U1, Z_), ONE, signs=[1, -1, -1])  # t = -1 + (1 - u1) z
def P_L(L):
    out = ONE
    for j in range(1, L + 1):
        out = rmul(alpha_pow(j, t), out)  # P_L = alpha^L(t) ... alpha(t)
    return out


for L in range(1, 5):
    check(alpha_pow(-1, P_L(L)) == rmul(P_L(L - 1), t), f"C1 alpha^-1(P_{L}) = P_{L-1} t")

# ---------------- D. eigen data ----------------
for Pm in ([[2, 1], [1, 1]], [[-2, -1], [-1, -1]], [[1, 1], [1, 0]], [[0, 1], [1, 3]], [[3, 2], [1, 1]], [[-1, -1], [-1, 0]]):
    M = sp.Matrix(Pm)
    lam = sp.symbols("lam")
    cp = sp.Poly((M - lam * sp.eye(2)).det(), lam)
    check(abs(M.det()) == 1 and len(sp.factor_list(cp.as_expr())[1]) == 1 and cp.degree() == 2
          and all(not r.is_rational for r in sp.solve(cp.as_expr(), lam)), f"D0 P={Pm} hyperbolic, irrational spectrum")
    Minv = M.inv()
    found = 0
    for rho, mult, vecs in Minv.T.eigenvects():
        if abs(sp.N(rho)) >= 1:
            continue
        xi = vecs[0]
        if sp.N(xi[0]) < 0:
            xi = -xi
        xi = sp.simplify(xi)
        # xi o P^{-1} = rho xi  (row vector xi^T P^{-1} = rho xi^T)
        check(sp.simplify((xi.T * Minv - rho * xi.T)) == sp.zeros(1, 2), f"D1 P={Pm} eigenform, rho={rho}")
        check(not sp.nsimplify(sp.simplify(xi[1] / xi[0])).is_rational, f"D2 P={Pm} xi injective on Z^2")
        x1 = xi[0]
        eps = 1 if sp.N(rho) > 0 else -1
        r = abs(rho)
        a, b = sp.symbols("a b", real=True)
        if eps == 1:
            bval = x1 / (1 - r)                       # -xi order, strict branch: r b = b - xi_1
            eq_branch_a = sp.solve(sp.Eq(r * a, a), a)  # equality branch in xi order: a = 0
            check(eq_branch_a == [0] and sp.N(bval) > 0, f"D3 P={Pm} eps=+1: b = xi1/(1-|rho|) > 0, equality branch a=0")
            # H7: a <= -b < 0 contradicts a = 0; and a < 0 in the strict branch
        else:
            sol = sp.solve([sp.Eq(r * b, a), sp.Eq(r * a, b - x1)], [a, b], dict=True)[0]
            check(sp.N(sol[a] + sol[b]) > 0, f"D3 P={Pm} eps=-1: equality branch gives a+b>0 (violates H7)")
            # strict branch: b = r a + xi1 and a + b <= 0 force a <= -xi1/(1+r) < 0
            check(sp.N(-x1 / (1 + r)) < 0, f"D4 P={Pm} eps=-1: a <= -xi1/(1+|rho|) < 0")
        found += 1
    check(found == 1, f"D5 P={Pm} exactly one eigenvalue of P^-1 inside the unit disc")

# ---------------- E. control: a one-dimensional quotient at another anchor of class U ----------------
m1, m2 = sp.symbols("mu1 mu2")
Pinv_ = [[1, -1], [-1, 2]]


def mono(mvec):
    return m1 ** mvec[0] * m2 ** mvec[1]


def sigma_inv(expr):  # mu^m -> mu^{P^-1 m}
    expr = sp.sympify(expr)
    return sp.simplify(expr.subs({m1: sp.Symbol("A"), m2: sp.Symbol("B")}, simultaneous=True)
                       .subs({sp.Symbol("A"): mono(mv(Pinv_, (1, 0))), sp.Symbol("B"): mono(mv(Pinv_, (0, 1)))},
                             simultaneous=True))


def cadd(*cs):
    out = {}
    for c in cs:
        for x, v in c.items():
            out[x] = sp.simplify(out.get(x, 0) + v)
    return {x: v for x, v in out.items() if v != 0}


def cmul(c, d):
    out = {}
    for x, v in c.items():
        for y, u in d.items():
            k = (x[0] + y[0], x[1] + y[1])
            out[k] = sp.simplify(out.get(k, 0) + v * u)
    return {x: v for x, v in out.items() if v != 0}


def th_inv(c):
    return {x: sp.simplify(v * mono((-x[0], -x[1]))) for x, v in c.items()}


def al_inv(c):
    return {mv(Pinv_, x): sigma_inv(v) for x, v in c.items()}


k = 1 - 1 / m1
eta = {(0, 0): 1, (1, 0): 1}
c0 = {(-1, 0): -1, (0, -1): -1}
c1 = {(-1, 0): 1 / m1, (0, -1): 1 / m2}
# e.c = c, e z = e (Z = theta^-1 on coordinates), e w = e k (W = k alpha^-1)
val = cadd({x: k * v for x, v in al_inv(eta).items()}, cmul(eta, c0), th_inv(cmul(eta, c1)))
check(val == {}, "E1 control: eta.(w + t') = 0 in V = L1 (Z = theta^-1, W = k alpha^-1)")
check(len(c1) == 2 and len(c0) == 2, "E2 control: t' = c0 + c1 z has l0 = 0, l1 = 1, c1 not a u-monomial (class U)")

print(f"ALL PASS ({len(PASS)} checks)")
