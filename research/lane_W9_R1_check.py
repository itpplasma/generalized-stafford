"""W9-R1 exact checks (sympy, generic model, identities are p-free; run: python3 -I check_lane_W9R1.py).
Model of R_{C2} = L2*(Z^2 x|_P Z): elements dict {(n, x): f} = sum w^n u^x f, f in L2 = K(z) on the RIGHT.
Rules: f w = w sigma^{-1}(f), u^x w = w u^{P^{-1}x}, f u^y = u^y tau_y(f), tau_y(z) = mu^y z, tau fixes K,
sigma(mu^m) = mu^{Pm}, sigma fixes z. lam_k := sigma^k(lam) are independent symbols (generic model)."""
import sympy as sp
z, mu1, mu2 = sp.symbols('z mu1 mu2')
LAM = {k: sp.Symbol('lam_%d' % k if k >= 0 else 'lam_m%d' % -k) for k in range(-8, 9)}
P = sp.Matrix([[2, 1], [1, 1]]); Pi = P.inv()
def mpow(x):  # mu^x
    return mu1**x[0] * mu2**x[1]
def sig(f, j):  # sigma^j on K, z fixed
    M = P**j
    sub = {mu1: mpow(M[:, 0]), mu2: mpow(M[:, 1])}
    sub.update({LAM[k]: LAM[k + j] for k in range(-8, 9) if -8 <= k + j <= 8})
    return sp.sympify(f).xreplace(sub)
def tau(f, x):
    return sp.sympify(f).xreplace({z: mpow(x) * z})
def key(n, x): return (n, (int(x[0]), int(x[1])))
def clean(A):
    out = {}
    for k, v in A.items():
        v = sp.cancel(sp.together(v))
        if v != 0: out[k] = v
    return out
def mul(A, B):
    C = {}
    for (n, x), f in A.items():
        for (m, xp), g in B.items():
            Pmx = (P**(-m)) * sp.Matrix(x)
            nx = (int(Pmx[0] + xp[0]), int(Pmx[1] + xp[1]))
            k = (n + m, nx)
            C[k] = C.get(k, 0) + tau(sig(f, -m), xp) * g
    return clean(C)
def add(A, B, s=1):
    C = dict(A)
    for k, v in B.items(): C[k] = C.get(k, 0) + s * v
    return clean(C)
def is_zero(A): return clean(A) == {}
# --- B = L2*Z^2 arithmetic (dict x -> f meaning sum u^x f), and the class map pi: R_{C2} -> B mod d~
def Bmul(a, b):
    return {k[1]: v for k, v in mul({(0, x): f for x, f in a.items()}, {(0, x): f for x, f in b.items()}).items()}
def Binv_unit(a):
    (x, f), = a.items()       # (u^x f)^{-1} = f^{-1} u^{-x} = u^{-x} tau_{-x}(f^{-1})
    return {(-x[0], -x[1]): sp.cancel(tau(1 / f, (-x[0], -x[1])))}
def alpha_inv(a):         # alpha^{-1}(u^x f) = u^{P^{-1}x} sigma^{-1}(f)
    out = {}
    for x, f in a.items():
        y = Pi * sp.Matrix(x); out[(int(y[0]), int(y[1]))] = sig(f, -1)
    return out
def Badd(a, b, s=1):
    c = dict(a)
    for k, v in b.items(): c[k] = c.get(k, 0) + s * v
    return {k: sp.cancel(v) for k, v in c.items() if sp.cancel(v) != 0}
def class_map(X, b):
    """For d~ = b + w (r = 1), e w = -e b; e w^n = e c_n, c_{n+1} = -b alpha^{-1}(c_n),
    e w^{-1} = -e alpha(b)^{-1}.  pi(sum w^n u^x f) = sum c_n u^x f.  X in d~ R_{C2} iff pi(X) = 0."""
    ns = [n for (n, _) in X]
    c = {0: {(0, 0): sp.Integer(1)}}
    for n in range(0, max(ns + [0])):
        c[n + 1] = {k: -v for k, v in Bmul(b, alpha_inv(c[n])).items()}
    # alpha(b)^{-1}: alpha = inverse of alpha_inv
    def alpha(a):
        out = {}
        for x, f in a.items():
            y = P * sp.Matrix(x); out[(int(y[0]), int(y[1]))] = sig(f, 1)
        return out
    for n in range(0, -min(ns + [0])):
        # e w^{-(n+1)} = e c_{-n} w^{-1};  (e beta) w^{-1} = e w^{-1} alpha(beta) = -e alpha(b)^{-1} alpha(beta)
        c[-(n + 1)] = {k: -v for k, v in Bmul(Binv_unit(alpha(b)), alpha(c[-n])).items()}
    tot = {}
    for (n, x), f in X.items():
        tot = Badd(tot, Bmul(c[n], {x: f}))
    return tot
ok = 0
def run_case(y, kap, label):
    global ok
    lam0, lamm1 = LAM[0], LAM[-1]
    g = 1 + lam0 * z
    # anchor d = kap u^y sigma^{-1}(g) + w tau_y(g)  (unit ends, (deg,ord) of both rows = (1,0): residue R1)
    d = clean({key(0, y): kap * sig(g, -1), key(1, (0, 0)): tau(g, y)})
    # d~ = d b1^{-1} = b + w with b = u^y kap sigma^{-1}(g)/tau_y(g)
    b1 = {(0, 0): tau(g, y)}
    dt = mul(d, {(0, (0, 0)): 1 / tau(g, y)})
    assert dt.get(key(1, (0, 0))) == 1; ok += 1
    b = {k[1]: v for k, v in dt.items() if k[0] == 0}
    # (1) gauge: e' = e h, h = g^{-1}:  h^{-1} b alpha^{-1}(h) = kap u^y  (b' = kap u^y)
    h = {(0, 0): 1 / g}
    bprime = Bmul(Bmul(Binv_unit(h), b), alpha_inv(h))
    assert bprime == {tuple(y): sp.cancel(kap)}, bprime; ok += 1
    # (2) zeta = tau_{-y} sigma^{-1}; zeta(g) = 1 + lam_{-1} mu^{-y} z; Bezout 1 = a g + bb zeta(g)
    my = (-y[0], -y[1])
    zg = sp.expand(tau(sig(g, -1), my))
    assert sp.expand(zg - (1 + lamm1 * mpow(my) * z)) == 0; ok += 1
    bb = lam0 / (lam0 - lamm1 * mpow(my)); a = 1 - bb
    assert sp.cancel(a * g + bb * zg - 1) == 0; ok += 1
    # (3) the integral vector r = a - w u^{-y} kap^{-1} bb  in R (coefficients in K)
    r = clean({key(0, (0, 0)): a, key(1, my): -bb / kap})
    # class(r) = e' = e g^{-1}:  r g - 1 in d R_{C2}
    X1 = add(mul(r, {(0, (0, 0)): g}), {(0, (0, 0)): 1}, -1)
    assert class_map(X1, b) == {}, label; ok += 1
    # r (w + kap u^y) in d R_{C2}  (so psi: R/(w+kap u^y)R -> D/tau2 D, 1 |-> class r, is well defined)
    f = clean({key(1, (0, 0)): 1, key(0, y): kap})
    X2 = mul(r, f)
    assert class_map(X2, b) == {}, label; ok += 1
    # control: r alone is NOT in dR_{C2}
    assert class_map(r, b) != {}; ok += 1
    print(label, "PASS")
run_case((0, 0), sp.Integer(1), "y=0, kappa=1 (d_lambda of W8-P)")
run_case((1, 0), mu1, "y=(1,0), kappa=mu1")
run_case((-1, 2), 1 + mu2, "y=(-1,2), kappa=1+mu2")
# (4) 1+z+zw+w^2 in characteristic 2: = (w+1)(w+1+z)  (w commutes with F_p(z)); in char 0 the
#     difference w^2+zw+1+z - (w+1)(w+1+z) = -2w(?) check symbolic and mod 2
W = sp.Symbol('W')
diff = sp.expand(W**2 + z*W + 1 + z - (W + 1) * (W + 1 + z))
assert sp.Poly(diff, W, z).trunc(2).is_zero; ok += 1
# (5) norm of theta (root of W^2+zW+1+z) over F_p(z) is 1+z: odd order at the sigma-fixed prime (1+z)
assert sp.expand(sp.Poly(W**2 + z*W + 1 + z, W).all_coeffs()[-1] - (1 + z)) == 0; ok += 1
# (6) companion matrix of W on E = S_w/(w^2 + w z + 1 + z) in basis (1, w): det = 1 + z
C = sp.Matrix([[0, -(1 + z)], [1, -z]]); assert sp.expand(C.det() - (1 + z)) == 0; ok += 1
# (7) z^2 - 4z - 4 (discriminant of W^2 + zW + 1 + z) is not a square in F_p(z) for odd p:
#     a monic quadratic is a square iff its discriminant 16 + 16 = 32 vanishes mod p
for p in [3, 5, 7, 11, 13, 17, 19, 23]:
    assert sp.Poly(z**2 - 4*z - 4, z, modulus=p).sqf_part().degree() == 2; ok += 1
print("ALL PASS", ok, "checks")
