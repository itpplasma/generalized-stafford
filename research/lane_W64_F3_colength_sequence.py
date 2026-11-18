#!/usr/bin/env python3
"""W64-F3: least colength c(t s^k) in R = L[x^+-;sigma][y^+-;tau], N = R/(y-1)R.

p = q = 2. L is the union of the fields L_e = F_(2^(2^e)); the script works in
L_4 = F_(2^16). sigma = Frobenius, tau = sigma^a with a = 1+2+8+64+... in Z_2,
so tau = Frobenius^11 on L_4. Conventions: x c = sigma(c) x, y c = tau(c) y,
xy = yx, right modules. N is identified with S = L[x^+-;sigma] and
n.(d x^k y^l) = tau^(-l)(n d x^k). Submodules of N are the right ideals gS
with g in F_2[x], g(0) = 1; the colength of gS is the number of irreducible
factors of g.
"""
import itertools
import random
import sys

POLY = 0x1002D          # x^16 + x^5 + x^3 + x^2 + 1
ORDER = 65535
EXP = [0] * (2 * ORDER)
LOG = [0] * 65536
v = 1
for i in range(ORDER):
    EXP[i] = v
    LOG[v] = i
    v <<= 1
    if v & 0x10000:
        v ^= POLY
assert v == 1 and len(set(EXP[:ORDER])) == ORDER, "generator is not primitive"
for i in range(ORDER, 2 * ORDER):
    EXP[i] = EXP[i - ORDER]

TAU = 11                # tau = Frobenius^11 on L_4
TAUINV = 5              # 11 + 5 = 16


def mul(a, b):
    return EXP[LOG[a] + LOG[b]] if a and b else 0


def inv(a):
    return EXP[ORDER - LOG[a]]


def frob(a, i):
    i %= 16
    return EXP[(LOG[a] << i) % ORDER] if a else 0


def level(e):
    """Elements of L_e inside L_4."""
    step = ORDER // (2 ** (2 ** e) - 1)
    return [0] + [EXP[step * i] for i in range(2 ** (2 ** e) - 1)]


# ---- S = L[x; sigma]: lists of left coefficients, index = degree ----------

def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def s_add(a, b):
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else 0) ^ (b[i] if i < len(b) else 0)
                 for i in range(n)])


def s_mul(a, b):
    out = [0] * (len(a) + len(b) - 1) if a and b else []
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    out[i + j] ^= mul(ai, frob(bj, i))
    return trim(out)


def s_map(a, i):
    """Apply Frobenius^i to the coefficients."""
    return [frob(c, i) for c in a]


def s_delta(a, k):
    """(tau^-1 - 1)^k on coefficients: the action of s^k on N."""
    a = list(a)
    for _ in range(k):
        a = s_add(s_map(a, TAUINV), a)
    return a


def left_rem(a, b):
    """r with a = b q + r, deg r < deg b."""
    a = list(a)
    d = len(b) - 1
    binv = inv(b[-1])
    while len(a) - 1 >= d and a:
        m = len(a) - 1
        q = frob(mul(a[-1], binv), -d % 16)
        for i, bi in enumerate(b):
            if bi:
                a[i + m - d] ^= mul(bi, frob(q, i))
        assert a[-1] == 0
        trim(a)
    return a


def gcld(a, b):
    while b:
        a, b = b, left_rem(a, b)
    return a


def submodule_generator(m):
    """g in F_2[x], g(0) = 1, with mR = gS inside N = S."""
    g = []
    for i in range(16):
        g = gcld(g, s_map(m, TAU * i)) if g else s_map(m, TAU * i)
    lo = next(i for i, c in enumerate(g) if c)
    g = g[lo:]
    g = s_mul(g, [inv(g[0])])
    assert all(c in (0, 1) for c in g), "generator not tau-fixed"
    return sum(1 << i for i, c in enumerate(g) if c)


def f2_deg(f):
    return f.bit_length() - 1


def f2_divmod(a, b):
    q = 0
    while a and f2_deg(a) >= f2_deg(b):
        sh = f2_deg(a) - f2_deg(b)
        q ^= 1 << sh
        a ^= b << sh
    return q, a


def omega(g):
    """Number of irreducible factors of g in F_2[x], with multiplicity."""
    n, f = 0, 2
    while f2_deg(g) >= 1:
        if f2_deg(f) * 2 > f2_deg(g):
            return n + 1
        q, r = f2_divmod(g, f)
        if r == 0:
            g, n = q, n + 1
        else:
            f += 1
    return n


def ell(m):
    return omega(submodule_generator(m))


# ---- R: dicts (i, j) -> c for c x^i y^j ----------------------------------

def r_mul(a, b):
    out = {}
    for (i, j), c in a.items():
        for (k, l), d in b.items():
            key = (i + k, j + l)
            val = out.get(key, 0) ^ mul(c, frob(d, i + TAU * j))
            if val:
                out[key] = val
            else:
                out.pop(key, None)
    return out


def r_add(a, b):
    out = dict(a)
    for key, d in b.items():
        val = out.get(key, 0) ^ d
        if val:
            out[key] = val
        else:
            out.pop(key, None)
    return out


def act(n, a):
    """n.a for n in N = S and a in R."""
    out = []
    for (k, l), d in a.items():
        term = s_mul(n, [0] * k + [d])
        out = s_add(out, s_map(term, TAUINV * l))
    return out


S_ELT = {(0, 0): 1, (0, 1): 1}       # s = y - 1 = y + 1


def r_pow(a, k):
    out = {(0, 0): 1}
    for _ in range(k):
        out = r_mul(out, a)
    return out


def selftest(rng):
    L4 = level(4)

    def rnd_r():
        return {(rng.randrange(3), rng.randrange(3)): rng.choice(L4[1:])
                for _ in range(3)}

    def rnd_s():
        return trim([rng.choice(L4) for _ in range(3)] + [rng.choice(L4[1:])])

    for _ in range(200):
        a, b, c, n = rnd_r(), rnd_r(), rnd_r(), rnd_s()
        assert r_mul(r_mul(a, b), c) == r_mul(a, r_mul(b, c))
        assert act(act(n, a), b) == act(n, r_mul(a, b))
        assert act(n, r_add(a, b)) == s_add(act(n, a), act(n, b))
        assert act(n, S_ELT) == s_delta(n, 1)
        u, w = rnd_s(), rnd_s()
        r = left_rem(u, w)
        assert len(r) < len(w)
    # s^(2^e) commutes with every element whose coefficients lie in L_e
    for e in range(4):
        Le = level(e)
        se = r_pow(S_ELT, 2 ** e)
        for _ in range(50):
            a = {(rng.randrange(3), rng.randrange(3)): rng.choice(Le[1:])
                 for _ in range(3)}
            assert r_mul(se, a) == r_mul(a, se)
    # Delta is nilpotent of index exactly 2^e on L_e and maps L_(e+1) onto L_e
    for e in range(4):
        Le, Le1 = level(e), level(e + 1)
        assert all(s_delta([c], 2 ** e) == [] for c in Le[1:])
        assert any(s_delta([c], 2 ** e - 1) != [] for c in Le[1:])
        img = {(s_delta([c], 2 ** e) or [0])[0] for c in Le1}
        assert img == set(Le)
    print("selftest: associativity, module axioms, s = Delta, division,",
          "ad-nilpotence, Delta^(2^e)(L_(e+1)) = L_e: OK")


def tails():
    w = level(1)[2]      # a generator of F_4^*
    th = level(2)[2]     # a generator of F_16^*
    return [
        ("x+1", 0, {(1, 0): 1, (0, 0): 1}),
        ("x^2+x+1", 0, {(2, 0): 1, (1, 0): 1, (0, 0): 1}),
        ("x+y", 0, {(1, 0): 1, (0, 1): 1}),
        ("(x+1)(y+1)+x^2 y^2", 0,
         r_add(r_mul({(1, 0): 1, (0, 0): 1}, S_ELT), {(2, 2): 1})),
        ("1+w x y+x^2 y^3, w in F_4", 1,
         {(0, 0): 1, (1, 1): w, (2, 3): 1}),
        ("x+th y+th^2 x y^2, th in F_16", 2,
         {(1, 0): 1, (0, 1): th, (1, 2): mul(th, th)}),
    ]


def candidates(e, rng, cap):
    Le = level(e)
    if len(Le) ** 2 <= cap:
        for c0, c1 in itertools.product(Le, Le):
            n = trim([c0, c1])
            if n:
                yield n
    else:
        for _ in range(cap):
            n = trim([rng.choice(Le), rng.choice(Le)])
            if n:
                yield n


def sequence_table(rng, kmax, cap):
    print("\nc(t s^k) and the least level e of a witness n = c0 + c1 x.")
    print("Entry: c/e. '*' = level exhausted or sampled without witness.")
    print("t".ljust(34) + " ".join(f"k={k}".ljust(5) for k in range(kmax + 1)))
    for name, _, t in tails():
        row = []
        for k in range(kmax + 1):
            tk = r_mul(t, r_pow(S_ELT, k))
            found = None
            best = None
            for e in range(5):
                for n in candidates(e, rng, cap):
                    m = act(n, tk)
                    if not m:
                        continue
                    val = ell(m)
                    best = val if best is None else min(best, val)
                    if val == 0:
                        found = e
                        break
                if found is not None:
                    break
            row.append((f"0/{found}" if found is not None
                        else f"<={best}*").ljust(5))
        print(name.ljust(34) + " ".join(row))


def fixed_witness_table(kmax):
    print("\nColength of the submodule generated by n.(t s^k) for the fixed")
    print("n = th (generator of F_16^*); '0el' = the element is zero.")
    th = level(2)[2]
    print("t".ljust(34) + " ".join(f"k={k}".ljust(5) for k in range(kmax + 1)))
    for name, _, t in tails():
        row = []
        for k in range(kmax + 1):
            m = act([th], r_mul(t, r_pow(S_ELT, k)))
            row.append((str(ell(m)) if m else "0el").ljust(5))
        print(name.ljust(34) + " ".join(row))


def transport_check(rng):
    """(c n).(t s^k) = n.t whenever 2^e | k and Delta^k(c) = 1 (Theorem 2)."""
    L4 = level(4)
    count = 0
    for name, et, t in tails():
        for e in range(et, 4):
            Le = level(e)
            for k in range(2 ** e, 16, 2 ** e):
                c = next(c for c in L4[1:] if s_delta([c], k) == [1])
                for _ in range(20):
                    n = trim([rng.choice(Le), rng.choice(Le), rng.choice(Le)])
                    lhs = act(s_mul([c], n), r_mul(t, r_pow(S_ELT, k)))
                    assert lhs == act(n, t), (name, e, k)
                    count += 1
    print(f"\ntransport (c n).(t s^k) = n.t: {count} cases OK")


def main():
    rng = random.Random(64)
    kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    selftest(rng)
    transport_check(rng)
    fixed_witness_table(kmax)
    sequence_table(rng, kmax, cap=400)


if __name__ == "__main__":
    main()
