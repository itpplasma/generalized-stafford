"""W8-T checker (exact sympy).  Supports, does not replace, W8-T-harder-testbed.md.
T = S[x;delta'], S = C[theta;delta], delta(z_i) = 1+z_{i+1}, delta' = eps = d/dz_1 on C,
delta'(theta) = 0.  Ring arithmetic in T copied from wave6/T/check_W6T.py (W6-T).
Run: python3 -I check_W8T.py
"""
import sympy as sp
from math import comb

K = 10
Z = sp.symbols('z1:%d' % (K + 1))
z1, z2, z3 = Z[0], Z[1], Z[2]
NCHK = 0
def ok(cond, msg):
    global NCHK
    assert cond, msg
    NCHK += 1

def delta(c):
    c = sp.sympify(c)
    return sp.together(sum(sp.diff(c, Z[i]) * (1 + Z[i + 1]) for i in range(K - 1)))
def eps(c):
    return sp.together(sp.diff(sp.sympify(c), z1))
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
def scal(c, d):
    return clean({k: c * v for k, v in d.items()})
def mul(A, B):  # elements of T: {(j,l): c} = sum c theta^j x^l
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
def Cc(c):
    return el(c)

# ---------------- Part 1: obstructions to delta' = g d/dz_1 ----------------
# (1a) [g eps, delta](c) = -delta(g) eps(c) on C (so commuting forces delta(g) = 0)
for g in [z1, z2, 1 + z1 * z3, z1 ** 2 + z2]:
    for c in [z1 ** 2 * z2, 1 / (1 + z1 * z2), z1 * z3 + z2]:
        lhs = g * eps(delta(c)) - delta(g * eps(c))
        ok(sp.cancel(lhs + delta(g) * eps(c)) == 0, "[g eps, delta] = -delta(g) eps")
# (1b) in T: [theta, g x] = delta(g) x, hence the subring <C, theta, g x> contains delta^k(g) x
for g in [z1, z2 * z1, 1 + z1 ** 2]:
    ok(comm(TH, mul(Cc(g), X)) == clean({(0, 1): delta(g)}), "[theta, g x] = delta(g) x")
# explicit unit-ideal witness for g = z1: delta(z1) - z1*? : 1 = delta(z1) - z2 ... with z2 = delta(z1)-1
# 1 = 1*delta(z1) - (delta(z1) - 1); delta(z1) - 1 = z2 is not a multiple of g; use delta^k:
# ideal (z1, 1+z2, 1+z3) contains 1+z2 which is a unit of C: x = (1+z2)^{-1} * (delta(z1) x)
ok(simp(delta(z1) - (1 + z2)) == 0, "delta(z1) = 1+z2, a unit of C, so x = (1+z2)^-1 [theta, z1 x]")
ok(mul(Cc(1 / (1 + z2)), comm(TH, mul(Cc(z1), X))) == X, "x in <C, theta, z1 x>")

# ---------------- Part 2: Euler-window certificate at d = x + z2/(z1-1) ----------------
w = z1 - 1
c_d = z2 / w
D = add(X, Cc(c_d))                     # anchor d
beta = 1 + z2                           # beta' = 1 + z2 in C_flat
THP = sub(TH, mul(Cc(1 + z2), X))       # theta' = theta - y_2 x  (W6-T)
E_ = mul(Cc(w), X)                      # Euler element e = w x
ok(mul(D, Cc(w)) == add(E_, Cc(beta)), "d w = w x + 1 + z2 = e + beta'")
ok(comm(X, Cc(w)) == ONE, "[x, w] = 1")
ok(comm(THP, Cc(w)) == {} and comm(THP, X) == {}, "theta' commutes with w and x")
ok(comm(Cc(beta), X) == {} and comm(THP, Cc(beta)) == clean({(0, 0): delta(beta)}),
   "beta' commutes with x; [theta', beta'] = delta(beta')")

# module M_d = T/dT = S (left C-coefficients {j: c}); actions computed exactly
def rC(m, g):     # m * g, g in C
    out = {}
    for j, c in m.items():
        for k in range(j + 1):
            dd = it(delta, g, k)
            if dd == 0:
                break
            out[j - k] = out.get(j - k, 0) + c * comb(j, k) * dd
    return clean(out)
def rTH(m):
    return clean({j + 1: c for j, c in m.items()})
def rX(m):        # m . x = -(delta'(m) + c_d m) mod dT   (delta' coefficientwise eps)
    return clean({j: -(eps(c) + c_d * c) for j, c in m.items()})
def madd(*ms):
    out = {}
    for m in ms:
        for k, v in m.items():
            out[k] = out.get(k, 0) + v
    return clean(out)
def msc(q, m):
    return clean({k: q * v for k, v in m.items()})
def act_T(m, A):  # m . A for A in T normal form sum c theta^j x^l: sum ((m c) theta^j) x^l
    res = {}
    for (j, l), c in A.items():
        y = rC(m, c)
        for _ in range(j):
            y = rTH(y)
        for _ in range(l):
            y = rX(y)
        res = madd(res, y)
    return res
# sanity: q_d(d) = 0 and q_d(d r) = 0 for sample r
ok(act_T({0: 1}, D) == {}, "1.d = 0")
for r in [TH, mul(TH, X), Cc(z1 * z2), mul(Cc(1 / (1 + z1)), mul(TH, TH))]:
    ok(act_T({0: 1}, mul(D, r)) == {}, "q_d(d r) = 0")
# consistency: sequential action equals action of the product
for A, B in [(TH, X), (X, Cc(z1 ** 2)), (THP, mul(Cc(w), X))]:
    ok(act_T(act_T({0: 1}, A), B) == act_T({0: 1}, mul(A, B)), "action is a right module action")

def rTHP(m):      # m . theta'
    return madd(rTH(m), msc(-1, rX(rC(m, 1 + z2))))
def rOmega(m):    # m . (-e - beta')  = -(m.w).x - m.beta'
    return madd(msc(-1, rX(rC(m, w))), msc(-1, rC(m, beta)))

# data: tail a = theta' x, offset B = theta   (both in R_0, so e_1 = 1, e_2 = w)
# t e_2 = theta' x d' with d' = d w ; window: t_{-1,2} = theta', t_{-1,1} = theta' beta', s* = theta'
gam = 1 + z3                              # delta(z2), a unit of C_flat
# 1 = theta' z2 gam^-1 - z2 theta' gam^-1  (simplicity witness for s* = theta')
lhs = sub(mul(mul(THP, Cc(z2)), Cc(1 / gam)), mul(mul(Cc(z2), THP), Cc(1 / gam)))
ok(lhs == ONE, "1 = tau_1 s* rho_1 + tau_2 s* rho_2")
taus = [ONE, Cc(-z2)]
rhos = [z2 / gam, 1 / gam]
Bdeg = 2
nodes = {0: [2, 3, 4], 1: [5, 6, 7]}     # N_{il}; occupied slots N-1 = 1..6, offset slots {0,-1}
H = {}
for i in (0, 1):
    for N in nodes[i]:
        H = add(H, mul(Cc(w ** N), taus[i]))
a_tail = mul(THP, X)
F = add(mul(TH, D), mul(H, mul(a_tail, D)))      # (B + H a) d
u = act_T({0: 1}, F)
u = rC(u, w)                                      # times e_2 = w
# slot projectors: slot n of M' = class of w^n S_1; Omega acts on slot n as n + ad_beta'
slots = [-1, 0, 1, 2, 3, 4, 5, 6]
Dnil = 1                                           # ad_beta'^2 kills every slot component here
Xs = sp.symbols('X')
def projector(n0):
    # p = 1 mod (X-n0)^2, p = 0 mod (X-n)^2 for other slots (Hermite / CRT in Q[X])
    others = sp.prod([(Xs - n) ** (Dnil + 1) for n in slots if n != n0])
    # p = others * r with r of degree <= Dnil chosen so that p = 1 mod (X-n0)^(Dnil+1)
    r = sp.symbols('r0:%d' % (Dnil + 1))
    rr = sum(r[k] * (Xs - n0) ** k for k in range(Dnil + 1))
    p = sp.expand(others * rr)
    eqs = [sp.diff(p, Xs, k).subs(Xs, n0) - (1 if k == 0 else 0) for k in range(Dnil + 1)]
    sol = sp.solve(eqs, r)
    return sp.Poly(sp.expand(p.subs(sol)), Xs)
def apply_poly(m, P):
    res = {}
    cur = m
    coeffs = list(reversed(P.all_coeffs()))
    for k, q in enumerate(coeffs):
        if q != 0:
            res = madd(res, msc(q, cur))
        if k < len(coeffs) - 1:
            cur = rOmega(cur)
    return res
total = {}
for i in (0, 1):
    Ns = nodes[i]
    for l, N in enumerate(Ns):
        n = N - 1
        lag = sp.prod([sp.Rational(1, N - M) for M in Ns if M != N])   # leading coeff weight
        comp = apply_poly(u, projector(n))                # e_n * component
        comp = rC(comp, 1 / w ** n)                       # shift slot n -> slot 0
        comp = rC(comp, rhos[i])                          # times rho_i  (S_1 element in C_flat)
        total = madd(total, msc(lag * (-1) ** Bdeg, comp))
ok(total == {0: 1}, "q_d((B + H a) d V) = 1 with V = w * sum(...): S certificate at d = x + z2/(z1-1)")
print("PASS Euler-window S certificate at d = x + z2/(z1-1), tail theta' x, offset theta; H =",
      "sum (z1-1)^N tau_i over N in", nodes)
print("all %d checks passed" % NCHK)
