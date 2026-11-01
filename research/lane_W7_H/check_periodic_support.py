"""Sanity check (exact arithmetic, illustration only, NOT a proof) for the
support-boundedness lemma of periodic-rank2.md, Section 3.

Laurent polynomials over K = QQ(mu1,mu2) (char 0 stand-in for F_p(mu1,mu2);
supports and the identities checked do not depend on the characteristic for
these examples) are dicts {(a,b): coeff}.  P = [[2,1],[1,1]] (as in L4).
theta(u^x) = mu^x u^x, alpha(mu^m u^x) = mu^{Pm} u^{Px}.
Run: python3 -I check_periodic_support.py
"""
import sympy as sp
mu1, mu2 = sp.symbols('mu1 mu2')
P = sp.Matrix([[2, 1], [1, 1]])

def mono(m):  # mu^m
    return mu1**m[0] * mu2**m[1]

def padd(f, g):
    h = dict(f)
    for k, v in g.items():
        h[k] = sp.simplify(h.get(k, 0) + v)
        if h[k] == 0: del h[k]
    return h

def pmul(f, g):
    h = {}
    for k1, v1 in f.items():
        for k2, v2 in g.items():
            k = (k1[0]+k2[0], k1[1]+k2[1])
            h[k] = h.get(k, 0) + v1*v2
    return {k: sp.simplify(v) for k, v in h.items() if sp.simplify(v) != 0}

def theta(f, j=1):
    return {k: sp.simplify(v*mono((j*k[0], j*k[1]))) for k, v in f.items()}

def sigma(c):
    return sp.simplify(c.subs({mu1: sp.Symbol('a'), mu2: sp.Symbol('b')}, simultaneous=True)
                       .subs({sp.Symbol('a'): mu1**P[0,0]*mu2**P[1,0],
                              sp.Symbol('b'): mu1**P[0,1]*mu2**P[1,1]}, simultaneous=True))

def alpha(f):
    out = {}
    for k, v in f.items():
        x = P*sp.Matrix(k)
        out[(int(x[0]), int(x[1]))] = sigma(v)
    return out

def mmul(X, Y):
    n = len(X)
    return [[ {} if False else
              (lambda acc: acc)( __import__('functools').reduce(padd, [pmul(X[i][t], Y[t][j]) for t in range(n)], {}))
              for j in range(n)] for i in range(n)]

def mmap(fn, X): return [[fn(e) for e in row] for row in X]

def supp(X): return set(k for row in X for e in row for k in e)

ONE = {(0, 0): sp.Integer(1)}
ZERO = {}
u1 = {(1, 0): sp.Integer(1)}

def width(S, l):
    vals = [l[0]*x + l[1]*y for (x, y) in S]
    return max(vals) - min(vals)

ev = P.T.eigenvects()
lp = [float(v) for v in ev[1][2][0]] if abs(float(ev[1][0])) > 1 else [float(v) for v in ev[0][2][0]]
lm = [float(v) for v in ev[0][2][0]] if abs(float(ev[1][0])) > 1 else [float(v) for v in ev[1][2][0]]
lam_p = max(abs(float(e[0])) for e in ev); lam_m = min(abs(float(e[0])) for e in ev)

# Example 1: gauge transform of the constant module C = [[0,1],[1,1]] over F_p,
# G = [[1,u1],[0,1]].  A = G^-1 C theta^-1(G), B = G^-1 alpha(G) (psi(e)=e on the constant form).
C = [[ZERO, ONE], [ONE, ONE]]
G = [[ONE, u1], [ZERO, ONE]]
Gi = [[ONE, {(1, 0): sp.Integer(-1)}], [ZERO, ONE]]
A = mmul(mmul(Gi, C), mmap(lambda e: theta(e, -1), G))
B = mmul(Gi, mmap(alpha, G))
Bi = mmul(mmap(alpha, Gi), G)
assert mmul(B, Bi) == [[ONE, ZERO], [ZERO, ONE]]
cp = width(supp(B), lp) + width(supp(Bi), lp); cm = width(supp(B), lm) + width(supp(Bi), lm)
Wp, Wm = cp/(lam_p-1), cm/(1-lam_m)
Ak = [[ONE, ZERO], [ZERO, ONE]]
ok = True
for k in range(1, 7):
    Ak = mmul(Ak, mmap(lambda e: theta(e, -(k-1)), A))
    lhs = mmul(B, mmap(alpha, Ak)); rhs = mmul(Ak, mmap(lambda e: theta(e, -k), B))
    assert all(sp.simplify(sp.Add(*[v for v in padd(lhs[i][j], {kk: -vv for kk, vv in rhs[i][j].items()}).values()])) == 0
               and padd(lhs[i][j], {kk: -vv for kk, vv in rhs[i][j].items()}) == {} for i in range(2) for j in range(2))
    S = supp(Ak)
    inside = all(abs(lp[0]*x+lp[1]*y) <= Wp+1e-9 and abs(lm[0]*x+lm[1]*y) <= Wm+1e-9 for (x, y) in S)
    ok &= inside
    print(f"ex1 k={k}: identity B alpha(A_k) = A_k theta^-k(B) OK; supp(A_k)={sorted(S)}; inside Omega: {inside}")
print("Example 1 (periodic): all supports inside Omega:", ok)

# Example 2: A = [[0,1],[1,u1]] (det -1 in K^x); supports of A_k grow linearly,
# consistent with the lemma's prediction that this module is NOT periodic.
A2 = [[ZERO, ONE], [ONE, u1]]
Ak = [[ONE, ZERO], [ZERO, ONE]]
for k in range(1, 7):
    Ak = mmul(Ak, mmap(lambda e: theta(e, -(k-1)), A2))
    print(f"ex2 k={k}: supp(A_k) = {sorted(supp(Ak))}")
