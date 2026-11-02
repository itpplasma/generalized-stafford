"""W13-C symbolic checks (char-0 generic model; all identities are char-free polynomial identities
in the module structure constants).  Run: python3 -I lane_W13_C_check_symbolic.py
Conventions as research/lane_W12_C_check_selfext.py: right modules, (e f).u^x = (e.u^x) tau_x(f),
(e f).w = (e.w) sigma^{-1}(f), tau_y(z) = mu^y z, sigma(mu^m) = mu^{Pm}, sigma fixes z, P = [[2,1],[1,1]].
d = w^2 + w(u1 - 3 - z) + 1 + z.
(1) S_{C,kappa}: e.u^x = e mu^{Cx}, e.w = e kappa (kappa in K) satisfies the R_C2 relations iff C P = P C
    (tested: C in Z[P] passes, a non-commuting C fails);
(2) v = e f:  v.d = e * Delta_{C,kappa}(f) with the formula of NOTE Section 2;
(3) top-z coefficients of Delta_{C,1} on a Laurent polynomial: z^{n+1}: (1-sigma^{-1}) g_n,
    z^n: A^C_n(g_n) + (1-sigma^{-1}) g_{n-1}, A^C_n(1) = mu^{Ce1+ne1} - 1;
(4) extension E (Section 3b): e2.u^x = e2, e2.w = e2 xi, e1.u^x = e1 + e2 A_x, e1.w = e1 + e2 c, with
    A = A1 (1, lambda), lambda^2 + lambda - 1 = 0, xi = theta^{-1}, theta = 2 + lambda: relations hold;
    with a non-root lambda or xi != theta^{-1} they fail (so the constraint is sharp);
(5) for v = e1 + e2 g: v.d = e2 [xi sigma^{-1}c - c + A1 - c z + Delta_xi(g)];
(6) z-expansion recursion for Delta_xi and the obstruction coefficient A^xi_{-1}(gamma).
"""
import sympy as sp
mu1, mu2, z, lam = sp.symbols('mu1 mu2 z lam')
P = sp.Matrix([[2, 1], [1, 1]])
ok = 0
def sig(f, k=1):
    M = P ** k
    return sp.sympify(f).xreplace({mu1: mu1 ** M[0, 0] * mu2 ** M[1, 0], mu2: mu1 ** M[0, 1] * mu2 ** M[1, 1]})
def tau(f, x):
    return sp.sympify(f).xreplace({z: mu1 ** x[0] * mu2 ** x[1] * z})
def zc(e, k, N=8):
    num, den = sp.together(sp.expand(e) * z ** N).as_numer_denom()
    assert not den.has(z)
    return sp.Poly(num, z).coeff_monomial(z ** (k + N)) / den
def mono(m): return mu1 ** m[0] * mu2 ** m[1]
def zero(e, rel=None):
    e = sp.together(sp.expand(e)); num = sp.numer(e)
    num = sp.expand(num)
    if rel is not None: num = sp.rem(sp.Poly(num, lam), sp.Poly(rel, lam)).as_expr()
    return sp.simplify(num) == 0

# ---------- generic n-dim module from structure: basis action on e_i given as vectors --------
class Mod:
    def __init__(s, U, W):  # U[x][i] = image of e_i under u^x (list of coeffs), W[i] = image under w
        s.U, s.W = U, W
    def u(s, v, x):
        n = len(v); out = [0] * n
        for i in range(n):
            ti = tau(v[i], x)
            for j in range(n): out[j] += s.U[x][i][j] * ti
        return out
    def w(s, v):
        n = len(v); out = [0] * n
        for i in range(n):
            ti = sig(v[i], -1)
            for j in range(n): out[j] += s.W[i][j] * ti
        return out
    def ux(s, v, x):  # u^x for general x via generators (x1,x2 >= 0 or negative handled by U table)
        for _ in range(abs(x[0])): v = s.u(v, (1, 0) if x[0] > 0 else (-1, 0))
        for _ in range(abs(x[1])): v = s.u(v, (0, 1) if x[1] > 0 else (0, -1))
        return v
    def d(s, v):
        vw = s.w(v); vww = s.w(vw); t1 = s.u(vw, (1, 0))
        return [vww[i] + t1[i] - (3 + z) * vw[i] + (1 + z) * v[i] for i in range(len(v))]
def relations(M, v, rel=None):
    good = True
    for x in ((1, 0), (0, 1)):
        Px = tuple(int(t) for t in P * sp.Matrix(x))
        a = M.u(M.w(v), x); b = M.w(M.ux(v, Px))
        good &= all(zero(p - q, rel) for p, q in zip(a, b))
    a = M.u(M.u(v, (1, 0)), (0, 1)); b = M.u(M.u(v, (0, 1)), (1, 0))
    good &= all(zero(p - q, rel) for p, q in zip(a, b))
    return good

kappa = (1 + mu1 * mu2 ** 2) / (mu2 + 3)
def S(C):
    Ce = lambda x: tuple(int(t) for t in C * sp.Matrix(x))
    U = {x: [[mono(Ce(x))]] for x in ((1, 0), (0, 1), (-1, 0), (0, -1))}
    return Mod(U, [[kappa]])
v0 = [(mu1 * z ** 2 + 3) / (z - mu2)]
# (1)
for C in (sp.eye(2) * 2, P - sp.eye(2), 3 * sp.eye(2) - 2 * P):
    assert relations(S(C), v0); ok += 1
assert not relations(S(sp.Matrix([[1, 0], [0, 0]])), v0); ok += 1
# (2)
f = v0[0]
for C in (P - sp.eye(2), 2 * P):
    a = tuple(int(t) for t in C * sp.Matrix([1, 0]))
    D = kappa * sig(kappa, -1) * sig(f, -2) + kappa * mono(a) * tau(sig(f, -1), (1, 0)) \
        - (3 + z) * kappa * sig(f, -1) + (1 + z) * f
    assert zero(S(C).d([f])[0] - D); ok += 1
# (3) top coefficients of Delta_{C,1}
for C, n in ((P - sp.eye(2), 2), (-2 * sp.eye(2) + P, -1), (-3 * sp.eye(2), 3)):
    a = tuple(int(t) for t in C * sp.Matrix([1, 0]))
    gs = {n: sp.Integer(1), n - 1: (mu1 + mu2 ** 2) / (1 + mu1), n - 2: mu2 / (mu1 + 2)}
    G = sum(v * z ** k for k, v in gs.items())
    Dl = sig(G, -2) + mono(a) * tau(sig(G, -1), (1, 0)) - (3 + z) * sig(G, -1) + (1 + z) * G
    Dl = sp.expand(Dl)
    c_top = zc(Dl, n + 1); c_n = zc(Dl, n)
    assert zero(c_top - (gs[n] - sig(gs[n], -1)))
    An = mono((a[0] + n, a[1])) - 1
    assert zero(c_n - (An + gs[n - 1] - sig(gs[n - 1], -1))); ok += 1
# (4),(5)
A1 = sp.Integer(5)
rel = lam ** 2 + lam - 1
c = (mu1 + mu2) / (1 + mu1 ** 2)
def E(lmb, xi):
    U = {(1, 0): [[1, A1], [0, 1]], (0, 1): [[1, lmb * A1], [0, 1]],
         (-1, 0): [[1, -A1], [0, 1]], (0, -1): [[1, -lmb * A1], [0, 1]]}
    return Mod(U, [[1, c], [0, xi]])   # e1.w = e1 + e2 c, e2.w = e2 xi
theta = 2 + lam
vv = [(z + mu1) / (z ** 2 - mu2), mu2 * z / (z + 1)]
assert relations(E(lam, 1 / theta), vv, rel); ok += 1
assert not relations(E(lam, 1 / (theta + 1)), vv, rel); ok += 1
assert not relations(E(sp.Integer(2), 1 / theta), vv); ok += 1
xi = sp.Rational(3, 7)   # generic xi for the v.d formula (formula does not need the relation)
g = (mu2 * z ** 2 + mu1) / (z ** 2 - mu1 * mu2)
res = E(lam, xi).d([sp.Integer(1), g])
Dxi = xi ** 2 * sig(g, -2) + xi * tau(sig(g, -1), (1, 0)) - (3 + z) * xi * sig(g, -1) + (1 + z) * g
assert zero(res[0]); assert zero(res[1] - (xi * sig(c, -1) - c + A1 - c * z + Dxi)); ok += 1
# (6) recursion for Delta_xi on z-Laurent polynomials, and A^xi_{-1}(gamma)
gs = {k: (mu1 ** k + mu2) / (1 + k ** 2 * mu1) for k in range(-3, 1)}
G = sum(v * z ** k for k, v in gs.items())
Dl = sp.expand(xi ** 2 * sig(G, -2) + xi * tau(sig(G, -1), (1, 0)) - (3 + z) * xi * sig(G, -1) + (1 + z) * G)
def Ax(k, y): return xi ** 2 * sig(y, -2) + xi * (mu1 ** k - 3) * sig(y, -1) + y
for k in range(-2, 1):
    assert zero(zc(Dl, k) - (Ax(k, gs[k]) + gs[k - 1] - xi * sig(gs[k - 1], -1)))
assert zero(zc(Dl, 1) - (gs[0] - xi * sig(gs[0], -1))); ok += 1
gam = sp.Symbol('gam')
assert zero(Ax(-1, gam) - gam * ((xi ** 2 - 3 * xi + 1) + xi / mu1)); ok += 1
print(f"check_symbolic: {ok} PASS")
