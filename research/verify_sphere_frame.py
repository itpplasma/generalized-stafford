"""Exact differential-frame certificate for the real algebraic 2-sphere.

Requires Python 3.10+ and SymPy. No numerical sampling is used.
The coefficient ring is Q[x,y,z]/(x*x+y*y+z*z-1), and D is the
Ore extension by delta=(1-x*x)*d_x-x*y*d_y-x*z*d_z.
This checks explicit finite-order differential inverses between
scalar pairs and tangent vector fields. It does not verify any
universal Stafford theorem or establish historical novelty.
"""
from __future__ import annotations
from functools import lru_cache
from math import comb
import sympy as s

x,y,z=s.symbols('x y z')
G=s.groebner([x*x+y*y+z*z-1],z,y,x,domain=s.QQ)
@lru_cache(None)
def red(p):
    return G.reduce(s.expand(p))[1]
@lru_cache(None)
def deriv(p):
    return red((1-x*x)*s.diff(p,x)-x*y*s.diff(p,y)-x*z*s.diff(p,z))

class Op:
    """Normal form sum a_i delta^i; product means composition."""
    def __init__(self,data=0):
        if isinstance(data,Op): self.c=data.c.copy(); return
        data=data if isinstance(data,dict) else {0:s.sympify(data)}
        self.c={i:red(s.sympify(a)) for i,a in data.items() if a!=0}
        self.c={i:a for i,a in self.c.items() if a!=0}
    def __add__(self,b):
        b=Op(b); d=self.c.copy()
        for i,a in b.c.items(): d[i]=d.get(i,0)+a
        return Op(d)
    __radd__=__add__
    def __neg__(self): return Op({i:-a for i,a in self.c.items()})
    def __sub__(self,b): return self+-Op(b)
    def __rsub__(self,b): return Op(b)+-self
    def __mul__(self,b):
        b=Op(b);d={}
        for i,a in self.c.items():
            for j,c in b.c.items():
                dc=c
                for ell in range(i+1):
                    k=i-ell+j
                    d[k]=d.get(k,0)+comb(i,ell)*a*dc
                    dc=deriv(dc)
        return Op(d)
    def __rmul__(self,b): return Op(b)*self
    def __eq__(self,b): return not (self-Op(b)).c
    def order(self): return max(self.c,default=-1)
    def __repr__(self): return str(self.c)

def eye(n): return [[Op(int(i==j)) for j in range(n)] for i in range(n)]
def mm(A,B):
    assert len(A[0])==len(B)
    return [[sum((A[i][k]*B[k][j] for k in range(len(B))),Op())
             for j in range(len(B[0]))] for i in range(len(A))]
def sub(A,B): return [[a-b for a,b in zip(ar,br)] for ar,br in zip(A,B)]
def E(i,j,a):
    M=eye(3);M[i-1][j-1]=Op(a);return M

def main():
    D=Op({1:1}); X,Y,Z=map(Op,(x,y,z)); one=Op(1)
    assert D*X-X*D==one-X*X
    assert D*Y-Y*D==-X*Y
    assert D*Z-Z*D==-X*Z
    b=Y+Z*D
    c=-b+X*Z
    assert Z==X*c+b*X
    u=X+c*(Z-D*Y)
    v=(one-X*D)*Y+X*Z
    assert X*u+b*v==one
    factors=[(3,2,D),(1,3,u*(one-Z)),(2,3,v*(one-Z)),
             (3,1,-X),(3,2,-b)]
    C=eye(3)
    for i,j,a in factors: C=mm(C,E(i,j,a))
    Ci=eye(3)
    for i,j,a in reversed(factors): Ci=mm(Ci,E(i,j,-a))
    assert mm(C,Ci)==eye(3)
    assert mm(Ci,C)==eye(3)
    row=[[X,Y,Z]]
    assert mm(row,C)==[[Op(0),Op(0),one]]
    A=[r[:2] for r in C]
    B=Ci[:2]
    n=[[X],[Y],[Z]]
    Pi=sub(eye(3),mm(n,row))
    Q=mm(B,Pi)
    assert mm(row,A)==[[Op(0),Op(0)]]
    assert mm(Q,A)==eye(2)
    assert mm(A,Q)==Pi
    assert mm(Q,n)==[[Op(0)],[Op(0)]]
    print('PASS: x*u + (y+z*delta)*v = 1')
    print('PASS: C and C_inverse are two-sided inverses')
    print('PASS: (x,y,z)*C = (0,0,1)')
    print('PASS: (x,y,z)*A = 0; Q*A = I_2; A*Q = I_3 - n*n^T; Q*n = 0')
    print('Maximum differential order of A:',max(a.order() for r in A for a in r))
    print('Maximum differential order of Q:',max(a.order() for r in Q for a in r))

if __name__=='__main__': main()