"""Independent checker (does not import ring_rp). Group law derived by rewriting
from the defining relations of Gfull: normal form mu^m u^x z^l w^n,
mu central in <mu,u,z>, z u^y z^-1 = mu^y u^y, w u^x w^-1 = u^{Px}, w mu^m w^-1 = mu^{Pm}, wz=zw.
Ring: F_2[Gfull]; check d*U + f*d*V == s with s supported on Lambda, s != 0."""
import json, re, sys
from fractions import Fraction
P = ((2,1),(1,1))
def mat(A,v): return (A[0][0]*v[0]+A[0][1]*v[1], A[1][0]*v[0]+A[1][1]*v[1])
PI = ((1,-1),(-1,2))
def Pn(n,v):
    A = P if n>=0 else PI
    for _ in range(abs(n)): v = mat(A,v)
    return v
# right-multiply normal form (m,x,l,n) by a single generator
def times_gen(g, gen):
    m,x,l,n = g
    kind, e = gen  # e = +-1
    if kind=='w': return (m,x,l,n+e)
    if kind=='z':  # z commutes with w
        return (m,x,l+e,n)
    if kind in ('u1','u2','mu1','mu2'):
        vec = (e,0) if kind[-1]=='1' else (0,e)
        pv = Pn(n,vec)          # w^n gen w^-n
        if kind.startswith('mu'):
            return ((m[0]+pv[0],m[1]+pv[1]),x,l,n)   # mu central in <mu,u,z>
        # z^l u^pv = mu^{l pv} u^pv z^l
        return ((m[0]+l*pv[0],m[1]+l*pv[1]),(x[0]+pv[0],x[1]+pv[1]),l,n)
def word(h):
    m1,m2,x1,x2,l,n = h
    w=[]
    for k,c in (('mu1',m1),('mu2',m2),('u1',x1),('u2',x2),('z',l),('w',n)):
        w += [(k,1 if c>0 else -1)]*abs(c)
    return w
cache={}
def gm(a,b):
    key=(a,b)
    if key in cache: return cache[key]
    g=((a[0],a[1]),(a[2],a[3]),a[4],a[5])
    for t in word(b): g = times_gen(g,t)
    r=(g[0][0],g[0][1],g[1][0],g[1][1],g[2],g[3]); cache[key]=r; return r
def mul(A,B):
    C={}
    for g in A:
        for h in B:
            k=gm(g,h); C[k]=C.get(k,0)^1
    return {k for k,v in C.items() if v}
def add(*xs):
    C={}
    for X in xs:
        for k in X: C[k]=C.get(k,0)^1
    return {k for k,v in C.items() if v}
def parse(s):
    out=set()
    for m in re.finditer(r'(\d+)\*\(([-\d, ]+)\)', s):
        c=int(m.group(1)); t=tuple(int(t) for t in m.group(2).split(','))
        assert c%2==1
        out ^= {t}
    return out
def M(m=(0,0),x=(0,0),l=0,n=0): return {(m[0],m[1],x[0],x[1],l,n)}
one=M(); u=M(x=(1,0)); v=M(x=(0,1)); z=M(l=1); w=M(n=1); mu1=M(m=(1,0))
# sanity relations from defining presentation (sets over F_2)
assert mul(z,u)==mul(mul(mu1,u),z)
assert mul(w,u)==mul(mul(mul(u,u),v),w)
assert mul(w,v)==mul(mul(u,v),w)
assert mul(w,mu1)==mul(mul(mul(mu1,mu1),M(m=(0,1))),w)
import random; random.seed(7)
gs=[tuple(random.randint(-2,2) for _ in range(6)) for _ in range(30)]
for a in gs[:10]:
  for b in gs[10:20]:
    for c in gs[20:]:
      assert gm(gm(a,b),c)==gm(a,gm(b,c))
def check(d,f,Ustr,Vstr,sstr,label):
    U=parse(Ustr); V=parse(Vstr); s=parse(sstr)
    lhs=add(mul(d,U), mul(mul(f,d),V))
    lam=all(k[2]==0 and k[3]==0 and k[4]==0 and k[5]==0 for k in lhs)
    print(label,'|U|',len(U),'|V|',len(V),'|s|',len(s),'lhs==s',lhs==s,'s in F2[Lambda]',lam,'nonzero',len(lhs)>0)
c=json.load(open(sys.argv[1]))
cw=json.load(open(sys.argv[2]))
d=add(one,u,v); a=add(u,one); H=add(z,mul(z,z))
for Bn,B in (('0',set()),('u',u)):
    e=c[Bn]; assert e['H']=='z+z^2' and e['a']=='u+1' and e['d']=='1+u+v'
    check(d, add(B,mul(H,a)), e['U'],e['V'],e['s'],'C-anchor B='+Bn)
dw=add(w,one); Hw=add(mu1,z)
check(dw, mul(Hw,a), cw['U'],cw['V'],cw['s'],'w-anchor')
