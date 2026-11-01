import sys
sys.path.insert(0,'/tmp/claude-0/-home-user/6f33370d-ef07-5e20-b176-9dcdc71f6fe8/scratchpad/wave4/A')
import probe_w1 as P
import indep_ring as I
a=P.parse("u+one"); B=P.parse("0*one"); h=P.parse("mu1+z")
phi=B+h*a
res,n=P.search(phi,2,(-3,3),(-3,3),(-2,2))
combo,labels,s=res
# t_j as F2 sets in independent format
tj={}
for i,(j,M) in enumerate(labels):
    if combo>>i&1:
        for k in M.c: tj.setdefault(j,set()).symmetric_difference_update({k})
def S(el): return {k for k,v in el.c.items() if v%2}
W=lambda n:I.M(n=n)
V=I.add(*[I.mul(W(-j),t) for j,t in tj.items()])
d=I.add(W(1),I.one); f=I.mul(I.add(I.M(m=(1,0)),I.M(l=1)), I.add(I.M(x=(1,0)),I.one))
sset=S(s)
X=I.add(I.mul(I.mul(f,d),V), sset, {(1,0,0,0,0,0)})
# pi(t w^n) = alpha^{-n}(t) = w^{-n} t w^n
acc=set()
for k in X:
    m1,m2,x1,x2,l,nn=k
    t={(m1,m2,x1,x2,l,0)}
    acc=I.add(acc, I.mul(I.mul(W(-nn),t),W(nn)))
print("terms tj:",{j:len(t) for j,t in tj.items()}, "|V|",len(V),"|s|",len(sset))
print("s in F2[Lambda] nonzero:", bool(sset) and all(k[2:]==(0,0,0,0) for k in sset))
print("pi(f d V - s) == 0 (independent ring):", acc==set())
