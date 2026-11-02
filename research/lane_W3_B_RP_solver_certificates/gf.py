"""GF(2^20) arithmetic and dense Gaussian elimination (numba). Heuristic screening only."""
import numpy as np
import numba as nb

MBITS = 20
Q1 = (1 << MBITS) - 1
POLY = (1 << 20) | (1 << 3) | 1  # x^20 + x^3 + 1 (primitive; checked below)
EXP = np.zeros(2 * Q1 + 2, dtype=np.int32)
LOG = np.zeros(Q1 + 1, dtype=np.int64)
_x = 1
for _i in range(Q1):
    EXP[_i] = _x
    LOG[_x] = _i
    _x <<= 1
    if _x >> MBITS:
        _x ^= POLY
assert _x == 1
EXP[Q1:2 * Q1] = EXP[:Q1]
assert len(np.unique(EXP[:Q1])) == Q1


def ev_poly(p, L1, L2):
    """Evaluate F_2 Laurent poly (iterable of (m1,m2)) at point with logs L1,L2."""
    v = 0
    for (a, b) in p:
        v ^= int(EXP[(a * L1 + b * L2) % Q1])
    return v


@nb.njit(cache=True)
def _mul(a, b, EXP, LOG):
    if a == 0 or b == 0:
        return 0
    return EXP[(LOG[a] + LOG[b]) % 1048575]


@nb.njit(cache=True)
def eliminate(A, b, EXP, LOG):
    """Row-reduce [A|b] in place (A: E x N int32). Returns (rank, solvable, pivcols array, pivrows).
    After return, A is in reduced row echelon form restricted to pivot rows 0..rank-1."""
    E, N = A.shape
    Q = 1048575
    piv = np.full(N, -1, np.int64)
    r = 0
    nzidx = np.empty(N + 1, np.int64)
    logrow = np.empty(N + 1, np.int64)
    for c in range(N):
        if r == E:
            break
        p = -1
        for i in range(r, E):
            if A[i, c] != 0:
                p = i
                break
        if p < 0:
            continue
        if p != r:
            for j in range(N):
                t = A[r, j]; A[r, j] = A[p, j]; A[p, j] = t
            t = b[r]; b[r] = b[p]; b[p] = t
        inv = EXP[(Q - LOG[A[r, c]]) % Q]
        li = LOG[inv]
        cnt = 0
        for j in range(c, N):
            if A[r, j] != 0:
                A[r, j] = EXP[(LOG[A[r, j]] + li) % Q]
                nzidx[cnt] = j
                logrow[cnt] = LOG[A[r, j]]
                cnt += 1
        if b[r] != 0:
            b[r] = EXP[(LOG[b[r]] + li) % Q]
        lb = LOG[b[r]] if b[r] != 0 else -1
        for i in range(E):
            if i == r:
                continue
            f = A[i, c]
            if f == 0:
                continue
            lf = LOG[f]
            for k in range(cnt):
                j = nzidx[k]
                A[i, j] ^= EXP[(lf + logrow[k]) % Q]
            if lb >= 0:
                b[i] ^= EXP[(lf + lb) % Q]
        piv[c] = r
        r += 1
    solvable = True
    for i in range(r, E):
        if b[i] != 0:
            solvable = False
            break
    return r, solvable, piv


def solve(A, b):
    """Return (rank, solvable, x) with x a particular solution (free vars 0)."""
    A = A.astype(np.int32).copy()
    b = b.astype(np.int32).copy()
    r, ok, piv = eliminate(A, b, EXP, LOG)
    x = np.zeros(A.shape[1], dtype=np.int64)
    if ok:
        for c in range(A.shape[1]):
            if piv[c] >= 0:
                x[c] = b[piv[c]]
    return r, ok, x, piv
