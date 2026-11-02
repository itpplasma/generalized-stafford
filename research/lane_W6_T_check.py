"""W6-T checker: exact arithmetic in the testbed T = S[x;delta'], S = C[theta;delta].
Supports (does not replace) the written proofs in W6-T-testbed.md.
Elements of R are dicts {(j,l): c} meaning sum c*theta^j*x^l (left C-coefficients),
c rational functions in z_1..z_K over Q. delta(z_i) = 1+z_{i+1}, eps = d/dz_1.
Run: python3 -I check_W6T.py
"""
import sympy as sp
from math import comb

K = 16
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

def clean(d):
    out = {}
    for k, v in d.items():
        v = sp.together(v)
        num, den = sp.fraction(v)
        if den.free_symbols == set():
            v = sp.expand(num) / den
        else:
            v = sp.cancel(v)
        assert Z[K - 1] not in sp.sympify(v).free_symbols, "truncation reached"
        if v != 0:
            out[k] = v
    return out

def add(*ds):
    out = {}
    for d in ds:
        for k, v in d.items():
            out[k] = out.get(k, 0) + v
    return clean(out)

def scal(c, d):  # left multiplication by c in C (or Q)
    return clean({k: c * v for k, v in d.items()})

def mul(A, B):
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

ONE = el(1)
X = el(1, 0, 1)
TH = el(1, 1, 0)
def C(c):
    return el(c)

def q(A):
    """image in M = R/xR = S: q(c theta^j x^l) = (-1)^l eps^l(c) theta^j"""
    out = {}
    for (j, l), c in A.items():
        out[(j, 0)] = out.get((j, 0), 0) + (-1) ** l * it(eps, c, l)
    return clean(out)

def sub(A, B):
    return add(A, scal(-1, B))

def comm(A, B):
    return sub(mul(A, B), mul(B, A))

def in_R0(A):
    """R_0 = {normal forms with coefficients in C_flat[z_1]}; we test the
    sufficient condition: every coefficient is a polynomial in z_1..z_K."""
    return all(sp.denom(sp.cancel(v)).free_symbols == set() for v in A.values())

# ---------------- 1. the hidden Weyl subring ----------------
y2 = 1 + z2
THP = sub(TH, mul(C(y2), X))           # theta' = theta - y_2 x
ok(comm(THP, C(z1)) == {}, "[theta',z1]=0")
ok(comm(THP, X) == {}, "[theta',x]=0")
ok(comm(X, C(z1)) == ONE, "[x,z1]=1")
for c in [z2, z3 * z2 + 1, 1 / (1 + z2 * z3), (z2 ** 2 + z3) / (1 + z2 + z3 * Z[3])]:
    ok(comm(THP, C(c)) == clean({(0, 0): delta(c)}), "[theta',c]=delta(c)")
    ok(comm(X, C(c)) == {}, "[x,c]=0 for c in C_flat")
    ok(comm(C(z1), C(c)) == {}, "[z1,c]=0")
# commuting derivations used: eps(delta(c)) = delta(eps(c))
for c in [z1 ** 3 * z2, 1 / (1 + z1 * z2), z1 / (1 - z1 + z3)]:
    ok(sp.cancel(eps(delta(c)) - delta(eps(c))) == 0, "[eps,delta]=0")

# ---------------- 2. certificates following the proof ----------------
def act(u, factors):
    """module action in M = S: q(u * f1 * f2 * ...) computed as ((u.f1).f2)...;
    exact because q is a right R-module map."""
    for f in factors:
        u = q(mul(u, f))
    return u

def kashiwara_extract(u, target_b):
    """u in M_0 (left coefficients polynomial in z1), u = sum_b s_b z1^b with s_b in
    ker delta'. Returns R-factors F with act(u, F) = s_target, and s_target.
    Step: s_b = (-1)^b/b! u_b.x^b; u_{b-1} = u_b - s_b z1^b = u_b.(1 - c_b x^b z1^b)."""
    D = max(sp.degree(v, z1) for v in u.values())
    F = []
    cur = u
    for b in range(D, target_b - 1, -1):
        cb = sp.Rational((-1) ** b, sp.factorial(b))
        sb = act(cur, [scal(cb, el(1, 0, b))])
        ok(all(eps(v) == 0 for v in sb.values()), "coefficient is delta'-constant")
        if b == target_b:
            return F + [scal(cb, el(1, 0, b))], sb
        step = sub(ONE, scal(cb, mul(el(1, 0, b), C(z1 ** b))))
        cur = act(cur, [step])
        ok(cur == {} or max(sp.degree(v, z1) for v in cur.values()) < b, "degree drops")
        F.append(step)
    raise RuntimeError

def certify(a, B, e1, e2, n, b_target, label):
    a0 = mul(C(e1), a)
    ok(in_R0(a0) and a0 != {}, label + ": e1*a in R_0, nonzero")
    r0 = mul(mul(B, X), C(e2))
    ok(in_R0(r0), label + ": B x e2 in R_0")
    t0 = mul(mul(a0, X), C(e2))
    ok(in_R0(t0) and t0 != {}, label + ": t0 = e1 a x e2 in R_0, nonzero")
    H0 = C(z1 ** n)
    f0 = add(r0, mul(H0, t0))
    H = mul(H0, C(e1))
    ok(sub(mul(mul(add(B, mul(H, a)), X), C(e2)), f0) == {}, label + ": (B+He1a)xe2 = f0")
    u = q(f0)
    ok(in_R0(u), label + ": u in M_0")
    F, s = kashiwara_extract(u, b_target)
    ok(list(s.keys()) == [(0, 0)] and s[(0, 0)].free_symbols == set() and s[(0, 0)] != 0,
       label + ": extracted coefficient is a nonzero rational")
    # V = e2 * F_1 * ... * F_k / s ; check q((B+Ha) x V) = 1 by sequential action
    y = q(mul(add(B, mul(H, a)), X))            # q((B+Ha)x)
    res = act(y, [C(e2)] + F + [C(1 / s[(0, 0)])])
    ok(res == ONE, label + ": q((B+Ha) x V) = 1, i.e. 1 - (B+Ha)xV in xR  (S certificate)")
    print("PASS", label, ": H = z1^%d*e1, V = e2*F_1*...*F_%d/(%s)" % (n, len(F), s[(0, 0)]), flush=True)

# (i) tail x, offset with a z1-pole (resists the naive delta'-closure)
# (i) tail x, offset with a z1-pole: u = q(Bxe2) + n(n-1) z1^(n-2) e2, top degree n-2+7
certify(X, mul(C(1 / (z1 - 1)), el(1, 3, 0)), 1, (z1 - 1) ** 5, 7, 10, "(i) tail x, B=(z1-1)^-1 theta^3")
# (ii) mixed tail with poles and positive x-degree, offset with poles
e = 1 + z1 * z2
a2 = add(mul(C(1 / e), el(1, 0, 2)), TH)
B2 = mul(el(1, 2, 0), C(1 / e))
certify(a2, B2, e, e ** 2, 8, 5, "(ii) a=(1+z1z2)^-1 x^2 + theta, B=theta^2 (1+z1z2)^-1")
print("all %d checks passed" % NCHK)
