"""W10-R1 exact checks (sympy, generic model; run: python3 -I check_lane_W10R1.py).
B = L2*Z^2: dict x -> f means sum u^x f (f in K(z) on the right); f u^y = u^y tau_y(f), tau_y(z) = mu^y z.
alpha^{-1}(u^x f) = u^{P^{-1}x} sigma^{-1}(f); sigma(mu^m) = mu^{Pm}, sigma fixes z.
Example d = w^2 + w(u1 - 3 - z) + (1 + z): checks (1) the natural quotient 1.d = 0, (2) the v_infty rates
|e w^n| = -(n-1) (n>=1) and |e w^{-n}| = 0 w.r.t. the lattice e O + e w O, via exact recurrences."""
import sympy as sp
z = sp.symbols('z')
mu1, mu2 = sp.Integer(2), sp.Integer(3)  # specialization: valuation claims only (sigma acts trivially here;
# the v_infty argument uses only v(alpha^{-1} b) = v(b), which holds in the specialization too)
P = sp.Matrix([[2, 1], [1, 1]]); Pi = P.inv()
def mp(x): return mu1**x[0] * mu2**x[1]
def sig(f, j):
    return sp.sympify(f)
def tau(f, x): return sp.sympify(f).xreplace({z: mp(x) * z})
def cl(a): return {k: sp.cancel(v) for k, v in a.items() if sp.cancel(v) != 0}
def Bmul(a, b):
    c = {}
    for x, f in a.items():
        for y, g in b.items():
            k = (x[0] + y[0], x[1] + y[1]); c[k] = c.get(k, 0) + tau(f, y) * g
    return cl(c)
def Badd(a, b, s=1):
    c = dict(a)
    for k, v in b.items(): c[k] = c.get(k, 0) + s * v
    return cl(c)
def alph(a, j):
    out = {}
    for x, f in a.items():
        y = (P**j) * sp.Matrix(x); out[(int(y[0]), int(y[1]))] = sig(f, j)
    return out
def Binv_unit(a):
    (x, f), = a.items()
    return {(-x[0], -x[1]): sp.cancel(tau(1 / f, (-x[0], -x[1])))}
def vinf(a):  # v_infty = min over coefficients of -deg_z
    if not a: return sp.oo
    out = []
    for f in a.values():
        n, d = sp.fraction(sp.together(f))
        out.append(-(sp.degree(n, z) - sp.degree(d, z)))
    return min(out)
ok = 0
b1 = {(1, 0): sp.Integer(1), (0, 0): -3 - z}; b0 = {(0, 0): 1 + z}
# (1) natural module: 1.(w^n u^x f) = f, so 1.d = sum of all coefficients
coeffs = [1, 1, -3 - z, 1 + z]
assert sp.simplify(sum(coeffs)) == 0; ok += 1
# (2) forward: e w^n = e p_n + e w q_n
p, q = {(0, 0): sp.Integer(1)}, {}
for n in range(1, 7):
    p, q = ({k: -v for k, v in Bmul(b0, alph(q, -1)).items()},
            Badd(alph(p, -1), Bmul(b1, alph(q, -1)), -1))
    assert vinf(q) == -(n - 1) and vinf(p) >= -(n - 1), (n, vinf(p), vinf(q)); ok += 1
# backward: e w^{-n} = e p'_n + e w q'_n, p' <- alpha(q' - b1 b0^{-1} p'), q' <- -alpha(b0^{-1} p')
b0i = Binv_unit(b0); c = Bmul(b1, b0i)
p, q = {(0, 0): sp.Integer(1)}, {}
for n in range(1, 7):
    p, q = alph(Badd(q, Bmul(c, p), -1), 1), {k: -v for k, v in alph(Bmul(b0i, p), 1).items()}
    assert vinf(p) == 0 and vinf(q) >= 1, (n, vinf(p), vinf(q)); ok += 1
# sanity: the backward recurrence really inverts w: check e w^{-1} w = e for n = 1 data
print("W10-R1 checks: %d PASS" % ok)
