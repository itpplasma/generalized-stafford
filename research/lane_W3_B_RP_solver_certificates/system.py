r"""Build the K-linear systems for  1 in dR + f dR  in R_P (K = F_2(mu1,mu2) central in T).

Mode 'psi' (d = w + t, t in T; exact reduction, proved in ANALYSIS.md section 1):
  for r in R with w-degrees >= -L put Phi_L(r) = sum_{k=0}^{L} Q_k r'_{-k}, where r' is r after the
  top reduction  w^n c -> w^{n-1} alpha^{-(n-1)}(t) c  (n >= 1) and Q_k = alpha^L(t)...alpha^{k+1}(t).
  Then r == w^{-L} Phi_L(r) mod dR.  Unknown V = sum_g g k_g (g = w^n u^x z^l, k_g in K);
  system  sum_g Phi_L(f d g) k_g = Q_0 .   Any solution gives f d V - 1 in dR.
Mode 'R': unknowns U, V; columns d g and f d g; target 1.
Columns are dicts row-key -> poly (row-key = T-monomial (x1,x2,l) or (n,x1,x2,l)).
"""
import itertools
import numpy as np
import rp
import gf


def top_reduce_phi(r, t, L):
    """Phi_L(r) for d = w + t."""
    r = {n: dict(tt) for n, tt in r.items()}
    lo, hi = (min(r), max(r)) if r else (0, 0)
    assert lo >= -L, (lo, L)
    for n in range(hi, 0, -1):
        if n in r:
            c = r.pop(n)
            r[n - 1] = rp.tadd(r.get(n - 1, {}), rp.tmul(rp.talpha(t, -(n - 1)), c))
    out = {}
    # Q_L = 1, Q_{k-1} = Q_k alpha^k(t)
    Qs = {L: rp.TONE}
    for k in range(L, 0, -1):
        Qs[k - 1] = rp.tmul(Qs[k], rp.talpha(t, k))
    for k in range(0, L + 1):
        if -k in r:
            out = rp.tadd(out, rp.tmul(Qs[k], r[-k]))
    return out, Qs[0]


def tbox(xr, lr):
    return [(x1, x2, l) for x1 in range(xr[0], xr[1] + 1) for x2 in range(xr[0], xr[1] + 1)
            for l in range(lr[0], lr[1] + 1)]


def build_psi(t, f, nr, xr, lr, L=None):
    d = rp.radd(rp.gen('w'), rp.RT(t))
    fd = rp.rmul(f, d)
    if L is None:
        L = max(0, -(min(fd) + nr[0]))
    cols, labels = [], []
    tb = tbox(xr, lr)
    Q0 = None
    for n in range(nr[0], nr[1] + 1):
        base, Q0 = top_reduce_phi(rp.rmul(fd, rp.RT(rp.TONE, n)), t, L)
        for (x1, x2, l) in tb:
            cols.append(rp.tmono_mul_right(base, (x1, x2), l))
            labels.append(('V', n, x1, x2, l))
    if Q0 is None:
        Q0 = top_reduce_phi({0: rp.TONE}, t, L)[1]
    return cols, labels, Q0, L


def rkeys(r):
    out = {}
    for n, tt in r.items():
        for (x1, x2, l), p in tt.items():
            out[(n, x1, x2, l)] = p
    return out


def build_R(d, f, nr, xr, lr, nrU=None, xrU=None, lrU=None):
    fd = rp.rmul(f, d)
    cols, labels = [], []
    nrU = nrU or nr; xrU = xrU or xr; lrU = lrU or lr
    for n in range(nrU[0], nrU[1] + 1):
        base = rp.rmul(d, rp.RT(rp.TONE, n))
        for (x1, x2, l) in tbox(xrU, lrU):
            cols.append(rkeys({m: rp.tmono_mul_right(tt, (x1, x2), l) for m, tt in base.items()}))
            labels.append(('U', n, x1, x2, l))
    for n in range(nr[0], nr[1] + 1):
        base = rp.rmul(fd, rp.RT(rp.TONE, n))
        for (x1, x2, l) in tbox(xr, lr):
            cols.append(rkeys({m: rp.tmono_mul_right(tt, (x1, x2), l) for m, tt in base.items()}))
            labels.append(('V', n, x1, x2, l))
    target = {(0, 0, 0, 0): rp.ONEP}
    return cols, labels, target


def to_matrix(cols, target, L1, L2):
    keys = {}
    for k in target:
        keys.setdefault(k, len(keys))
    for c in cols:
        for k in c:
            keys.setdefault(k, len(keys))
    A = np.zeros((len(keys), len(cols)), dtype=np.int32)
    for j, c in enumerate(cols):
        for k, p in c.items():
            A[keys[k], j] = gf.ev_poly(p, L1, L2)
    b = np.zeros(len(keys), dtype=np.int32)
    for k, p in target.items():
        b[keys[k]] = gf.ev_poly(p, L1, L2)
    return A, b, keys


def screen(cols, target, seed=0):
    import random
    rnd = random.Random(seed)
    L1, L2 = rnd.randrange(1, gf.Q1), rnd.randrange(1, gf.Q1)
    A, b, keys = to_matrix(cols, target, L1, L2)
    r, ok, x, piv = gf.solve(A, b)
    return dict(rank=r, ok=ok, ncols=A.shape[1], nrows=A.shape[0], x=x, piv=piv, pt=(L1, L2))


# ---------------- mode 'C': d = 1 + u + v  (d in C = K[u^{+-1}, v^{+-1}]) ----------------
# dR = sum_n w^n d_n T with d_n = alpha^{-n}(d) = 1 + u^{p_n} + u^{q_n}, (p_n, q_n) = columns of P^{-n};
# d_n T = sum_l (d_n C) z^l, so r in dR iff every (n,l) coefficient c_{n,l} in C (written w^n c z^l)
# is divisible by d_n.  In coordinates U = u^{p_n}, V = u^{q_n}: d_n = 1+U+V and
# c in d_n C  iff  c(U, 1+U) = 0  in K(U)  iff  (1+U)^B c(U, 1+U) = 0 in K[U^{+-1}].
def _binom_row(b):
    """(1+U)^b over F_2 for b >= 0: set of exponents."""
    return frozenset(e for e in range(b + 1) if (b & e) == e)


def c_rows(r, B):
    """Map R-element r to dict row-key (n, l, e) -> poly, applying ev_n on each (n,l) component."""
    out = {}
    for n, tt in r.items():
        M = rp.Pn(n)   # x = a p_n + b q_n  <=>  (a,b) = P^n x
        for (x1, x2, l), p in tt.items():
            a, b = rp.mv(M, (x1, x2))
            assert b + B >= 0, (b, B)
            for e in _binom_row(b + B):
                k = (n, l, a + e)
                s = out.get(k, frozenset()) ^ p
                if s:
                    out[k] = s
                else:
                    out.pop(k, None)
    return out


def build_C(f, nr, xr, lr, B=None):
    d = rp.parse('one+u+v')
    fd = rp.rmul(f, d)
    raw, labels = [], []
    for n in range(nr[0], nr[1] + 1):
        base = rp.rmul(fd, rp.RT(rp.TONE, n))
        for (x1, x2, l) in tbox(xr, lr):
            raw.append({m: rp.tmono_mul_right(tt, (x1, x2), l) for m, tt in base.items()})
            labels.append(('V', n, x1, x2, l))
    if B is None:
        B = 0
        for r in raw:
            for n, tt in r.items():
                M = rp.Pn(n)
                for (x1, x2, l) in tt:
                    B = max(B, -rp.mv(M, (x1, x2))[1])
    cols = [c_rows(r, B) for r in raw]
    target = c_rows({0: rp.TONE}, B)
    return cols, labels, target, B
