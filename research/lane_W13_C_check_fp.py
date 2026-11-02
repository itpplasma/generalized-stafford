"""W13-C exact F_p oracle (independent of sympy): Laurent polynomials in mu over F_p as dicts.
Run: python3 -I lane_W13_C_check_fp.py
sigma^{-1}(mu^m) = mu^{P^{-1} m}, P = [[2,1],[1,1]], P^{-1} = [[1,-1],[-1,2]].
(a) theta in F_p with theta^2 - 3 theta + 1 = 0 exists exactly for p = 5 or p = +-1 mod 5 (p < 60 listed);
(b) Hom(M_2,S_C) step: for a != 0 in a box, mu^a - 1 is NOT (1 - sigma^{-1}) y for any y supported in
    the box [-B,B]^2 (linear algebra over F_p), while for a = 0 it is (y = 0);
(c) quotient obstruction (Section 3b): with xi = theta^{-1}, f = gamma((xi^2-3xi+1) + xi mu1^{-1}) is NOT
    (1 - xi sigma^{-1}) y for y supported in the box; and the weighted orbit functional
    Phi(f) = sum_j xi^j f_{P^j m0} (m0 = (-1,0)) equals gamma*xi != 0 and vanishes on the image (random y);
(d) control: the constant equation (1 - xi sigma^{-1}) y = -A1 has the solution y = -A1/(1-xi) in F_p.
Box searches are illustrations of the proved statements, not part of the proofs.
"""
import itertools, random
ok = 0
Pi = ((1, -1), (-1, 2)); Pm = ((2, 1), (1, 1))
def ap(M, m): return (M[0][0] * m[0] + M[0][1] * m[1], M[1][0] * m[0] + M[1][1] * m[1])
def solvable(p, coef, f, B):
    """is there y with supp in [-B,B]^2 and y - coef*sigma^{-1}(y) = f ?"""
    box = list(itertools.product(range(-B, B + 1), repeat=2))
    rows = {}
    cols = []
    for m in box:
        col = {m: 1}
        mm = ap(Pi, m); col[mm] = (col.get(mm, 0) - coef) % p
        cols.append({k: v for k, v in col.items() if v})
    keys = sorted(set(k for c in cols for k in c) | set(f))
    idx = {k: i for i, k in enumerate(keys)}
    n = len(cols)
    A = [[0] * (n + 1) for _ in keys]
    for j, c in enumerate(cols):
        for k, v in c.items(): A[idx[k]][j] = v
    for k, v in f.items(): A[idx[k]][n] = v % p
    # gaussian elimination mod p
    r = 0
    for j in range(n):
        piv = next((i for i in range(r, len(A)) if A[i][j]), None)
        if piv is None: continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][j], p - 2, p)
        A[r] = [x * inv % p for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][j]:
                t = A[i][j]; A[i] = [(x - t * y) % p for x, y in zip(A[i], A[r])]
        r += 1
    return all(any(row[:n]) or row[n] == 0 for row in A)
# (a)
primes = [q for q in range(2, 60) if all(q % d for d in range(2, q))]
has = [q for q in primes if any((t * t - 3 * t + 1) % q == 0 for t in range(q))]
assert has == [q for q in primes if q == 5 or q % 5 in (1, 4)], has; ok += 1
# (b)
for p in (2, 3, 11):
    for a in [(1, 0), (0, 1), (-1, 1), (2, -1), (1, 1)]:
        assert not solvable(p, 1, {a: 1, (0, 0): p - 1}, 3)
    assert solvable(p, 1, {}, 3); ok += 1
# (c),(d)
for p in (5, 11, 19, 29):
    for theta in [t for t in range(p) if (t * t - 3 * t + 1) % p == 0]:
        xi = pow(theta, p - 2, p)
        assert xi != 1
        for gamma in (1, 2):
            f = {(0, 0): gamma * (xi * xi - 3 * xi + 1) % p, (-1, 0): gamma * xi % p}
            f = {k: v for k, v in f.items() if v}
            assert not solvable(p, xi, f, 3)
            # weighted orbit functional
            def Phi(h):
                s, m, w = 0, (-1, 0), 1
                orbit = [(-1, 0)]
                for _ in range(12): orbit.append(ap(Pm, orbit[-1]))
                back = [(-1, 0)]
                for _ in range(12): back.append(ap(Pi, back[-1]))
                tot = 0
                for j, mm in enumerate(orbit): tot += pow(xi, j, p) * h.get(mm, 0)
                for j, mm in enumerate(back[1:], 1): tot += pow(xi, -j % (p - 1), p) * h.get(mm, 0)
                return tot % p
            assert Phi(f) == gamma * xi % p
            for _ in range(5):
                y = {(random.randint(-3, 3), random.randint(-3, 3)): random.randint(1, p - 1) for _ in range(6)}
                img = {}
                for m, v in y.items():
                    img[m] = (img.get(m, 0) + v) % p
                    mm = ap(Pi, m); img[mm] = (img.get(mm, 0) - xi * v) % p
                assert Phi(img) == 0
        A1 = 3
        yy = (-A1) * pow((1 - xi) % p, p - 2, p) % p
        assert (yy - xi * yy + A1) % p == 0
    ok += 1
print(f"check_fp: {ok} PASS")
