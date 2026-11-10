#!/usr/bin/env python3
"""W18-T4 oracle: closed shifts of x in T.

Operator model on test functions f(z1..z6): x = d/dz1, theta' acts as
eta = sum_{i>=2} (1+z_{i+1}) d/dz_i, elements of C by multiplication.
Checked exactly:
 (1) for gamma_der = c * F'(z1) with c in the tail ring and F in Q[z1]_(z1),
     h = eta(c) * F satisfies d h/dz1 = eta(gamma_der), and the substitution
     x -> x + gamma, theta' -> theta' + h respects [x', c] = eps(c),
     [th', c] = eta(c), [th', x'] = 0 for a mixed-denominator test c;
 (2) the decomposition of gamma = z2/(1-z1)^2 + z3/(z1+2) + z4 z1^3 into an
     exact part and a residue part with (H_res);
 (3) negative control: for the residue part z3/(z1+2), eta(gamma) has no
     rational z1-antiderivative (sympy returns a logarithm).
Finite checks only.
"""
import sympy as sp

NV = 9
z = sp.symbols('z1:%d' % (NV + 1))
z1 = z[0]
f = sp.Function('f')(*z[:6])


def eta(g):
    return sp.expand(sum((1 + z[i]) * sp.diff(g, z[i - 1]) for i in range(2, NV)))


def comm(A, B, g):
    return sp.simplify(A(B(g)) - B(A(g)))


checks = []
tests = [(z[1] * z[2], 1 / (1 - z1)), (z[3] + z[4]**2, z1**2 / (1 + z1)), (z[2], sp.Rational(1, 3) * z1**4)]
cmix = z[1] / (1 + z1 * z[2])                     # a mixed denominator in E
for k, (c, F) in enumerate(tests):
    gder = sp.simplify(c * sp.diff(F, z1))
    h = sp.simplify(eta(c) * F)
    checks.append((f"dh/dz1 = eta(gamma_der) ({k})", sp.simplify(sp.diff(h, z1) - eta(gder)) == 0))
    Xp = lambda g, gm=gder: sp.diff(g, z1) + gm * g
    THp = lambda g, hh=h: eta(g) + hh * g
    mul = lambda cc: (lambda g: cc * g)
    checks.append((f"[x',c] = eps(c) ({k})", sp.simplify(comm(Xp, mul(cmix), f) - sp.diff(cmix, z1) * f) == 0))
    checks.append((f"[th',c] = eta(c) ({k})", sp.simplify(comm(THp, mul(cmix), f) - eta(cmix) * f) == 0))
    checks.append((f"[th',x'] = 0 ({k})", sp.simplify(comm(THp, Xp, f)) == 0))

gamma = z[1] / (1 - z1)**2 + z[2] / (z1 + 2) + z[3] * z1**3
gder = z[1] / (1 - z1)**2 + z[3] * z1**3          # = z2*(1/(1-z1))' + z4*(z1^4/4)'
gres = z[2] / (z1 + 2)
checks.append(("decomposition", sp.simplify(gamma - gder - gres) == 0))
checks.append(("exact part is a z1-derivative over the tail", sp.simplify(
    gder - sp.diff(z[1] / (1 - z1) + z[3] * z1**4 / 4, z1)) == 0))
anti = sp.integrate(eta(gres), z1)
checks.append(("control: residue part has a log antiderivative", anti.has(sp.log)))

bad = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS " if ok else "FAIL ") + n)
print("RESULT:", "PASS" if not bad else "FAIL " + ", ".join(bad), f"({len(checks)} checks)")
raise SystemExit(1 if bad else 0)
