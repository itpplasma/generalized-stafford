"""The 22 open inputs (11 undecided + 11 heuristic-only) of the L4 E1 grid, R_P, p=2.
Each: (dname, aname, Bname).  For psi mode: d = lam * (w + t) with lam a T-unit monomial."""
import rp

UNDECIDED = [('(u+1)*(z+1)+w', a, B) for a in ('u+1', 'w+1') for B in ('0', 'u')] + \
            [('mu1+u+z*w', a, B) for a in ('u+1', 'w+1') for B in ('0', 'u')] + \
            [('1+u+w', 'u+1', '0'), ('1+u+w', 'u+1', 'u'), ('1+z+w', 'w+1', 'u')]
HEURISTIC = [('w+1', 'u+1', 'u'), ('w+1', 'w+1', 'u'), ('1+u+w', 'w+1', '0'), ('1+u+w', 'w+1', 'u'),
             ('1+z+w', 'u+1', '0'), ('1+z+w', 'u+1', 'u'), ('1+z+w', 'w+1', '0'),
             ('1+u+v', 'w+1', '0'), ('1+u+v', 'w+1', 'u'), ('u+1', 'w+1', '0'), ('u+1', 'w+1', 'u')]
ALL = UNDECIDED + HEURISTIC

# psi-form data: d = lam*(w+t); lam given as expression (T-unit monomial), t as expression in T
PSI = {'w+1': ('one', 'one'), '1+u+w': ('one', 'one+u'), '1+z+w': ('one', 'one+z'),
       '(u+1)*(z+1)+w': ('one', '(u+1)*(z+1)'), 'mu1+u+z*w': ('z', 'zi*(mu1+u)')}


def ring_input(dn, an, Bn):
    return rp.parse(dn), rp.parse(an), rp.parse(Bn)
