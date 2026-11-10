#!/usr/bin/env python3
"""W18-T3 oracle: the substitution x -> x + gamma, theta' -> theta' + h,
fixing z1 and C_b, respects the defining relations of R_0 = A_1(S_1).

Operators act on test functions f(z1..z6): x = d/dz1, theta' = eta =
sum_{i>=2} (1+z_{i+1}) d/dz_i, elements of C act by multiplication.
gamma is a polynomial in z1 with tail coefficients, h = int_0^{z1} eta(gamma).
Checked: [x', z1] = 1, [x', c] = 0, [th', c] = eta(c), [th', z1] = 0,
[th', x'] = 0 for x' = x + gamma, th' = theta' + h, and the inverse
substitution returns x and theta'.  Negative control: th' = theta' (h = 0)
must fail [th', x'] = 0.  Finite checks only.
"""
import sympy as sp

NV = 9
z = sp.symbols('z1:%d' % (NV + 1))
z1 = z[0]
f = sp.Function('f')(*z[:6])


def eta(g):
    return sp.expand(sum((1 + z[i]) * sp.diff(g, z[i - 1]) for i in range(2, NV)))


def X(g, gamma=0):
    return sp.expand(sp.diff(g, z1) + gamma * g)


def TH(g, h=0):
    return sp.expand(eta(g) + h * g)


def comm(A, B, g):
    return sp.expand(A(B(g)) - B(A(g)))


def mul(c):
    return lambda g: sp.expand(c * g)


checks = []
gammas = [z[2] * z1**2 + z[3], (1 + z[4]) * z1**3 - z[2] * z[5] * z1]
c = z[2] * z[3] + z[4]**2
for k, gamma in enumerate(gammas):
    h = sp.integrate(eta(gamma), (z1, 0, z1))
    Xp = lambda g, gm=gamma: X(g, gm)
    THp = lambda g, hh=h: TH(g, hh)
    checks.append((f"[x',z1]=1 ({k})", sp.simplify(comm(Xp, mul(z1), f) - f) == 0))
    checks.append((f"[x',c]=0 ({k})", sp.simplify(comm(Xp, mul(c), f)) == 0))
    checks.append((f"[th',c]=eta(c) ({k})", sp.simplify(comm(THp, mul(c), f) - eta(c) * f) == 0))
    checks.append((f"[th',z1]=0 ({k})", sp.simplify(comm(THp, mul(z1), f)) == 0))
    checks.append((f"[th',x']=0 ({k})", sp.simplify(comm(THp, Xp, f)) == 0))
    checks.append((f"h in C_b[z1] ({k})", sp.Poly(h, z1).degree() >= 0 and not h.has(sp.log)))
    # inverse: x' - gamma = x and th' - h = theta' (gamma, h fixed by the substitution)
    checks.append((f"inverse ({k})", sp.simplify(Xp(f) - gamma * f - X(f)) == 0 and sp.simplify(THp(f) - h * f - TH(f)) == 0))
    neg = sp.simplify(comm(lambda g: TH(g), Xp, f)) == 0
    checks.append((f"control h=0 fails [th',x']=0 ({k})", not neg))

bad = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS " if ok else "FAIL ") + n)
print("RESULT:", "PASS" if not bad else "FAIL " + ", ".join(bad), f"({len(checks)} checks)")
raise SystemExit(1 if bad else 0)
