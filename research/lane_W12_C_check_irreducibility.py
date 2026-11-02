"""W12-C checks for the irreducibility of E_d, d = w^2 + w(u1-3-z) + 1 + z in R_P, P = [[2,1],[1,1]].

Run: python3 -I lane_W12_C_check_irreducibility.py

(1) exact eigen data of L in {P^{-1}, P} (both conventions for sigma), the widths forced by the
    tropical lemma, and the lattice points of the forced parallelogram (exact arithmetic in Q(sqrt5));
    PASS means the only lattice point is 0 while the forced width is > 0 (contradiction).
(2) independent brute-force sanity check (NOT part of the proof): over F_p, p in {2,3,5,7}, every
    kappa in F_p^*, both signs, both L, there is no nonzero D in F_p[u^{+-1}] supported in a box with
    kappa^2 sigma^2(D) +- kappa (u1-3) sigma(D) + D = 0.
(3) the same with mu-variables and a general monomial epsilon over a small 4-dimensional box.
"""
import itertools, sympy as sp

P = sp.Matrix([[2, 1], [1, 1]])
ok = 0

# ---------- (1) exact tropical parallelogram ----------
for name, L in (("P^-1", P.inv()), ("P", P)):
    LT = L.T
    ev = LT.eigenvects()
    data = {}
    for lam, mult, vecs in ev:
        lam = sp.nsimplify(lam)
        psi = vecs[0]
        if sp.N(psi[0]) < 0 or (psi[0] == 0 and sp.N(psi[1]) < 0):
            psi = -psi
        c = psi[0]  # psi(e1)
        if sp.N(c) < 0:
            psi = -psi; c = -c
        assert sp.N(c) > 0
        if sp.N(lam) > 1:
            width = sp.simplify(c / (lam * (lam - 1)))
        else:
            width = sp.simplify(c / (1 - lam))
        data[lam] = (psi, width)
    assert all(sp.N(l) > 0 for l in data), "positive eigenvalues needed"
    # enumerate lattice points v with 0 <= psi(v) <= width for both eigen-directions
    (l1, (psi1, w1)), (l2, (psi2, w2)) = data.items()
    pts = []
    for a in range(-30, 31):
        for b in range(-30, 31):
            v1 = sp.N(psi1[0] * a + psi1[1] * b, 40); v2 = sp.N(psi2[0] * a + psi2[1] * b, 40)
            if -1e-30 <= v1 <= sp.N(w1, 40) + 1e-30 and -1e-30 <= v2 <= sp.N(w2, 40) + 1e-30:
                pts.append((a, b))
    # the parallelogram is bounded: check the box was big enough (vertices of the parallelogram)
    M = sp.Matrix([[psi1[0], psi1[1]], [psi2[0], psi2[1]]])
    corners = [M.inv() * sp.Matrix([s, t]) for s in (0, w1) for t in (0, w2)]
    assert all(abs(sp.N(x)) < 30 for cr in corners for x in cr)
    assert pts == [(0, 0)], pts
    assert sp.N(w1) > 0 and sp.N(w2) > 0
    print(f"L = {name}: eigen-widths {sp.nsimplify(w1)} (~{float(w1):.4f}), {sp.nsimplify(w2)} (~{float(w2):.4f});"
          f" lattice points of the forced parallelogram: {pts} -> contradiction")
    ok += 1

# ---------- (2) brute force over F_p in u-variables ----------
def matpow_apply(L, v, k):
    for _ in range(k):
        v = (L[0, 0] * v[0] + L[0, 1] * v[1], L[1, 0] * v[0] + L[1, 1] * v[1])
    return v

def kernel_dim_mod_p(rows, ncols, p):
    # rows: list of dicts col->coeff ; Gaussian elimination mod p, return nullity
    rows = [dict((c, v % p) for c, v in r.items() if v % p) for r in rows]
    rows = [r for r in rows if r]
    rank = 0; pivots = {}
    basis = []
    for r in rows:
        r = dict(r)
        for pc, pr in basis:
            if pc in r:
                f = r[pc]
                for c, v in pr.items():
                    r[c] = (r.get(c, 0) - f * v) % p
                    if r[c] == 0: del r[c]
        if r:
            pc = min(r); inv = pow(r[pc], p - 2, p)
            r = {c: v * inv % p for c, v in r.items()}
            # reduce existing basis
            nb = []
            for qc, qr in basis:
                if pc in qr:
                    f = qr[pc]
                    qr = dict(qr)
                    for c, v in r.items():
                        qr[c] = (qr.get(c, 0) - f * v) % p
                        if qr[c] == 0: del qr[c]
                nb.append((qc, qr))
            basis = nb + [(pc, r)]
    return ncols - len(basis)

R = 3
box = [(a, b) for a in range(-R, R + 1) for b in range(-R, R + 1)]
idx = {v: i for i, v in enumerate(box)}
for name, L in (("P^-1", P.inv()), ("P", P)):
    L = [[int(L[i, j]) for j in range(2)] for i in range(2)]
    Lm = sp.Matrix(L)
    for p in (2, 3, 5, 7):
        for kappa in range(1, p):
            for sgn in (1, -1):
                eqs = {}
                def add(expo, col, coef):
                    eqs.setdefault(expo, {}); eqs[expo][col] = eqs[expo].get(col, 0) + coef
                for v in box:
                    col = idx[v]
                    s1 = matpow_apply(Lm, v, 1); s2 = matpow_apply(Lm, v, 2)
                    add(tuple(s2), col, kappa * kappa)
                    add((s1[0] + 1, s1[1]), col, sgn * kappa)
                    add(tuple(s1), col, -3 * sgn * kappa)
                    add(v, col, 1)
                nul = kernel_dim_mod_p(list(eqs.values()), len(box), p)
                assert nul == 0, (name, p, kappa, sgn, nul)
    print(f"L = {name}: no nonzero D in F_p[u] on box [-{R},{R}]^2 for p in 2,3,5,7, all kappa, both signs")
    ok += 1

# ---------- (3) small 4-variable box with general monomial epsilon ----------
R4 = 1
box4 = list(itertools.product(range(-R4, R4 + 1), repeat=4))
idx4 = {v: i for i, v in enumerate(box4)}
Linv = P.inv()
def act(v, k):  # sigma^k on exponent (m1,m2,x1,x2), L acts on both blocks
    m = sp.Matrix(v[:2]); x = sp.Matrix(v[2:])
    Lk = Linv ** k
    m = Lk * m; x = Lk * x
    return (int(m[0]), int(m[1]), int(x[0]), int(x[1]))
for p in (2, 3):
    for kappa in range(1, p):
        for e in itertools.product(range(-1, 2), repeat=4):
            ea = tuple(a + b for a, b in zip(e, act(e, 1)))  # exponent of eps*sigma(eps)
            eqs = {}
            def add(expo, col, coef):
                eqs.setdefault(expo, {}); eqs[expo][col] = eqs[expo].get(col, 0) + coef
            for v in box4:
                col = idx4[v]
                s1 = act(v, 1); s2 = act(v, 2)
                add(tuple(a + b for a, b in zip(ea, s2)), col, kappa * kappa)
                t = tuple(a + b for a, b in zip(e, s1))
                add((t[0], t[1], t[2] + 1, t[3]), col, -kappa)
                add(t, col, 3 * kappa)
                add(v, col, 1)
            assert kernel_dim_mod_p(list(eqs.values()), len(box4), p) == 0
print("4-variable box [-1,1]^4, all monomial eps in [-1,1]^4, p = 2,3: no solution"); ok += 1
print(f"W12-C irreducibility checks: {ok} PASS")
