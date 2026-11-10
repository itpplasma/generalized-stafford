#!/usr/bin/env python3
"""W18-T oracle: the derivation identities used by the b-monic dimension bound.

C0 = L (x) C0'' inside C, L = Q[z1]_(z1), C0'' the Nagata ring on the tail
blocks.  eps = d/dz1, delta(z_i) = 1 + z_{i+1}, eta = delta - (1+z2) eps.

Checked exactly on polynomials (the identities are Leibniz-local, so they
extend to the localizations by the quotient rule):
  (1) eta(z1) = 0 and eta = sum_{i>=2} (1+z_{i+1}) d/dz_i,
  (2) [eps, eta] = 0,
  (3) [d/dz_{j+1}, eta] = d/dz_j for j >= 2  (descent in the simplicity proof),
  (4) eps kills C0'' (x commutes with the tail) and eta kills L (b commutes
      with z1),
  (5) the Ore identity b c^2 = c^2 b + 2 c eta(c) + ... used for torsion
      stability, checked as operators on test functions,
  (6) the tail-derivative descent of the simplicity proof produces a
      nonzero constant from a nonzero tail polynomial.
Negative controls: [d/dz2, eta] must not equal d/dz1, and eps must not kill z1.
Finite checks support, and do not prove, the written argument.
"""
import random
import sympy as sp

NV = 12
z = sp.symbols('z1:%d' % (NV + 1))


def d(f, i):
    return sp.diff(f, z[i - 1])


def delta(f):
    return sp.expand(sum((1 + z[i]) * d(f, i) for i in range(1, NV)))


def eps(f):
    return d(f, 1)


def eta(f):
    return sp.expand(delta(f) - (1 + z[1]) * eps(f))


def eta_tail(f):
    return sp.expand(sum((1 + z[i]) * d(f, i) for i in range(2, NV)))


def rand_poly(vars_, deg=3, terms=6, seed=None):
    rng = random.Random(seed)
    f = 0
    for _ in range(terms):
        mono = 1
        for _ in range(rng.randint(0, deg)):
            mono *= rng.choice(vars_)
        f += rng.randint(-5, 5) * mono
    return sp.expand(f)


checks = []


def check(name, ok):
    checks.append((name, bool(ok)))


low = list(z[:6])            # stays far from the truncation index NV
tail = list(z[1:6])
check("eta(z1) = 0", eta(z[0]) == 0)
for s in range(3):
    f = rand_poly(low, seed=s)
    check(f"eta equals tail field (seed {s})", sp.expand(eta(f) - eta_tail(f)) == 0)
    check(f"[eps, eta] = 0 (seed {s})", sp.expand(eps(eta(f)) - eta(eps(f))) == 0)
    for j in range(2, 5):
        lhs = sp.expand(d(eta(f), j + 1) - eta(d(f, j + 1)))
        check(f"[d_{j+1}, eta] = d_{j} (seed {s})", sp.expand(lhs - d(f, j)) == 0)
g_tail = rand_poly(tail, seed=11)
g_l = rand_poly([z[0]], seed=12)
check("eps kills tail polynomial", eps(g_tail) == 0)
check("eta kills z1 polynomial", eta(g_l) == 0)

# (5) b acts on functions as eta + (multiplication), c as multiplication:
# b c^2 - c^2 b - 2 c eta(c) - (lower) on a test function phi.
c = rand_poly(tail, seed=13)
phi = rand_poly(low, seed=14)
lhs = eta(sp.expand(c**2 * phi)) - c**2 * eta(phi)
check("b c^2 = c^2 b + 2 c eta(c) as operators", sp.expand(lhs - 2 * c * eta(c) * phi) == 0)

# (6) tail-derivative descent: top-degree mixed partial of a tail polynomial.
F = sp.Poly(rand_poly(tail, deg=3, terms=5, seed=15), *tail)
mono = max(F.monoms(), key=sum)
G = F.as_expr()
for var, k in zip(tail, mono):
    G = sp.diff(G, var, k)
check("descent reaches a nonzero constant", G != 0 and sp.simplify(G).is_number)

# negative controls
f = rand_poly(low, seed=21)
neg1 = sp.expand(d(eta(f), 2) - eta(d(f, 2)) - d(f, 1)) == 0
neg2 = eps(z[0]) == 0
checks_neg = [("[d2, eta] = d1 (must fail)", neg1), ("eps kills z1 (must fail)", neg2)]

bad = [n for n, ok in checks if not ok] + [n for n, ok in checks_neg if ok]
for n, ok in checks:
    print(("PASS " if ok else "FAIL ") + n)
for n, ok in checks_neg:
    print(("FAIL " if ok else "PASS ") + n + " rejected")
print("RESULT:", "PASS" if not bad else "FAIL " + ", ".join(bad), f"({len(checks)} checks, {len(checks_neg)} controls)")
raise SystemExit(1 if bad else 0)
