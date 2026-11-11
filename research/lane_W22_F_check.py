"""Finite checks for lane W22-F (Lang descent through window groups).

Part A: the affine-parabolic group of Lemma 4.1 acts transitively on independent
tuples with prescribed residues (brute force over F_2 and F_3; the lemma itself is
proved over every field, this is an illustration).
Part B: the coefficient-window model of R_P at w - 1 (W21-E Theorem 4.1(d) with
b_t = 0): recount the generators against M_Delta(n), and check that they meet at
least the Gaussian binomial [n-1, Delta-1]_p orbits of GL_Delta(F_p) acting on
coefficient matrices by column operations, the bound of Proposition 5.2(c).

Run: python3 -I research/lane_W22_F_check.py
"""

import itertools

CHECKS = 0


def check(cond, msg):
    global CHECKS
    if not cond:
        raise AssertionError(msg)
    CHECKS += 1


# ---------- linear algebra over F_p ----------

def rank(rows, p):
    m = [list(r) for r in rows]
    rk, col = 0, 0
    ncols = len(m[0]) if m else 0
    while rk < len(m) and col < ncols:
        piv = next((i for i in range(rk, len(m)) if m[i][col] % p), None)
        if piv is None:
            col += 1
            continue
        m[rk], m[piv] = m[piv], m[rk]
        inv = pow(m[rk][col], p - 2, p)
        m[rk] = [(v * inv) % p for v in m[rk]]
        for i in range(len(m)):
            if i != rk and m[i][col] % p:
                f = m[i][col]
                m[i] = [(a - f * b) % p for a, b in zip(m[i], m[rk])]
        rk += 1
        col += 1
    return rk


def matvec(g, v, p):
    return tuple(sum(g[i][j] * v[j] for j in range(len(v))) % p for i in range(len(g)))


def all_matrices(d, p):
    for ent in itertools.product(range(p), repeat=d * d):
        yield tuple(tuple(ent[i * d:(i + 1) * d]) for i in range(d))


def span(vectors, p):
    out = set()
    d = len(vectors[0])
    for coeffs in itertools.product(range(p), repeat=len(vectors)):
        out.add(tuple(sum(c * v[i] for c, v in zip(coeffs, vectors)) % p for i in range(d)))
    return out


# ---------- Part A ----------

def part_a(p, d, ubasis, xs):
    """V = F_p^d, U = span(ubasis), residues xs; group P = {g in GL(V): gU = U, (g-1)V in U}."""
    U = span(ubasis, p)
    group = []
    for g in all_matrices(d, p):
        if rank([list(r) for r in g], p) < d:
            continue
        if any(matvec(g, u, p) not in U for u in U):
            continue
        ok = True
        for i in range(d):
            e = tuple(1 if j == i else 0 for j in range(d))
            ge = matvec(g, e, p)
            if tuple((a - b) % p for a, b in zip(ge, e)) not in U:
                ok = False
                break
        if ok:
            group.append(g)
    cosets = [[tuple((a + b) % p for a, b in zip(x, u)) for u in U] for x in xs]
    good = [tup for tup in itertools.product(*cosets) if rank([list(v) for v in tup], p) == len(xs)]
    if not good:
        return 0, 0
    start = good[0]
    orbit = {tuple(matvec(g, v, p) for v in start) for g in group}
    return len(good), len(orbit & set(good)) if orbit <= set(good) else -1


def run_part_a():
    cases = [
        (2, 3, [(1, 0, 0), (0, 1, 0)], [(0, 0, 1), (0, 0, 1)]),   # dependent residues
        (2, 3, [(1, 0, 0), (0, 1, 0)], [(0, 0, 1), (0, 0, 0)]),   # one residue zero
        (2, 3, [(1, 0, 0)], [(0, 1, 0), (0, 0, 1)]),              # independent residues
        (3, 3, [(1, 0, 0), (0, 1, 0)], [(0, 0, 1), (0, 0, 2)]),
        (2, 4, [(1, 0, 0, 0), (0, 1, 0, 0)], [(0, 0, 1, 0), (0, 0, 1, 0), (0, 0, 0, 1)]),
    ]
    for p, d, ub, xs in cases:
        ngood, norbit = part_a(p, d, ub, xs)
        check(ngood > 0, f"no independent tuple in case {(p, d)}")
        check(ngood == norbit, f"P not transitive: {ngood} good, orbit {norbit}")


# ---------- Part B ----------

def poly_gcd(a, b, p):
    """gcd of coefficient lists (low degree first) over F_p, monic, [] for zero."""
    def trim(f):
        f = [c % p for c in f]
        while f and f[-1] == 0:
            f.pop()
        return f
    a, b = trim(a), trim(b)
    while b:
        inv = pow(b[-1], p - 2, p)
        while len(a) >= len(b) and a:
            f = (a[-1] * inv) % p
            s = len(a) - len(b)
            a = trim([ai - (f * b[i - s] if i >= s else 0) for i, ai in enumerate(a)])
        a, b = b, a
    if a:
        inv = pow(a[-1], p - 2, p)
        a = [(c * inv) % p for c in a]
    return a


def is_power_of_z(f):
    return bool(f) and f[-1] == 1 and all(c == 0 for c in f[:-1])


def gaussian(n, k, p):
    num, den = 1, 1
    for i in range(k):
        num *= p ** (n - i) - 1
        den *= p ** (i + 1) - 1
    return num // den


def m_delta(n, delta, p):
    return sum(p ** (k * delta) - p ** ((k - 1) * delta + 1) + p - 1 for k in range(1, n + 1))


def colspace(H, p):
    cols = [tuple(H[i][b] for i in range(len(H))) for b in range(len(H[0]))]
    basis = []
    for c in cols:
        if rank([list(v) for v in basis + [c]], p) > len(basis):
            basis.append(c)
    return frozenset(span(basis, p)) if basis else frozenset()


def run_part_b():
    for p, delta, n in [(2, 2, 2), (2, 2, 3), (2, 2, 4), (3, 2, 2), (3, 2, 3), (2, 3, 3), (2, 3, 4)]:
        good, spaces = 0, set()
        for ent in itertools.product(range(p), repeat=n * delta):
            if not any(ent):
                continue
            H = [ent[i * delta:(i + 1) * delta] for i in range(n)]
            g = []
            for b in range(delta):
                g = poly_gcd(g, [H[i][b] for i in range(n)], p)
            if is_power_of_z(g):
                good += 1
                if rank([list(r) for r in H], p) == delta:
                    spaces.add(colspace(H, p))
        check(good == m_delta(n, delta, p), f"count mismatch p={p} D={delta} n={n}")
        bound = gaussian(n - 1, delta - 1, p)
        check(len(spaces) >= bound, f"orbit bound fails p={p} D={delta} n={n}")
        print(f"  p={p} Delta={delta} n={n}: generators {good}, full-rank column spaces "
              f"{len(spaces)}, Gaussian bound {bound}")


if __name__ == "__main__":
    run_part_a()
    run_part_b()
    print(f"lane W22-F checker: {CHECKS} assertions passed")
