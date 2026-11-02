r"""Exact arithmetic in R_P = T[w^{+-1}; alpha] over F_2 (wave-3 lane B).

Same ring as wave1/L4/ring_rp.py (p = 2, P = [[2,1],[1,1]]), different representation:

  T-element : dict  (x1, x2, l) -> poly,   poly = frozenset of (m1, m2)  (F_2[mu^{+-1}])
              meaning  sum  poly(mu) * u^x z^l,  mu central in T.
  R-element : dict  n -> T-element,  meaning  sum_n  w^n * t_n.

Rules: z^l u^y = mu^{l y} u^y z^l ;  w t = alpha(t) w ;  alpha(mu^m u^x z^l) = mu^{Pm} u^{Px} z^l.
Hence (w^n a)(w^k b) = w^{n+k} alpha^{-k}(a) b.
Gfull normal form (checker): w^n * mu^m u^x z^l = mu^{P^n m} u^{P^n x} z^l w^n.
"""
from functools import lru_cache

P = ((2, 1), (1, 1))
PI = ((1, -1), (-1, 2))


@lru_cache(maxsize=None)
def Pn(n):
    M = ((1, 0), (0, 1))
    B = P if n >= 0 else PI
    for _ in range(abs(n)):
        M = ((B[0][0] * M[0][0] + B[0][1] * M[1][0], B[0][0] * M[0][1] + B[0][1] * M[1][1]),
             (B[1][0] * M[0][0] + B[1][1] * M[1][0], B[1][0] * M[0][1] + B[1][1] * M[1][1]))
    return M


def mv(M, v):
    return (M[0][0] * v[0] + M[0][1] * v[1], M[1][0] * v[0] + M[1][1] * v[1])


# ---------------- polys over F_2 (Laurent, 2 variables) -----------------
def padd(a, b):
    return a ^ b


def pmul(a, b):
    out = set()
    for (p1, p2) in a:
        for (q1, q2) in b:
            out ^= {(p1 + q1, p2 + q2)}
    return frozenset(out)


def pshift(a, m):
    return frozenset((p1 + m[0], p2 + m[1]) for (p1, p2) in a)


def palpha(a, n):
    M = Pn(n)
    return frozenset(mv(M, m) for m in a)


ONEP = frozenset({(0, 0)})


# ---------------- T -----------------
def tadd(*xs):
    out = {}
    for X in xs:
        for k, p in X.items():
            q = out.get(k, frozenset()) ^ p
            if q:
                out[k] = q
            else:
                out.pop(k, None)
    return out


def tmul(A, B):
    out = {}
    for (x1, x2, l), p in A.items():
        for (y1, y2, k), q in B.items():
            key = (x1 + y1, x2 + y2, l + k)
            r = pshift(pmul(p, q), (l * y1, l * y2))
            s = out.get(key, frozenset()) ^ r
            if s:
                out[key] = s
            else:
                out.pop(key, None)
    return out


def tmono_mul_right(A, x, l):
    """A * u^x z^l (fast)."""
    out = {}
    for (x1, x2, ll), p in A.items():
        out[(x1 + x[0], x2 + x[1], ll + l)] = pshift(p, (ll * x[0], ll * x[1]))
    return out


def talpha(A, n):
    if n == 0:
        return A
    M = Pn(n)
    out = {}
    for (x1, x2, l), p in A.items():
        y = mv(M, (x1, x2))
        out[(y[0], y[1], l)] = palpha(p, n)
    return out


def tscal(A, p):
    out = {}
    for k, q in A.items():
        r = pmul(q, p)
        if r:
            out[k] = r
    return out


def T(*terms):
    """T(((m1,m2),(x1,x2),l), ...) monomials with coefficient 1."""
    out = {}
    for (m, x, l) in terms:
        out = tadd(out, {(x[0], x[1], l): frozenset({m})})
    return out


TONE = {(0, 0, 0): ONEP}


# ---------------- R -----------------
def radd(*xs):
    out = {}
    for X in xs:
        for n, t in X.items():
            s = tadd(out.get(n, {}), t)
            if s:
                out[n] = s
            else:
                out.pop(n, None)
    return out


def rmul(A, B):
    out = {}
    for n, a in A.items():
        for k, b in B.items():
            s = tadd(out.get(n + k, {}), tmul(talpha(a, -k), b))
            if s:
                out[n + k] = s
            else:
                out.pop(n + k, None)
    return out


def RT(t, n=0):
    return {n: t} if t else {}


def iszero(r):
    return not r


# generators
def gen(name):
    if name == 'one':
        return RT(TONE)
    if name == 'w':
        return RT(TONE, 1)
    if name == 'wi':
        return RT(TONE, -1)
    tbl = {'u': ((0, 0), (1, 0), 0), 'v': ((0, 0), (0, 1), 0), 'z': ((0, 0), (0, 0), 1),
           'ui': ((0, 0), (-1, 0), 0), 'vi': ((0, 0), (0, -1), 0), 'zi': ((0, 0), (0, 0), -1),
           'mu1': ((1, 0), (0, 0), 0), 'mu2': ((0, 1), (0, 0), 0),
           'mu1i': ((-1, 0), (0, 0), 0), 'mu2i': ((0, -1), (0, 0), 0)}
    return RT(T(tbl[name]))


def parse(expr):
    """Evaluate a ring expression string over generators (python syntax, ^ for power)."""
    names = ['one', 'w', 'wi', 'u', 'v', 'z', 'ui', 'vi', 'zi', 'mu1', 'mu2', 'mu1i', 'mu2i']

    class X:
        def __init__(s, r):
            s.r = r

        def __add__(s, o):
            return X(radd(s.r, o.r if isinstance(o, X) else (gen('one') if o % 2 else {})))

        __radd__ = __add__

        def __mul__(s, o):
            return X(rmul(s.r, o.r))

        def __pow__(s, k):
            r = gen('one')
            for _ in range(k):
                r = rmul(r, s.r)
            return X(r)

    env = {k: X(gen(k)) for k in names}
    e = expr.replace('^', '**')
    if e.strip() == '0':
        return {}
    return eval(e, {'__builtins__': {}}, env).r


# ---------------- conversion to Gfull normal form -----------------
def to_gfull(r):
    """set of (m1,m2,x1,x2,l,n) (F_2 coefficients)."""
    out = set()
    for n, t in r.items():
        M = Pn(n)
        for (x1, x2, l), p in t.items():
            y = mv(M, (x1, x2))
            for m in p:
                mm = mv(M, m)
                out ^= {(mm[0], mm[1], y[0], y[1], l, n)}
    return out


def gfull_str(s):
    return ' + '.join('1*(%d, %d, %d, %d, %d, %d)' % g for g in sorted(s)) or '0'


def selftest():
    u, v, z, w, mu1, mu2 = (gen(k) for k in ('u', 'v', 'z', 'w', 'mu1', 'mu2'))
    eq = lambda a, b: not radd(a, b)
    assert eq(rmul(z, u), rmul(rmul(mu1, u), z))
    assert eq(rmul(z, v), rmul(rmul(mu2, v), z))
    assert eq(rmul(w, u), rmul(rmul(rmul(u, u), v), w))
    assert eq(rmul(w, v), rmul(rmul(u, v), w))
    assert eq(rmul(w, mu1), rmul(rmul(rmul(mu1, mu1), mu2), w))
    assert eq(rmul(w, mu2), rmul(rmul(mu1, mu2), w))
    assert eq(rmul(w, z), rmul(z, w))
    assert eq(rmul(w, gen('wi')), gen('one'))
    import random
    random.seed(3)
    names = ['u', 'v', 'z', 'w', 'wi', 'ui', 'zi', 'mu1', 'mu2i']
    def rnd():
        r = {}
        for _ in range(3):
            m = gen('one')
            for _ in range(3):
                m = rmul(m, gen(random.choice(names)))
            r = radd(r, m)
        return r
    for _ in range(20):
        a, b, c = rnd(), rnd(), rnd()
        assert eq(rmul(rmul(a, b), c), rmul(a, rmul(b, c)))
        assert eq(rmul(a, radd(b, c)), radd(rmul(a, b), rmul(a, c)))
    return True


if __name__ == '__main__':
    print('selftest', selftest())
