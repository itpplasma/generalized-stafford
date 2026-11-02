"""W12-C checks for the natural module N0 of M_2 = R_C2/dR_C2, d = w^2 + w(u1-3-z) + 1 + z (P = [[2,1],[1,1]]).
Run: python3 -I lane_W12_C_check_selfext.py

Conventions (W8-P line 21): f u^y = u^y tau_y(f), f w = w sigma^{-1}(f), tau_y(z) = mu^y z, sigma(mu^m) = mu^{Pm}.
N0 = L2 e with e.u^x = e, e.w = e, (e f).u^x = e tau_x(f), (e f).w = e sigma^{-1}(f).
(1) the semilinear actions on N0 and on the extension V_c (e1.w = e1 + e2 c, e1.u = e1, c in K) satisfy the
    defining relations of R_C2 (checked on a generic element, char 0 model; relations are char-free identities);
(2) for v = e1 + e2 g, v.d = e2 * [sigma^{-1}c - c - z c + Delta(g)], Delta as in the note;
(3) the coefficient recursion of Delta on z-expansions: Delta(sum g_k z^k) = sum z^k [A_k g_k + (1-sigma^{-1}) g_{k-1}];
(4) the obstruction: A_{-1}(g_{-1}) with g_{-1} = kappa0 + gamma(mu1 - 1) has, for every kappa0 and gamma != 0,
    either nonzero constant term or nonzero coefficient sum on the sigma-orbit of (0,-1): not in Im(1 - sigma^{-1}).
"""
import sympy as sp
mu1, mu2, z = sp.symbols('mu1 mu2 z')
P = sp.Matrix([[2, 1], [1, 1]]); Pi = P.inv()
ok = 0
def sig(f, k=1):
    M = P ** k
    return sp.sympify(f).xreplace({mu1: mu1 ** M[0, 0] * mu2 ** M[1, 0], mu2: mu1 ** M[0, 1] * mu2 ** M[1, 1]})
def tau(f, x):
    return sp.sympify(f).xreplace({z: mu1 ** x[0] * mu2 ** x[1] * z})
# module elements: pair (f1, f2) meaning e1 f1 + e2 f2 ; generic c in K
c = sp.Function('c')(mu1, mu2)  # symbolic: we use a concrete generic rational function instead
c = (mu1 + 2 * mu2 ** 2) / (1 + mu1 * mu2)
def act_u(v, x):   # (e1 f1 + e2 f2).u^x = e1 tau(f1) + e2 tau(f2)   (e1.u = e1, e2.u = e2)
    return (tau(v[0], x), tau(v[1], x))
def act_w(v):      # e1 f.w = e1.w sigma^{-1}(f) = (e1 + e2 c) sigma^{-1} f
    f1, f2 = v
    return (sig(f1, -1), sig(f2, -1) + c * sig(f1, -1))
def act_f(v, f):
    return (v[0] * f, v[1] * f)
def eq(a, b): return all(sp.simplify(x - y) == 0 for x, y in zip(a, b))
v0 = (mu1 * z + 3 / (z + mu2), z ** 2 - mu2)
# relation w u^x = u^{Px} w (right action: v.w.u^x = v.u^{Px}.w)
for x in ((1, 0), (0, 1)):
    Px = tuple(int(t) for t in P * sp.Matrix(x))
    assert eq(act_u(act_w(v0), x), act_w(act_u(v0, Px))); ok += 1
# relation f w = w sigma^{-1}(f): v.f.w = v.w.sigma^{-1}(f)
f = (mu1 + z) / (mu2 - z ** 3)
assert eq(act_w(act_f(v0, f)), act_f(act_w(v0), sig(f, -1))); ok += 1
# relation f u^x = u^x tau_x(f)
assert eq(act_u(act_f(v0, f), (1, 0)), act_f(act_u(v0, (1, 0)), tau(f, (1, 0)))); ok += 1
assert eq(act_u(act_u(v0, (1, 0)), (0, 1)), act_u(act_u(v0, (0, 1)), (1, 0))); ok += 1
# (2) v.d for v = e1 + e2 g
g = (mu2 * z ** 2 + mu1) / (z - mu1 * mu2)
def act_d(v):
    vw = act_w(v); vww = act_w(vw)
    t1 = act_u(vw, (1, 0)); t2 = act_f(vw, -3 - z); t3 = act_f(v, 1 + z)
    return tuple(sp.simplify(a + b + cc + dd) for a, b, cc, dd in zip(vww, t1, t2, t3))
def Delta(h):
    return sig(h, -2) + tau(sig(h, -1), (1, 0)) - (3 + z) * sig(h, -1) + (1 + z) * h
res = act_d((sp.Integer(1), g))
assert sp.simplify(res[0]) == 0
assert sp.simplify(res[1] - (sig(c, -1) - c - z * c + Delta(g))) == 0; ok += 1
assert sp.simplify(Delta(sp.Integer(1))) == 0; ok += 1
# (3) recursion on a Laurent polynomial in z with generic K-coefficients
gs = {k: (mu1 ** k + mu2) / (1 + k ** 2 * mu1) for k in range(-2, 3)}
G = sum(v * z ** k for k, v in gs.items())
D = sp.expand(sp.together(Delta(G)) * z ** 2)
def A(k, y): return sig(y, -2) + (mu1 ** k - 3) * sig(y, -1) + y
for k in range(-2, 4):
    pred = (A(k, gs[k]) if k in gs else 0) + ((gs[k - 1] - sig(gs[k - 1], -1)) if (k - 1) in gs else 0)
    got = sp.Poly(D, z).coeff_monomial(z ** (k + 2))
    assert sp.simplify(got - pred) == 0, k
ok += 1
# (4) the obstruction at z^{-1}
gam, kap = sp.symbols('gamma kappa0')
gm1 = kap + gam * (mu1 - 1)
E = sp.expand(A(-1, gm1))
terms = sp.Poly(E * mu1 ** 5 * mu2 ** 5, mu1, mu2).terms()
coef = {(a - 5, b - 5): cf for (a, b), cf in terms}
print("A_{-1}(g_{-1}) monomials:", coef)
def orbit(m, n=12):
    out = {tuple(m)}; v = sp.Matrix(m); w = sp.Matrix(m)
    for _ in range(n):
        v = Pi * v; w = P * w; out.add(tuple(int(t) for t in v)); out.add(tuple(int(t) for t in w))
    return out
assert sp.simplify(coef.get((0, 0), 0) - (gam - kap)) == 0
O = orbit((0, -1))
s01 = sum(cf for m, cf in coef.items() if m in O)
assert sp.simplify(s01 - gam) == 0, s01
# e1 orbit sum (needed only for completeness)
s10 = sum(cf for m, cf in coef.items() if m in orbit((1, 0)))
print("constant term:", coef.get((0, 0)), " orbit(0,-1) sum:", s01, " orbit(1,0) sum:", sp.simplify(s10))
ok += 1
print(f"W12-C self-extension checks: {ok} PASS")
