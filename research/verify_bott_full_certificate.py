"""Expand every coefficient of the order-six Bott idempotent certificate.

Python 3.10+ and SymPy. Exact sparse arithmetic over Gaussian rationals,
modulo x0^2+x1^2+x2^2+x3^2+z^2=1; no numerical sampling.
Requires a C++17 compiler with checked __int128 arithmetic
(CXX environment variable, default c++; GCC and Clang are suitable).
This checks a finite certificate, NOT any universal Stafford theorem.
"""
from __future__ import annotations
from math import comb
from functools import lru_cache
from time import perf_counter
from sympy.polys.rings import ring
from sympy.polys.domains import QQ_I

K, x0, x1, x2, x3, z, t = ring('x0,x1,x2,x3,z,t', QQ_I)
I = K.ground_new(QQ_I(0, 1))
one, zero = K.one, K.zero
z2 = 1-x0*x0-x1*x1-x2*x2-x3*x3

@lru_cache(None)
def zpower(n: int):
    return z2**(n//2) * (z if n%2 else one)

def reduce_poly(p):
    """Unique normal form of degree <=1 in the monic coordinate z."""
    p = K(p)
    out = zero
    for powers, coef in p.items():
        j = powers[4]
        if j < 2:
            out += K.term_new(powers, coef)
        else:
            pp = powers[:4]+(0,)+powers[5:]
            out += K.term_new(pp, coef)*zpower(j)
    return out

def op(a):
    if isinstance(a, tuple):
        return a
    return (reduce_poly(a),)

def trim(a):
    a = list(a)
    while len(a)>1 and not a[-1]:
        a.pop()
    return tuple(a)

def add(a, b):
    a, b = op(a), op(b)
    return trim([(a[i] if i<len(a) else zero)+(b[i] if i<len(b) else zero)
                 for i in range(max(len(a), len(b)))])

def neg(a):
    return tuple(-q for q in op(a))

def sub(a, b):
    return add(a, neg(b))

def mul(a, b):
    """Normal-ordered product, using D_t*f=f*D_t+f'."""
    a, b = op(a), op(b)
    out = [zero]*(len(a)+len(b)-1)
    for i, aa in enumerate(a):
        if not aa:
            continue
        for j, bb in enumerate(b):
            der = bb
            for k in range(i+1):
                if not der:
                    break
                out[i+j-k] += comb(i,k)*aa*der
                der = der.diff(t)
    return trim([reduce_poly(p) for p in out])

def mat(a):
    return [[op(q) for q in row] for row in a]

def mm(a, b):
    if len(a[0]) != len(b):
        raise ValueError('Matrix dimensions do not match')
    out = mat([[0]*len(b[0]) for _ in a])
    for i in range(len(a)):
        for k in range(len(b)):
            if not any(a[i][k]):
                continue
            for j in range(len(b[0])):
                out[i][j] = add(out[i][j], mul(a[i][k], b[k][j]))
    return out

def ms(a, b):
    return [[sub(x,y) for x,y in zip(ar,br)] for ar,br in zip(a,b)]

def check(a, b, label):
    if not (len(a)==len(b) and len(a[0])==len(b[0])):
        raise AssertionError((label, 'matrix dimensions'))
    for i in range(len(a)):
        for j in range(len(a[0])):
            diff = sub(a[i][j], b[i][j])
            if any(diff):
                raise AssertionError((label, i, j, diff))
    print('PASS:', label, flush=True)

def main():
    start = perf_counter()
    q = [[x0+I*x3, x2+I*x1], [-x2+I*x1, x0-I*x3]]
    qs = [[x0-I*x3, -x2-I*x1], [x2-I*x1, x0+I*x3]]
    e = mat([[(1+z)/2, 0, q[0][0]/2, q[0][1]/2],
             [0, (1+z)/2, q[1][0]/2, q[1][1]/2],
             [qs[0][0]/2, qs[0][1]/2, (1-z)/2, 0],
             [qs[1][0]/2, qs[1][1]/2, 0, (1-z)/2]])
    L = mat([[1,0], [0,1], [t,0], [0,t]])
    W = mat([[1,0,t,0], [0,1,0,t]])
    p, phi = mm(e,L), mm(W,e)
    b = (1-z)/2
    c = x0
    d, w, dp = 1-b+c*t+b*t*t, 1+t*t, c+2*b*t
    U = tuple(reduce_poly(v) for v in [
        -6*(d+4*t*dp+b*t*t),
        -2*(12*t*d+(13*t*t+4)*dp+2*b*t*w),
        -((31*t*t+10)*d+14*t*w*dp+b*w*w)/2,
        -w*(6*t*d+w*dp)/2, -w*w*d/6])
    V = tuple(reduce_poly(v) for v in [
        ((7*t*t+2)*d-2*t*w*dp+b*w*w)/2,
        w*(10*t*d-w*dp)/6, w*w*d/6])
    partial2 = (zero,zero,one)
    check([[add(mul(d,U),mul(mul(partial2,d),V))]], mat([[1]]),
          'ordered scalar identity')
    check(mm(e,e), e, 'e^2=e')
    check(mm(phi,p), mat([[d,0],[0,d]]), 'phi_i p_j=delta_ij d')
    scol = [[add(mul(p[j][0],U),mul(p[j][1],V))] for j in range(4)]
    psi = [[add(phi[0][j],mul(partial2,phi[1][j])) for j in range(4)]]
    check(mm(psi,scol), mat([[1]]), 'psi s=1')
    check(mm(e,scol), scol, 'e s=s')
    check(mm(psi,e), psi, 'psi e=psi')
    f = ms(e,mm(scol,psi))
    maxorder = max(len(o)-1 for row in f for o in row)
    if maxorder != 6:
        raise AssertionError(('order',maxorder))
    print('Expanded f: order',maxorder,'coefficient monomials',
          sum(len(q) for row in f for o in row for q in o),flush=True)

    from math import lcm
    from pathlib import Path
    import os
    import shutil
    import subprocess
    import tempfile

    terms, denominator = [], 1
    for i,row in enumerate(f):
        for j,o in enumerate(row):
            for k,poly in enumerate(o):
                for exps,a in poly.items():
                    denominator = lcm(denominator,int(a.x.denominator),int(a.y.denominator))
                    terms.append((i,j,k,exps,a))
    compiler = shutil.which(os.environ.get('CXX','c++'))
    if compiler is None:
        raise RuntimeError('A C++17 compiler is required; set CXX to its executable')
    source = Path(__file__).with_name('bott_full_square.cpp')
    if not source.is_file():
        raise FileNotFoundError(source)
    with tempfile.TemporaryDirectory(prefix='bott-certificate-') as tmp:
        data = Path(tmp)/'coefficients.dat'
        with data.open('w') as out:
            out.write(f'{denominator} {len(terms)}\n')
            for i,j,k,exps,a in terms:
                re,im = a.x*denominator,a.y*denominator
                if re.denominator!=1 or im.denominator!=1:
                    raise AssertionError('Denominator clearing was not exact')
                out.write(' '.join(map(str,(i,j,k,*exps,int(re),int(im))))+'\n')
        binary = Path(tmp)/'bott_full_square'
        subprocess.run([compiler,'-O2','-std=c++17',str(source),'-o',str(binary)],
                       check=True,timeout=120)
        subprocess.run([str(binary),str(data)],check=True,timeout=180)
        bad = subprocess.run([str(binary),str(data),'--negative-control'],
                             capture_output=True,text=True,timeout=180)
        if bad.returncode!=1 or 'FAIL: row' not in bad.stderr:
            raise AssertionError(('negative control',bad.returncode,bad.stdout,bad.stderr))
        print('PASS: adding 1 to f[0,0] is rejected by the expanded checker',flush=True)
    print('PASS: every coefficient of f^2=f, with Gaussian denominator',denominator)
    print('Elapsed %.3fs'%(perf_counter()-start))

if __name__ == '__main__':
    main()
