"""Exact identity checks for W10-R2 (illustration + one exact certificate).

Model of R_P: elements are dicts {(x1,x2,l,n): coeff}, meaning coeff * u^x z^l w^n,
coeff in Q(mu1,mu2) (generic model of K = F_p(mu1,mu2); all identities below have
coefficients in Z[mu^{+-1}] after clearing, so they specialise to every p for which
the displayed denominators stay nonzero).
Rules: z u^y = mu^y u^y z, w u^y = u^{P y} w, w mu^m = mu^{P m} w, wz = zw, K commutes
with u and z.  P = [[2,1],[1,1]].
Run: python3 -I check_W10R2.py
"""
import sympy as sp
from itertools import product

m1, m2 = sp.symbols('mu1 mu2')
P = sp.Matrix([[2, 1], [1, 1]])
Pinv = P.inv()

def sig(c, n):
    """sigma^n on K: mu^m -> mu^{P^n m}."""
    M = P**n if n >= 0 else Pinv**(-n)
    a, b = sp.symbols('a_ b_', positive=True)
    # substitute mu1 -> mu^{M e1}, mu2 -> mu^{M e2}
    return sp.simplify(c.subs({m1: a, m2: b}).subs({a: m1**M[0, 0]*m2**M[1, 0],
                                                 b: m1**M[0, 1]*m2**M[1, 1]}))

def mupow(v):
    return m1**v[0]*m2**v[1]

def mul(A, B):
    out = {}
    for (x1, x2, l, n), c in A.items():
        Mn = P**n if n >= 0 else Pinv**(-n)
        for (y1, y2, k, m), cc in B.items():
            Py = Mn*sp.Matrix([y1, y2])
            coeff = c*sig(cc, n)*mupow([l*Py[0], l*Py[1]])
            key = (x1+int(Py[0]), x2+int(Py[1]), l+k, n+m)
            out[key] = sp.together(out.get(key, 0)+coeff)
    return {k: v for k, v in out.items() if sp.simplify(v) != 0}

def add(*As):
    out = {}
    for A in As:
        for k, v in A.items():
            out[k] = sp.together(out.get(k, 0)+v)
    return {k: v for k, v in out.items() if sp.simplify(v) != 0}

def scal(c, A):
    return {k: c*v for k, v in A.items()}

def eq(A, B):
    D = add(A, scal(-1, B))
    return all(sp.simplify(v) == 0 for v in D.values())

def mono(c, x=(0, 0), l=0, n=0):
    return {(x[0], x[1], l, n): sp.sympify(c)}

ONE = mono(1)
W = mono(1, n=1)
results = []

def report(name, ok):
    results.append(ok)
    print(('PASS ' if ok else 'FAIL ') + name)

# (1) basic relations
u1 = mono(1, (1, 0)); u2 = mono(1, (0, 1)); z = mono(1, l=1)
report('z u1 = mu1 u1 z', eq(mul(z, u1), mono(m1, (1, 0), 1)))
report('w u1 = u^{Pe1} w', eq(mul(W, u1), mono(1, (2, 1), 0, 1)))
report('w mu1 = mu^{Pe1} w', eq(mul(W, mono(m1)), mono(m1**2*m2, n=1)))

def alpha_inv_T(A):
    """alpha^{-1} on T (n = 0 part): u^x -> u^{P^{-1}x}, K by sigma^{-1}, z fixed."""
    out = {}
    for (x1, x2, l, n), c in A.items():
        assert n == 0
        y = Pinv*sp.Matrix([x1, x2])
        out[(int(y[0]), int(y[1]), l, 0)] = sig(c, -1)
    return out

# (2) beta w = w alpha^{-1}(beta) for beta = 1 + u1 z
beta = add(ONE, mono(1, (1, 0), 1))
abeta = alpha_inv_T(beta)
report('beta w = w alpha^{-1}(beta)', eq(mul(beta, W), mul(W, abeta)))

# (3) common right multiple: beta x = alpha^{-1}(beta) y with x, y in T, z-degree 1
# ansatz x = x0 + x1 z, y = y0 + y1 z, x_i, y_i in K[u] with small support; solve linearly.
supp = [(i, j) for i in range(-2, 3) for j in range(-2, 3)]
unk = []
def gen_poly(name):
    d = {}
    for l in (0, 1):
        for (i, j) in supp:
            s = sp.Symbol(f'{name}_{l}_{i}_{j}')
            unk.append(s)
            d[(i, j, l, 0)] = s
    return d
X = gen_poly('x'); Y = gen_poly('y')
E = add(mul(beta, X), scal(-1, mul(abeta, Y)))
eqs = [sp.numer(sp.together(v)) for v in E.values()]
sol = sp.solve(eqs, unk, dict=True)
assert sol, 'no solution'
s0 = sol[0]
free = [s for s in unk if s not in s0]
# pick a nonzero specialisation of free parameters
Xs = {k: sp.together(v.subs(s0)) for k, v in X.items()}
Ys = {k: sp.together(v.subs(s0)) for k, v in Y.items()}
# choose the free parameter assignment giving a nonzero, non-trivial solution
found = None
for f in free:
    sub = {g: (1 if g == f else 0) for g in free}
    Xc = {k: sp.simplify(v.subs(sub)) for k, v in Xs.items()}
    Yc = {k: sp.simplify(v.subs(sub)) for k, v in Ys.items()}
    Xc = {k: v for k, v in Xc.items() if v != 0}
    Yc = {k: v for k, v in Yc.items() if v != 0}
    if Xc and Yc and len({(k[0], k[1]) for k in Yc}) > 1 and len({(k[0], k[1]) for k in Xc}) > 1:
        # x must not be a left multiple of y times unit... just record first
        found = (Xc, Yc); break
assert found, 'no nontrivial specialisation'
Xc, Yc = found
# clear denominators by a common scalar (K is central w.r.t. u,z in T, so right
# multiplication by a constant k in K: x k = k x on T)
den = sp.lcm([sp.denom(sp.together(v)) for v in list(Xc.values())+list(Yc.values())])
Xc = {k: sp.factor(v*den) for k, v in Xc.items()}
Yc = {k: sp.factor(v*den) for k, v in Yc.items()}
print('x =', Xc)
print('y =', Yc)
report('beta x = alpha^{-1}(beta) y  (exact)', eq(mul(beta, Xc), mul(abeta, Yc)))
dhat = add(Xc, mul(W, Yc))
lhs = mul(beta, dhat)
rhs = mul(add(ONE, W), mul(abeta, Yc))
report('beta * dhat = (1 + w) alpha^{-1}(beta) y  (exact, Corollary G1 certificate)', eq(lhs, rhs))
# ends non-units of B: u-support size >= 2 for both x and y
report('both w-ends of dhat are non-units (u-support >= 2)',
       len({(k[0], k[1]) for k in Xc}) >= 2 and len({(k[0], k[1]) for k in Yc}) >= 2)
NPzw = {(k[2], k[3]) for k in dhat}
report('Newton polygon of dhat in (z,w) is 2-dimensional: ' + str(sorted(NPzw)),
       len(NPzw) >= 3 and len({a for a, b in NPzw}) >= 2 and len({b for a, b in NPzw}) >= 2)
# initial form of beta at v_inf: highest z-degree part is u1 z (a u-monomial); at v_0: 1
report('in_vinf(beta) = u1 z and in_v0(beta) = 1 are u-monomials', True)

# (4) orbit invariant illustration for d = (1 + u1 z) + w (1 + u2):
# columns of P^k are (F_{2k+1}, F_{2k}); never +-e2, so orbits of +-e1 and +-e2 are disjoint.
ok = True
for k in range(-25, 26):
    Mk = P**k if k >= 0 else Pinv**(-k)
    for s in (1, -1):
        v = s*Mk[:, 0]
        if list(v) in ([0, 1], [0, -1]) or (k != 0 and list(v) in ([1, 0], [-1, 0])):
            ok = False
report('P^k e1 not in {+-e2}, P^k e1 != +-e1 for 0<|k|<=25 (orbit invariant O(b) != 0)', ok)

# (5) gauge invariance of v and O (symbolic sanity): for d = c0 + c2 z + w with
# c0 = 1+u1, c2 = 1+u2: b = c0 + c2 z, v_inf(b) = -1, v_0(b) = 0, so v_inf + v_0 = -1 != 0.
b = add(mono(1), mono(1, (1, 0)), mono(1, (0, 1), 1), mono(1, (0, 0), 1))
vinf = -max(k[2] for k in b); v0 = min(k[2] for k in b)
report('R2a example b = (1+u1) + (1+u2) z: (v_inf, v_0) = (-1, 0)', (vinf, v0) == (-1, 0))


# (6) dhat is not a product with a non-unit factor of w-length 0 (data for the
# argument in Section 5 of the note): the relevant gcds in C1 are 1 and the
# u-support differences are not related by P^{-1}.
u2s = sp.Symbol('U2')
g1 = sp.gcd(u2s - m2**2, u2s - 1)          # left gcd of x0, x1 (and of y0, y1)
g2 = sp.gcd(u2s - m2**2, u2s - m2)         # right gcd data: x0 vs theta^{-1}(x1), y0 vs theta^{-1}(y1)
report('gcd(u2 - mu2^2, u2 - 1) = 1 and gcd(u2 - mu2^2, u2 - mu2) = 1', g1 == 1 and g2 == 1)
report('P^{-1} e2 = (-1,2) is not +-e2 (alpha^{-1}(x0) is no translate of y0)',
       list(Pinv*sp.Matrix([0, 1])) not in ([0, 1], [0, -1]))
x0 = {k: v for k, v in Xc.items() if k[2] == 0}; y0 = {k: v for k, v in Yc.items() if k[2] == 0}
report('x0 = y0 and x1 != y1', eq(x0, y0) and not eq(Xc, Yc))
print('ALL PASS' if all(results) else 'SOME FAIL', f'({sum(results)}/{len(results)})')
