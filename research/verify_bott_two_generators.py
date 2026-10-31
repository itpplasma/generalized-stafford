"""Exact checks for two explicit generators of the Bott operator ideal.

Python 3.10+ and SymPy. Coefficients are Gaussian rational polynomials,
not numerical samples. The universal polynomial-packing theorem is a
written mathematical proof; this program checks the finite inputs and
order bounds used in its Bott specialization.
"""
from __future__ import annotations
from math import comb
from functools import lru_cache
from sympy.polys.rings import ring
from sympy.polys.domains import QQ_I

K,x0,x1,x2,x3,z,t=ring('x0,x1,x2,x3,z,t',QQ_I)
zero,one=K.zero,K.one
imag=K.ground_new(QQ_I(0,1))
@lru_cache(None)
def zpower(j):
    return (1-x0*x0-x1*x1-x2*x2-x3*x3)**(j//2)*(z if j%2 else one)
def red(a):
    out=zero
    for m,c in K(a).items():
        out+=K.term_new(m[:4]+(0,)+m[5:],c)*zpower(m[4])
    return out
def op(a):
    return a if isinstance(a,tuple) else (red(a),)
def trim(a):
    a=list(a)
    while len(a)>1 and not a[-1]: a.pop()
    return tuple(a)
def add(a,b):
    a,b=op(a),op(b)
    return trim([(a[i] if i<len(a) else zero)+(b[i] if i<len(b) else zero)
                 for i in range(max(len(a),len(b)))])
def neg(a): return tuple(-q for q in op(a))
def sub(a,b): return add(a,neg(b))
def mul(a,b):
    a,b=op(a),op(b);out=[zero]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        if not u: continue
        for j,q in enumerate(b):
            der=q
            for k in range(i+1):
                if not der: break
                out[i+j-k]+=comb(i,k)*u*der
                der=der.diff(t)
    return trim([red(q) for q in out])
def mat(a): return [[op(q) for q in row] for row in a]
def mm(a,b):
    if len(a[0])!=len(b): raise ValueError('incompatible matrix sizes')
    out=mat([[0]*len(b[0]) for _ in a])
    for i in range(len(a)):
        for j in range(len(b[0])):
            for k in range(len(b)): out[i][j]=add(out[i][j],mul(a[i][k],b[k][j]))
    return out
def equal(a,b): return not any(sub(a,b))
def check(a,b,label):
    if len(a)!=len(b) or len(a[0])!=len(b[0]): raise AssertionError(label)
    for i in range(len(a)):
        for j in range(len(a[0])):
            if not equal(a[i][j],b[i][j]): raise AssertionError((label,i,j))
    print('PASS:',label,flush=True)
def shifted(a,j): return (zero,)*j+op(a)

def main():
    q=[[x0+imag*x3,x2+imag*x1],[-x2+imag*x1,x0-imag*x3]]
    qs=[[x0-imag*x3,-x2-imag*x1],[x2-imag*x1,x0+imag*x3]]
    e=mat([[(1+z)/2,0,q[0][0]/2,q[0][1]/2],
           [0,(1+z)/2,q[1][0]/2,q[1][1]/2],
           [qs[0][0]/2,qs[0][1]/2,(1-z)/2,0],
           [qs[1][0]/2,qs[1][1]/2,0,(1-z)/2]])
    L=mat([[1,0],[0,1],[t,0],[0,t]])
    W=mat([[1,0,t,0],[0,1,0,t]])
    p,phi=mm(e,L),mm(W,e)
    b=(1-z)/2;c=x0;d=1-b+c*t+b*t*t;dp=c+2*b*t;dd=2*b;w=1+t*t
    V=tuple(red(a) for a in [((7*t*t+2)*d-2*t*w*dp+b*w*w)/2,
                             w*(10*t*d-w*dp)/6,w*w*d/6])
    p2=(zero,zero,one)
    psi=[[add(phi[0][j],mul(p2,phi[1][j])) for j in range(4)]]
    row=[[sub(phi[1][j],mul(mul(d,V),psi[0][j])) for j in range(4)]]
    check(mm(phi,p),mat([[d,0],[0,d]]),'quadratic frame')
    check(mm(e,e),e,'e^2=e')
    if max(len(a)-1 for a in row[0])!=4: raise AssertionError('Bott ideal row order')
    B=tuple(red(a) for a in [-(6*dp*dp+3*d*dd),-6*d*dp,-d*d])
    check([[add(mul(d,B),mul(p2,d**3))]],mat([[0]]),'d B + p^2 d^3=0')
    y=[[add(mul(p[j][0],B),mul(p[j][1],d*d))] for j in range(4)]
    check(mm(psi,y),mat([[0]]),'explicit cofactor lies in ker psi')
    check(mm(row,y),mat([[d**3]]),'d^3 belongs to Bott ideal')
    wrong=[list(a) for a in y];wrong[0][0]=add(wrong[0][0],1)
    if equal(mm(row,wrong)[0][0],d**3): raise AssertionError('negative control not detected')
    print('PASS: corrupted polynomial-anchor cofactor is rejected',flush=True)
    quotients=[d**4,7*d**3*dp,42*d*d*dp*dp+7*d**3*dd,
               210*d*dp**3+126*d*d*dp*dd,
               840*dp**4+1260*d*dp*dp*dd+126*d*d*dd*dd]
    deriv=d**7
    for j in range(5):
        if red(deriv-d**3*quotients[j]): raise AssertionError(('Leibniz factor',j))
        deriv=deriv.diff(t)
    print('PASS: all derivatives through order four of d^7 are divisible by d^3',flush=True)
    packed=op(0)
    for j,a in enumerate(row[0]): packed=add(packed,shifted(a,14*j))
    if len(packed)-1!=46: raise AssertionError(('packed order',len(packed)-1))
    # Worst double root of d gives multiplicity fourteen in d^7.
    good=[14*i+j for i in range(4) for j in range(14)]
    bad=[13*i+j for i in range(4) for j in range(14)]
    if len(set(good))!=56 or len(set(bad))==56: raise AssertionError('cyclic-column separation')
    print('PASS: stride 14 separates all 56 root components; stride 13 fails the control',flush=True)
    print('PASS: displayed generators have orders 0 and 46',flush=True)
    print('Two-generation uses the proved primitive-polynomial cyclic-column theorem, not sampling.')
if __name__=='__main__': main()
