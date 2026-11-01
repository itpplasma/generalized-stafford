"""Exact sympy checks for lane W7-P2-C2 (chart C2 of R_P).

Model: R_{C2} = K(z) * Gamma2, Gamma2 = Z^2 x|_P Z, P = [[2,1],[1,1]].
Element = dict {(x1,x2,n): f} meaning sum f(mu1,mu2,z) u^x w^n (coefficient on the LEFT).
Rules (L4 Section 2 / W3 Lemma 1): u^x z u^-x = mu^-x z, mu central in <mu,u,z>,
w u^x w^-1 = u^{Px}, w mu^m w^-1 = mu^{Pm}, w z = z w.
All identities checked are p-free (integer coefficients), so they hold over F_p(mu1,mu2).
Run: python3 check_lane_P2.py
"""
import random
import sympy as sp

mu1, mu2, z = sp.symbols('mu1 mu2 z')
P = sp.Matrix([[2, 1], [1, 1]])
Pinv = P.inv()

def matpow(n):
    return P**n if n >= 0 else Pinv**(-n)

def mupow(v):
    return mu1**int(v[0]) * mu2**int(v[1])

def sigma_n(f, n):
    """w^n f w^-n : mu^m -> mu^{P^n m} on K, z fixed."""
    M = matpow(n)
    im1 = mupow(M * sp.Matrix([1, 0]))
    im2 = mupow(M * sp.Matrix([0, 1]))
    return sp.simplify(f.subs({mu1: im1, mu2: im2}, simultaneous=True))

def conj_u(f, x):
    """u^x f u^-x : z -> mu^-x z."""
    return f.subs(z, z / mupow(x))

def mul(a, b):
    out = {}
    for (x1, x2, n), f in a.items():
        for (y1, y2, m), g in b.items():
            coeff = f * conj_u(sigma_n(g, n), (x1, x2))
            y = matpow(n) * sp.Matrix([y1, y2])
            key = (x1 + int(y[0]), x2 + int(y[1]), n + m)
            out[key] = sp.simplify(out.get(key, 0) + coeff)
    return {k: v for k, v in out.items() if sp.simplify(v) != 0}

def eq(a, b):
    keys = set(a) | set(b)
    return all(sp.simplify(sp.together(a.get(k, 0) - b.get(k, 0))) == 0 for k in keys)

def U(x1, x2): return {(x1, x2, 0): sp.Integer(1)}
def Wp(n): return {(0, 0, n): sp.Integer(1)}
def F(f): return {(0, 0, 0): sp.sympify(f)}

ok = True
def check(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name)
    ok = ok and cond

# A. associativity on random monomial-type elements and defining relations
random.seed(1)
cands = [F(1 + z), F(mu1 + z * mu2), U(1, 0), U(0, -1), U(1, 1), Wp(1), Wp(-1),
         {(1, 0, 1): mu2 + z, (0, 0, 0): sp.Integer(1)}]
for _ in range(12):
    a, b, c = (random.choice(cands) for _ in range(3))
    if not eq(mul(mul(a, b), c), mul(a, mul(b, c))):
        check('associativity', False)
        break
else:
    check('associativity (12 random triples)', True)
for x in [(1, 0), (0, 1), (2, -1)]:
    check('z u^x = mu^x u^x z, x=%s' % (x,), eq(mul(F(z), U(*x)), mul(F(mupow(x)), mul(U(*x), F(z)))))
    Px = P * sp.Matrix(x)
    check('w u^x w^-1 = u^{Px}, x=%s' % (x,), eq(mul(mul(Wp(1), U(*x)), Wp(-1)), U(int(Px[0]), int(Px[1]))))
    Pix = Pinv * sp.Matrix(x)
    check('u^x w = w u^{P^-1 x}, x=%s' % (x,), eq(mul(U(*x), Wp(1)), mul(Wp(1), U(int(Pix[0]), int(Pix[1])))))
check('w z = z w', eq(mul(Wp(1), F(z)), mul(F(z), Wp(1))))
check('w mu1 w^-1 = mu^{P e1} = mu1^2 mu2', eq(mul(mul(Wp(1), F(mu1)), Wp(-1)), F(mu1**2 * mu2)))

# B. f u^y = u^y f(mu^y z)  (right-coefficient form used for lambda_x, rho)
for y in [(1, 0), (-1, 2)]:
    f = (1 + z) / (mu1 + z)
    check('f u^y = u^y f(mu^y z), y=%s' % (y,), eq(mul(F(f), U(*y)), mul(U(*y), F(f.subs(z, mupow(y) * z)))))

# C. beta(u^x) = (1+z) alpha^-1(u^x) (1+z)^-1 = u^{P^-1 x} (1+mu^{P^-1 x} z)/(1+z)
for x in [(1, 0), (0, 1), (1, 1)]:
    lhs = mul(mul(F(1 + z), mul(mul(Wp(-1), U(*x)), Wp(1))), F(1 / (1 + z)))
    y = Pinv * sp.Matrix(x)
    yy = (int(y[0]), int(y[1]))
    rhs = mul(U(*yy), F((1 + mupow(yy) * z) / (1 + z)))
    check('beta(u^x) formula, x=%s' % (x,), eq(lhs, rhs))

# D. W(v0 u^x) = -v0 u^{P^-1x} (1+mu^{P^-1x} z) given v0 w = -v0 (1+z):
#    ring identity u^x w = w u^{P^-1x} and (1+z) u^y = u^y (1+mu^y z)
for y in [(1, -1), (-1, 2), (3, 1)]:
    check('(1+z)u^y = u^y(1+mu^y z), y=%s' % (y,), eq(mul(F(1 + z), U(*y)), mul(U(*y), F(1 + mupow(y) * z))))

# E. residue at infinity / at 0 of tau_y(rho)/rho is mu^{y deg rho} / mu^{y ord0 rho}
t = sp.symbols('t')
for rho in [1 + z, (1 + z) / (mu1 + 2 * z**3), z**2 * (1 + mu2 * z)]:
    num, den = sp.fraction(sp.together(rho))
    deg = sp.degree(num, z) - sp.degree(den, z)
    ord0 = min(sp.Poly(num, z).monoms())[0] - min(sp.Poly(den, z).monoms())[0]
    for y in [(1, 0), (2, -1)]:
        q = sp.simplify(rho.subs(z, mupow(y) * z) / rho)
        check('lim_inf tau_y(rho)/rho = mu^(y*deg), rho=%s y=%s' % (rho, y),
              sp.simplify(sp.limit(q.subs(z, 1 / t), t, 0) - mupow((deg * y[0], deg * y[1]))) == 0)
        check('lim_0 tau_y(rho)/rho = mu^(y*ord0), rho=%s y=%s' % (rho, y),
              sp.simplify(sp.limit(q, z, 0) - mupow((ord0 * y[0], ord0 * y[1]))) == 0)

# F. trace obstruction: (P^T)^k M (P^T)^-k - M has trace 0, never k c I with c != 0
M = sp.Matrix(2, 2, sp.symbols('m0:4'))
for k in (1, 2):
    check('trace((P^T)^k M (P^T)^-k - M) = 0, k=%d' % k,
          sp.simplify(((P.T)**k * M * (P.T)**(-k) - M).trace()) == 0)
check('P hyperbolic: no eigenvalue of modulus 1, char poly irreducible over Q',
      sp.Poly(P.charpoly().as_expr(), P.charpoly().gen).is_irreducible and abs(P.trace()) > 2)

# G. sharpness control: natural module L = K(z), l.(f u^x w^n) = sigma_{u^x w^n}^{-1}(l f);
#    for d = w - 1 the vector 1 is killed, so (R/dR)_{C2} has a 1-dim quotient (deg rho0 = ord0 rho0 = 0).
def act_L(l, elem):
    """right action of the crossed product on L: l.(f u^x w^n) = (u^x w^n)^{-1}-image of l f."""
    tot = 0
    for (x1, x2, n), f in elem.items():
        h = l * f
        # gamma = u^x w^n acts on L by h -> u^x w^n h w^-n u^-x = conj_u(sigma_n(h)); inverse:
        h = sigma_n(conj_u(h, (-x1, -x2)), -n)
        tot += h
    return sp.simplify(tot)
for (a, b) in [(F(z), U(1, 0)), (U(1, 1), Wp(1)), (Wp(1), F(mu1 + z)), ({(1, 0, 1): mu2 + z}, U(0, 1))]:
    l = (1 + mu1 * z) / (2 + z)
    check('L is a right module: (l.a).b = l.(ab)', sp.simplify(act_L(act_L(l, a), b) - act_L(l, mul(a, b))) == 0)
check('d = w - 1 kills 1 in L', act_L(sp.Integer(1), {(0, 0, 1): sp.Integer(1), (0, 0, 0): sp.Integer(-1)}) == 0)

print('ALL PASS' if ok else 'SOME FAILURE')
