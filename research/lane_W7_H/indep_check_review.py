# Independent oracle for periodic-rank2.md Sec.3 bound (illustration, not proof).
# Laurent polys over QQ(m1,m2) as dict {(a,b): sympy expr}. Gauge-transformed constant modules.
import sympy as sp, random, itertools, math
m1,m2=sp.symbols('m1 m2')
def cl(h): return {k:v for k,v in ((k,sp.cancel(v)) for k,v in h.items()) if v!=0}
def add(f,g):
    h=dict(f)
    for k,v in g.items(): h[k]=h.get(k,0)+v
    return cl(h)
def mul(f,g):
    h={}
    for a,x in f.items():
        for b,y in g.items():
            k=(a[0]+b[0],a[1]+b[1]); h[k]=h.get(k,0)+x*y
    return cl(h)
def th(f,j): return {k:v*m1**(j*k[0])*m2**(j*k[1]) for k,v in f.items()}
def al(f,P):
    out={}
    for k,v in f.items():
        x=(P[0][0]*k[0]+P[0][1]*k[1], P[1][0]*k[0]+P[1][1]*k[1])
        # sigma on K: mu^m -> mu^{Pm}
        s=v.subs({m1:sp.Symbol('A'),m2:sp.Symbol('B')},simultaneous=True).subs(
          {sp.Symbol('A'):m1**P[0][0]*m2**P[1][0], sp.Symbol('B'):m1**P[0][1]*m2**P[1][1]},simultaneous=True)
        out[x]=s
    return cl(out)
def mm(X,Y): return [[ (lambda L: L)(__import__('functools').reduce(add,[mul(X[i][t],Y[t][j]) for t in range(2)],{})) for j in range(2)] for i in range(2)]
def mp(f,X): return [[f(e) for e in r] for r in X]
def Pow(P,n):
    R=[[1,0],[0,1]]
    for _ in range(n): R=[[sum(R[i][t]*P[t][j] for t in range(2)) for j in range(2)] for i in range(2)]
    return R
ONE={(0,0):sp.Integer(1)}; Z={}
def mono(a,b,c=1): return {(a,b):sp.Integer(c)}
random.seed(3)
def rlp():
    return cl({(random.randint(-1,1),random.randint(-1,1)):sp.Integer(random.choice([1,-1,2])) for _ in range(2)})
allok=True
for P,n0 in [([[2,1],[1,1]],1),([[0,1],[1,1]],1),([[0,1],[1,1]],2),([[1,1],[1,0]],1)]:
    Pp=Pow(P,n0)
    E=[[ONE,rlp()],[Z,ONE]]; F=[[ONE,Z],[rlp(),ONE]]
    Ei=[[ONE,{k:-v for k,v in E[0][1].items()}],[Z,ONE]]; Fi=[[ONE,Z],[{k:-v for k,v in F[1][0].items()},ONE]]
    G=mm(E,F); Gi=mm(Fi,Ei)
    C=[[Z,ONE],[ONE,mono(0,0,1)]]
    A=mm(mm(Gi,C),mp(lambda e:th(e,-1),G))
    B=mm(Gi,mp(lambda e:al(e,Pp),G)); Bi=mm(mp(lambda e:al(e,Pp),Gi),G)
    M=sp.Matrix(Pp).T
    ev=sorted([(abs(float(l)),[float(c) for c in v[0]]) for l,_,v in M.eigenvects()])
    (lm,vm),(lp,vp)=ev
    S=lambda X:{k for r in X for e in r for k in e}
    w=lambda T,l:max(l[0]*a+l[1]*b for a,b in T)-min(l[0]*a+l[1]*b for a,b in T)
    Wp=(w(S(B),vp)+w(S(Bi),vp))/(lp-1); Wm=(w(S(B),vm)+w(S(Bi),vm))/(1-lm)
    Ak=[[ONE,Z],[Z,ONE]]; ok=True
    for k in range(1,6):
        Ak=mm(Ak,mp(lambda e:th(e,-(k-1)),A))
        L=mm(B,mp(lambda e:al(e,Pp),Ak)); R=mm(Ak,mp(lambda e:th(e,-k),B))
        idok=all(add(L[i][j],{kk:-vv for kk,vv in R[i][j].items()})=={} for i in range(2) for j in range(2))
        ins=all(abs(vp[0]*a+vp[1]*b)<=Wp+1e-9 and abs(vm[0]*a+vm[1]*b)<=Wm+1e-9 for a,b in S(Ak))
        ok&=idok and ins
    print(P,n0,"identity+Omega ok:",ok,"W+=%.2f W-=%.2f"%(Wp,Wm))
    allok&=ok
print("ALL OK:",allok)
