"""Exact spot checks for lane W22-C (docs/lane-W22-C-covering-subrings.md).

Ring B = K[z^(+-1/p^inf)][u, u^-1; phi], c u = u phi(c), phi(c) = c^p, here with
coefficients in a finite field F_q, q = p^m (exact arithmetic).  Elements of B are
dicts {n: O-element}, O-elements are dicts {Fraction gamma: F_q element}.
The checks are evidence for the identities used in the note; the proofs are in the note.
"""
from fractions import Fraction as Fr
from itertools import product
import random

P = 3          # characteristic
M = 2          # F_q = F_9 = F_3[i]/(i^2 + 1)
MOD = (1, 0, 1)  # i^2 + 1, coefficients low to high


def fq(a=0, b=0):
    return (a % P, b % P)


def fadd(x, y):
    return tuple((a + b) % P for a, b in zip(x, y))


def fneg(x):
    return tuple((-a) % P for a in x)


def fmul(x, y):
    a0, a1 = x
    b0, b1 = y
    # (a0 + a1 i)(b0 + b1 i), i^2 = -1
    return ((a0 * b0 - a1 * b1) % P, (a0 * b1 + a1 * b0) % P)


def fpow(x, e):
    r = fq(1)
    for _ in range(e):
        r = fmul(r, x)
    return r


def frob(x, k):
    """x^(p^k) for k in Z; Frobenius has order M on F_q."""
    return fpow(x, P ** (k % M))


ZERO, ONE = fq(0), fq(1)


def clean(d):
    return {k: v for k, v in d.items() if v and v != ZERO}


def o_add(f, g):
    h = dict(f)
    for k, v in g.items():
        h[k] = fadd(h.get(k, ZERO), v)
    return clean(h)


def o_mul(f, g):
    h = {}
    for a, x in f.items():
        for b, y in g.items():
            h[a + b] = fadd(h.get(a + b, ZERO), fmul(x, y))
    return clean(h)


def o_phi(f, k):
    return {g * Fr(P) ** k: frob(x, k) for g, x in f.items()}


def o_ev1(f):
    s = ZERO
    for x in f.values():
        s = fadd(s, x)
    return s


def b_add(r, s):
    h = dict(r)
    for n, c in s.items():
        h[n] = o_add(h.get(n, {}), c)
    return {n: c for n, c in h.items() if c}


def b_neg(r):
    return {n: {g: fneg(x) for g, x in c.items()} for n, c in r.items()}


def b_mul(r, s):
    h = {}
    for n, c in r.items():
        for m, d in s.items():
            h[n + m] = o_add(h.get(n + m, {}), o_mul(o_phi(c, m), d))
    return {n: c for n, c in h.items() if c}


def b_scal(lam, r):
    return {n: {g: fmul(lam, x) for g, x in c.items()} for n, c in r.items() if c}


def comm(r, s):
    return b_add(b_mul(r, s), b_neg(b_mul(s, r)))


def rho1(r):
    return {n: o_ev1(c) for n, c in r.items() if o_ev1(c) != ZERO}


one = {0: {Fr(0): ONE}}
u = {1: {Fr(0): ONE}}
uinv = {-1: {Fr(0): ONE}}
z = {0: {Fr(1): ONE}}
t = b_add(u, b_neg(z))


def bpow(r, e):
    out = one
    for _ in range(e):
        out = b_mul(out, r)
    return out


def rand_elem(rng, degs=(-1, 0, 1, 2), dens=(1, 2, 3)):
    r = {}
    for n in degs:
        c = {}
        for _ in range(2):
            g = Fr(rng.randint(-4, 6), rng.choice(dens))
            c[g] = fq(rng.randrange(P), rng.randrange(P))
        r = b_add(r, {n: clean(c)})
    return r


checks = 0


def ok(cond, msg):
    global checks
    assert cond, msg
    checks += 1


# 1. Commutator certificate: rho_1(h_m(t)) = u^m - 1 is central in F_q[u^±;phi],
#    so [h_m(t), r] lies in m_1 B; it is nonzero for r outside F_p[t].
h = b_add(bpow(b_add(t, one), M), b_neg(one))       # h_m(t) = (t+1)^m - 1
ok(rho1(h) == rho1(b_add(bpow(u, M), b_neg(one))), "rho_1(h_m(t)) = u^m - 1")
rng = random.Random(1)
for _ in range(40):
    r = rand_elem(rng)
    c = comm(h, r)
    ok(rho1(c) == {}, "[h_m(t), r] in m_1 B")
    ok(c != {}, "[h_m(t), r] != 0 for random r")
lam = fq(0, 1)                                      # i in F_9 \ F_3
ok(comm(h, {0: {Fr(0): lam}}) != {}, "[h_m(t), lambda] != 0")

# 2. Centralizer leading-coefficient step: for s = t^n the u^(N+n-1)-equation has
#    right side lambda phi^N(s_{n-1}) - lambda^(p^(n-1)) s_{n-1}; its orbit traces
#    are lambda^(p^(n-1)) - lambda.  Check s_{n-1} = -sum_j z^(p^j) for t^n.
for n in (2, 3):
    s = bpow(t, n)
    expect = clean({Fr(P) ** j: fq(-1) for j in range(n)})
    ok(s[n - 1] == expect, "u^(n-1)-coefficient of t^n")
    ok(s[n] == {Fr(0): ONE} and s[0] == {Fr(n): fpow(fq(-1), n)}, "top/bottom of t^n")


# Orbit trace T_r(f) = sum_k phi^(-nk)(f at p^(r+nk)), exponents of the form p^e.
def orbit_trace(f, n, r):
    tot = ZERO
    for g, x in f.items():
        e = 0
        gg = g
        while gg != 1 and gg.denominator == 1 and gg.numerator % P == 0:
            gg /= P
            e += 1
        while gg != 1 and gg.numerator == 1 and gg.denominator % P == 0:
            gg *= P
            e -= 1
        if gg == 1 and e % n == r:
            tot = fadd(tot, frob(x, -(e - r)))
    return tot


for n in (2, 3):
    for _ in range(20):
        X = clean({Fr(P) ** rng.randint(-3, 4): fq(rng.randrange(P), rng.randrange(P))
                   for _ in range(4)})
        diff = o_add(o_phi(X, n), {g: fneg(x) for g, x in X.items()})
        for r_ in range(n):
            ok(orbit_trace(diff, n, r_) == ZERO, "orbit trace kills phi^n(X) - X")

# 3. F_p[t] misses (u-1)B: 1.t^i = T^i(1), T f = f^p - z f, z-degree p^(i-1).
f = {Fr(0): ONE}
for i in range(1, 6):
    f = o_add(o_mul(o_phi(f, 1), {Fr(0): ONE}), o_mul({Fr(1): fq(-1)}, f))
    ok(max(f) == P ** (i - 1), "z-degree of T^i(1)")

# 4. <t, u^-1> contains u^-1 (z - 1) in m_1 B.
w = b_add(b_neg(b_add(b_mul(uinv, t), b_neg(one))), b_neg(uinv))
ok(w == {-1: {Fr(1): ONE, Fr(0): fq(-1)}}, "u^-1 t - 1 + ... = u^-1(z - 1)")

# 5. k = 0: lambda t - t lambda^p = (lambda^p - lambda) z.
L = {0: {Fr(0): lam}}
Lp = {0: {Fr(0): frob(lam, 1)}}
ok(b_add(b_mul(L, t), b_neg(b_mul(t, Lp))) ==
   {0: {Fr(1): fadd(frob(lam, 1), fneg(lam))}}, "lambda t - t lambda^p")

# 6. k < 0: w_K = (t+1)^K x^2 (t+1)^K - x (t+1)^(2K) x lies in m_1 B and is nonzero.
for K in (1, 2):
    for _ in range(6):
        c = clean({Fr(rng.randint(-3, 3), rng.choice((1, 3))): fq(rng.randrange(P), rng.randrange(P))
                   for _ in range(3)})
        if not c:
            continue
        x = {-K: c}
        T1 = bpow(b_add(t, one), K)
        wk = b_add(b_mul(b_mul(T1, b_mul(x, x)), T1), b_neg(b_mul(b_mul(x, bpow(T1, 2)), x)))
        ok(rho1(wk) == {}, "w_K in m_1 B")
        ok(wk != {} and min(wk) == -2 * K, "w_K nonzero with order -2K")

# 7. k > 0, lambda transcendental: words in U = t+1, X = u^k lambda have rho_1-value
#    u^D lambda^(N_w), N_w = sum p^(e_i); (D, N_w) determines the word.
for k in (1, 2):
    seen = {}
    for length in range(0, 9):
        for word in product("UX", repeat=length):
            D, Nw = 0, 0
            for letter in reversed(word):       # build from the right
                if letter == "U":
                    D += 1
                else:
                    Nw += P ** D                # lambda twisted by u-degree to its right
                    D += k
            key = (D, Nw)
            ok(key not in seen, "rho_1 injective on words (k > 0)")
            seen[key] = word

# 8. ann(1) = 0 in F_p<t, u^k lambda>, p >= 3: leading exponent (z-deg, lam-deg) of 1.w.
for k in (1, 2):
    seen = {}
    for length in range(0, 9):
        for word in product("TX", repeat=length):
            d, e = 0, 0
            for letter in word:                 # 1.w applies letters left to right
                if letter == "T":
                    d, e = (1, e) if d == 0 else (P * d, P * e)
                else:
                    d, e = P ** k * d, P ** k * e + 1
            ok((d, e) not in seen, "leading monomials of 1.w distinct")
            seen[(d, e)] = word

print(f"lane W22-C checks passed: {checks}")
