"""Exact checks for lane W9-R2 (illustrations; universal claims rest on R2-nonunit-ends.md).
P = [[2,1],[1,1]], symbols mu1, mu2 generic (sympy), any p (identities are over Z).
(1) V_{M,kappa}: W U_x = U_{P^{-1}x} W for M in Z[P]  (exponent identity P^{-1}M = M P^{-1}).
(2) e(w+b) = 0 in V_{M,kappa} for b = u1+u2-3 with kappa = -(sum b_x mu^{Mx}) != 0.
(3) distinct classes: M_b = bP (b=1..5) pairwise differ mod Z I.
(4) Weierstrass division in A[[v]] truncated, commutative toy (gamma = id): h = F q + rho, rho in V.
(5) valuation table for the triangle anchors c0 + c1 w + c2 z (Theorem R2-1 hypotheses)."""
import sympy as sp
P = sp.Matrix([[2,1],[1,1]]); Pi = P.inv()
mu1, mu2 = sp.symbols('mu1 mu2', positive=True)
def mono(m): return mu1**m[0]*mu2**m[1]
ok = True
def chk(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name); ok &= bool(cond)
for (a,b) in [(0,1),(2,-3),(1,4)]:
    M = a*sp.eye(2)+b*P
    chk(f"(1) P^-1 M == M P^-1 for M={a}I+{b}P", Pi*M == M*Pi)
# (2): e u^x = e mu^{Mx}; b = u1 + u2 - 3 ; e w = e kappa
for (a,b) in [(0,1),(1,2)]:
    M = a*sp.eye(2)+b*P
    supp = {(1,0):1,(0,1):1,(0,0):-3}
    s = sum(c*mono(M*sp.Matrix(x)) for x,c in supp.items())
    kappa = -s
    chk(f"(2) e(w+b)=0, kappa={sp.simplify(kappa)} nonzero", sp.simplify(kappa+s)==0 and sp.simplify(kappa)!=0)
Ms = [k*P for k in range(1,6)]
diff_ok = all(not ((Ms[i]-Ms[j])[0,1]==0 and (Ms[i]-Ms[j])[1,0]==0 and (Ms[i]-Ms[j])[0,0]==(Ms[i]-Ms[j])[1,1]) for i in range(5) for j in range(i))
chk("(3) kP pairwise distinct mod ZI", diff_ok)
# (4) toy Weierstrass: A = Q[s, s^-1] commutative, F = phi + v*g, phi = 1 + 2 s + s^2 (len 2)
s, v = sp.symbols('s v')
phi = 1 + 2*s + 3*s**2; g = s**-1 + 5*s**3
F = phi + v*g
h = s**5 + v*s**-2 + v**2*(s**3 - 7)
N = 4  # truncate at v^N
q = 0; rho = 0; rem = sp.expand(h)
for n in range(N):
    hn = sp.expand(rem).coeff(v, n)
    # divide hn by phi in Q[s^±]: hn = phi*qn + rn, rn supported on s^0, s^1
    num = sp.expand(hn * s**10)
    qq, rr = sp.div(num, phi, s)
    # rr has degree < 2 but includes the s^10 shift; fix negative part by adjusting
    # simpler: Laurent division by reducing top and bottom degrees
    hn_ = sp.expand(hn); qn = 0
    for _ in range(60):
        terms = sp.Poly(sp.expand(hn_*s**20), s).as_dict()
        degs = sorted(k[0]-20 for k in terms)
        if not degs or (degs[0] >= 0 and degs[-1] <= 1): break
        if degs[-1] > 1:
            m = degs[-1]; c = terms[(m+20,)]; t = c/3*s**(m-2)
        else:
            m = degs[0]; c = terms[(m+20,)]; t = c*s**m
        qn += t; hn_ = sp.expand(hn_ - phi*t)
    q += qn*v**n; rho += hn_*v**n
    rem = sp.expand(rem - F*qn*v**n - hn_*v**n)
resid = sp.expand(h - F*q - rho)
low = all(sp.expand(resid).coeff(v, n) == 0 for n in range(N))
rho_ok = all(set(k[0]-20 for k in sp.Poly(sp.expand(rho.coeff(v,n)*s**20), s).as_dict()) <= {0,1} for n in range(N) if rho.coeff(v,n)!=0)
chk("(4) h - F q - rho = O(v^N), rho in span(1,s)[[v]]", low and rho_ok)
# (5) valuation table: rows b0 = c0 + c2 z, b1 = alpha^{-1}(c1); unit iff monomial (c's) or c0 c2 same monomial
cases = {
 'c1,c2 monomial, c0 general': dict(b1unit=True, b0unit=False, inf=( -1, 0), zero=(0,0), in_inf_b0_mono=True),
 'c0,c2 same monomial, c1 general': dict(b1unit=False, b0unit=True, inf=(-1,0), zero=(0,0)),
 'c1 monomial, c0,c2 general': dict(b1unit=True, b0unit=False, inf=(-1,0), zero=(0,0), in_inf_b0_mono=False),
}
def covered(c):
    (i0,i1),(z0,z1) = c['inf'], c['zero']
    for (x0,x1,mono0) in [(i0,i1,c.get('in_inf_b0_mono',False)),(z0,z1,False)]:
        if c['b1unit'] and (x1 < x0 or (x0 < x1 and mono0)): return True
        if c['b0unit'] and x0 < x1: return True
    return False
exp = {'c1,c2 monomial, c0 general':True,'c0,c2 same monomial, c1 general':True,'c1 monomial, c0,c2 general':False}
for k,c in cases.items(): chk(f"(5) {k}: covered={covered(c)}", covered(c)==exp[k])
print('ALL PASS' if ok else 'SOME FAIL')
