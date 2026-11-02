r"""Produce an exact certificate  d*U + (B + H*a)*d*V = s,  s in F_2[Lambda]\0,  for an input of R_P.
Usage: python3 certify.py 'd' 'a' 'B' 'H' 'box' [mode]      (box = ((n0,n1),(x0,x1),(l0,l1)))
Writes certs/<tag>.json.  Every proposed solution is verified exactly (F_2) here and again by
check_certs.py (independent group law)."""
import sys, os, json, time, random
import rp, system, exact, inputs


def divide_left(t, r, L):
    """U with (w+t) U = r, or None. r: R-element."""
    r = {n: dict(tt) for n, tt in r.items()}
    U = {}
    if not r:
        return U
    hi = max(r)
    for n in range(hi, 0, -1):
        if n in r:
            c = r.pop(n)
            U = rp.radd(U, {n - 1: c})
            r[n - 1] = rp.tadd(r.get(n - 1, {}), rp.tmul(rp.talpha(t, -(n - 1)), c))
            if not r[n - 1]:
                r.pop(n - 1)
    lo = min(r) if r else 0
    for k in range(0, -lo):
        if -k in r:
            c = r.pop(-k)
            U = rp.radd(U, {-k - 1: c})
            r[-k - 1] = rp.tadd(r.get(-k - 1, {}), rp.tmul(rp.talpha(t, k + 1), c))
            if not r[-k - 1]:
                r.pop(-k - 1)
    return U if not r else None


def poly_R(pdict):
    return frozenset(pdict)


def certify_psi(dn, an, Bn, H, bx, seed=0, verbose=True):
    d, a, B = inputs.ring_input(dn, an, Bn)
    f = rp.radd(B, rp.rmul(rp.parse(H), a))
    lam, t = inputs.PSI[dn]
    lamR = rp.parse(lam); lamI = rp.parse({'one': 'one', 'z': 'zi'}[lam])
    tt = rp.parse(t).get(0, {})
    dprime = rp.radd(rp.gen('w'), rp.RT(tt))
    assert not rp.radd(rp.rmul(lamR, dprime), d)
    f2 = rp.rmul(rp.rmul(lamI, f), lamR)
    cols, labels, Q0, L = system.build_psi(tt, f2, *bx)
    t0 = time.time()
    order = sorted(range(len(cols)), key=lambda j: (sum(abs(v) for v in labels[j][1:]), j))
    res = exact.choose_J(cols, Q0, seed=seed, order=order)
    if res is None:
        return None, 'screen: unsolvable at random point'
    J, I = res
    J, I = exact.minimize_J(cols, Q0, J, seed=seed)
    sq = exact.Square(cols, Q0, I, J)
    rr = random.Random(5 + seed)
    r = [rr.randrange(1, exact.Q1 + 1) for _ in range(sq.c)]
    a0 = exact.axis_degrees(sq, 0, r)
    a1 = exact.axis_degrees(sq, 1, r)
    if verbose:
        print('c', sq.c, 'axis', a0, a1, f'{time.time()-t0:.1f}s', flush=True)
    if a0 is None or a1 is None:
        return None, 'degree discovery failed'
    mQ = [(i, j) for i in range(a0[0] + 1) for j in range(a1[0] + 1)]
    mN = [(i, j) for i in range(a0[1], a0[2] + 1) for j in range(a1[1], a1[2] + 1)]
    if len(mQ) + len(mN) <= int(os.environ.get("BOXMAX", "0")):
        rec, msg = exact.reconstruct_box(sq, mQ, mN, seed=7 + seed, r=r)
    else:
        rec, msg = exact.reconstruct_tensor(sq, r, a0, a1, seed=7 + seed, verbose=verbose)
    if verbose:
        print('reconstruct', msg, len(mQ) + len(mN), f'{time.time()-t0:.1f}s', flush=True)
    if rec is None:
        return None, msg
    Qp, Ps = rec
    if not exact.exact_check(cols, Q0, J, Qp, Ps):
        return None, 'exact check of K-system failed'
    # V' = sum_j g_j P_j  (g = w^n u^x z^l, P_j right K-coefficient = inside T part)
    V = {}
    for j, pj in zip(J, Ps):
        if not pj:
            continue
        _, n, x1, x2, l = labels[j]
        V = rp.radd(V, {n: {(x1, x2, l): frozenset(pj)}})
    Qpoly = frozenset(Qp)
    s = {0: {(0, 0, 0): Qpoly}}
    r_ = rp.radd(rp.rmul(rp.rmul(f2, dprime), V), s)
    U = divide_left(tt, r_, L + 5)
    if U is None:
        return None, 'left division failed'
    assert not rp.radd(rp.rmul(dprime, U), rp.rmul(rp.rmul(f2, dprime), V), s)
    # back to d = lam d': U_o = U lam^-1, V_o = V lam^-1, s unchanged (lam commutes with mu)
    Uo = rp.rmul(U, lamI); Vo = rp.rmul(V, lamI)
    lhs = rp.radd(rp.rmul(d, Uo), rp.rmul(rp.rmul(f, d), Vo))
    assert not rp.radd(lhs, s), 'final identity failed'
    cert = dict(d=dn, a=an, B=Bn, H=H, box=bx, mode='psi', c=sq.c, axis=[a0, a1],
                U=rp.gfull_str(rp.to_gfull(Uo)), V=rp.gfull_str(rp.to_gfull(Vo)),
                s=rp.gfull_str(rp.to_gfull(s)),
                sizes=dict(U=len(rp.to_gfull(Uo)), V=len(rp.to_gfull(Vo)), s=len(Qp)),
                seconds=round(time.time() - t0, 1))
    return cert, 'ok'


def certify_R(dn, an, Bn, H, bx, seed=0, verbose=True, bxU=None):
    d, a, B = inputs.ring_input(dn, an, Bn)
    f = rp.radd(B, rp.rmul(rp.parse(H), a))
    if bxU is None:
        bxU = bx
    cols, labels, tgt = system.build_R(d, f, *bx, *bxU)
    t0 = time.time()
    order = sorted(range(len(cols)), key=lambda j: (sum(abs(v) for v in labels[j][1:]), j))
    res = exact.choose_J(cols, tgt, seed=seed, order=order)
    if res is None:
        return None, 'screen: unsolvable at random point'
    J, I = res
    J, I = exact.minimize_J(cols, tgt, J, seed=seed)
    sq = exact.Square(cols, tgt, I, J)
    rr = random.Random(5 + seed)
    r = [rr.randrange(1, exact.Q1 + 1) for _ in range(sq.c)]
    a0 = exact.axis_degrees(sq, 0, r)
    a1 = exact.axis_degrees(sq, 1, r)
    if verbose:
        print('c', sq.c, 'axis', a0, a1, f'{time.time()-t0:.1f}s', flush=True)
    if a0 is None or a1 is None:
        return None, 'degree discovery failed'
    mQ = [(i, j) for i in range(a0[0] + 1) for j in range(a1[0] + 1)]
    mN = [(i, j) for i in range(a0[1], a0[2] + 1) for j in range(a1[1], a1[2] + 1)]
    if len(mQ) + len(mN) <= int(os.environ.get("BOXMAX", "0")):
        rec, msg = exact.reconstruct_box(sq, mQ, mN, seed=7 + seed, r=r)
    else:
        rec, msg = exact.reconstruct_tensor(sq, r, a0, a1, seed=7 + seed, verbose=verbose)
    if verbose:
        print('reconstruct', msg, len(mQ) + len(mN), f'{time.time()-t0:.1f}s', flush=True)
    if rec is None:
        return None, msg
    Qp, Ps = rec
    if not exact.exact_check(cols, tgt, J, Qp, Ps):
        return None, 'exact check of K-system failed'
    U, V = {}, {}
    for j, pj in zip(J, Ps):
        if not pj:
            continue
        kind, n, x1, x2, l = labels[j]
        term = {n: {(x1, x2, l): frozenset(pj)}}
        if kind == 'U':
            U = rp.radd(U, term)
        else:
            V = rp.radd(V, term)
    s = {0: {(0, 0, 0): frozenset(Qp)}}
    lhs = rp.radd(rp.rmul(d, U), rp.rmul(rp.rmul(f, d), V))
    assert not rp.radd(lhs, s), 'final identity failed'
    cert = dict(d=dn, a=an, B=Bn, H=H, box=bx, mode='R', c=sq.c, axis=[a0, a1],
                U=rp.gfull_str(rp.to_gfull(U)), V=rp.gfull_str(rp.to_gfull(V)),
                s=rp.gfull_str(rp.to_gfull(s)),
                sizes=dict(U=len(rp.to_gfull(U)), V=len(rp.to_gfull(V)), s=len(Qp)),
                seconds=round(time.time() - t0, 1))
    return cert, 'ok'


def tag(dn, an, Bn):
    return ('d=%s_a=%s_B=%s' % (dn, an, Bn)).replace('*', '').replace('(', '').replace(')', '').replace('+', 'p')


def cdivide(c, n):
    """Exact quotient of c in C (T-element with l = 0 keys) by d_n = 1+u^{p_n}+u^{q_n}, or None."""
    M = rp.Pn(n); Mi = rp.Pn(-n)
    # to (a,b) coordinates
    poly = {}
    for (x1, x2, l), p in c.items():
        assert l == 0
        poly[rp.mv(M, (x1, x2))] = p
    q = {}
    while poly:
        bmax = max(k[1] for k in poly)
        bmin = min(k[1] for k in poly)
        top = {k: p for k, p in poly.items() if k[1] == bmax}
        if bmax == bmin:
            return None   # nonzero remainder of V-degree bmin
        for (a, b), p in top.items():
            # quotient term p U^a V^(b-1); subtract (1+U+V) * it
            key = (a, b - 1)
            q[key] = q.get(key, frozenset()) ^ p
            for kk in ((a, b - 1), (a + 1, b - 1), (a, b)):
                s = poly.get(kk, frozenset()) ^ p
                if s:
                    poly[kk] = s
                else:
                    poly.pop(kk, None)
    out = {}
    for (a, b), p in q.items():
        if p:
            x = rp.mv(Mi, (a, b))
            out[(x[0], x[1], 0)] = p
    return out


def certify_C(dn, an, Bn, H, bx, seed=0, verbose=True):
    assert dn == '1+u+v'
    d, a, B = inputs.ring_input(dn, an, Bn)
    f = rp.radd(B, rp.rmul(rp.parse(H), a))
    cols, labels, tgt, Bexp = system.build_C(f, *bx)
    t0 = time.time()
    order = sorted(range(len(cols)), key=lambda j: (sum(abs(v) for v in labels[j][1:]), j))
    res = exact.choose_J(cols, tgt, seed=seed, order=order)
    if res is None:
        return None, 'screen: unsolvable at random point'
    J, I = exact.minimize_J(cols, tgt, res[0], seed=seed)
    sq = exact.Square(cols, tgt, I, J)
    rr = random.Random(5 + seed)
    r = [rr.randrange(1, exact.Q1 + 1) for _ in range(sq.c)]
    a0 = exact.axis_degrees(sq, 0, r)
    a1 = exact.axis_degrees(sq, 1, r)
    if verbose:
        print('c', sq.c, 'axis', a0, a1, f'{time.time()-t0:.1f}s', flush=True)
    if a0 is None or a1 is None:
        return None, 'degree discovery failed'
    rec, msg = exact.reconstruct_tensor(sq, r, a0, a1, seed=7 + seed, verbose=verbose)
    if verbose:
        print('reconstruct', msg, f'{time.time()-t0:.1f}s', flush=True)
    if rec is None:
        return None, msg
    Qp, Ps = rec
    if not exact.exact_check(cols, tgt, J, Qp, Ps):
        return None, 'exact check of K-system failed'
    V = {}
    for j, pj in zip(J, Ps):
        if pj:
            _, n, x1, x2, l = labels[j]
            V = rp.radd(V, {n: {(x1, x2, l): frozenset(pj)}})
    s = {0: {(0, 0, 0): frozenset(Qp)}}
    rem = rp.radd(rp.rmul(rp.rmul(f, d), V), s)   # must lie in dR
    U = {}
    for n, tt in rem.items():
        byl = {}
        for (x1, x2, l), p in tt.items():
            byl.setdefault(l, {})[(x1, x2, 0)] = p
        for l, cc in byl.items():
            qq = cdivide(cc, n)
            if qq is None:
                return None, 'C-division failed'
            # w^n d_n q z^l = d w^n q z^l ; U gets w^n q z^l
            U = rp.radd(U, {n: rp.tmono_mul_right(qq, (0, 0), l)})
    lhs = rp.radd(rp.rmul(d, U), rp.rmul(rp.rmul(f, d), V))
    assert not rp.radd(lhs, s), 'final identity failed'
    cert = dict(d=dn, a=an, B=Bn, H=H, box=bx, mode='C', c=sq.c, axis=[a0, a1],
                U=rp.gfull_str(rp.to_gfull(U)), V=rp.gfull_str(rp.to_gfull(V)),
                s=rp.gfull_str(rp.to_gfull(s)),
                sizes=dict(U=len(rp.to_gfull(U)), V=len(rp.to_gfull(V)), s=len(Qp)),
                seconds=round(time.time() - t0, 1))
    return cert, 'ok'


if __name__ == '__main__':
    dn, an, Bn, H, bx = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], eval(sys.argv[5])
    mode = sys.argv[6] if len(sys.argv) > 6 else ('psi' if dn in inputs.PSI else 'R')
    seed = int(sys.argv[7]) if len(sys.argv) > 7 else 0
    fn = {'psi': certify_psi, 'R': certify_R, 'C': certify_C}[mode]
    cert, msg = fn(dn, an, Bn, H, bx, seed=seed)
    print(dn, an, Bn, H, bx, '->', msg, cert['sizes'] if cert else '')
    if cert:
        os.makedirs('certs', exist_ok=True)
        json.dump(cert, open('certs/%s.json' % tag(dn, an, Bn), 'w'), indent=1)
