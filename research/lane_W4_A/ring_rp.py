r"""Exact arithmetic for the candidate ring R_P (L4 falsifier lane).

R_P = F_p[Gfull] localized at S = F_p[Lambda] \ {0}, where Gfull has normal-form
elements mu^m u^x z^l w^n  (m, x in Z^2; l, n in Z) with group law

  (m,x,l,n)(m',x',l',n') = (m + P^n m' + l * <1,...>(P^n x'),  x + P^n x',  l+l',  n+n')

where for y in Z^2 the term "l*P^n x'" means the Z^2-vector l*(P^n x'), i.e.
z u^y z^-1 = mu^y u^y, w u^x w^-1 = u^{P x}, w mu^m w^-1 = mu^{P m}, w z = z w.
Lambda = {(m,0,0,0)} is central in Gamma = <mu,u,z> and normalized by w.

R_P = K *_c G with K = F_p(mu1,mu2), G = Gfull/Lambda = Z^3 x|_{P+1} Z.

Elements of F_p[Gfull] are dicts {(m1,m2,x1,x2,l,n): coeff mod p}.
All arithmetic is exact over F_p.
"""
import itertools
import numpy as np

P = np.array([[2, 1], [1, 1]], dtype=np.int64)   # columns: P e1=(2,1), P e2=(1,1); det 1
PINV = np.array([[1, -1], [-1, 2]], dtype=np.int64)
_pow_cache = {}


def set_P(M):
    global P, PINV, _pow_cache
    P = np.array(M, dtype=np.int64)
    det = int(round(np.linalg.det(P)))
    assert det in (1, -1)
    PINV = np.array([[P[1, 1], -P[0, 1]], [-P[1, 0], P[0, 0]]], dtype=np.int64) * det
    assert (P @ PINV == np.eye(2, dtype=np.int64)).all()
    _pow_cache = {}


def Ppow(n):
    if n not in _pow_cache:
        M = np.eye(2, dtype=np.int64)
        B = P if n >= 0 else PINV
        for _ in range(abs(n)):
            M = M @ B
        _pow_cache[n] = M
    return _pow_cache[n]


def gmul(g, h):
    m1, m2, x1, x2, l, n = g
    a1, a2, y1, y2, l2, n2 = h
    M = Ppow(n)
    pm1 = M[0, 0] * a1 + M[0, 1] * a2
    pm2 = M[1, 0] * a1 + M[1, 1] * a2
    py1 = M[0, 0] * y1 + M[0, 1] * y2
    py2 = M[1, 0] * y1 + M[1, 1] * y2
    return (int(m1 + pm1 + l * py1), int(m2 + pm2 + l * py2),
            int(x1 + py1), int(x2 + py2), l + l2, n + n2)


E = (0, 0, 0, 0, 0, 0)


def ginv(g):
    m1, m2, x1, x2, l, n = g
    # solve g h = E
    M = Ppow(-n)
    y = M @ np.array([-x1, -x2])
    # (m + P^n a + l P^n y) = 0 with P^n y = -x
    t = -np.array([m1, m2]) + l * np.array([x1, x2])  # P^n a = -m - l*(P^n y) = -m + l x
    a = M @ t
    h = (int(a[0]), int(a[1]), int(y[0]), int(y[1]), -l, -n)
    assert gmul(g, h) == E and gmul(h, g) == E
    return h


class El:
    __slots__ = ("c", "p")

    def __init__(self, c, p):
        self.p = p
        self.c = {k: v % p for k, v in c.items() if v % p}

    def __add__(self, o):
        o = lift(o, self.p)
        c = dict(self.c)
        for k, v in o.c.items():
            c[k] = (c.get(k, 0) + v) % self.p
        return El(c, self.p)

    __radd__ = __add__

    def __neg__(self):
        return El({k: -v for k, v in self.c.items()}, self.p)

    def __sub__(self, o):
        return self + (-lift(o, self.p))

    def __rsub__(self, o):
        return lift(o, self.p) - self

    def __mul__(self, o):
        o = lift(o, self.p)
        c = {}
        for g, a in self.c.items():
            for h, b in o.c.items():
                k = gmul(g, h)
                c[k] = (c.get(k, 0) + a * b) % self.p
        return El(c, self.p)

    def __rmul__(self, o):
        return lift(o, self.p) * self

    def iszero(self):
        return not self.c

    def __repr__(self):
        return " + ".join(f"{v}*{k}" for k, v in sorted(self.c.items())) or "0"


def lift(o, p):
    if isinstance(o, El):
        return o
    return El({E: int(o)}, p)


def mono(p, m=(0, 0), x=(0, 0), l=0, n=0, coeff=1):
    return El({(m[0], m[1], x[0], x[1], l, n): coeff}, p)


def gens(p):
    return dict(
        one=mono(p), mu1=mono(p, m=(1, 0)), mu2=mono(p, m=(0, 1)),
        u=mono(p, x=(1, 0)), v=mono(p, x=(0, 1)), z=mono(p, l=1), w=mono(p, n=1),
        ui=mono(p, x=(-1, 0)), vi=mono(p, x=(0, -1)), zi=mono(p, l=-1), wi=mono(p, n=-1),
        mu1i=mono(p, m=(-1, 0)), mu2i=mono(p, m=(0, -1)))


def is_lambda(g):
    return g[2] == 0 and g[3] == 0 and g[4] == 0 and g[5] == 0


# ---------------- GF(p) linear algebra ----------------

def rank_mod_p(A, p):
    A = A.copy() % p
    rows, cols = A.shape
    r = 0
    for c in range(cols):
        if r == rows:
            break
        piv = np.nonzero(A[r:, c])[0]
        if len(piv) == 0:
            continue
        i = r + piv[0]
        if i != r:
            A[[r, i]] = A[[i, r]]
        inv = pow(int(A[r, c]), p - 2, p)
        A[r] = (A[r] * inv) % p
        nz = np.nonzero(A[:, c])[0]
        nz = nz[nz != r]
        if len(nz):
            A[nz] = (A[nz] - np.outer(A[nz, c], A[r])) % p
        r += 1
    return r


def solve_lambda_target(columns, p, want_solution=False):
    """columns: list of El. Decide whether some F_p-combination of the columns
    lies in F_p[Lambda] and is nonzero.  Returns (bool, solution-or-None)."""
    rowidx = {}
    for col in columns:
        for k in col.c:
            if k not in rowidx:
                rowidx[k] = len(rowidx)
    keys = list(rowidx)
    lam = [i for i, k in enumerate(keys) if is_lambda(k)]
    non = [i for i, k in enumerate(keys) if not is_lambda(k)]
    A = np.zeros((len(keys), len(columns)), dtype=np.int64)
    for j, col in enumerate(columns):
        for k, v in col.c.items():
            A[rowidx[k], j] = v
    N = A[non]
    L = A[lam]
    rN = rank_mod_p(N, p) if len(non) else 0
    rNL = rank_mod_p(np.vstack([N, L]), p) if len(lam) else rN
    ok = rNL > rN
    sol = None
    if ok and want_solution:
        sol = find_solution(N, L, p)
    return ok, sol


def nullspace_mod_p(A, p):
    A = A.copy() % p
    rows, cols = A.shape
    piv_cols = []
    r = 0
    for c in range(cols):
        if r == rows:
            break
        piv = np.nonzero(A[r:, c])[0]
        if len(piv) == 0:
            continue
        i = r + piv[0]
        if i != r:
            A[[r, i]] = A[[i, r]]
        inv = pow(int(A[r, c]), p - 2, p)
        A[r] = (A[r] * inv) % p
        nz = np.nonzero(A[:, c])[0]
        nz = nz[nz != r]
        if len(nz):
            A[nz] = (A[nz] - np.outer(A[nz, c], A[r])) % p
        piv_cols.append(c)
        r += 1
    free = [c for c in range(cols) if c not in set(piv_cols)]
    basis = []
    for f in free:
        v = np.zeros(cols, dtype=np.int64)
        v[f] = 1
        for i, pc in enumerate(piv_cols):
            v[pc] = (-A[i, f]) % p
        basis.append(v)
    return basis


def find_solution(N, L, p):
    for v in nullspace_mod_p(N, p) if N.shape[0] else [np.eye(N.shape[1], dtype=np.int64)[j] for j in range(N.shape[1])]:
        if ((L @ v) % p).any():
            return v
    return None


def box(mr=(0, 0), xr=(-1, 1), lr=(-1, 1), nr=(-1, 1)):
    out = []
    for m1, m2 in itertools.product(range(mr[0], mr[1] + 1), repeat=2):
        for x1, x2 in itertools.product(range(xr[0], xr[1] + 1), repeat=2):
            for l in range(lr[0], lr[1] + 1):
                for n in range(nr[0], nr[1] + 1):
                    out.append((m1, m2, x1, x2, l, n))
    return out


def test_membership(d, f, p, boxU, boxV, want_solution=False):
    """Is there U',V' supported in the boxes with d U' + f d V' in F_p[Lambda]\\0 ?
    (Equivalent to 1 in dR+fdR witnessed with these numerators.)"""
    cols = [d * El({g: 1}, p) for g in boxU]
    fd = f * d
    cols += [fd * El({g: 1}, p) for g in boxV]
    ok, sol = solve_lambda_target(cols, p, want_solution)
    if ok and want_solution and sol is not None:
        U = El({g: int(sol[i]) for i, g in enumerate(boxU)}, p)
        V = El({g: int(sol[len(boxU) + i]) for i, g in enumerate(boxV)}, p)
        s = d * U + fd * V
        assert all(is_lambda(k) for k in s.c) and not s.iszero()
        return True, (U, V, s)
    return ok, None


def selftest(p=2):
    import random
    random.seed(1)
    gs = [tuple(random.randint(-2, 2) for _ in range(6)) for _ in range(40)]
    for a in gs[:12]:
        for b in gs[12:24]:
            for c in gs[24:36]:
                assert gmul(gmul(a, b), c) == gmul(a, gmul(b, c))
        ginv(a)
    G = gens(p)
    u, v, z, w, mu1, mu2 = G['u'], G['v'], G['z'], G['w'], G['mu1'], G['mu2']
    # defining relations
    assert (z * u - mu1 * u * z).iszero()
    assert (z * v - mu2 * v * z).iszero()
    assert (u * v - v * u).iszero()
    assert (w * u - u * u * v * w).iszero()           # w u w^-1 = u^2 v
    assert (w * v - u * v * w).iszero()               # w v w^-1 = u v
    assert (w * mu1 - mu1 * mu1 * mu2 * w).iszero()
    assert (w * mu2 - mu1 * mu2 * w).iszero()
    assert (w * z - z * w).iszero()
    for g in (u, v, z, w):
        assert (g * mu1 * mu2 - mu1 * mu2 * g).iszero() or g is w
    return True


if __name__ == "__main__":
    print("selftest", selftest(2), selftest(3))


# ---------------- fast GF(2) decision via xor basis ----------------

def solve_lambda_target_gf2(columns):
    """p=2 only. Returns combination bitmask (over column indices) whose sum is a
    nonzero element of F_2[Lambda], or None."""
    rowidx_non, rowidx_lam = {}, {}
    for col in columns:
        for k in col.c:
            if is_lambda(k):
                rowidx_lam.setdefault(k, len(rowidx_lam))
            else:
                rowidx_non.setdefault(k, len(rowidx_non))
    nl = len(rowidx_lam)
    basis = {}  # leading bit -> (vec, combo)
    for j, col in enumerate(columns):
        vec = 0
        for k in col.c:
            if is_lambda(k):
                vec |= 1 << rowidx_lam[k]
            else:
                vec |= 1 << (nl + rowidx_non[k])
        combo = 1 << j
        while vec:
            lb = vec.bit_length() - 1
            if lb in basis:
                bv, bc = basis[lb]
                vec ^= bv
                combo ^= bc
            else:
                basis[lb] = (vec, combo)
                if lb < nl:
                    return combo
                break
    return None


def test_membership_gf2(d, f, boxU, boxV):
    cols = [d * El({g: 1}, 2) for g in boxU]
    fd = f * d
    cols += [fd * El({g: 1}, 2) for g in boxV]
    combo = solve_lambda_target_gf2(cols)
    if combo is None:
        return False, None
    U = El({g: 1 for i, g in enumerate(boxU) if combo >> i & 1}, 2)
    V = El({g: 1 for i, g in enumerate(boxV) if combo >> (len(boxU) + i) & 1}, 2)
    s = d * U + fd * V
    assert all(is_lambda(k) for k in s.c) and not s.iszero(), "certificate check failed"
    return True, (U, V, s)
