"""W21-C checks for docs/lane-W21-C-cf42-quotients.md.  Run: python3 -I research/lane_W21_C_check.py

Conventions (W12-C, W13-C): right modules; (v f).u^x = (v.u^x) tau_x(f), (v f).w = (v.w) sigma^{-1}(f),
tau_y(z) = mu^y z, sigma(mu^m) = mu^{Pm}, sigma fixes z, P = [[2,1],[1,1]], w u^x = u^{Px} w,
d = w^2 + w(u1 - 3 - z) + 1 + z, so v.d = W(W v) + U_1(W v) - (3+z) W v + (1+z) v.

Parts 1-4 are exact identity checks in a characteristic-zero generic model (the identities are polynomial in the
structure constants and hold in every characteristic).  Part 5 is a finite-field control with a declared range;
it illustrates Proposition 5.1 and is not part of any proof.

(1) arithmetic of P: the invariant form q, the vectors P^{-1}e1, P^{-2}e1, the commutant of P;
(2) the module at a torsion-twisted orbit in nu-coordinates (mu = nu^N, N = 2, zeta of order 2, period 3,
    C = P): defining relations, a non-commuting C fails, and the z-coefficients of v.d agree with the system
    used in Proposition 5.1 (one numeric instance, not an identity in symbolic zeta, N, C);
(3) Case 1 of Proposition 6.1: the obstruction polynomial A_{-1}(kappa0 + gamma(mu1 - 1)) and the orbit of (0,-1);
(4) Case 2 of Proposition 6.1: defining relations of the extension, e1.d, and A_{-1}(y) = y theta^{-1} mu1^{-1};
(5) control: for q in {4, 3, 5, 7, 9, 11, 13} and every character zeta: Z^2 -> F_q^x, the two top inhomogeneous
    orders of the system of Proposition 5.1 (with n = 0, C = 0) are solvable by Laurent polynomials with exponents
    in the box [-2,2]^2 only for zeta = 1; for q = 4 a nontrivial zeta passes the first order alone.
"""
import itertools
import sympy as sp

ok = 0
P = sp.Matrix([[2, 1], [1, 1]])
Pi = P.inv()

# ---------------------------------------------------------------- (1) arithmetic of P
x1, x2 = sp.symbols('x1 x2')
q = lambda a, b: a ** 2 - a * b - b ** 2
Px = P * sp.Matrix([x1, x2])
assert sp.expand(q(Px[0], Px[1]) - q(x1, x2)) == 0; ok += 1
assert list(Pi * sp.Matrix([1, 0])) == [1, -1] and list(Pi * Pi * sp.Matrix([1, 0])) == [2, -3]; ok += 1
assert (P - sp.eye(2)).det() == -1; ok += 1
a, b, c, d = sp.symbols('a b c d')
M = sp.Matrix([[a, b], [c, d]])
sol = sp.solve(list(M * P - P * M), [a, c], dict=True)[0]
assert sp.simplify(M.subs(sol) - (d * sp.eye(2) + b * (P - sp.eye(2)))) == sp.zeros(2, 2); ok += 1

# ---------------------------------------------------------------- (2) torsion-twisted orbit, nu-coordinates
n1, n2, z = sp.symbols('n1 n2 z')
N = 2
def sig(f, k=1):
    Mk = P ** k
    return sp.sympify(f).xreplace({n1: n1 ** Mk[0, 0] * n2 ** Mk[1, 0], n2: n1 ** Mk[0, 1] * n2 ** Mk[1, 1]})
def nu(e): return n1 ** e[0] * n2 ** e[1]
def tau(f, x): return sp.sympify(f).xreplace({z: nu((N * x[0], N * x[1])) * z})
def mat(Mx, x): return tuple(int(t) for t in Mx * sp.Matrix(x))
L = 3
assert (P ** 3 - sp.eye(2)).applyfunc(lambda t: t % 2) == sp.zeros(2, 2); ok += 1
def omega(Cm, i, x):                      # omega_i(u^x) = zeta_{P^{-i}x} nu^{Cx}, zeta_x = (-1)^{x_1}
    return (-1) ** (mat(Pi ** i, x)[0] % 2) * nu(mat(Cm, x))
def U(Cm, s, x): return [omega(Cm, i, x) * tau(s[i], x) for i in range(L)]
def W(s): return [sig(s[(i + 1) % L], -1) for i in range(L)]
def same(s, t): return all(sp.simplify(sp.together(p_ - q_)) == 0 for p_, q_ in zip(s, t))
s0 = [n1 * z + 2 / z, z ** 2 - n2 + n1 / z, 3 + n1 * n2 * z]
for x in ((1, 0), (0, 1)):
    assert same(U(P, W(s0), x), W(U(P, s0, mat(P, x)))); ok += 1          # (v.w).u^x = (v.u^{Px}).w
assert same(U(P, U(P, s0, (1, 0)), (0, 1)), U(P, s0, (1, 1))); ok += 1
Cbad = sp.Matrix([[1, 0], [0, 0]])
assert not same(U(Cbad, W(s0), (1, 0)), W(U(Cbad, s0, mat(P, (1, 0))))); ok += 1
def act_d(Cm, s):
    ws = W(s); wws = W(ws); t1 = U(Cm, ws, (1, 0))
    return [sp.expand(wws[i] + t1[i] - (3 + z) * ws[i] + (1 + z) * s[i]) for i in range(L)]
def zcoef(e, k, sh=6):
    return sp.Poly(sp.expand(e * z ** sh), z).coeff_monomial(z ** (k + sh))
g = {(i, k): (i + 1) * n1 ** (k + i) + n2 ** (i - k) + (k + 2) * n1 * n2 for i in range(L) for k in range(-2, 2)}
gg = lambda i, k: g.get((i % L, k), sp.Integer(0))
v = [sum(gg(i, k) * z ** k for k in range(-2, 2)) for i in range(L)]
vd = act_d(P, v)
for i in range(L):
    for k in range(-1, 3):
        rhs = (sig(gg(i + 2, k), -2) + (omega(P, i, (1, 0)) * n1 ** (N * k) - 3) * sig(gg(i + 1, k), -1) + gg(i, k)
               + gg(i, k - 1) - sig(gg(i + 1, k - 1), -1))
        assert sp.simplify(zcoef(vd[i], k) - rhs) == 0
ok += 1

# ---------------------------------------------------------------- (3) Case 1: trivial by trivial
mu1, mu2, gam, kap = sp.symbols('mu1 mu2 gam kap')
def sigm(f, k=1):
    Mk = P ** k
    return sp.sympify(f).xreplace({mu1: mu1 ** Mk[0, 0] * mu2 ** Mk[1, 0], mu2: mu1 ** Mk[0, 1] * mu2 ** Mk[1, 1]})
Am1 = lambda y: sigm(y, -2) + (1 / mu1 - 3) * sigm(y, -1) + y
poly = sp.expand(Am1(kap + gam * (mu1 - 1)))
terms = sp.Poly(sp.expand(poly * mu1 * mu2 ** 3), mu1, mu2).terms()
supp = {(e[0] - 1, e[1] - 3): cf for e, cf in terms}
assert supp[(0, -1)] == gam; ok += 1
assert [e for e in supp if q(*e) == -1] == [(0, -1)]; ok += 1
assert sp.simplify(supp[(0, 0)] - (gam - kap)) == 0; ok += 1

# ---------------------------------------------------------------- (4) Case 2: the theta-twisted extension
th, a1, y0 = sp.symbols('th a1 y0')
rel = th ** 2 - 3 * th + 1
thinv = 3 - th                                   # th * (3 - th) = 1 modulo rel
lam = th - 2
def zero(e):
    num = sp.numer(sp.together(sp.expand(e)))
    return sp.rem(sp.Poly(sp.expand(num), th), sp.Poly(rel, th)).as_expr().expand() == 0
def taum(f, x): return sp.sympify(f).xreplace({z: mu1 ** x[0] * mu2 ** x[1] * z})
cc = (mu1 + 2 * mu2 ** 2) / (1 + mu1 * mu2)
def UE(vv, x):                                   # e1.u^x = e1 + e2 a1 (x1 + lam x2), e2.u^x = e2
    return (taum(vv[0], x), taum(vv[1], x) + a1 * (x[0] + lam * x[1]) * taum(vv[0], x))
def WE(vv):                                      # e1.w = e1 + e2 c, e2.w = e2 th^{-1}
    return (sigm(vv[0], -1), thinv * sigm(vv[1], -1) + cc * sigm(vv[0], -1))
assert zero(th * thinv - 1); ok += 1
assert zero(lam ** 2 + lam - 1); ok += 1
vv = ((z + mu1) / (z ** 2 - mu2), mu2 * z / (z + 1))
for x in ((1, 0), (0, 1)):
    lhs = UE(WE(vv), x); rhs = WE(UE(vv, mat(P, x)))
    assert all(zero(p_ - q_) for p_, q_ in zip(lhs, rhs)); ok += 1
lhs = UE(UE(vv, (1, 0)), (0, 1)); rhs = UE(UE(vv, (0, 1)), (1, 0))
assert all(zero(p_ - q_) for p_, q_ in zip(lhs, rhs)); ok += 1
def dE(vv):
    wv = WE(vv); wwv = WE(wv); t1 = UE(wv, (1, 0))
    return tuple(wwv[i] + t1[i] - (3 + z) * wv[i] + (1 + z) * vv[i] for i in range(2))
T = lambda f: thinv * sigm(f, -1)
gE = (mu2 * z ** 2 + mu1) / (z ** 2 - mu1 * mu2)
DT = T(T(gE)) + taum(T(gE), (1, 0)) - (3 + z) * T(gE) + (1 + z) * gE
res = dE((sp.Integer(1), gE))
assert zero(res[0]) and zero(res[1] - (T(cc) - cc - z * cc + a1 + DT)); ok += 1
assert zero(thinv ** 2 * y0 + (1 / mu1 - 3) * thinv * y0 + y0 - y0 * thinv / mu1); ok += 1
assert sp.rem(sp.Poly(1 - 3 + 1, th), sp.Poly(rel, th)).as_expr() == -1; ok += 1      # theta = 1 is not a root

# ---------------------------------------------------------------- (5) finite-field control
PINV = ((1, -1), (-1, 2))
def app(Mx, e): return (Mx[0][0] * e[0] + Mx[0][1] * e[1], Mx[1][0] * e[0] + Mx[1][1] * e[1])
class GF:
    """GF(p^e), e in {1, 2}; for e = 2 elements are a0 + a1 t with t^2 = -irr[1] t - irr[0]."""
    def __init__(s, p, e=1, irr=None):
        s.p, s.e, s.irr, s.q = p, e, irr, p ** e
        s.elems = list(itertools.product(range(p), repeat=e))
        s.zero = (0,) * e; s.one = (1,) + (0,) * (e - 1)
        s.invt = {}
        for u in s.elems:
            for w_ in s.elems:
                if s.mul(u, w_) == s.one: s.invt[u] = w_
    def add(s, u, w_): return tuple((i + j) % s.p for i, j in zip(u, w_))
    def neg(s, u): return tuple((-i) % s.p for i in u)
    def mul(s, u, w_):
        if s.e == 1: return ((u[0] * w_[0]) % s.p,)
        c0 = u[0] * w_[0]; c1 = u[0] * w_[1] + u[1] * w_[0]; c2 = u[1] * w_[1]
        return ((c0 - c2 * s.irr[0]) % s.p, (c1 - c2 * s.irr[1]) % s.p)
    def pw(s, u, k):
        r = s.one
        for _ in range(k % (s.q - 1)): r = s.mul(r, u)
        return r
def consistent(F, rows, rhs):
    piv = {}
    for r, bb in zip(rows, rhs):
        r = {k: v_ for k, v_ in r.items() if v_ != F.zero}
        while True:
            cols = [k for k in r if k in piv]
            if not cols: break
            k = cols[0]; pr, pb = piv[k]; f = r[k]
            for kk, vv_ in pr.items():
                nv = F.add(r.get(kk, F.zero), F.neg(F.mul(f, vv_)))
                if nv == F.zero: r.pop(kk, None)
                else: r[kk] = nv
            bb = F.add(bb, F.neg(F.mul(f, pb)))
        if not r:
            if bb != F.zero: return False
            continue
        k = min(r); iv = F.invt[r[k]]
        piv[k] = ({kk: F.mul(iv, vv_) for kk, vv_ in r.items()}, F.mul(iv, bb))
    return True
def control(F, z1, z2, box, orders):
    """Unknown Laurent polynomials h_{i,-1}, h_{i,-2} with exponents in the box; equations of order 0
    (sigma^{-1}h_{i+1,-1} - h_{i,-1} = zeta_i - 1) and, if orders == 2, of order -1."""
    zeta = lambda e: F.mul(F.pw(z1, e[0]), F.pw(z2, e[1]))
    orb = [(1, 0)]; e2 = [(0, 1)]
    while True:
        e_, f_ = app(PINV, orb[-1]), app(PINV, e2[-1])
        if zeta(e_) == zeta((1, 0)) and zeta(f_) == zeta((0, 1)): break
        orb.append(e_); e2.append(f_)
    Lz = len(orb); zi = [zeta(e) for e in orb]
    B = [(i, j) for i in range(-box, box + 1) for j in range(-box, box + 1)]
    var = {}; eqs = {}; rhsd = {}
    def col(i, j, e): return var.setdefault((i % Lz, j, e), len(var))
    def add(key, cl, val):
        dct = eqs.setdefault(key, {}); dct[cl] = F.add(dct.get(cl, F.zero), val)
    three = ((3 % F.p),) + (0,) * (F.e - 1)
    for i in range(Lz):
        for e in B:
            e1_ = app(PINV, e); e2_ = app(PINV, e1_)
            cl = col(i, -1, e)
            add(('E0', i, e), cl, F.neg(F.one)); add(('E0', (i - 1) % Lz, e1_), cl, F.one)
            if orders == 2:
                add(('E1', i, e), cl, F.one)
                add(('E1', (i - 1) % Lz, (e1_[0] - 1, e1_[1])), cl, zi[(i - 1) % Lz])
                add(('E1', (i - 1) % Lz, e1_), cl, F.neg(three))
                add(('E1', (i - 2) % Lz, e2_), cl, F.one)
                cl2 = col(i, -2, e)
                add(('E1', i, e), cl2, F.one); add(('E1', (i - 1) % Lz, e1_), cl2, F.neg(F.one))
        rhsd[('E0', i, (0, 0))] = F.add(zi[i], F.neg(F.one))
    keys = sorted(set(eqs) | set(rhsd), key=str)
    return consistent(F, [eqs.get(k, {}) for k in keys], [rhsd.get(k, F.zero) for k in keys])
n_ident = ok                                      # identity checks end here; the rest is the control
first_only = 0
for F in (GF(2, 2, (1, 1)), GF(3), GF(5), GF(7), GF(3, 2, (1, 0)), GF(11), GF(13)):
    units = [u for u in F.elems if u != F.zero]
    for z1 in units:
        for z2 in units:
            full = control(F, z1, z2, 2, 2)
            assert full == ((z1, z2) == (F.one, F.one))
            if (z1, z2) != (F.one, F.one) and control(F, z1, z2, 2, 1): first_only += 1
    ok += 1
assert first_only > 0; ok += 1                    # the first order alone does not exclude all torsion orbits
print(f"lane_W21_C_check: {n_ident} identity checks PASS, {ok - n_ident} control assertions PASS")
