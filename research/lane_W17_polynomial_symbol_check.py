#!/usr/bin/env python3
"""W17-T-polynomial-symbol oracle: exact noncommutative control of the
all-degree polynomial-residue derivation.

A = K[b; eta] with K = Q(z1,z2,...), eta(z1) = 0, eta(z_i) = 1 + z_{i+1} for
i >= 2, epsilon = d/dz1, so b*c = c*b + eta(c).  beta = sum_{l=0}^m r_l(z1) b^l
with r_l rational and regular at z1 = 0, r_m != 0.  p = sum_{i=0}^n a_i b^i is
monic of degree n and E = epsilon(p) + beta*p - p*beta.

Products are genuine Ore products (Leibniz binomials) and E = p*q + R is
genuine monic RIGHT-ideal division, q on the RIGHT of p, deg R < n.

  phi_i = d/dz_{W-i} a_i          (0 if W-i < 2),   P(X) = sum phi_i X^i
  psi_j = d/dz_{W+m-n-j} q_j     (0 if index < 2),  Q(X) = sum psi_j X^j
  S(U)  = sum_{j : W+m-j >= 2} d/dz_{W+m-j} u_j X^j   for U = sum u_j b^j

Checked: S(E) = r_m*((X+1)^m - X^m)*P(X); S(p*q) = (X+1)^n*Q(X);
S(R) = S(E) - S(p*q); the quotient support bound; deg P < n;
gcd((X+1)^m - X^m, (X+1)^n) = 1; nonzero P is not divisible by (X+1)^n.
Negative controls: the reversed product q*p and omission of the negative commutator term are
required to FAIL and their rejection is reported.

Finite cases only: these support, and do not prove, the universal statement.
"""
from __future__ import annotations
from math import comb
import sympy as sp

NV = 16                                   # z1..zNV, beyond every eta iteration reached
z = sp.symbols('z1:%d' % (NV + 1))     # z[k] = z_{k+1}
X = sp.Symbol('X')
CHECKS = []


def check(name, cond):
    if not cond:
        raise AssertionError('FAILED: %s' % name)
    CHECKS.append(name)


# ------------------------------------------------------------------ K = Q(z,...)
def norm(f):
    """Canonical form of an element of K: one cancelled rational function."""
    return sp.cancel(f)


def eta(f):
    """eta = sum_{i>=2} (1 + z_{i+1}) d/dz_i, hence eta(z1) = 0."""
    return norm(sum((1 + z[i + 1]) * sp.diff(f, z[i]) for i in range(1, NV - 1)))


def etan(f, k):
    for _ in range(k):
        f = eta(f)
    return f


def eps(f):
    return norm(sp.diff(f, z[0]))


def topvar(f):
    """Largest tail index k >= 2 with z_k in f (numerator or denominator), else 0."""
    num, den = sp.fraction(sp.sympify(norm(f)))
    syms = sp.sympify(num).free_symbols | sp.sympify(den).free_symbols
    tail = [s.name for s in syms if s.name[:1] == 'z' and s.name[1:].isdigit()]
    idx = [int(s[1:]) for s in tail]
    return max(idx) if idx else 0


# -------------------------------------------------------- Ore polynomials in b
def lead(p):
    while len(p) > 1 and p[-1] == 0:
        p = p[:-1]
    return p


def oadd(p, q, sign=1):
    n = max(len(p), len(q))
    return [norm((p[k] if k < len(p) else 0) + sign * (q[k] if k < len(q) else 0))
            for k in range(n)]


def omul(p, q):
    """Genuine Ore product, coefficients on the left:
    b^i * c = sum_{h=0}^{i} C(i,h) eta^{i-h}(c) b^h."""
    if not p or not q:
        return []
    out = [sp.Integer(0)] * (len(p) + len(q) - 1)
    for i, pi in enumerate(p):
        if pi == 0:
            continue
        for j, qj in enumerate(q):
            if qj == 0:
                continue
            for h in range(i + 1):
                out[h + j] += pi * comb(i, h) * etan(qj, i - h)
    return [norm(c) for c in out]


def Lshift(d):
    """Left-multiply by b with the raw rule b*c = c*b + eta(c), no binomials:
    b * (sum_h c_h b^h) = sum_h (c_h b^{h+1} + eta(c_h) b^h)."""
    out = {}
    for h, c in d.items():
        if c == 0:
            continue
        out[h + 1] = norm(out.get(h + 1, sp.Integer(0)) + c)
        e = eta(c)
        if e != 0:
            out[h] = norm(out.get(h, 0) + e)
    return out


def omul_swap(p, q):
    """Independent product path: every b crosses every coefficient one swap at a
    time (dict degree -> coeff), sharing no code with omul's Leibniz formula."""
    out = {}
    for i, pi in enumerate(p):
        if pi == 0:
            continue
        for j, qj in enumerate(q):
            if qj == 0:
                continue
            d = {0: qj}
            for _ in range(i):
                d = Lshift(d)
            for h, c in d.items():
                v = norm(pi * c)
                if v != 0:
                    out[h + j] = norm(out.get(h + j, sp.Integer(0)) + v)
    n = (max(out) + 1) if out else 1
    return [out.get(k, sp.Integer(0)) for k in range(n)]


def oeq(p, q):
    return all(norm((p[k] if k < len(p) else 0) - (q[k] if k < len(q) else 0)) == 0
               for k in range(max(len(p), len(q))))


def odiv_right(E, p):
    """Monic right-ideal division: E = p*q + R, deg R < deg p, q on the right.
    p monic of degree n forces the leading term of p*(c*b^k) to be c*b^{n+k}."""
    n = len(p) - 1
    assert p[n] == 1, 'divisor must be monic'
    R = [norm(c) for c in E]
    q = [sp.Integer(0)] * max(len(E) - n, 0)
    for s in range(len(R) - 1, n - 1, -1):
        c = R[s]
        if c == 0:
            continue
        q[s - n] = c
        R = oadd(R, omul(p, [sp.Integer(0)] * (s - n) + [c]), sign=-1)
    assert all(r == 0 for r in R[n:]), 'remainder did not drop below deg p'
    return lead(q), lead(R[:n])


# --------------------------------------------------------------- symbol extraction
def diff_idx(f, k):
    """d/dz_k for k >= 2, else 0."""
    return sp.Integer(0) if k < 2 else norm(sp.diff(f, z[k - 1]))


def S_of(U, W, m):
    """S(U) = sum_{j : W+m-j >= 2} d/dz_{W+m-j} u_j X^j, dict degree -> coeff."""
    out = {}
    for j, u in enumerate(U):
        if W + m - j >= 2:
            c = diff_idx(u, W + m - j)
            if c != 0:
                out[j] = c
    return out


def binom_pow(n):
    return {a: sp.Integer(comb(n, a)) for a in range(n + 1)}


def pmul(A, B):
    out = {}
    for a, ca in A.items():
        for b, cb in B.items():
            out[a + b] = norm(out.get(a + b, sp.Integer(0)) + ca * cb)
    return {k: v for k, v in out.items() if v != 0}


def pscale(A, c):
    return {k: v for k, v in ((k, norm(v * c)) for k, v in A.items()) if v != 0}


def psub(A, B):
    out = {}
    for k in set(A) | set(B):
        v = norm(A.get(k, sp.Integer(0)) - B.get(k, sp.Integer(0)))
        if v != 0:
            out[k] = v
    return out


def peq(A, B):
    return all(norm(A.get(k, sp.Integer(0)) - B.get(k, sp.Integer(0))) == 0
               for k in set(A) | set(B))


# ------------------------------------------------------------------ case builder
def make_case(n, m, W, rat, zero_mid, lead_zero):
    """Finite rational fixtures use tail variables only through z_{W-i}.
    The oracle differentiates their actual rational and nonlinear coefficients."""
    a = []
    for i in range(n):
        top = W - i
        if rat:
            c = (1 + z[0]) * z[1] / ((z[0] - 2) * (1 + z[1] ** 2))
        else:
            c = sp.Rational((-1) ** i * (i + 2), i + 3)
        g = z[1] ** 2 + (i + 1) * z[1] * z[2] if top >= 3 else z[1] ** 2
        a.append(norm(c * z[top - 1] + g))
    a.append(sp.Integer(1))
    r = []
    for l in range(m + 1):
        if l == m:
            r.append(z[0] / (z[0] - 1) if lead_zero else sp.Rational(3, 5))
        elif zero_mid and l % 2 == 1:
            r.append(sp.Integer(0))
        else:
            r.append(norm(sp.Rational(l - 1, l + 4) + z[0] / (z[0] + 2)))
    return a, r


# ------------------------------------------------------------------------ driver
rows = []
for n in range(1, 5):
    for m in range(1, 5):
        W = n + 2
        tag = 'n=%d,m=%d' % (n, m)
        a, r = make_case(n, m, W, rat=(n <= 2 and m <= 2), zero_mid=(m >= 3),
                         lead_zero=(m % 2 == 1))
        p, beta = [norm(c) for c in a], [norm(c) for c in r]
        assert beta[m] != 0, 'leading beta coefficient must be nonzero'

        # E = epsilon(p) + beta*p - p*beta by genuine Ore arithmetic
        E = oadd(oadd([eps(c) for c in p], omul(beta, p)), omul(p, beta), sign=-1)
        E = lead([norm(c) for c in E])

        q, R = odiv_right(E, p)

        check(tag + ' algebra eta(z1)=0, eta(z2)=1+z3', eta(z[0]) == 0 and eta(z[1]) == 1 + z[2])
        check(tag + ' Ore product is noncommutative: b*z2 - z2*b = 1+z3',
              oadd(omul([sp.Integer(0), sp.Integer(1)], [z[1]]),
                  omul([z[1]], [sp.Integer(0), sp.Integer(1)]), sign=-1)[0] == 1 + z[2])
        check(tag + ' associativity (p*beta)*p = p*(beta*p)',
              all(norm(x - y) == 0 for x, y in zip(omul(omul(p, beta), p),
                                                   omul(p, omul(beta, p)))))
        check(tag + ' division reconstructs E = p*q + R',
              all(norm(x - y) == 0 for x, y in zip(oadd(omul(p, q), R), E)))
        check(tag + ' independent swap product agrees: beta*p, p*beta, p*q',
              oeq(omul(beta, p), omul_swap(beta, p))
              and oeq(omul(p, beta), omul_swap(p, beta))
              and oeq(omul(p, q), omul_swap(p, q)))
        check(tag + ' deg R < n', len(R) - 1 < n)
        check(tag + ' deg E = m+n-2 (top two degrees of [beta,p] cancel, a_n=1)',
              len(E) - 1 == max(m + n - 2, n - 1))
        check(tag + ' variable supply inside NV',
              max([topvar(c) for c in E + q + R + p + beta] + [W + m]) <= NV)

        check(tag + ' support a_i through z_{W-i}, a_n = 1',
              all(topvar(p[i]) <= W - i for i in range(n)) and p[n] == 1)
        check(tag + ' quotient support bound: q_j through z_{W+m-n-j}',
              all(topvar(q[j]) <= max(W + m - n - j, 1) for j in range(len(q))))

        P = {i: c for i in range(n + 1) if (c := diff_idx(p[i], W - i)) != 0}
        Q = {j: c for j in range(len(q)) if (c := diff_idx(q[j], W + m - n - j)) != 0}
        SE, Spq, SR = S_of(E, W, m), S_of(omul(p, q), W, m), S_of(R, W, m)
        tgtE = pscale(pmul({a_: sp.Integer(comb(m, a_)) for a_ in range(m)}, P), beta[m])

        check(tag + ' S(E) = r_m*((X+1)^m - X^m)*P(X)', peq(SE, tgtE))
        check(tag + ' S(p*q) = (X+1)^n * Q(X)', peq(Spq, pmul(binom_pow(n), Q)))
        check(tag + ' S(R) = S(E) - S(p*q)', peq(SR, psub(SE, Spq)))
        check(tag + ' deg P < n', (max(P) if P else -1) < n)
        check(tag + ' gcd((X+1)^m-X^m, (X+1)^n) = 1',
              sp.gcd(sp.Poly((X + 1) ** m - X ** m, X), sp.Poly((X + 1) ** n, X)).as_expr() == 1)
        if P:
            check(tag + ' nonzero P not divisible by (X+1)^n',
                  sp.rem(sp.Poly(sum(c * X ** k for k, c in P.items()), X),
                        sp.Poly((X + 1) ** n, X)) != 0)

        # negative controls (must FAIL in this noncommuting case)
        q_nonzero = any(c != 0 for c in q)
        Drev = psub(S_of(omul(q, p), W, m), pmul(binom_pow(n), Q))
        neg_rev = (not peq(Drev, {})) if q_nonzero else None
        E_wrong = oadd(E, omul(p, beta), sign=+1)      # Detect loss of -p*beta.
        Dsign = psub(S_of(E_wrong, W, m), tgtE)
        neg_sign = not peq(Dsign, {})
        check(tag + ' negative control omitted commutator term REJECTED', neg_sign)
        if q_nonzero:
            check(tag + ' negative control reversed product q*p REJECTED', neg_rev)
            k = min(Drev)
            print('%s witness q*p: X^%d coefficient %s'
                  % (tag, k, str(Drev[k])[:70] + ('...' if len(str(Drev[k])) > 70 else '')))
        else:
            print('%s note: m=1 gives [beta,p] of degree n-1 < n, quotient q = 0, '
                  'so the reversed-product control is vacuous here' % tag)
        k = min(Dsign)
        print('%s witness omitted term: X^%d coefficient %s'
              % (tag, k, str(Dsign[k])[:70] + ('...' if len(str(Dsign[k])) > 70 else '')))

        rows.append((n, m, len(q) - 1, max(P) if P else -1, len(R) - 1, neg_rev, neg_sign))
        print('%s W=%d degq=%d degR=%d degP=%d |SE|=%d |Spq|=%d |SR|=%d '
              'reject(q*p)=%s reject(omitted term)=%s'
              % (tag, W, len(q) - 1, len(R) - 1, max(P) if P else -1,
                 len(SE), len(Spq), len(SR), neg_rev, neg_sign))

print('cases: %d   reversed-product controls rejecting: %d/%d   '
      'omitted-term controls rejecting: %d   checks passed: %d'
      % (len(rows), sum(1 for r in rows if r[5] is True),
         sum(1 for r in rows if r[5] is not None),
         sum(1 for r in rows if r[6]), len(CHECKS)))
print('ALL PASS (finite cases; not a universal proof)')
