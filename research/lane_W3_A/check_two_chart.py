"""Exact checks for the two-chart note (wave 3, lane A).  p = 2.
Run:  python3 -I check_two_chart.py   (from this directory; uses the unmodified
copy ring_rp.py of research/lane_L4/ring_rp.py for search, and an independent
word-rewriting multiplier, copied in spirit from check_rp_certificates_independent.py,
for verification).
Checks:
 (A) the chart relations used in Section 1 (crossed-product structures R = C1*Gamma', R = C2*Gamma2);
 (B) explicit certificates 1 in c1 T + c2 T for sample nonzero c1 in K[u,v], c2 in K[z]
     (Lemma 2, comaximality; finite instances only);
 (C) control certificates of the C2-chart shape at the C1-anchor d = u+1 with H in K[z^{+-1}].
Finite computations only; the universal statements rest on the written proofs."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ring_rp import El, box, gens, solve_lambda_target_gf2, test_membership_gf2, is_lambda

# ---------- independent multiplier (normal form mu^m u^x z^l w^n), F_2 coefficients ----------
P = ((2, 1), (1, 1)); PI = ((1, -1), (-1, 2))
def mat(A, v): return (A[0][0]*v[0]+A[0][1]*v[1], A[1][0]*v[0]+A[1][1]*v[1])
def Pn(n, v):
    A = P if n >= 0 else PI
    for _ in range(abs(n)): v = mat(A, v)
    return v
def times_gen(g, kind, e):
    m, x, l, n = g
    if kind == 'w': return (m, x, l, n+e)
    if kind == 'z': return (m, x, l+e, n)
    vec = (e, 0) if kind[-1] == '1' else (0, e)
    pv = Pn(n, vec)
    if kind.startswith('mu'): return ((m[0]+pv[0], m[1]+pv[1]), x, l, n)
    return ((m[0]+l*pv[0], m[1]+l*pv[1]), (x[0]+pv[0], x[1]+pv[1]), l, n)
def gm(a, b):
    g = ((a[0], a[1]), (a[2], a[3]), a[4], a[5])
    for k, c in (('mu1', b[0]), ('mu2', b[1]), ('u1', b[2]), ('u2', b[3]), ('z', b[4]), ('w', b[5])):
        for _ in range(abs(c)): g = times_gen(g, k, 1 if c > 0 else -1)
    return (g[0][0], g[0][1], g[1][0], g[1][1], g[2], g[3])
def mul(A, B):
    C = {}
    for g in A:
        for h in B:
            k = gm(g, h); C[k] = C.get(k, 0) ^ 1
    return {k for k, v in C.items() if v}
def add(*xs):
    C = {}
    for X in xs:
        for k in X: C[k] = C.get(k, 0) ^ 1
    return {k for k, v in C.items() if v}
def M(m=(0, 0), x=(0, 0), l=0, n=0): return {(m[0], m[1], x[0], x[1], l, n)}
def S(e): return set(e.c)            # El (p=2) -> set
nA = nB = nC = 0
# ---------- (A) chart relations ----------
one = M(); u1 = M(x=(1, 0)); u2 = M(x=(0, 1)); z = M(l=1); w = M(n=1); zi = M(l=-1); wi = M(n=-1)
mu1 = M(m=(1, 0)); mu2 = M(m=(0, 1))
for xv in [(1, 0), (0, 1), (2, -1), (-3, 5)]:
    ux = M(x=xv); uxi = M(x=(-xv[0], -xv[1])); mux = M(m=(-xv[0], -xv[1]))
    assert mul(mul(ux, z), uxi) == mul(mux, z); nA += 1          # u^x z u^-x = mu^-x z
    assert mul(mul(z, ux), zi) == mul(M(m=xv), ux); nA += 1      # z u^x z^-1 = mu^x u^x
    assert mul(mul(w, ux), wi) == M(x=mat(P, xv)); nA += 1       # w u^x w^-1 = u^{Px}
    assert mul(mul(w, M(m=xv)), wi) == M(m=mat(P, xv)); nA += 1  # w mu^m w^-1 = mu^{Pm}
    for n in range(-2, 3):                                       # Gamma2 products carry no scalar
        for yv in [(1, 0), (0, 1), (1, 1)]:
            assert mul(mul(ux, M(n=n)), mul(M(x=yv), M(n=1))) == mul(M(x=xv), mul(M(x=Pn(n, yv)), M(n=n+1))); nA += 1
assert mul(w, z) == mul(z, w); nA += 1
for n in range(1, 13):   # P^n != I: Gamma' and Gamma2 act faithfully (sigma^n != id on K)
    assert Pn(n, (1, 0)) != (1, 0) or Pn(n, (0, 1)) != (0, 1); nA += 1
print('(A) chart relations:', nA, 'assertions')
# ---------- (B) comaximality certificates ----------
G = gens(2)
U, V, Z, W, MU1, MU2 = G['u'], G['v'], G['z'], G['w'], G['mu1'], G['mu2']
pairs = {'u+1 | z+1': (U+1, Z+1), 'u+1 | z^2+z+1': (U+1, Z*Z+Z+1), '1+u+v | z+1': (1+U+V, Z+1),
         '1+u+v | z^2+mu1 z+1': (1+U+V, Z*Z+MU1*Z+1), 'u+mu1 | z+mu2': (U+MU1, Z+MU2),
         'u^2 v+1 | mu2 z^2+1': (U*U*V+1, MU2*Z*Z+1)}
for name, (c1, c2) in pairs.items():
    done = False
    for B in [((-1, 1), (-1, 1), (-1, 1), (0, 0)), ((-2, 2), (-2, 2), (-2, 2), (0, 0)), ((-3, 3), (-3, 3), (-3, 3), (0, 0))]:
        bx = box(*B)
        cols = [c1*El({g: 1}, 2) for g in bx] + [c2*El({g: 1}, 2) for g in bx]
        combo = solve_lambda_target_gf2(cols)
        if combo is None: continue
        A1 = {g for i, g in enumerate(bx) if combo >> i & 1}
        A2 = {g for i, g in enumerate(bx) if combo >> (len(bx)+i) & 1}
        s = add(mul(S(c1), A1), mul(S(c2), A2))      # independent recomputation
        assert s and all(k[2] == 0 and k[3] == 0 and k[4] == 0 and k[5] == 0 for k in s)
        print('(B)', name, ': c1*X + c2*Y = nonzero element of F_2[mu^+-1] (a unit of R_P); |X|,|Y| =', len(A1), len(A2))
        nB += 1; done = True; break
    assert done, name
# ---------- (C) control certificates (T-internal, C1-anchor, H in K[z]) ----------
d = U+1
for an, a, H in [('z+v', Z+V, Z), ('z+v+1', Z+V+1, Z), ('uz+v', U*Z+V, Z)]:
    ok = False
    for B in [((-1, 1), (-1, 1), (-1, 1), (0, 0)), ((-1, 1), (-2, 2), (-2, 2), (-1, 1)), ((-2, 2), (-2, 2), (-2, 2), (-1, 1))]:
        bx = box(*B)
        ok, sol = test_membership_gf2(d, H*a, bx, bx)
        if ok: break
    assert ok
    Uc, Vc, s = sol
    lhs = add(mul(S(d), S(Uc)), mul(mul(S(H*a), S(d)), S(Vc)))
    assert lhs == S(s) and all(k[2] == 0 and k[3] == 0 and k[4] == 0 and k[5] == 0 for k in lhs) and lhs
    print('(C) d=u+1, a=%s, B=0, H=z : 1 = dU + HadV (after a unit of K); |U|,|V| =' % an, len(Uc.c), len(Vc.c))
    nC += 1
print('ALL CHECKS PASSED:', nA, 'relation assertions,', nB, 'comaximality certificates,', nC, 'control certificates')
