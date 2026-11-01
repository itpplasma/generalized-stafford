#!/usr/bin/env python3
"""Exact finite controls for semilinear division-coefficient compression.

Hamilton quaternions over Q(x,y), with commuting difference generators u,v.
Right coefficients: (u^m v^n a)(u^r v^s b)
= u^(m+r) v^(n+s) sigma_x^(-r) sigma_y^(-s)(a) b.
These computations are NOT a universal proof, a proof of simplicity, or
independent review. No polynomial degrees or group supports are truncated.
"""
from __future__ import annotations
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
import sympy as s

x,y=s.symbols('x y')
Z=(s.S.Zero,)*4
ONE=(s.S.One,s.S.Zero,s.S.Zero,s.S.Zero)
QI=(s.S.Zero,s.S.One,s.S.Zero,s.S.Zero)
QJ=(s.S.Zero,s.S.Zero,s.S.One,s.S.Zero)
QK=(s.S.Zero,s.S.Zero,s.S.Zero,s.S.One)
COUNTS=Counter()

def check(name: str, cond: bool) -> None:
    if not cond:
        raise AssertionError(name)
    COUNTS[name]+=1

def q(a=0,b=0,c=0,d=0):
    return tuple(s.cancel(t) for t in (a,b,c,d))

def add(a,b):
    return q(*(v+w for v,w in zip(a,b)))

def neg(a):
    return tuple(-v for v in a)

def mul(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return q(a0*b0-a1*b1-a2*b2-a3*b3,
             a0*b1+a1*b0+a2*b3-a3*b2,
             a0*b2-a1*b3+a2*b0+a3*b1,
             a0*b3+a1*b2-a2*b1+a3*b0)

def inverse(a):
    norm=s.cancel(sum(z*z for z in a))
    if norm==0:
        raise ZeroDivisionError('zero quaternion norm')
    return q(a[0]/norm,-a[1]/norm,-a[2]/norm,-a[3]/norm)

def shift(a,r,t):
    return q(*(z.subs({x:x+r,y:y+t}, simultaneous=True) for z in a))

def clean(a):
    return {k:v for k,v in a.items() if v!=Z}

def plus(*args):
    out={}
    for a in args:
        for k,z in a.items():
            out[k]=add(out.get(k,Z),z)
    return clean(out)

def minus(a):
    return {k:neg(z) for k,z in a.items()}

def times(a,b, wrong_sign=False):
    out={}
    for (m,n),aa in a.items():
        for (r,t),bb in b.items():
            z=mul(shift(aa,r if wrong_sign else -r,t if wrong_sign else -t),bb)
            key=(m+r,n+t)
            out[key]=add(out.get(key,Z),z)
    return clean(out)

I={(0,0):ONE}
UVAR={(1,0):ONE}
VVAR={(0,1):ONE}

def const(a):
    return {} if a==Z else {(0,0):a}

def rem_d(a):
    """Remainder after division by 1+u on the LEFT; no v reduction."""
    out={}
    for (m,n),c in a.items():
        out[n]=add(out.get(n,Z),c if m%2==0 else neg(c))
    return {n:c for n,c in out.items() if c!=Z}

def divide_left_d(a):
    """Return b with a=(1+u)b, rejecting nonzero remainder."""
    if any(m<0 for m,n in a):
        raise ValueError('this checker division expects nonnegative u degrees')
    maxm=max((m for m,n in a), default=0)
    ys=sorted({n for m,n in a})
    out={}
    for n in ys:
        previous=Z
        for m in range(maxm):
            bm=add(a.get((m,n),Z),neg(previous))
            if bm!=Z:
                out[m,n]=bm
            previous=bm
        if add(a.get((maxm,n),Z),neg(previous))!=Z:
            raise ArithmeticError('nonzero left-division remainder')
    return out

def split(a):
    aa,b,c,d=a
    return s.Matrix([[aa+s.I*b,-c-s.I*d],[c-s.I*d,aa-s.I*b]])

def matrix_equal(a,b):
    return all(s.cancel(s.expand(z))==0 for z in a-b)

def solve_right(A, b):
    """Exact elimination for A z=b over the quaternion division ring."""
    rows=len(A); cols=len(A[0]) if rows else 0
    m=[list(A[i])+[b[i]] for i in range(rows)]
    pivots=[]; r=0
    for c in range(cols):
        k=next((k for k in range(r,rows) if m[k][c]!=Z),None)
        if k is None:
            continue
        m[k],m[r]=m[r],m[k]
        inv=inverse(m[r][c])
        m[r]=[mul(inv,z) for z in m[r]]
        for k in range(rows):
            if k!=r and m[k][c]!=Z:
                factor=m[k][c]
                m[k]=[add(z,neg(mul(factor,w))) for z,w in zip(m[k],m[r])]
        pivots.append(c); r+=1
        if r==rows:
            break
    for row in m:
        if all(z==Z for z in row[:cols]) and row[cols]!=Z:
            return None
    out=[Z]*cols
    for rr,c in enumerate(pivots):
        out[c]=m[rr][cols]
    return out

def apply_matrix(A,z):
    result=[]
    for row in A:
        total=Z
        for a,b in zip(row,z):
            total=add(total,mul(a,b))
        result.append(total)
    return result

def mixing_checks():
    # Neither fixed two-plane contains a coordinate line. Mixing obtains
    # three coordinate D-lines, but not the fourth: full rank is unnecessary.
    A=[[ONE,Z],[ONE,ONE],[Z,ONE],[Z,Z]]
    h=q(x*x,x,0,0)
    c=q(0,1,x,0)
    ci=inverse(c)
    vals=[h,shift(h,1,0),mul(mul(ci,shift(h,2,0)),c),shift(h,3,0)]
    check('maximal_field_not_stable',mul(mul(ci,QI),c)[2:]!=(s.S.Zero,s.S.Zero))
    pc=split(ci)
    check('twisted_eigenbasis',matrix_equal(split(vals[2])*pc,pc*split(shift(h,2,0))))
    N=[row+[add(mul(QJ,z),mul(vals[i],z)) for z in row]
       for i,row in enumerate(A)]
    for j in range(4):
        target=[ONE if i==j else Z for i in range(4)]
        check('initial_plane_has_no_coordinate',solve_right(A,target) is None)
        sol=solve_right(N,target)
        if j<3:
            check('original_division_coordinate_recovered',sol is not None)
            check('original_division_coordinate_identity',apply_matrix(N,sol)==target)
        else:
            check('negative_full_row_rank',sol is None)
    return 4

def render(a):
    return [{'u':m,'v':n,'quaternion':[str(z) for z in c]}
            for (m,n),c in sorted(a.items())]

def certificate():
    d=plus(I,UVAR)
    a=plus(const(QI),times(VVAR,const(QJ)))
    B=const(q(0,0,x,0))
    H=const(q(x*x*y,x,0,0))
    X=2*x-1
    r0=q(-(2*y-1)/(y-1),0,1,0)
    r0i=inverse(r0)
    # V=[1+(1+u)(i/(2(y-1))-(2x-1)/2)] r0^{-1}.
    k0=q(-X/2,1/(2*(y-1)),0,0)
    V=times(plus(I,times(d,const(k0))),const(r0i))
    F=plus(B,times(H,a))
    N=times(F,d)
    w=rem_d(N)
    w0=q(-1,X*y,1,0)
    w1=q(0,0,X*(y-1),1)
    check('quotient_remainder_formula',w=={0:w0,1:w1})
    dd0=add(w0,neg(shift(w0,-1,0)))
    dd1=add(w1,neg(shift(w1,-1,0)))
    check('difference_remainder_0',dd0==q(0,2*y,0,0))
    check('difference_remainder_1',dd1==q(0,0,2*(y-1),0))
    check('constant_recovery',add(w0,neg(mul(mul(dd0,inverse(dd1)),w1)))==r0)
    check('right_cofactor_order',neg(mul(inverse(dd1),w1))==k0)
    NV=times(N,V)
    check('quotient_bezout',rem_d(NV)=={0:ONE})
    U=divide_left_d(plus(I,minus(NV)))
    check('full_ordered_identity',plus(times(d,U),times(times(F,d),V))==I)
    wrongF=plus(B,times(a,H))
    check('negative_commuted_tail',plus(times(d,U),times(times(wrongF,d),V))!=I)
    check('negative_wrong_action_sign',
          plus(times(d,U,True),times(times(F,d,True),V,True))!=I)
    corrupt=plus(U,I)
    check('negative_corrupt_U',plus(times(d,corrupt),times(times(F,d),V))!=I)
    check('H_is_noncentral',times(H,a)!=times(a,H))
    check('denominator_nonzero',r0!=Z)
    return {'input':{'d':render(d),'a':render(a),'B':render(B)},
            'H':render(H),'U':render(U),'V':render(V),
            'sizes':{'U':len(U),'V':len(V)},
            'identity':'1=dU+(B+Ha)dV'}

def algebra_checks():
    basis=[ONE,QI,QJ,QK]
    for aa in basis:
        for bb in basis:
            check('split_representation',matrix_equal(split(mul(aa,bb)),split(aa)*split(bb)))
            for cc in basis:
                check('quaternion_associativity',mul(mul(aa,bb),cc)==mul(aa,mul(bb,cc)))
    for aa in [QI,QJ,QK,q(x,y,1,0),q(1,x,y,1),q(x*x*y,x,0,0)]:
        ai=inverse(aa)
        check('quaternion_inverse',mul(aa,ai)==ONE and mul(ai,aa)==ONE)
    samples=[I,UVAR,VVAR,const(q(x,0,1,0)),
             {(1,-1):q(0,x,y,0)},plus(UVAR,const(QI))]
    for aa in samples:
        for bb in samples:
            for cc in samples:
                check('skew_associativity',times(times(aa,bb),cc)==times(aa,times(bb,cc)))
    for aa in [q(x,y,1,0),QI,QJ,q(x*x*y,x,0,0)]:
        check('skew_shift_relation',
              times(UVAR,const(aa))==times(const(shift(aa,1,0)),UVAR))
    # The separable field K(i) has two distinct eigenvalues; neither is repeated.
    h=q(x*x*y,x,0,0)
    check('maximal_field_eigenvalues',
          split(h)==s.diag(x*x*y+s.I*x,x*x*y-s.I*x))
    check('semilinear_shifted_eigenvalues',
          matrix_equal(split(shift(h,-1,0)),s.diag((x-1)**2*y+s.I*(x-1),
                                      (x-1)**2*y-s.I*(x-1))))
    # A single split line need NOT be an invertible matrix; descent needs
    # the original module to be a one-dimensional space over a DIVISION ring.
    e11=s.diag(1,0)
    e22=s.diag(0,1)
    check('negative_split_corner_is_not_unit',e11.rank()==1 and e11.det()==0)
    check('negative_matrix_right_ideal_not_full',e11*e22==s.zeros(2))
    return len(samples)**3

def f4mul(a,b):
    # F_4 = F_2[zeta]/(zeta^2+zeta+1); bit representation.
    c=0
    while b:
        if b&1:
            c ^= a
        b >>= 1
        a <<= 1
        if a&4:
            a ^= 7
    return c

def f4addpoly(*args):
    out={}
    for a in args:
        for k,c in a.items():
            out[k]=out.get(k,0)^c
            if not out[k]:
                del out[k]
    return out

def residue3(a):
    a=Fraction(a)
    return (a.numerator*pow(a.denominator,-1,3))%3

def symbol_monomial(u=0,v=0,alpha=0,beta=0,c=1):
    return {(u,v,Fraction(alpha),Fraction(beta)):c} if c else {}

def symbol_times(a,b):
    # Ambient right normal form u^r v^s alpha^m beta^n. The coefficient
    # exponents have powers-of-two denominators. No quotient/truncation.
    out={}
    for (r,s,m,n),c in a.items():
        for (t,w,mm,nn),cc in b.items():
            m0=m*Fraction(4)**(-t-w)
            n0=n*Fraction(4)**(-t)
            phase=[1,2,3][residue3(n0*mm)]
            key=(r+t,s+w,m0+mm,n0+nn)
            value=f4mul(f4mul(c,cc),phase)
            out[key]=out.get(key,0)^value
            if not out[key]:
                del out[key]
    return out

def positive_characteristic_checks():
    one=symbol_monomial()
    u=symbol_monomial(u=1); v=symbol_monomial(v=1)
    alpha=symbol_monomial(alpha=1); beta=symbol_monomial(beta=1)
    X=symbol_monomial(alpha=3); Y=symbol_monomial(beta=3)
    check('F4_symbol_relation',symbol_times(beta,alpha)==symbol_monomial(alpha=1,beta=1,c=2))
    check('F4_central_coefficient_X',symbol_times(X,beta)==symbol_times(beta,X))
    check('F4_central_coefficient_Y',symbol_times(Y,alpha)==symbol_times(alpha,Y))
    check('F4_full_Frobenius_alpha',symbol_times(u,alpha)==symbol_times(symbol_monomial(alpha=4),u))
    check('F4_full_Frobenius_beta',symbol_times(u,beta)==symbol_times(symbol_monomial(beta=4),u))
    check('F4_partial_Frobenius_alpha',symbol_times(v,alpha)==symbol_times(symbol_monomial(alpha=4),v))
    check('F4_partial_Frobenius_beta',symbol_times(v,beta)==symbol_times(beta,v))
    check('F4_centre_action_faithful_control',symbol_times(u,X)!=symbol_times(X,u))
    d=f4addpoly(one,u)  # characteristic two: 1-u=1+u
    H=symbol_monomial(alpha=4)
    W=f4addpoly(symbol_monomial(alpha=6),X)  # X(X-1)
    # 1=dU+HdV, U=-1/(X-1), V=alpha^2/[X(X-1)]. Clear
    # the common denominator W on the RIGHT: UW=-X and VW=alpha^2.
    lhs=f4addpoly(symbol_times(d,X),symbol_times(symbol_times(H,d),symbol_monomial(alpha=2)))
    check('F4_cleared_original_certificate',lhs==W)
    wrong=f4addpoly(symbol_times(d,X),symbol_times(symbol_times(d,H),symbol_monomial(alpha=2)))
    check('F4_negative_centralized_H',wrong!=W)
    check('F4_denominator_nonzero',W!={})
    samples=[one,u,v,alpha,beta,symbol_monomial(u=-1,v=1,alpha=Fraction(1,2),beta=Fraction(-1,4),c=2)]
    for aa in samples:
        for bb in samples:
            for cc in samples:
                check('F4_skew_symbol_associativity',symbol_times(symbol_times(aa,bb),cc)==symbol_times(aa,symbol_times(bb,cc)))
    return {'characteristic':2,'centre_of_infinite_ring':'F_4 (proved in note)',
            'coefficient_division_degree':3,
            'd':'1-u','a':'1','B':'0','H':'alpha^4=X alpha',
            'U':'-1/(X-1)','V':'alpha^2/[X(X-1)]',
            'cleared_identity':'X(X-1)=(1-u)(-X)+alpha^4(1-u)alpha^2',
            'scope':'Exact finite symbol identities only; division, simplicity, and quotient dimension use the written proof.'}

def main():
    triples=algebra_checks()
    coordinates=mixing_checks()
    cert=certificate()
    finite_centre=positive_characteristic_checks()
    report={'status':'passed','assertions':sum(COUNTS.values()),
            'checks':dict(COUNTS),'skew_associativity_triples':triples,
            'original_division_coordinate_tests':coordinates,
            'scope':'Exact listed quaternion/difference and characteristic-two symbol identities only; '
                    'not a universal proof, verification of infinite ring properties, or independent audit.'}
    out=Path(__file__).resolve().parent
    (out/'finite_centre_division_certificate.json').write_text(json.dumps(finite_centre,indent=2)+'\n')
    (out/'division_coefficient_certificate.json').write_text(json.dumps(cert,indent=2)+'\n')
    (out/'division_coefficient_results.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    print('Witness sizes:',cert['sizes'])

if __name__=='__main__':
    main()
