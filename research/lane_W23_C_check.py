#!/usr/bin/env python3
"""Exact checks for lane W23-C (docs/lane-W23-C-function-field-dichotomy.md).

Ring of Theorem 3: K = F_p(mu1, mu2), C = K[u1^+-1, u2^+-1], T = C[z^+-1; theta]
with z c = theta(c) z, theta(u_i) = mu_i u_i; alpha(u^x) = u^(Px), alpha(mu^m) =
mu^(Pm), P = [[2,1],[1,1]]; alpha' = alpha on C and alpha'(z) = lam z with
lam = 1 + mu1.  The identities below are checked in sympy over Q; they involve
only Z[mu^+-1, u^+-1, lam^-1, alpha^-1(lam)^-1] (no division by an integer),
hence they hold modulo every prime.

(1) alpha and theta commute on the generators of C.
(2) Multiplicativity on random elements of T of the coefficient formula
    alpha'(sum c_i z^i) = sum alpha(c_i) lam^i z^i, which equals
    sum alpha(c_i) (lam z)^i because theta(lam) = lam; alpha'^{-1} inverts it.
(3) The right action t.w = alpha'^{-1}(t) on T satisfies (t.w).s = (t alpha'(s)).w.
(4) Normalization identity used for (B.1'): alpha'(g) lam^{-m} has coefficients
    alpha(c_i) lam^(i-m).
(5) Orbit facts: P^b != I for 0 < |b| <= 60; the exponents P^j e1 (|j| <= 30)
    are pairwise distinct and never opposite (so 1 + mu^(P^j e1) are pairwise
    non-associate, as in L4c Lemma 6.1).
(6) The ideals I_n = (u1^n - 1, u2^n - 1) of C are alpha- and alpha^{-1}-stable
    for n = 1..4 (Groebner reduction over Q after clearing monomial units).
(7) Negative control, required to FAIL: with lam = 1 + u1, not fixed by theta,
    the coefficient formula of (2) is not multiplicative (it is not (lam z)^i).
"""
import random
import sympy as sp

mu1, mu2, u1, u2 = sp.symbols("mu1 mu2 u1 u2")
lam = 1 + mu1
fails = []
checks = 0


def check(cond, msg):
    global checks
    checks += 1
    if not cond:
        fails.append(msg)


def theta(c, k=1):
    return sp.together(c.subs({u1: mu1**k * u1, u2: mu2**k * u2}, simultaneous=True))


def alpha(c):
    return sp.together(c.subs({u1: u1**2 * u2, u2: u1 * u2,
                               mu1: mu1**2 * mu2, mu2: mu1 * mu2}, simultaneous=True))


def alpha_inv(c):
    # P^{-1} = [[1,-1],[-1,2]]: u1 -> u1 u2^{-1}, u2 -> u1^{-1} u2^2
    return sp.together(c.subs({u1: u1 / u2, u2: u2**2 / u1,
                               mu1: mu1 / mu2, mu2: mu2**2 / mu1}, simultaneous=True))


def is_zero(e):
    return sp.simplify(sp.together(e)) == 0


# elements of T (over Frac C for the checks): dict k -> coefficient, meaning sum c_k z^k
def mul(a, b):
    out = {}
    for i, ai in a.items():
        for j, bj in b.items():
            out[i + j] = out.get(i + j, 0) + ai * theta(bj, i)
    return out


def ap(a, lm=lam):  # alpha'(sum c_i z^i) = sum alpha(c_i) lm^i z^i
    return {i: alpha(c) * lm**i for i, c in a.items()}


def ap_inv(a):      # alpha'^{-1}(z) = alpha^{-1}(lam)^{-1} z
    li = alpha_inv(lam)
    return {i: alpha_inv(c) * li**(-i) for i, c in a.items()}


def eq(a, b):
    keys = set(a) | set(b)
    return all(is_zero(a.get(k, 0) - b.get(k, 0)) for k in keys)


def rand_coeff(rng):
    terms = 0
    for _ in range(2):
        e = [rng.randint(-1, 1) for _ in range(4)]
        terms += rng.randint(-3, 3) * mu1**e[0] * mu2**e[1] * u1**e[2] * u2**e[3]
    return terms + rng.randint(1, 3)


def rand_T(rng):
    return {k: rand_coeff(rng) for k in rng.sample([-1, 0, 1, 2], 2)}


# (1) alpha theta = theta alpha on generators
for g in (mu1, mu2, u1, u2):
    check(is_zero(alpha(theta(g)) - theta(alpha(g))), f"alpha theta != theta alpha on {g}")
    check(is_zero(alpha_inv(alpha(g)) - g), f"alpha^-1 alpha != id on {g}")

# (2) the coefficient formula for alpha' is multiplicative and inverted by alpha'^{-1}
rng = random.Random(23)
for _ in range(6):
    a, b = rand_T(rng), rand_T(rng)
    check(eq(ap(mul(a, b)), mul(ap(a), ap(b))), "alpha' not multiplicative")
    check(eq(ap_inv(ap(a)), a), "alpha'^{-1} alpha' != id")
    check(eq(ap(ap_inv(a)), a), "alpha' alpha'^{-1} != id")

# (3) module axiom on X' = T: (t.w).s = (t alpha'(s)).w with t.w = alpha'^{-1}(t)
for _ in range(4):
    t, s = rand_T(rng), rand_T(rng)
    check(eq(mul(ap_inv(t), s), ap_inv(mul(t, ap(s)))), "module axiom fails")

# (4) normalization: alpha'(g) * lam^{-m} = z^m + sum alpha(c_i) lam^(i-m) z^i
for m in (1, 2, 3):
    g = {i: rand_coeff(rng) for i in range(m)}
    g[m] = sp.Integer(1)
    lhs = mul(ap(g), {0: lam**(-m)})
    rhs = {i: alpha(c) * lam**(i - m) for i, c in g.items()}
    check(eq(lhs, rhs), f"normalization identity fails at m = {m}")

# (5) orbit facts for P
P = sp.Matrix([[2, 1], [1, 1]])
for b in range(1, 61):
    check(P**b != sp.eye(2) and P**(-b) != sp.eye(2), f"P^{b} = I")
e1 = sp.Matrix([1, 0])
vecs = {j: tuple(P**j * e1) for j in range(-30, 31)}
vals = list(vecs.values())
check(len(set(vals)) == len(vals), "P^j e1 not pairwise distinct")
check(all(tuple(-x for x in v) not in set(vals) for v in vals), "P^j e1 = -P^k e1 occurs")

# (6) alpha-stability of I_n = (u1^n - 1, u2^n - 1)
for n in range(1, 5):
    G = sp.groebner([u1**n - 1, u2**n - 1], u1, u2, order="lex")
    images = [u1**(2 * n) * u2**n - 1, u1**n * u2**n - 1,          # alpha
              u1**n - u2**n, u2**(2 * n) - u1**n]                    # alpha^{-1}, units cleared
    for f in images:
        check(G.reduce(sp.expand(f))[1] == 0, f"I_{n} not stable: {f}")

# (7) negative control: lam = 1 + u1 is not theta-fixed; the formula must fail
bad = 1 + u1
neg_rng = random.Random(7)
neg_failures = 0
for _ in range(6):
    a, b = rand_T(neg_rng), rand_T(neg_rng)
    if not eq(ap(mul(a, b), bad), mul(ap(a, bad), ap(b, bad))):
        neg_failures += 1
check(neg_failures > 0, "negative control (lam = 1 + u1) did not fail")
print(f"negative control: {neg_failures} of 6 products not multiplicative (expected > 0)")

print(f"{checks} checks, {len(fails)} failures")
for f in fails:
    print("FAIL:", f)
if fails:
    raise SystemExit(1)
print("PASS")
