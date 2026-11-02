"""Lane W16-RP-w-plus-t: exact checks of the repaired Lemma 1 (normal form modulo d = w + t).

Ring: R_P = K*G with K = F_p(mu1,mu2), p = 2 for the certificates, P = [[2,1],[1,1]].
Group law (closed form, L4 note Section 2, implemented here from scratch; neither rp.py nor the
L4 checker is imported):
    (m,x,l,n)(m',x',l',n') = (m + P^n m' + l P^n x', x + P^n x', l+l', n+n'),
normal form g = mu^m u^x z^l w^n, tuple order (m1,m2,x1,x2,l,n) as in the W3-B certificates.
alpha(h) = w h w^-1 sends (m,x,l,0) to (Pm,Px,l,0); h w = w alpha^-1(h).

Lemma 1 (repaired, any characteristic): for r = sum_n w^n r'_n (r'_n in T, w on the LEFT) with
r'_n = 0 for n < -L, put Q_L = 1, Q_{k-1} = -Q_k alpha^k(t) and Phi_L(r) = sum_n Q_{-n} r'_n.
Then r - w^{-L} Phi_L(r) lies in dR and Phi_L vanishes on dR.

Checks:
 A. group-law associativity on random triples, and the closed form against the generator
    rewriting of the defining relations (independent oracle);
 B. integer coefficients (hence every characteristic, signs included): for random t, r, the
    explicit left division r = d*Y + w^{-L}*rho is re-multiplied with the group law and
    rho == Phi_L(r); and Phi_L(d*y) == 0 for random y;
 C. the committed W3-B certificates with d = w + t (rows 12, 13, 17):
    dU + fdV == s (own multiplication), Phi_L(dU) == 0 and Phi_L(fdV) == Q_0 * s over F_2;
 D. the trivial module C2^triv (u^x acts by tau_x, w by sigma^-1) is an R-module and is killed
    by d_* = w - 1 + (1 - u1) z over Z.
Usage: python3 -I check_lemma1.py [path-to-certs-dir]
"""
import json, os, random, sys

P = ((2, 1), (1, 1))
PI = ((1, -1), (-1, 2))


def mv(A, v):
    return (A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1])


_pc = {}


def Pn(n, v):
    key = (n, v)
    if key not in _pc:
        A = P if n >= 0 else PI
        r = v
        for _ in range(abs(n)):
            r = mv(A, r)
        _pc[key] = r
    return _pc[key]


def gmul(a, b):
    m1, m2, x1, x2, l, n = a
    M1, M2, X1, X2, L, N = b
    pm = Pn(n, (M1, M2))
    px = Pn(n, (X1, X2))
    return (m1 + pm[0] + l * px[0], m2 + pm[1] + l * px[1], x1 + px[0], x2 + px[1], l + L, n + N)


# ---- generator-rewriting oracle (from the defining relations only) ----
def times_gen(g, kind, e):
    m1, m2, x1, x2, l, n = g
    if kind == 'w':
        return (m1, m2, x1, x2, l, n + e)
    if kind == 'z':
        return (m1, m2, x1, x2, l + e, n)
    vec = (e, 0) if kind[-1] == '1' else (0, e)
    pv = Pn(n, vec)  # w^n gen w^-n
    if kind.startswith('mu'):
        return (m1 + pv[0], m2 + pv[1], x1, x2, l, n)
    return (m1 + l * pv[0], m2 + l * pv[1], x1 + pv[0], x2 + pv[1], l, n)  # z^l u^v = mu^{lv} u^v z^l


def gmul_oracle(a, b):
    g = a
    for k, c in zip(('mu1', 'mu2', 'u1', 'u2', 'z', 'w'), b):
        for _ in range(abs(c)):
            g = times_gen(g, k, 1 if c > 0 else -1)
    return g


# ---- group ring with coefficients in Z or F_p ----
class Ring:
    def __init__(s, p):
        s.p = p  # 0 means Z

    def red(s, c):
        return c % s.p if s.p else c

    def add(s, *els):
        r = {}
        for e in els:
            for g, c in e.items():
                r[g] = r.get(g, 0) + c
        return {g: s.red(c) for g, c in r.items() if s.red(c)}

    def scale(s, c, a):
        return {g: s.red(c * v) for g, v in a.items() if s.red(c * v)}

    def mul(s, a, b):
        r = {}
        for g, c in a.items():
            for h, e in b.items():
                k = gmul(g, h)
                r[k] = r.get(k, 0) + c * e
        return {g: s.red(c) for g, c in r.items() if s.red(c)}


def alpha_pow(k, h):
    """alpha^k on an element of T (n = 0 components)."""
    r = {}
    for (m1, m2, x1, x2, l, n), c in h.items():
        assert n == 0
        pm, px = Pn(k, (m1, m2)), Pn(k, (x1, x2))
        g = (pm[0], pm[1], px[0], px[1], l, 0)
        r[g] = r.get(g, 0) + c
    return r


def left_coeffs(r):
    """r = sum_g c g, g = h w^n = w^n alpha^-n(h): return {n: r'_n in T}."""
    out = {}
    for (m1, m2, x1, x2, l, n), c in r.items():
        pm, px = Pn(-n, (m1, m2)), Pn(-n, (x1, x2))
        h = (pm[0], pm[1], px[0], px[1], l, 0)
        d = out.setdefault(n, {})
        d[h] = d.get(h, 0) + c
    return out


ONE = {(0, 0, 0, 0, 0, 0): 1}


def Phi(Rg, t, r, L):
    lc = {n: Rg.add(v) for n, v in left_coeffs(r).items()}
    lc = {n: v for n, v in lc.items() if v}
    if not lc:
        return {}
    assert min(lc) >= -L, 'L too small'
    kmin = -max(lc)
    Q = {L: ONE}
    for k in range(L, kmin, -1):  # Q_{k-1} = -Q_k alpha^k(t)
        Q[k - 1] = Rg.scale(-1, Rg.mul(Q[k], alpha_pow(k, t)))
    return Rg.add(*[Rg.mul(Q[-n], v) for n, v in lc.items()])


def Qk(Rg, t, L, k):
    Q = ONE
    for j in range(L, k, -1):
        Q = Rg.scale(-1, Rg.mul(Q, alpha_pow(j, t)))
    return Q


def wpow(n):
    return {(0, 0, 0, 0, 0, n): 1}


def left_divide(Rg, t, r, L):
    """Explicit division r = (w+t) Y + w^{-L} rho by descending w-degree (left form)."""
    d = Rg.add(wpow(1), t)
    Y = {}
    rem = dict(r)
    while True:
        lc = {n: Rg.add(v) for n, v in left_coeffs(rem).items()}
        lc = {n: v for n, v in lc.items() if v}
        if not lc or max(lc) == -L:
            break
        N = max(lc)
        assert N > -L
        y = Rg.mul(wpow(N - 1), lc[N])  # d * w^{N-1} y_N kills the top term
        Y = Rg.add(Y, y)
        rem = Rg.add(rem, Rg.scale(-1, Rg.mul(d, y)))
    rho = Rg.mul(wpow(L), rem) if rem else {}
    return Y, rho


def rand_T(rng, k, box=1, lbox=(0, 1)):
    e = {}
    for _ in range(k):
        g = (rng.randint(-box, box), rng.randint(-box, box), rng.randint(-box, box),
             rng.randint(-box, box), rng.randint(*lbox), 0)
        e[g] = e.get(g, 0) + rng.choice([-2, -1, 1, 1, 2, 3])
    return {g: c for g, c in e.items() if c}


def rand_R(rng, k, nlo, nhi):
    e = {}
    for _ in range(k):
        g = (rng.randint(-1, 1), rng.randint(-1, 1), rng.randint(-1, 1), rng.randint(-1, 1),
             rng.randint(-1, 1), rng.randint(nlo, nhi))
        e[g] = e.get(g, 0) + rng.choice([-1, 1, 2])
    return {g: c for g, c in e.items() if c}


def parse(sexpr):
    out = {}
    for term in sexpr.split(' + '):
        term = term.strip()
        if not term or term == '0':
            continue
        c, g = term.split('*', 1)
        g = tuple(int(v) for v in g.strip('() ').split(','))
        out[g] = (out.get(g, 0) + int(c)) % 2
    return {g: c for g, c in out.items() if c}


GEN = {'u': (0, 0, 1, 0, 0, 0), 'v': (0, 0, 0, 1, 0, 0), 'z': (0, 0, 0, 0, 1, 0), 'w': (0, 0, 0, 0, 0, 1),
       'mu1': (1, 0, 0, 0, 0, 0), 'mu2': (0, 1, 0, 0, 0, 0)}


def ev2(expr):
    """Tiny parser for the certificate strings: sums of products of generators and 1, over F_2."""
    expr = expr.replace(' ', '').replace('·', '*')
    if expr == '0':
        return {}
    F2 = Ring(2)
    tot = {}
    for summand in expr.split('+'):
        prod = ONE
        for fac in summand.split('*'):
            prod = F2.mul(prod, ONE if fac == '1' else {GEN[fac]: 1})
        tot = F2.add(tot, prod)
    return tot


def main():
    rng = random.Random(16)
    fails = 0
    # A. law
    for _ in range(300):
        a, b, c = [tuple(rng.randint(-2, 2) for _ in range(6)) for _ in range(3)]
        if gmul(gmul(a, b), c) != gmul(a, gmul(b, c)) or gmul(a, b) != gmul_oracle(a, b):
            fails += 1
    print('A law: associativity + generator-rewriting oracle on 300 triples:', 'PASS' if not fails else 'FAIL')
    # B. integer coefficients
    Z = Ring(0)
    okB = True
    for trial in range(25):
        t = rand_T(rng, rng.randint(1, 3))
        if not t:
            continue
        d = Z.add(wpow(1), t)
        L = 3
        r = rand_R(rng, 6, -L, 2)
        Y, rho = left_divide(Z, t, r, L)
        if Z.add(Z.mul(d, Y), Z.mul(wpow(-L), rho), Z.scale(-1, r)):
            okB = False
        if Z.add(rho, Z.scale(-1, Phi(Z, t, r, L))):
            okB = False
        y = rand_R(rng, 4, -1, 1)
        if Phi(Z, t, Z.mul(d, y), L + 2):
            okB = False
    print('B Lemma 1 over Z (signs, every characteristic): division identity re-multiplied, rho == Phi_L(r),'
          ' Phi_L(dR) == 0 on 25 random (t, r, y):', 'PASS' if okB else 'FAIL')
    # sign necessity: with the char-2 recursion (no sign) the identity fails over Z
    t = {(0, 0, 1, 0, 0, 0): 1, (0, 0, 0, 0, 1, 0): 1}
    r = wpow(1)
    Y, rho = left_divide(Z, t, r, 1)
    Q = Qk(Z, t, 1, -1)  # coefficient for w^1 is Q_{-1}
    print('  sign check: w ≡ w^{-1} Q_{-1} with Q_{-1} = (+1)·alpha(t)·t over Z (sign (-1)^2):',
          'PASS' if Z.add(rho, Z.scale(-1, Q)) == {} else 'FAIL')
    r = ONE
    Y, rho = left_divide(Z, t, r, 1)
    Q = Qk(Z, t, 1, 0)
    print('  sign check: 1 ≡ w^{-1} Q_0 with Q_0 = -alpha(t) over Z:',
          'PASS' if Z.add(rho, Z.scale(-1, Q)) == {} and Q == Z.scale(-1, alpha_pow(1, t)) else 'FAIL')
    # C. certificates
    cdir = sys.argv[1] if len(sys.argv) > 1 else \
        '/home/user/generalized-stafford/research/lane_W3_B_RP_solver_certificates/certs'
    F2 = Ring(2)
    okC = True
    for fn in ['d=wp1_a=wp1_B=u.json', 'd=1pupw_a=wp1_B=0.json', 'd=1pzpw_a=wp1_B=0.json']:
        c = json.load(open(os.path.join(cdir, fn)))
        d, a, B, H = ev2(c['d']), ev2(c['a']), ev2(c['B']), ev2(c['H'])
        t = F2.add(d, wpow(1))  # char 2: t = d - w = d + w
        assert all(g[5] == 0 for g in t)
        f = F2.add(B, F2.mul(H, a))
        U, V, s = parse(c['U']), parse(c['V']), parse(c['s'])
        dU = F2.mul(d, U)
        fdV = F2.mul(F2.mul(f, d), V)
        ident = F2.add(dU, fdV) == s
        L = max(1, -min(g[5] for g in list(dU) + list(fdV)))
        p1 = Phi(F2, t, dU, L) == {}
        p2 = F2.add(Phi(F2, t, fdV, L), F2.mul(Qk(F2, t, L, 0), s)) == {}
        okC &= ident and p1 and p2
        print('C %-26s d=%s t=d+w |U|=%d |V|=%d L=%d: dU+fdV==s %s, Phi_L(dU)==0 %s, Phi_L(fdV)==Q_0 s %s'
              % (fn, c['d'], len(U), len(V), L, ident, p1, p2))
    # D. trivial module C2^triv over Z: basis mu^m z^l, (mu^m z^l).g
    def act(mon, g):
        (a1, a2, l), (m1, m2, x1, x2, L, n) = mon, g
        e = (a1 + m1 + l * x1, a2 + m2 + l * x2)  # tau_x(z^l) = mu^{l x} z^l
        e = Pn(-n, e)  # sigma^{-n}
        return (e[0], e[1], l + L)
    okD = True
    for _ in range(300):
        g, h = [tuple(rng.randint(-2, 2) for _ in range(6)) for _ in range(2)]
        mon = (rng.randint(-2, 2), rng.randint(-2, 2), rng.randint(-2, 2))
        if act(act(mon, g), h) != act(mon, gmul(g, h)):
            okD = False
    dstar = {(0, 0, 0, 0, 0, 1): 1, (0, 0, 0, 0, 0, 0): -1, (0, 0, 0, 0, 1, 0): 1, (0, 0, 1, 0, 1, 0): -1}
    img = {}
    for g, c in dstar.items():
        k = act((0, 0, 0), g)
        img[k] = img.get(k, 0) + c
    killed = all(v == 0 for v in img.values())
    print('D C2^triv is a right R-module (300 random pairs) and 1·d_* == 0 over Z:',
          'PASS' if okD and killed else 'FAIL')
    allok = not fails and okB and okC and okD
    print('ALL', 'PASS' if allok else 'FAIL')
    sys.exit(0 if allok else 1)


if __name__ == '__main__':
    main()
