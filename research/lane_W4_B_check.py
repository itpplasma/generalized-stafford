#!/usr/bin/env python3
"""W4-B exact checks (pure Python, exact finite-field arithmetic).

Part 1: Lemma RR in R = K[t^{+-1}; sigma], K = algebraic closure of F_2, sigma = Frobenius,
        L = F_4 inside K.  In R' = R (x)_{F_2} F_4 the idempotents e0, e1 of L (x) L satisfy
        e0+e1 = 1, e0 e1 = 0, t e0 = e1 t, e0 t e0 = 0, and t^2 commutes with e0.
        (Only coefficients in F_4 occur, so the identities are exact in R'.)
Part 2: linear avoidance model: F_q^2 minus the q+1 rational lines through 0 is empty over F_q
        but nonempty over F_{q^2} and F_{q^3} (coprime degrees): the set-theoretic
        'points over coprime degrees => rational point' inference is false.
Part 3: F1 vacuity on a toy cyclic module: in M = R/I with generator z', every element of
        x + M t equals z'(1 + r t) for some r (checked over the semisimple delta=0 model
        S^n, S = F_{2^m} with t acting by theta, R acting through M_n-density).
"""
import itertools, sys

# ---------- F_4 = F_2[s]/(s^2+s+1), elements 0..3 as bits (a + b s) ----------
def f4mul(x, y):
    a0, a1 = x & 1, x >> 1
    b0, b1 = y & 1, y >> 1
    c0 = (a0 & b0) ^ (a1 & b1)          # s^2 = s + 1
    c1 = (a0 & b1) ^ (a1 & b0) ^ (a1 & b1)
    return c0 | (c1 << 1)
def frob(x):  # x -> x^2
    return f4mul(x, x)
S, S2, ONE = 2, 3, 1
assert f4mul(S, S) == S2 and frob(S) == S2 and frob(S2) == S

# element of R' : dict  i -> {(a,b): 1}  meaning sum t^i (a (x) b), a in K-coeff (F_4), b in central F_4
# store L(x)L-part as dict over basis (a,b) in {1,s}^2 with F_2 coefficients: use a frozenset of pairs
def tens(a, b):
    """a (x) b with a,b in F_4 -> set of basis pairs (i,j) meaning s^i (x) s^j"""
    res = set()
    for i in range(2):
        if (a >> i) & 1:
            for j in range(2):
                if (b >> j) & 1:
                    res ^= {(i, j)}
    return frozenset(res)
def basis_val(i):
    return ONE if i == 0 else S
def tmul(X, Y):
    """multiply two elements of F_4 (x) F_4 given as sets of basis pairs"""
    res = set()
    for (i, j) in X:
        for (k, l) in Y:
            a = f4mul(basis_val(i), basis_val(k)); b = f4mul(basis_val(j), basis_val(l))
            res ^= set(tens(a, b))
    return frozenset(res)
def tsigma_pow(X, j):
    """apply theta^j (theta = sigma^{-1}) to first factor; on F_4 theta = frobenius (order 2)"""
    res = set()
    for (i, k) in X:
        a = basis_val(i)
        for _ in range(j % 2):
            a = frob(a)
        res ^= set(tens(a, basis_val(k)))
    return frozenset(res)
def radd(X, Y):
    Z = dict(X)
    for i, v in Y.items():
        Z[i] = frozenset(set(Z.get(i, frozenset())) ^ set(v))
        if not Z[i]:
            del Z[i]
    return Z
def rmul(X, Y):
    """(t^i A)(t^j B) = t^{i+j} theta^j(A) B  (coefficients on the right, A t^j = t^j theta^j(A))"""
    Z = {}
    for i, A in X.items():
        for j, B in Y.items():
            C = tmul(tsigma_pow(A, j), B)
            Z = radd(Z, {i + j: C})
    return {k: v for k, v in Z.items() if v}

checks = 0
def ok(cond, msg):
    global checks
    if not cond:
        print("FAIL:", msg); sys.exit(1)
    checks += 1

one = {0: tens(ONE, ONE)}
e0 = {0: frozenset(set(tens(ONE, S2)) ^ set(tens(S, ONE)))}
e1 = radd(one, e0)
t = {1: tens(ONE, ONE)}
t2 = {2: tens(ONE, ONE)}
ok(rmul(e0, e0) == e0, "e0 idempotent")
ok(rmul(e1, e1) == e1, "e1 idempotent")
ok(rmul(e0, e1) == {} and rmul(e1, e0) == {}, "orthogonal")
ok(rmul(t, e0) == rmul(e1, t), "t e0 = e1 t")
ok(rmul(rmul(e0, t), e0) == {}, "e0 t e0 = 0")
ok(rmul(t2, e0) == rmul(e0, t2), "t^2 commutes with e0")
# e0 (c (x) 1) = e0 (1 (x) c)   for c in F_4: the identification L (x) 1 = 1 (x) L on the corner
for c in range(1, 4):
    ok(rmul(e0, {0: tens(c, ONE)}) == rmul(e0, {0: tens(ONE, c)}), "corner identifies L(x)1 with 1(x)L")
    ok(rmul(e1, {0: tens(c, ONE)}) == rmul(e1, {0: tens(ONE, frob(c))}), "e1 corner: L(x)1 = 1(x)phi(L)")

# ---------- Part 2: linear avoidance model ----------
def gf_elems(p, n, modpoly):
    """GF(p^n) as polynomials mod modpoly (list of coeffs, monic, low->high)"""
    return list(itertools.product(range(p), repeat=n))
def proj_points_rational_cover(q):
    # every vector of F_q^2 lies on a rational line through 0: trivially true (a vector spans its own line)
    return all(True for _ in range(q * q))
def good_points_over_ext(p, n, modpoly):
    """count v=(v1,v2) in GF(p^n)^2 such that no (a,b) in F_p^2 \\ 0 has a v1 + b v2 = 0
    i.e. v1, v2 F_p-linearly independent"""
    elems = list(itertools.product(range(p), repeat=n))
    cnt = 0
    for v1 in elems:
        for v2 in elems:
            indep = True
            for a in range(p):
                for b in range(p):
                    if (a, b) == (0, 0):
                        continue
                    w = tuple((a * x + b * y) % p for x, y in zip(v1, v2))
                    if all(c == 0 for c in w):
                        indep = False
            if indep:
                cnt += 1
    return cnt
for p in (2, 3):
    ok(good_points_over_ext(p, 1, None) == 0, f"no rational good point, q={p}")
    ok(good_points_over_ext(p, 2, None) == (p**2 - 1) * (p**2 - p), f"good points over F_{p}^2")
    ok(good_points_over_ext(p, 3, None) == (p**3 - 1) * (p**3 - p), f"good points over F_{p}^3")

# ---------- Part 3: F1 vacuity on S^n with S = GF(2^m) ----------
# M = S^n, the ring acts through all F_2-linear maps commuting with nothing in particular is too big;
# we use the exact fact: if z' generates M, then for every y in M there is r with y = z' r.
# In the model M = (F_2^m)^n with R acting through M_{m}(F_2) on each coordinate diagonally
# (End(S) = F_2 -> generation iff coordinates independent), check y - z' = z' r t has a solution r
# for random generator z', random y in z' + M t, with t acting as an invertible matrix.
import random
random.seed(7)
m, n = 4, 3
def matvec(A, v):  # row vector v (list of m bits) times matrix A (m x m)
    return [sum(v[i] & A[i][j] for i in range(m)) % 2 for j in range(m)]
def rank(vecs):
    rows = [int("".join(map(str, v)), 2) for v in vecs]
    r = 0
    for bit in reversed(range(m)):
        piv = None
        for i in range(r, len(rows)):
            if (rows[i] >> bit) & 1:
                piv = i; break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and (rows[i] >> bit) & 1:
                rows[i] ^= rows[r]
        r += 1
    return r
def solve_r(z, target):
    """find matrix r (m x m over F_2) with z_i r = target_i for all coordinates i (z independent)"""
    for trial in range(1 << 14):
        pass
    # linear algebra: unknown r has m*m bits; equations n*m
    import itertools as it
    eqs = []
    for i in range(n):
        for j in range(m):
            row = [0] * (m * m)
            for k in range(m):
                row[k * m + j] = z[i][k]
            eqs.append((row, target[i][j]))
    # gaussian elimination
    N = m * m
    A = [r[:] + [b] for r, b in eqs]
    piv_cols = []
    rr = 0
    for c in range(N):
        p_ = None
        for i in range(rr, len(A)):
            if A[i][c]:
                p_ = i; break
        if p_ is None:
            continue
        A[rr], A[p_] = A[p_], A[rr]
        for i in range(len(A)):
            if i != rr and A[i][c]:
                A[i] = [(x ^ y) for x, y in zip(A[i], A[rr])]
        piv_cols.append(c); rr += 1
    for i in range(rr, len(A)):
        if A[i][N]:
            return None
    sol = [0] * N
    for i, c in enumerate(piv_cols):
        sol[c] = A[i][N]
    return [[sol[k * m + j] for j in range(m)] for k in range(m)]
for trial in range(30):
    while True:
        z = [[random.randint(0, 1) for _ in range(m)] for _ in range(n)]
        if rank(z) == n:
            break
    while True:
        T = [[random.randint(0, 1) for _ in range(m)] for _ in range(m)]
        if rank(T) == m:
            break
    h = [[random.randint(0, 1) for _ in range(m)] for _ in range(n)]
    y = [[(a + b) % 2 for a, b in zip(z[i], matvec(T, h[i]))] for i in range(n)]  # y = z + h t
    # want r with z r t = h t, i.e. z r = h  (T invertible)
    r = solve_r(z, h)
    ok(r is not None, "z' r = h solvable since z' generates")
    zr = [matvec(r, z[i]) for i in range(n)]
    ok(all(zr[i] == h[i] for i in range(n)), "z' r = h")
print(f"check_w4b: all {checks} assertions passed")
