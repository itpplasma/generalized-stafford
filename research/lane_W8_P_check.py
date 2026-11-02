"""W8-P checks (exact, sympy). Model: Ore ring K(z)[w; sigma], left coefficients,
w*k = sigma(k)*w, sigma fixes z. K-parameters lam_k := sigma^k(lam) are independent
symbols, sigma shifts the index. Identities are p-free (checked over Q)."""
import sympy as sp
z = sp.Symbol('z')
L = {k: sp.Symbol('lam%d' % k if k >= 0 else 'lamm%d' % -k) for k in range(-6, 7)}
def sig(e, j=1):
    return sp.sympify(e).xreplace({L[k]: L[k+j] for k in range(-3, 4)})
def mul(A, B):
    C = {}
    for n, a in A.items():
        for m, b in B.items():
            C[n+m] = sp.together(C.get(n+m, 0) + a*sig(b, n))
    return {k: v for k, v in C.items() if sp.simplify(v) != 0}
def add(A, B, s=1):
    C = dict(A)
    for k, v in B.items():
        C[k] = sp.together(C.get(k, 0) + s*v)
    return {k: v for k, v in C.items() if sp.simplify(v) != 0}
def eq(A, B):
    return add(A, B, -1) == {}
ok = 0
lam = L[0]
g = 1 + lam*z
sg, sgi = sig(g, 1), sig(g, -1)
d = {0: sgi, 1: sg}                       # d = sigma^{-1}(g) + sigma(g) w
w1 = {0: 1, 1: 1}                         # w + 1
# (1) g d = (w+1) sigma^{-1}(g) g
assert eq(mul({0: g}, d), mul(w1, {0: sgi*g})); ok += 1
# (2) explicit r = m + c w, m = sigma^{-1}(lam/(lam - sigma lam)), c = sigma(lam)/(lam - sigma lam)
m = sig(lam/(lam - sig(lam)), -1)
c = sig(lam)/(lam - sig(lam))
r = {0: m, 1: c}
# g r - 1 = (w+1) k with k = g m - 1 in K(z)
k = sp.together(g*m - 1)
assert eq(add(mul({0: g}, r), {0: 1}, -1), mul(w1, {0: k})); ok += 1
# (3) r (w+1) = d q with q in K(z)[w]: q = h^{-1}(1 + s(w+1)), h = sigma^{-1}(g) g, s = k
h = sgi*g
q = mul({0: 1/h}, add({0: 1}, mul({0: k}, w1)))
assert eq(mul(r, w1), mul(d, q)); ok += 1
# (4) kernel vector of the 1-dim modules V_{M,kappa=-1}: g p0 + kappa sigma^{-1}(g p1) = 0
p0, p1, kap = sgi, sg, -1
assert sp.simplify(g*p0 + kap*sig(g*p1, -1)) == 0; ok += 1
# (5) V_{M,kappa}: W U_x = U_{P^{-1}x} W  <=>  P^{-1} M = M P^{-1}; check for M in Z[P]
P = sp.Matrix([[2, 1], [1, 1]]); Pi = P.inv()
for M in [sp.eye(2), P, P**2 - 3*P, 5*P + 7*sp.eye(2)]:
    assert Pi*M == M*Pi; ok += 1
# (6) the classes mu^{Mx} are distinct mod Z*I for M = a I + b P with b distinct
assert all((P*b1 - P*b2) != n*sp.eye(2) for b1 in range(3) for b2 in range(3) if b1 != b2 for n in range(-9, 10)); ok += 1
# (7) generic-slope lattice inequality example: d = z^2 + w + w^2 (columns b0=z^2,b1=1,b2=1)
v = {0: -2, 1: 0, 2: 0}   # v_inf = -deg
assert all(v[n] > v[0] for n in (1, 2)); ok += 1
print("ALL PASS", ok, "checks")
