r"""Exact solver for a K-linear system  sum_j col_j k_j = target  (entries in F_2[mu^{+-1}]),
K = F_2(mu1, mu2), by evaluation at points of GF(2^20)^2 and sparse rational reconstruction.

Pipeline (all heuristic steps are only used to PROPOSE; the output is verified exactly over F_2):
 1. at a random point choose a small column set J with target in span (independent columns) and
    pivot rows I (|I| = |J|), so A[I,J] k = b[I] has a unique solution over K;
 2. rows are multiplied by monomials so all entries are polynomials;
 3. along a random line s + t*x reconstruct a random combination kappa = sum r_j k_j as P(t)/Q(t):
    gives the total degrees D_Q, D_N of the reduced common denominator and numerators;
 4. solve for the coefficients of Q (deg <= D_Q) and N = kappa*Q (deg <= D_N) from values at random
    points; normalise Q to F_2 coefficients;
 5. interpolate P_j = k_j * Q (deg <= D_N) at random points (multi-RHS);
 6. EXACT check over F_2[mu]: sum_j col_j P_j == target * Q on ALL rows (not just I).
"""
import random
import numpy as np
import numba as nb
import gf

EXP, LOG, Q1 = gf.EXP, gf.LOG, gf.Q1


@nb.njit(cache=True)
def gmul(a, b, EXP, LOG):
    if a == 0 or b == 0:
        return 0
    return EXP[(LOG[a] + LOG[b]) % 1048575]


@nb.njit(cache=True)
def ginv(a, EXP, LOG):
    return EXP[(1048575 - LOG[a]) % 1048575]


@nb.njit(cache=True)
def eval_entries(ptr, ma, mb, L1, L2, EXP):
    n = ptr.shape[0] - 1
    out = np.zeros(n, np.int32)
    for e in range(n):
        v = 0
        for k in range(ptr[e], ptr[e + 1]):
            v ^= EXP[(ma[k] * L1 + mb[k] * L2) % 1048575]
        out[e] = v
    return out


@nb.njit(cache=True)
def solve_sq(M, rhs, EXP, LOG):
    """Solve square M x = rhs (copies). returns (ok, x)."""
    n = M.shape[0]
    A = M.copy()
    b = rhs.copy()
    nr = b.shape[1]
    for c in range(n):
        p = -1
        for i in range(c, n):
            if A[i, c] != 0:
                p = i
                break
        if p < 0:
            return False, b
        if p != c:
            for j in range(n):
                t = A[c, j]; A[c, j] = A[p, j]; A[p, j] = t
            for j in range(nr):
                t = b[c, j]; b[c, j] = b[p, j]; b[p, j] = t
        inv = ginv(A[c, c], EXP, LOG)
        for j in range(c, n):
            A[c, j] = gmul(A[c, j], inv, EXP, LOG)
        for j in range(nr):
            b[c, j] = gmul(b[c, j], inv, EXP, LOG)
        for i in range(n):
            if i != c and A[i, c] != 0:
                f = A[i, c]
                for j in range(c, n):
                    if A[c, j] != 0:
                        A[i, j] ^= gmul(f, A[c, j], EXP, LOG)
                for j in range(nr):
                    if b[c, j] != 0:
                        b[i, j] ^= gmul(f, b[c, j], EXP, LOG)
    return True, b


@nb.njit(cache=True)
def nullspace_vec(M, EXP, LOG):
    """One nonzero nullspace vector of M (rows x cols) if nullity >= 1; also returns nullity."""
    R, C = M.shape
    A = M.copy()
    piv = np.full(C, -1, np.int64)
    r = 0
    for c in range(C):
        if r == R:
            break
        p = -1
        for i in range(r, R):
            if A[i, c] != 0:
                p = i
                break
        if p < 0:
            continue
        if p != r:
            for j in range(C):
                t = A[r, j]; A[r, j] = A[p, j]; A[p, j] = t
        inv = ginv(A[r, c], EXP, LOG)
        for j in range(c, C):
            A[r, j] = gmul(A[r, j], inv, EXP, LOG)
        for i in range(R):
            if i != r and A[i, c] != 0:
                f = A[i, c]
                for j in range(c, C):
                    if A[r, j] != 0:
                        A[i, j] ^= gmul(f, A[r, j], EXP, LOG)
        piv[c] = r
        r += 1
    nullity = C - r
    x = np.zeros(C, np.int32)
    fc = -1
    for c in range(C):
        if piv[c] < 0:
            fc = c
            break
    if fc < 0:
        return x, nullity
    x[fc] = 1
    for c in range(C):
        if piv[c] >= 0:
            x[c] = A[piv[c], fc]
    return x, nullity


def gpow(a, e):
    if a == 0:
        return 0
    return int(EXP[(int(LOG[a]) * e) % Q1])


def gm(a, b):
    return 0 if a == 0 or b == 0 else int(EXP[(int(LOG[a]) + int(LOG[b])) % Q1])


class Square:
    """A[I,J], b[I] with monomial row scaling, evaluable at points."""

    def __init__(self, cols, target, I_keys, J):
        self.J = J
        self.I = I_keys
        c = len(J)
        assert len(I_keys) == c
        # row min exponents
        rowmin = {}
        for k in I_keys:
            ms = []
            for j in J:
                ms += list(cols[j].get(k, ()))
            ms += list(target.get(k, ()))
            rowmin[k] = (min(m[0] for m in ms), min(m[1] for m in ms)) if ms else (0, 0)
        ptr, ma, mb = [0], [], []
        for k in I_keys:
            s = rowmin[k]
            for j in J:
                for m in cols[j].get(k, ()):
                    ma.append(m[0] - s[0]); mb.append(m[1] - s[1])
                ptr.append(len(ma))
        bptr, ba, bb = [0], [], []
        for k in I_keys:
            s = rowmin[k]
            for m in target.get(k, ()):
                ba.append(m[0] - s[0]); bb.append(m[1] - s[1])
            bptr.append(len(ba))
        self.ptr = np.array(ptr, np.int64); self.ma = np.array(ma, np.int64); self.mb = np.array(mb, np.int64)
        self.bptr = np.array(bptr, np.int64); self.ba = np.array(ba, np.int64); self.bb = np.array(bb, np.int64)
        self.c = c

    def solve_at(self, x1, x2):
        """x1, x2 nonzero field elements. Returns solution vector or None."""
        L1, L2 = int(LOG[x1]), int(LOG[x2])
        M = eval_entries(self.ptr, self.ma, self.mb, L1, L2, EXP).reshape(self.c, self.c)
        b = eval_entries(self.bptr, self.ba, self.bb, L1, L2, EXP).reshape(self.c, 1)
        ok, x = solve_sq(M, b, EXP, LOG)
        return x[:, 0].copy() if ok else None


def choose_J(cols, target, seed=0, order=None):
    """At a random point: minimal prefix (in 'order') of columns whose span contains target,
    restricted to pivot columns; returns (J, I_keys) or None."""
    import system
    rnd = random.Random(seed)
    L1, L2 = rnd.randrange(1, Q1), rnd.randrange(1, Q1)
    order = order if order is not None else list(range(len(cols)))
    A, b, keys = system.to_matrix([cols[j] for j in order], target, L1, L2)
    r, ok, x, piv = gf.solve(A, b)
    if not ok:
        return None
    # binary search the minimal prefix with target in span
    lo, hi = 1, len(order)
    while lo < hi:
        mid = (lo + hi) // 2
        r2, ok2, x2, piv2 = gf.solve(A[:, :mid], b)
        if ok2:
            hi = mid
        else:
            lo = mid + 1
    r2, ok2, x2, piv2 = gf.solve(A[:, :lo], b)
    pc = [c for c in range(lo) if piv2[c] >= 0]
    # restrict to columns with nonzero solution coefficient, recheck
    pc = [c for c in pc if x2[c] != 0]
    r3, ok3, x3, piv3 = gf.solve(A[:, pc], b)
    assert ok3 and r3 == len(pc)
    # choose independent rows: eliminate on transpose
    Asub = A[:, pc]
    rT, okT, xT, pivT = gf.solve(Asub.T.copy(), np.zeros(len(pc), np.int32))
    rows = [i for i in range(Asub.shape[0]) if pivT[i] >= 0]
    assert len(rows) == len(pc)
    inv = {v: k for k, v in keys.items()}
    return [order[c] for c in pc], [inv[i] for i in rows]


def unirat(ts, ys, Dmax=400):
    """Univariate rational reconstruction y = P/Q over GF(2^20); returns (degP, degQ) minimal."""
    n = len(ts)
    for D in range(0, Dmax + 1):
        # unknowns P_0..P_D, Q_0..Q_D; equations P(t) + y Q(t) = 0
        npts = 2 * D + 2 + 4
        if npts > n:
            return None
        M = np.zeros((npts, 2 * D + 2), np.int32)
        for i in range(npts):
            tp = 1
            for e in range(D + 1):
                M[i, e] = tp
                M[i, D + 1 + e] = gm(ys[i], tp)
                tp = gm(tp, ts[i])
        x, nul = nullspace_vec(M, EXP, LOG)
        if nul >= 1:
            Pc = x[:D + 1]; Qc = x[D + 1:]
            if not Qc.any():
                continue
            dP = max([e for e in range(D + 1) if Pc[e]] or [-1])
            dQ = max([e for e in range(D + 1) if Qc[e]])
            # verify on remaining points
            okv = True
            for i in range(npts, n):
                pv = 0; qv = 0; tp = 1
                for e in range(D + 1):
                    pv ^= gm(Pc[e], tp); qv ^= gm(Qc[e], tp); tp = gm(tp, ts[i])
                if pv != gm(ys[i], qv):
                    okv = False
                    break
            if okv:
                return dP, dQ, D
    return None


def degrees_on_line(sq, seed=1, npts=None, Dmax=300):
    rnd = random.Random(seed)
    s1, s2, d1, d2 = (rnd.randrange(1, Q1 + 1) for _ in range(4))
    r = [rnd.randrange(1, Q1 + 1) for _ in range(sq.c)]
    ts, ys = [], []
    npts = npts or (2 * Dmax + 30)
    t = 0
    while len(ts) < npts:
        t = rnd.randrange(1, Q1 + 1)
        x1 = s1 ^ gm(t, d1); x2 = s2 ^ gm(t, d2)
        if x1 == 0 or x2 == 0:
            continue
        sol = sq.solve_at(x1, x2)
        if sol is None:
            continue
        kap = 0
        for j in range(sq.c):
            kap ^= gm(r[j], int(sol[j]))
        ts.append(t); ys.append(kap)
        if len(ts) >= 40 and len(ts) % 40 == 0:
            res = unirat(ts, ys, Dmax=(len(ts) - 10) // 2)
            if res is not None and 2 * res[2] + 20 < len(ts):
                return res, r
    return unirat(ts, ys, Dmax), r


def monos(D):
    return [(a, e - a) for e in range(D + 1) for a in range(e + 1)]


def reconstruct(sq, DQ, DN, seed=2, extra=30):
    """Return (Qpoly, [Pj polys]) as dicts monomial->GF value, Q normalised to F_2 (or None)."""
    rnd = random.Random(seed)
    r = [rnd.randrange(1, Q1 + 1) for _ in range(sq.c)]
    mQ, mN = monos(DQ), monos(DN)
    need = len(mQ) + len(mN) + extra
    pts, sols = [], []
    while len(pts) < need:
        x1, x2 = rnd.randrange(1, Q1 + 1), rnd.randrange(1, Q1 + 1)
        sol = sq.solve_at(x1, x2)
        if sol is None:
            continue
        pts.append((x1, x2)); sols.append(sol)
    M = np.zeros((need, len(mQ) + len(mN)), np.int32)
    for i, ((x1, x2), sol) in enumerate(zip(pts, sols)):
        kap = 0
        for j in range(sq.c):
            kap ^= gm(r[j], int(sol[j]))
        for c, (a, b) in enumerate(mQ):
            M[i, c] = gm(kap, gm(gpow(x1, a), gpow(x2, b)))
        for c, (a, b) in enumerate(mN):
            M[i, len(mQ) + c] = gm(gpow(x1, a), gpow(x2, b))
    x, nul = nullspace_vec(M, EXP, LOG)
    if nul != 1:
        return None, 'nullity %d' % nul
    qc = x[:len(mQ)]
    nz = [int(v) for v in qc if v]
    if not nz:
        return None, 'Q zero'
    sc = int(ginv(nz[0], EXP, LOG))
    Qp = {}
    for c, (a, b) in enumerate(mQ):
        v = gm(int(qc[c]), sc)
        if v not in (0, 1):
            return None, 'Q not over F_2'
        if v:
            Qp[(a, b)] = 1
    # numerators: P_j(pt) = sol_j * Q(pt); multi-RHS interpolation on first len(mN)+extra points
    V = np.zeros((need, len(mN)), np.int32)
    Y = np.zeros((need, sq.c), np.int32)
    for i, ((x1, x2), sol) in enumerate(zip(pts, sols)):
        qv = 0
        for (a, b) in Qp:
            qv ^= gm(gpow(x1, a), gpow(x2, b))
        for c, (a, b) in enumerate(mN):
            V[i, c] = gm(gpow(x1, a), gpow(x2, b))
        for j in range(sq.c):
            Y[i, j] = gm(int(sol[j]), qv)
    # least-squares-free: pick independent rows via elimination on [V|Y]
    A = V.copy(); B = Y.copy()
    r_, ok_, piv = _rowsolve(A, B)
    if not ok_:
        return None, 'numerator interpolation inconsistent'
    Ps = []
    for j in range(sq.c):
        pj = {}
        for c, (a, b) in enumerate(mN):
            v = int(piv[c, j]) if True else 0
            if v not in (0, 1):
                return None, 'P not over F_2'
            if v:
                pj[(a, b)] = 1
        Ps.append(pj)
    return (Qp, Ps), 'ok'


@nb.njit(cache=True)
def _rowsolve_nb(A, B, EXP, LOG):
    R, C = A.shape
    nr = B.shape[1]
    piv = np.full(C, -1, np.int64)
    r = 0
    for c in range(C):
        p = -1
        for i in range(r, R):
            if A[i, c] != 0:
                p = i
                break
        if p < 0:
            continue
        if p != r:
            for j in range(C):
                t = A[r, j]; A[r, j] = A[p, j]; A[p, j] = t
            for j in range(nr):
                t = B[r, j]; B[r, j] = B[p, j]; B[p, j] = t
        inv = ginv(A[r, c], EXP, LOG)
        for j in range(c, C):
            A[r, j] = gmul(A[r, j], inv, EXP, LOG)
        for j in range(nr):
            B[r, j] = gmul(B[r, j], inv, EXP, LOG)
        for i in range(R):
            if i != r and A[i, c] != 0:
                f = A[i, c]
                for j in range(c, C):
                    if A[r, j] != 0:
                        A[i, j] ^= gmul(f, A[r, j], EXP, LOG)
                for j in range(nr):
                    if B[r, j] != 0:
                        B[i, j] ^= gmul(f, B[r, j], EXP, LOG)
        piv[c] = r
        r += 1
    ok = r == C
    for i in range(r, R):
        for j in range(nr):
            if B[i, j] != 0:
                ok = False
    X = np.zeros((C, nr), np.int32)
    if ok:
        for c in range(C):
            X[c, :] = B[piv[c], :]
    return r, ok, X


def _rowsolve(A, B):
    return _rowsolve_nb(A, B, EXP, LOG)


def exact_check(cols, target, J, Qp, Ps, rowmin_shift=None):
    """Exact over F_2: sum_j cols[J[j]] * (P_j * m_row^{-1}...)  -- we work with unscaled cols:
    since only rows were scaled by monomials, the identity A k = b with k_j = P_j/Q is
    sum_j col_j P_j = target * Q exactly (Laurent, F_2)."""
    acc = {}
    def addp(key, poly):
        s = acc.get(key, set())
        s ^= poly
        acc[key] = s
    for j, pj in zip(J, Ps):
        if not pj:
            continue
        P = frozenset(pj)
        for k, p in cols[j].items():
            prod = set()
            for (a, b) in p:
                for (c, d) in P:
                    prod ^= {(a + c, b + d)}
            addp(k, prod)
    Qf = frozenset(Qp)
    for k, p in target.items():
        prod = set()
        for (a, b) in p:
            for (c, d) in Qf:
                prod ^= {(a + c, b + d)}
        addp(k, prod)
    return all(not v for v in acc.values())


def _unirat_try(ts, ys, D):
    n = len(ts)
    npts = 2 * D + 2 + 4
    if npts > n:
        return None
    M = np.zeros((npts, 2 * D + 2), np.int32)
    for i in range(npts):
        tp = 1
        for e in range(D + 1):
            M[i, e] = tp
            M[i, D + 1 + e] = gm(ys[i], tp)
            tp = gm(tp, ts[i])
    x, nul = nullspace_vec(M, EXP, LOG)
    if nul < 1:
        return None
    Pc = x[:D + 1]; Qc = x[D + 1:]
    if not Qc.any():
        return None
    for i in range(npts, n):
        pv = 0; qv = 0; tp = 1
        for e in range(D + 1):
            pv ^= gm(int(Pc[e]), tp); qv ^= gm(int(Qc[e]), tp); tp = gm(tp, ts[i])
        if pv != gm(ys[i], qv):
            return None
    return Pc, Qc, D


def unirat_full(ts, ys, Dmax=400):
    """Minimal-D rational fit (binary search on D; solvability is monotone in D)."""
    Dmax = min(Dmax, (len(ts) - 6) // 2 - 1)
    if Dmax < 0:
        return None
    top = _unirat_try(ts, ys, Dmax)
    if top is None:
        return None
    lo, hi, best = 0, Dmax, top
    while lo < hi:
        mid = (lo + hi) // 2
        r = _unirat_try(ts, ys, mid)
        if r is not None:
            hi, best = mid, r
        else:
            lo = mid + 1
    return best if best[2] == lo else _unirat_try(ts, ys, lo)


def axis_degrees(sq, var, r, seed=11, step=40, Dmax=600):
    """Fix the other variable at a random beta; reconstruct kappa as a Laurent rational function of
    mu_var. Returns (dq, nlo, nhi): Q (monomial-free) has var-degree dq, N=kappa*Q has var-exponents
    in [nlo, nhi]."""
    rnd = random.Random(seed + var)
    beta = rnd.randrange(1, Q1 + 1)
    ts, ys = [], []
    while True:
        t = rnd.randrange(1, Q1 + 1)
        x1, x2 = (t, beta) if var == 0 else (beta, t)
        sol = sq.solve_at(x1, x2)
        if sol is None:
            continue
        kap = 0
        for j in range(sq.c):
            kap ^= gm(r[j], int(sol[j]))
        ts.append(t); ys.append(kap)
        if len(ts) >= step and len(ts) == step:
            step = int(step * 1.5) + 10
            res = unirat_full(ts, ys, Dmax=(len(ts) - 20) // 2)
            if res is not None and 2 * res[2] + 20 < len(ts):
                Pc, Qc, D = res
                nzP = [e for e in range(D + 1) if Pc[e]]
                nzQ = [e for e in range(D + 1) if Qc[e]]
                oq = nzQ[0]
                return nzQ[-1] - oq, nzP[0] - oq, nzP[-1] - oq
            if len(ts) > 2 * Dmax + 40:
                return None


def reconstruct_box(sq, mQ, mN, seed=2, extra=30, r=None):
    """As reconstruct() but with explicit monomial lists (Laurent allowed in mN)."""
    rnd = random.Random(seed)
    r = r or [rnd.randrange(1, Q1 + 1) for _ in range(sq.c)]
    need = len(mQ) + len(mN) + extra
    pts, sols = [], []
    while len(pts) < need:
        x1, x2 = rnd.randrange(1, Q1 + 1), rnd.randrange(1, Q1 + 1)
        sol = sq.solve_at(x1, x2)
        if sol is None:
            continue
        pts.append((x1, x2)); sols.append(sol)
    def mval(x1, x2, a, b):
        return gm(gpow(x1, a % Q1), gpow(x2, b % Q1))
    M = np.zeros((need, len(mQ) + len(mN)), np.int32)
    for i, ((x1, x2), sol) in enumerate(zip(pts, sols)):
        kap = 0
        for j in range(sq.c):
            kap ^= gm(r[j], int(sol[j]))
        for c, (a, b) in enumerate(mQ):
            M[i, c] = gm(kap, mval(x1, x2, a, b))
        for c, (a, b) in enumerate(mN):
            M[i, len(mQ) + c] = mval(x1, x2, a, b)
    x, nul = nullspace_vec(M, EXP, LOG)
    if nul != 1:
        return None, 'nullity %d' % nul
    qc = x[:len(mQ)]
    nz = [int(v) for v in qc if v]
    if not nz:
        return None, 'Q zero'
    sc = int(ginv(nz[0], EXP, LOG))
    Qp = {}
    for c, (a, b) in enumerate(mQ):
        v = gm(int(qc[c]), sc)
        if v not in (0, 1):
            return None, 'Q not over F_2'
        if v:
            Qp[(a, b)] = 1
    V = np.zeros((need, len(mN)), np.int32)
    Y = np.zeros((need, sq.c), np.int32)
    for i, ((x1, x2), sol) in enumerate(zip(pts, sols)):
        qv = 0
        for (a, b) in Qp:
            qv ^= mval(x1, x2, a, b)
        for c, (a, b) in enumerate(mN):
            V[i, c] = mval(x1, x2, a, b)
        for j in range(sq.c):
            Y[i, j] = gm(int(sol[j]), qv)
    r_, ok_, X = _rowsolve(V, Y)
    if not ok_:
        return None, 'numerator interpolation inconsistent'
    Ps = []
    for j in range(sq.c):
        pj = {}
        for c, (a, b) in enumerate(mN):
            v = int(X[c, j])
            if v not in (0, 1):
                return None, 'P not over F_2'
            if v:
                pj[(a, b)] = 1
        Ps.append(pj)
    return (Qp, Ps), 'ok'


def minimize_J(cols, target, J, seed=0):
    """Greedy inclusion-minimal subset of J whose span (at a random point) contains target.
    Returns (J', I_keys)."""
    import system
    rnd = random.Random(1000 + seed)
    L1, L2 = rnd.randrange(1, Q1), rnd.randrange(1, Q1)
    A, b, keys = system.to_matrix([cols[j] for j in J], target, L1, L2)
    alive = list(range(len(J)))
    for c in sorted(range(len(J)), reverse=True):
        trial = [x for x in alive if x != c]
        if not trial:
            continue
        r2, ok2, x2, piv2 = gf.solve(A[:, trial], b)
        if ok2:
            alive = trial
    Asub = A[:, alive]
    rT, okT, xT, pivT = gf.solve(Asub.T.copy(), np.zeros(len(alive), np.int32))
    rows = [i for i in range(Asub.shape[0]) if pivT[i] >= 0]
    assert len(rows) == len(alive)
    inv = {v: k for k, v in keys.items()}
    return [J[c] for c in alive], [inv[i] for i in rows]


def _line_fit(sq, r, fixed_var, fixed_val, dq, nlo, nhi, rnd, extra=4, want_P=False):
    """On the line mu_{fixed_var} = fixed_val: fit Q (exponents 0..dq) and N = kappa Q (nlo..nhi) in the
    free variable; optionally numerators P_j (nlo..nhi).  Returns (Qc, Pc or None) arrays of GF values."""
    nQ, nN = dq + 1, nhi - nlo + 1
    need = nQ + nN + extra
    ts, sols = [], []
    while len(ts) < need:
        t = rnd.randrange(1, Q1 + 1)
        x1, x2 = (fixed_val, t) if fixed_var == 0 else (t, fixed_val)
        sol = sq.solve_at(x1, x2)
        if sol is None:
            continue
        ts.append(t); sols.append(sol)
    M = np.zeros((need, nQ + nN), np.int32)
    for i, (t, sol) in enumerate(zip(ts, sols)):
        kap = 0
        for j in range(sq.c):
            kap ^= gm(r[j], int(sol[j]))
        for e in range(nQ):
            M[i, e] = gm(kap, gpow(t, e))
        for e in range(nN):
            M[i, nQ + e] = gpow(t, (nlo + e) % Q1)
    x, nul = nullspace_vec(M, EXP, LOG)
    if nul != 1:
        return None, None
    Qc = x[:nQ].copy()
    if not want_P:
        return Qc, None
    Vm = np.zeros((need, nN), np.int32)
    Y = np.zeros((need, sq.c), np.int32)
    for i, (t, sol) in enumerate(zip(ts, sols)):
        qv = 0
        for e in range(nQ):
            qv ^= gm(int(Qc[e]), gpow(t, e))
        for e in range(nN):
            Vm[i, e] = gpow(t, (nlo + e) % Q1)
        for j in range(sq.c):
            Y[i, j] = gm(int(sol[j]), qv)
    rk, ok, X = _rowsolve(Vm, Y)
    if not ok:
        return None, None
    return Qc, X


def _peval(coeffs, t, lo=0):
    v = 0
    for e, c in enumerate(coeffs):
        if c:
            v ^= gm(int(c), gpow(t, (lo + e) % Q1))
    return v


def reconstruct_tensor(sq, r, a0, a1, seed=3, extra_lines=3, verbose=False):
    """Tensor (line-by-line) reconstruction of Q and P_j; see module notes. Returns ((Qp, Ps), msg)."""
    rnd = random.Random(seed)
    dq1, n1lo, n1hi = a0
    dq2, n2lo, n2hi = a1
    alpha0 = rnd.randrange(1, Q1 + 1)
    q0, _ = _line_fit(sq, r, 0, alpha0, dq2, n2lo, n2hi, rnd)
    if q0 is None:
        return None, 'q0 fit failed'
    nz = [e for e in range(dq2 + 1) if q0[e]]
    lcinv = int(ginv(int(q0[nz[-1]]), EXP, LOG))
    q0 = np.array([gm(int(c), lcinv) for c in q0], np.int64)
    nlines = max(dq2 + 1, n2hi - n2lo + 1) + extra_lines
    import os, multiprocessing as mp
    global _G
    _G = (sq, r, dq1, n1lo, n1hi, alpha0, q0)
    cand = [(rnd.randrange(1, Q1 + 1), rnd.randrange(1 << 30)) for _ in range(nlines + 8)]
    nproc = int(os.environ.get('NPROC', '4'))
    if nproc > 1:
        with mp.get_context('fork').Pool(nproc) as pool:
            outs = pool.map(_line_job, cand, chunksize=1)
    else:
        outs = [_line_job(cb) for cb in cand]
    betas, Qrows, Prows = [], [], []
    for o in outs:
        if o is not None and len(betas) < nlines:
            betas.append(o[0]); Qrows.append(o[1]); Prows.append(o[2])
    if len(betas) < nlines:
        return None, 'too few good lines'
    nb_ = len(betas)
    # interpolate in mu2: Q coefficient of mu1^a is a poly in mu2 with exponents 0..dq2
    VQ = np.zeros((nb_, dq2 + 1), np.int32)
    VP = np.zeros((nb_, n2hi - n2lo + 1), np.int32)
    for i, b in enumerate(betas):
        for e in range(dq2 + 1):
            VQ[i, e] = gpow(b, e)
        for e in range(n2hi - n2lo + 1):
            VP[i, e] = gpow(b, (n2lo + e) % Q1)
    YQ = np.array([[int(Qrows[i][a]) for a in range(dq1 + 1)] for i in range(nb_)], np.int32)
    rk, ok, XQ = _rowsolve(VQ.copy(), YQ)
    if not ok:
        return None, 'Q mu2-interpolation inconsistent'
    nz = [int(v) for v in XQ.flatten() if v]
    if not nz:
        return None, 'Q zero'
    sc = int(ginv(nz[0], EXP, LOG))
    Qp = {}
    for a in range(dq1 + 1):
        for e in range(dq2 + 1):
            v = gm(int(XQ[e, a]), sc)
            if v not in (0, 1):
                return None, 'Q not over F_2'
            if v:
                Qp[(a, e)] = 1
    nN1 = n1hi - n1lo + 1
    Ps = [dict() for _ in range(sq.c)]
    # YP columns: (j, a) flattened
    YP = np.zeros((nb_, sq.c * nN1), np.int32)
    for i in range(nb_):
        X = Prows[i]  # shape (nN1, c)
        YP[i, :] = X.T.reshape(-1)
    rk, ok, XP = _rowsolve(VP.copy(), YP)
    if not ok:
        return None, 'P mu2-interpolation inconsistent'
    for j in range(sq.c):
        for a in range(nN1):
            col = j * nN1 + a
            for e in range(n2hi - n2lo + 1):
                v = gm(int(XP[e, col]), sc)
                if v not in (0, 1):
                    return None, 'P not over F_2'
                if v:
                    Ps[j][(n1lo + a, n2lo + e)] = 1
    return (Qp, Ps), 'ok'


_G = None


def _line_job(cb):
    beta, sd = cb
    sq, r, dq1, n1lo, n1hi, alpha0, q0 = _G
    rnd = random.Random(sd)
    Qc, X = _line_fit(sq, r, 1, beta, dq1, n1lo, n1hi, rnd, want_P=True)
    if Qc is None:
        return None
    cur = _peval(Qc, alpha0)
    want = _peval(q0, beta)
    if cur == 0 or want == 0:
        return None
    sc = gm(want, int(ginv(cur, EXP, LOG)))
    Qc = np.array([gm(int(c), sc) for c in Qc], np.int32)
    X = np.array([[gm(int(v), sc) for v in row] for row in X], np.int32)
    return beta, Qc, X
