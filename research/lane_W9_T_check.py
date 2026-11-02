"""W9-T checker (exact sympy).  Supports, does not replace, W9-T-two-chart-gluing.md.
T = S[x;delta'], S = C[theta;delta], delta(z_i) = 1+z_{i+1}, delta' = eps = d/dz_1 on C,
delta'(theta) = 0.  T-arithmetic copied from wave8/T/check_W8T.py (itself from W6-T).
Anchor d_2 = x + z2/(z1-1) + z3/(z1-2).  Run: python3 -I check_W9T.py   (a few minutes)
"""
import sympy as sp
from math import comb, factorial

K = 10
Z = sp.symbols('z1:%d' % (K + 1))
z1, z2, z3 = Z[0], Z[1], Z[2]
z = z1
NCHK = 0
def ok(cond, msg):
    global NCHK
    assert cond, msg
    NCHK += 1
    print("ok", NCHK, msg, flush=True)

def delta(c):
    c = sp.sympify(c)
    return sp.together(sum(sp.diff(c, Z[i]) * (1 + Z[i + 1]) for i in range(K - 1)))
def eps(c):
    return sp.together(sp.diff(sp.sympify(c), z1))
def deltat(c):          # theta' = theta - y2 x acts on C by delta - y2 eps (kills z1)
    return sp.together(delta(c) - (1 + z2) * eps(c))
def it(f, c, n):
    for _ in range(n):
        c = f(c)
    return c
def simp(v):
    v = sp.cancel(sp.together(v))
    assert Z[K - 1] not in sp.sympify(v).free_symbols, "truncation reached"
    return v
def clean(d):
    out = {}
    for k, v in d.items():
        v = simp(v)
        if v != 0:
            out[k] = v
    return out
def add(*ds):
    out = {}
    for d in ds:
        for k, v in d.items():
            out[k] = out.get(k, 0) + v
    return clean(out)
madd = add
def scal(c, d):
    return clean({k: c * v for k, v in d.items()})
def mul(A, B):  # elements of T: {(j,l): c} = sum c theta^j x^l  (left coefficients)
    out = {}
    for (j, l), c in A.items():
        for (j2, l2), c2 in B.items():
            for i in range(l + 1):
                e = it(eps, c2, i)
                if e == 0:
                    break
                for i2 in range(j + 1):
                    dd = it(delta, e, i2)
                    if dd == 0:
                        break
                    key = (j - i2 + j2, l - i + l2)
                    out[key] = out.get(key, 0) + c * comb(l, i) * comb(j, i2) * dd
    return clean(out)
def el(c=1, j=0, l=0):
    return {(j, l): sp.sympify(c)}
def sub(A, B):
    return add(A, scal(-1, B))
def comm(A, B):
    return sub(mul(A, B), mul(B, A))
ONE = el(1); X = el(1, 0, 1); TH = el(1, 1, 0)
gam = z2 / (z - 1) + z3 / (z - 2)
D2 = add(X, el(gam))                         # the anchor d_2
THP = sub(TH, mul(el(1 + z2), X))            # theta'

# ---------- Part 0: relations used (R_0 = S_1 (x) L <x>, L = Q[z1]_(z1)) ----------
ok(comm(X, el(z)) == ONE, "[x, z1] = 1")
ok(comm(THP, el(z)) == {} and comm(THP, X) == {}, "theta' commutes with z1 and x")
for g in [1 / (z - 3), 1 / (z - 1) ** 2, (z + 5) / (z ** 2 + 7)]:
    ok(comm(THP, el(g)) == {} and comm(X, el(g)) == clean(el(eps(g))), "theta' commutes with g(z1) in L; [x,g] = g'")
for c in [z2, z3, z2 * Z[3] / (1 + Z[4])]:
    ok(comm(THP, el(c)) == clean(el(delta(c))) and comm(X, el(c)) == {}, "[theta', c] = delta(c), [x,c] = 0 on C_b")
ok(comm(el(z2), comm(el(z2), THP)) == {} and comm(el(z3), comm(el(z3), THP)) == {},
   "ad_{z2}^2, ad_{z3}^2 kill theta' (local nilpotence of ad_beta on S_1, degree 1)")
ok(comm(el(z2), el(z3)) == {}, "beta_1 = z2 and beta_2 = z3 commute")

# ---------- module M = T/d_2T, theta'-basis, right coefficients: m = sum theta'^j m_j ----------
def rC(m, c):
    return clean({j: v * c for j, v in m.items()})
def rTHP(m):            # theta'^j c theta' = theta'^{j+1} c - theta'^j deltat(c)
    out = {}
    for j, v in m.items():
        out[j + 1] = out.get(j + 1, 0) + v
        out[j] = out.get(j, 0) - deltat(v)
    return clean(out)
def lC(c, m):           # c theta'^j = sum_i C(j,i) theta'^{j-i} (-deltat)^i(c)
    out = {}
    for j, v in m.items():
        for i in range(j + 1):
            dd = it(deltat, c, i)
            if dd == 0:
                break
            out[j - i] = out.get(j - i, 0) + comb(j, i) * (-1) ** i * dd * v
    return clean(out)
def rX(m):              # m.x = -(eps(m) + gam m)
    e = clean({j: eps(v) for j, v in m.items()})
    return scal(-1, add(e, lC(gam, m)))
def rTH(m):             # theta = theta' + y2 x
    return add(rTHP(m), rX(rC(m, 1 + z2)))
def act(m, A):          # A in T, left-coefficient normal form sum c theta^j x^l
    res = {}
    for (j, l), c in A.items():
        y = rC(m, c)
        for _ in range(j):
            y = rTH(y)
        for _ in range(l):
            y = rX(y)
        res = add(res, y)
    return res
ONE_M = {0: sp.Integer(1)}
ok(act(ONE_M, D2) == {}, "1.d_2 = 0")
for r in [TH, mul(TH, X), el(z1 * z2), mul(el(1 / (1 + z1)), mul(TH, TH))]:
    ok(act(ONE_M, mul(D2, r)) == {}, "q(d_2 r) = 0")
for A, B in [(TH, X), (X, el(z1 ** 2)), (THP, mul(el(z1 - 3), X)), (TH, TH)]:
    ok(act(act(ONE_M, A), B) == act(ONE_M, mul(A, B)), "right module action is consistent")

# independent module implementation (W8-T style: theta-basis, LEFT coefficients) for re-verification
def L_rC(m, g):
    out = {}
    for j, c in m.items():
        for k in range(j + 1):
            dd = it(delta, g, k)
            if dd == 0:
                break
            out[j - k] = out.get(j - k, 0) + c * comb(j, k) * dd
    return clean(out)
def L_act(m, A):
    res = {}
    for (j, l), c in A.items():
        y = L_rC(m, c)
        for _ in range(j):
            y = clean({jj + 1: cc for jj, cc in y.items()})
        for _ in range(l):
            y = clean({jj: -(eps(cc) + gam * cc) for jj, cc in y.items()})
        res = add(res, y)
    return res

def polar(m, c, k):     # S_1-valued coefficient of (z1-c)^{-k}: theta'-rep {j: coefficient}
    out = {}
    for j, v in m.items():
        w = sp.symbols('w')
        vv = sp.cancel(v.subs(z, c + w) * w ** k)          # regular at w = 0 iff pole order <= k
        num, den = sp.fraction(vv)
        val = sp.cancel(num.subs(w, 0) / den.subs(w, 0)) if den.subs(w, 0) != 0 else None
        assert val is not None, "pole order exceeds k"
        out[j] = val
    return clean(out)

def certificate(name, Boff, a_tail, H, s_list, k_pair):
    F = add(mul(Boff, D2), mul(H, mul(a_tail, D2)))       # (B + H a) d_2
    v = act(ONE_M, F)
    for (c, k, expect) in s_list:
        ok(polar(v, c, k) == clean(expect), name + ": polar coefficient at (z1-%s)^-%d equals window prediction" % (c, k))
    cols = []
    m = v
    for kk in range(max(k_pair) + 1):
        cols.append(m)
        m = rX(m)
    i, j = k_pair
    Pi, Qi = cols[i].get(1, 0), cols[i].get(0, 0)
    Pj, Qj = cols[j].get(1, 0), cols[j].get(0, 0)
    ok(set(cols[i]) <= {0, 1} and set(cols[j]) <= {0, 1}, name + ": theta'-degree <= 1")
    det = simp(Pi * Qj - Pj * Qi)
    num, den = sp.fraction(det)
    orig = {s: 0 for s in Z}
    ok(num.subs(orig) != 0 and den.subs(orig) != 0,
       name + ": Cramer minor has nonzero value at the origin, hence is a unit of C (value %s)" % det.subs(orig))
    bi, bj = simp(-Pj / det), simp(Pi / det)
    for b in (bi, bj):
        nb, db = sp.fraction(b)
        ok(db.subs(orig) != 0, name + ": V coefficient has denominator in E (nonzero constant term)")
    # V = x^i b_i + x^j b_j ; v.V = (v.x^i).b_i + (v.x^j).b_j  (module action; consistency checked above)
    ok(add(rC(cols[i], bi), rC(cols[j], bj)) == ONE_M, name + ": q((B+Ha)d_2 V) = 1  (theta'-basis module)")
    # independent re-verification of the module data entering V: compute v.x^k (k = 0, i, j) with the
    # theta-basis LEFT-coefficient module (W8-T style, F acting via its T-normal form) and convert back.
    mL = L_act(ONE_M, F)
    for kk in (0, i, j):
        y = mL
        for _ in range(kk):
            y = clean({jj: -(eps(cc) + gam * cc) for jj, cc in y.items()})
        conv = {}
        for jj, cc in y.items():                      # class of cc theta^jj, read in the theta'-basis module
            conv = add(conv, act(ONE_M, el(cc, jj, 0)))
        ok(conv == cols[kk], name + ": v.x^%d agrees in the independent left-coefficient module" % kk)
    return (i, bi, j, bj)

# Certificate 1: offset B = theta, tail a = theta'; t = a d_2 = x theta' + theta' gam, top b = 1, a_1 = theta'.
# s* = theta', 1 = theta' z2/y3 - z2 theta'/y3 (tau = 1, -z2); points 3, 4 (regular, outside poles).
H1 = add(el(1 / (z - 3)), el(-z2 / (z - 4)))
certificate("cert1 (offset theta, tail theta')", TH, THP, H1,
            [(3, 2, {1: 1}), (4, 2, {1: -z2, 0: 1 + z3})],   # -z2 theta' = -theta' z2 + y3 (right normal form)
            (2, 3))
ok(add(mul(mul(THP, el(z2)), el(1 / (1 + z3))), scal(-1, mul(mul(el(z2), THP), el(1 / (1 + z3))))) == ONE,
   "simplicity witness 1 = theta' z2/y3 - z2 theta'/y3")
# Certificate 2: offset 0 (window indispensable), tail a = (z1+z2) theta': a_1 = (z1+z2) theta' depends on z1,
# so two points per tau: a_1(c) = (c+z2) theta'.  Points 3,4 for tau=1 and 5,6 for tau=-z2.
H2 = add(el(1 / (z - 3)), el(1 / (z - 4)), el(-z2 / (z - 5)), el(-z2 / (z - 6)))
# (c + z2) theta' in right normal form: theta' (c + z2) - y3
cert2_pred = [(3, 2, {1: 3 + z2, 0: -(1 + z3)}), (4, 2, {1: 4 + z2, 0: -(1 + z3)}),
              (5, 2, {1: -z2 * (5 + z2), 0: (1 + z3) * (5 + 2 * z2)}), (6, 2, {1: -z2 * (6 + z2), 0: (1 + z3) * (6 + 2 * z2)})]
certificate("cert2 (offset 0, tail (z1+z2)theta')", {}, mul(el(z1 + z2), THP), H2, cert2_pred, (2, 3))
print("all %d checks passed" % NCHK)
