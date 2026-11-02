"""Verify certificate JSON files with the group law of the INDEPENDENT checker
/home/user/generalized-stafford/research/lane_L4/check_rp_certificates_independent.py
(its definitions are executed verbatim up to its main section; rp.py is NOT imported).
Checks  d*U + (B + H*a)*d*V == s,  s supported on Lambda, s != 0, with d, a, B, H rebuilt from the
strings in the JSON.  Usage: python3 -I check_certs.py certs/*.json"""
import sys, json
SRC = '/home/user/generalized-stafford/research/lane_L4/check_rp_certificates_independent.py'
src = open(SRC).read().split("c=json.load(open(sys.argv[1]))")[0]
ns = {'__name__': 'chk'}
exec(src, ns)
mul, add, M, parse = ns['mul'], ns['add'], ns['M'], ns['parse']


class _NoCache(dict):
    # the checker memoises every (a,b) pair; for multi-million-term certificates that exhausts
    # memory, so memoisation is disabled (results are recomputed by the same rewriting law).
    def __contains__(self, k):
        return False

    def __setitem__(self, k, v):
        pass


ns['cache'] = _NoCache()


class X:
    def __init__(s, S):
        s.S = S

    def __add__(s, o):
        return X(add(s.S, o.S if isinstance(o, X) else (M() if o % 2 else set())))

    __radd__ = __add__

    def __mul__(s, o):
        return X(mul(s.S, o.S))

    def __pow__(s, k):
        r = M()
        for _ in range(k):
            r = mul(r, s.S)
        return X(r)


ENV = {'one': X(M()), 'u': X(M(x=(1, 0))), 'v': X(M(x=(0, 1))), 'z': X(M(l=1)), 'w': X(M(n=1)),
       'ui': X(M(x=(-1, 0))), 'vi': X(M(x=(0, -1))), 'zi': X(M(l=-1)), 'wi': X(M(n=-1)),
       'mu1': X(M(m=(1, 0))), 'mu2': X(M(m=(0, 1))), 'mu1i': X(M(m=(-1, 0))), 'mu2i': X(M(m=(0, -1)))}


def ev(e):
    if e.strip() == '0':
        return set()
    return eval(e.replace('^', '**'), {'__builtins__': {}}, ENV).S


def check(fn):
    c = json.load(open(fn))
    d, a, B, H = ev(c['d']), ev(c['a']), ev(c['B']), ev(c['H'])
    f = add(B, mul(H, a))
    U, V, s = parse(c['U']), parse(c['V']), parse(c['s'])
    lhs = add(mul(d, U), mul(mul(f, d), V))
    lam = all(k[2] == 0 and k[3] == 0 and k[4] == 0 and k[5] == 0 for k in lhs)
    ok = (lhs == s) and lam and len(lhs) > 0
    print('%-60s d=%s a=%s B=%s H=%s |U|=%d |V|=%d |s|=%d lhs==s:%s s in F2[Lambda]:%s nonzero:%s => %s'
          % (fn, c['d'], c['a'], c['B'], c['H'], len(U), len(V), len(s), lhs == s, lam, len(lhs) > 0,
             'PASS' if ok else 'FAIL'), flush=True)
    return ok


if __name__ == '__main__':
    res = [check(fn) for fn in sys.argv[1:]]
    print('PASS %d / %d' % (sum(res), len(res)))
    sys.exit(0 if all(res) else 1)
