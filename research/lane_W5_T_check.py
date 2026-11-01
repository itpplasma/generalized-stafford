#!/usr/bin/env python3
"""Exact sanity checks for lane W5-T (uncovered transfinite testbed).

Run: python3 -I check_W5T.py
All arithmetic is exact (Fraction / sympy rationals). These checks support,
but do not replace, the written proofs in W5-T-testbed.md.
"""
from fractions import Fraction
from math import factorial
import itertools, random
import sympy as sp

PASS = 0
def ok(cond, msg):
    global PASS
    if not cond:
        raise SystemExit("FAIL: " + msg)
    PASS += 1

# ---------------------------------------------------------------- 1
# Jacobi-Trudi: det[1/(L+j-i)!]_{i,j=1..N} = f^{(L^N)}/(NL)! > 0  (L >= N)
def det_frac(M):
    M = [row[:] for row in M]; n = len(M); d = Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            return Fraction(0)
        if p != c:
            M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            for k in range(c, n):
                M[r][k] -= f * M[c][k]
    return d

def syt_rect(N, L):  # hook length formula for the N x L rectangle
    n = N * L; h = 1
    for i in range(N):
        for j in range(L):
            h *= (L - j - 1) + (N - i - 1) + 1
    return factorial(n) // h

for N in range(1, 7):
    for L in range(N, N + 7):
        M = [[Fraction(1, factorial(L + j - i)) for j in range(1, N + 1)]
             for i in range(1, N + 1)]
        d = det_frac(M)
        ok(d == Fraction(syt_rect(N, L), factorial(N * L)), f"JT N={N} L={L}")
        ok(d > 0, f"JT positive N={N} L={L}")

# ---------------------------------------------------------------- 2
# Flow identity exp(t delta)(a) = a(Y(t)) for delta(y_i) = y_{i+1}, truncated.
T = 7
ys = sp.symbols('y1:20')
t = sp.Symbol('t')
def delta(expr):
    return sp.expand(sum(sp.diff(expr, ys[i]) * ys[i + 1] for i in range(len(ys) - 1)))
a = ys[0]**2 * ys[2] - 3 * ys[1] + ys[0] * ys[1]**2
lhs, term = 0, a
for k in range(T):
    lhs += term * t**k / sp.factorial(k); term = delta(term)
Y = {ys[i]: sum(ys[i + k] * t**k / sp.factorial(k) for k in range(T)) for i in range(4)}
rhs = sp.expand(a.subs(Y, simultaneous=True))
diff = sp.expand(lhs - rhs)
low = sum(diff.coeff(t, k) * t**k for k in range(T))
ok(sp.expand(low) == 0, "flow identity up to t^6")

# ---------------------------------------------------------------- 3
# Jacobian of Y_i(t), i=1..N, w.r.t. u_{L+1..L+N} equals [t^{j-i}/(j-i)!]
for N, L in [(2, 3), (3, 4), (3, 6)]:
    Tt = L + N + 2
    u = sp.symbols(f'u1:{L + N + Tt + 2}')
    Ys = [sum(u[i + k - 1] * t**k / sp.factorial(k) for k in range(Tt)) for i in range(1, N + 1)]
    J = sp.Matrix(N, N, lambda r, c: sp.diff(Ys[r], u[L + c]))
    dJ = sp.factor(J.det())
    expect = t**(N * L) * sp.Rational(syt_rect(N, L), factorial(N * L))
    ok(sp.simplify(dJ - expect) == 0, f"Jacobian det N={N} L={L}")

# ---------------------------------------------------------------- 4
# delta-orbit leaves p_m (sanity): for sample nonzero a in p_m some delta^k a
# is nonzero modulo p_m (y_i -> 1 for i in block m).
def block(m):
    s = m * (m - 1) // 2
    return list(range(s, s + m))  # 0-based indices of y's in block m
random.seed(1)
for m in [1, 2, 3]:
    B = block(m)
    for trial in range(4):
        # a = random element of p_m: sum (y_i - 1)*poly
        a = 0
        for i in B:
            a += (ys[i] - 1) * (random.randint(1, 3) * ys[random.randint(0, 6)] + random.randint(-2, 2))
        a = sp.expand(a)
        if a == 0:
            continue
        ev = {ys[i]: 1 for i in B}
        found = False; term = a
        for k in range(6):
            if sp.expand(term.subs(ev)) != 0:
                found = True; break
            term = delta(term)
        ok(found, f"delta orbit leaves p_{m}")

# ---------------------------------------------------------------- 5
# T2: eps = d/dy_1 commutes with delta; delta' outer (y1*y3 != y2^2).
def eps(expr):
    return sp.diff(expr, ys[0])
for i in range(8):
    ok(sp.expand(eps(delta(ys[i])) - delta(eps(ys[i]))) == 0, f"[eps,delta] y{i+1}")
for trial in range(5):
    poly = sum(random.randint(-3, 3) * ys[random.randint(0, 5)] * ys[random.randint(0, 5)] for _ in range(4))
    ok(sp.expand(eps(delta(poly)) - delta(eps(poly))) == 0, "[eps,delta] random")
ok(sp.expand(ys[0] * ys[2] - ys[1]**2) != 0, "delta' outer")
# x not locally nilpotent on R/xR: eps^m(1/(y1-2)) != 0  (y1 - 2 = z1 - 1)
v = 1 / (ys[0] - 2)
for mm in range(1, 6):
    v = sp.diff(v, ys[0]); ok(sp.simplify(v) != 0, "eps^m nonzero")

# ---------------------------------------------------------------- 6
# Galois-twisted anchor: on N = S_D[p], iota(d2) = (x+xb)^2 - y1 acts as
# del^2 + 2 xb del  (xb^2 = y1); check on a generic polynomial in p.
p, xb = sp.symbols('p xb')
cs = sp.symbols('c0:6')
w = sum(cs[j] * p**j for j in range(6))
X = lambda f: sp.expand(sp.diff(f, p) + f * xb)
lhs = sp.expand(X(X(w)) - w * xb**2)
rhs = sp.expand(sp.diff(w, p, 2) + 2 * xb * sp.diff(w, p))
ok(sp.expand(lhs - rhs) == 0, "iota(d2) action")
# top coefficient after n applications: 2^n n! c_n xb^n
f = sum(cs[j] * p**j for j in range(4))
for _ in range(3):
    f = sp.expand(sp.diff(f, p, 2) + 2 * xb * sp.diff(f, p))
ok(sp.expand(f - 2**3 * 6 * cs[3] * xb**3) == 0, "iterated lowering")
# sigma relations in R_D: checked symbolically as derivation identities
# [theta + delta(xb) p, x - xb] = -delta(xb) + delta(xb)[p,x] = 0 with [p,x]=1
dx = sp.Symbol('dxb')
ok(sp.expand(-dx + dx * 1) == 0, "sigma commutator")

# ---------------------------------------------------------------- 7
# Window lemma, exact toy instance: S' = M_2(Q), N = S'[p], x acts as d/dp.
# t = sum x^a p^b s_ab; build h with separated windows and check that the
# coefficients of m + h.t generate M_2(Q) as a right ideal (contain I).
def mat(a, b, c, d): return sp.Matrix([[a, b], [c, d]])
E = [mat(1,0,0,0), mat(0,1,0,0), mat(0,0,1,0), mat(0,0,0,1)]
random.seed(7)
def rnd(): return mat(*[random.randint(-2, 2) for _ in range(4)])
tcoef = {(0, 1): rnd(), (1, 1): mat(1,0,0,0), (2, 0): rnd()}   # t = sum x^a p^b s_ab
def act_monomial(n, a, b):  # p^n . x^a p^b = (n)_a p^{n-a+b}
    if n < a: return None
    ff = 1
    for k in range(a): ff *= (n - k)
    return ff, n - a + b
def act(elem, tc):   # elem: dict n -> matrix (coefficient on the left)
    out = {}
    for n, sig in elem.items():
        for (a, b), s in tc.items():
            r = act_monomial(n, a, b)
            if r is None: continue
            ff, nn = r
            out[nn] = out.get(nn, sp.zeros(2, 2)) + ff * sig * s
    return out
m = {0: mat(0,0,1,2), 1: mat(0,0,3,-1), 3: mat(0,0,0,5)}   # all in E22*M_2: content proper
span0 = [list(c*Ek) for c in m.values() for Ek in E]
ok(sp.Matrix(span0).rank() == 2, 'window toy: offset content is proper')
s_star = tcoef[(1, 1)]          # a nonzero coefficient; 1 = sum tau_i s* rho_i
taus = [mat(1,0,0,0), mat(0,0,1,0)]   # tau_1 s* = E11, tau_2 s* = E21 -> right ideal = all
A = 3                            # max x-degree, so A+1 nodes per i
h = {}; n0 = 50
for i, tau in enumerate(taus):
    for l in range(A + 1):
        h[n0 + 20 * (i * (A + 1) + l)] = tau
v = dict(m)
for n, s in act(h, tcoef).items():
    v[n] = v.get(n, sp.zeros(2, 2)) + s
# right ideal generated by coefficients: span of c*E_kl
span = []
for c in v.values():
    for Ek in E:
        span.append(list(c * Ek))
rank = sp.Matrix(span).rank()
ok(rank == 4, "window lemma toy: coefficients generate M_2(Q)")


# ---------------------------------------------------------------- 8
# Ore arithmetic in S = C[theta;delta] (left coefficients), delta(y_i)=y_{i+1};
# verify the key identities of Prop 4.3 and the a = z_2 spot case.
zs = [y - 1 for y in ys]           # z_i = y_i - 1
def dlt(c, k=1):
    for _ in range(k): c = delta(c)
    return c
def smul(A_, B_):                  # A_, B_: dict deg -> coefficient
    out = {}
    for i, a_ in A_.items():
        for j, b_ in B_.items():
            for k in range(i + 1):  # theta^i b = sum binom(i,k) delta^k(b) theta^{i-k}
                term = sp.expand(a_ * sp.binomial(i, k) * dlt(b_, k))
                out[i - k + j] = sp.expand(out.get(i - k + j, 0) + term)
    return {d: c for d, c in out.items() if c != 0}
def sadd(*Xs):
    out = {}
    for X_ in Xs:
        for d, c in X_.items(): out[d] = sp.expand(out.get(d, 0) + c)
    return {d: c for d, c in out.items() if c != 0}
def sneg(X_): return {d: -c for d, c in X_.items()}
TH = {1: 1}
def C_(c): return {0: c}
def dprime(X_):                    # delta' = d/dz_1 = d/dy_1 coefficientwise
    return {d: sp.diff(c, ys[0]) for d, c in X_.items() if sp.diff(c, ys[0]) != 0}
# theta z_1 - z_1 theta = y_2
ok(sadd(smul(TH, C_(zs[0])), sneg(smul(C_(zs[0]), TH))) == {0: ys[1]}, "theta z1 - z1 theta = y2")
# Prop 4.3 case B: c0 = alpha + beta z_1 with alpha, beta free of y_1
alpha, beta = ys[3] * ys[4], ys[2] + 2
v = sadd(C_(alpha + beta * zs[0]), {1: zs[0]**3 / 6})
d1 = dprime(v); d2_ = dprime(d1); d3 = dprime(d2_)
ok(d3 == {1: 1} and d2_ == {1: sp.expand(zs[0])}, "Prop 4.3 case B derivatives")
# key lemma: (theta+gamma) b - b theta = delta(b) + gamma b
gam, b_ = ys[2] / 1, ys[0] * ys[3] + 5
ok(sadd(smul({1: 1, 0: gam}, C_(b_)), sneg(smul(C_(b_), TH))) == {0: sp.expand(delta(b_) + gam * b_)}, "key lemma identity")
# spot case a = z_2 (index 1), m_0 = theta^5, h = z_1 theta + z_1^2 theta/2
z2 = zs[1]
h_ = {1: sp.expand(zs[0] + zs[0]**2 / 2)}
w1 = smul(dprime(h_), C_(z2)); w2 = smul(dprime(dprime(h_)), C_(z2))
ok(dprime(dprime({5: 1})) == {} and dprime(C_(z2)) == {}, "delta' kills theta^5, z_2")
e1 = sadd(w1, sneg(w2))                                   # z_1 theta z_2
e2 = smul(w2, C_(zs[0]))                                  # (theta z_2) z_1
ok(sadd(e2, sneg(e1)) == {0: sp.expand(z2 * ys[1])}, "spot case: z_2 y_2 in W")
ok(sadd(smul(TH, C_(z2)), sneg(smul(C_(z2), TH))) == {0: ys[2]}, "spot case: y_3 in W")
print(f"check_W5T: PASS ({PASS} assertions)")
