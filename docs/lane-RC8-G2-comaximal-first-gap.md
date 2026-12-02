# The dimension-one normal form after activation: method boundaries

Research note, 2 December 2026. Controller-checked; no independent audit.

## Notation

\(R\) is a nonzero simple unital right Noetherian ring. Modules are right
modules. For \(x\) in a module, \(\operatorname{ann}(x)=\{r\in R:xr=0\}\).
\(h(F)=\sum_S\dim_{D_S}\operatorname{Hom}_R(F,S)\) is the head dimension of
a finitely generated module \(F\), summed over simple modules \(S\) up to
isomorphism, with \(D_S=\operatorname{End}_R(S)\).

The **normal form** is the \(\delta=1\) case of
[the sharpened normal form](lane-RC7-G2-sharpened-normal-form.md): a
finitely generated Goldie-torsion module \(M\), a cyclic essential maximal
submodule \(N=cR\), \(I=\operatorname{ann}(c)\), \(S=M/N\) simple. Fix
\(y\in M\setminus N\), \(J=\{r:yr\in N\}\) and \(\theta:J\to N\),
\(\theta(j)=yj\). For \(n\in N\), \(y+n\) generates \(M\) exactly when
\(j\mapsto\theta(j)+nj\) maps \(J\) onto \(N\).

## 1. Activation and the comaximal form

**Lemma 1.** There is \(u\notin J\) with \(\{r:ur\in J\}+I=R\).

*Proof.* \(RI=R\) by simplicity, so \(uI\not\subseteq J\) for some \(u\),
and \(u\notin J\). Then \(uI+J=R\). For \(r\in R\) write \(ur=ui+j\) with
\(i\in I\), \(j\in J\). Thus \(r-i\in\{x:ux\in J\}\). \(\square\)

Replacing \(y\) by \(yu\) gives \(J+I=R\). This step fails in every
commutative ring, where \(J+I=R\) forces
\(\operatorname{Ext}^1(R/J,R/I)=0\).

**Lemma 2.** If some \(g\in M\setminus N\) has
\(\operatorname{ann}(g)+I=R\), then \(M=(c+g)R\).

*Proof.* Choose \(e\in\operatorname{ann}(g)\) with \(e-1\in I\). Then
\(ce=c\) and
\[
 (c+g)(1-e)=c-ce+g-ge=g .
\]
So \(g\) and \(c\) lie in \((c+g)R\), and \(M=N+gR\). \(\square\)

The hypothesis of Lemma 2 says that some \(i\in I\) has \(gi=-g\) for a
vector \(g\) outside \(N\). It is an instance of the comaximal pair EQ-10.
No construction of such a pair from the normal form is known.

## 2. Three methods that cannot supply the pair

**(a) The generator identity \(J^*J=R\).** Let \(D\) be a Dedekind domain
with a nonprincipal maximal ideal \(J\), \(q\in J^{-1}\setminus D\),
\(M=D+qD=J^{-1}\), \(N=D\). Then \(J^{-1}J=D\) holds, while
\((q+r)J=D\) for some \(r\in D\) would make \(J=(q+r)^{-1}D\) principal.
An argument using only the finite identity \(1=\sum p_kj_k\),
\(p_k\in J^*\), therefore cannot compress it to one translate. In the
simple case the identity gives only \(M=yR+(y+c)R\).

**(b) Central combinations of a tuple.** Let \(k\subseteq Z(R)\) be a field
and \(u=(u_1,\dots,u_r)\in M^r\) with \(M^r/uR\) finitely generated. If
\(h(M^r/uR)<r\), some \(\sum_j\lambda_ju_j\), \(\lambda\in k^r\), generates
\(M\): a bad \(\lambda\) gives a map \(\lambda\otimes g\) killing \(u\),
and \(k\)-independent bad \(\lambda\) give \(D_S\)-independent maps. The
criterion never applies beyond the trivial case, since maps supported on
one coordinate give
\[
 h(M^r/uR)\ \ge\ \sum_{j=1}^r h(M/u_jR)\ \ge\ r
\]
unless some \(u_j\) already generates \(M\).

**(c) Annihilator maximality without a zero-divisor.** For
\(R=A_1(k)\), \(\operatorname{char}k=0\), the module \(N=R_R\) is cyclic and
1-critical, and no nonzero element of \(R\) kills a nonzero element of
\(N\). Hence every maximal right ideal contains all such elements. A proof
that the annihilators of nonzero elements of a 1-critical Goldie-torsion
module sum to \(R\) (the rung \(W_\infty\) of EQ-12) must use a nonzero
\(z\) with \(nz=0\) through \(RzR=R\).

For such \(z\in\operatorname{ann}(n)\) and \(r\in R\), the product \(rz\)
kills a nonzero element as soon as \(n\in Nr\). Simplicity gives
\(1=\sum r_iz_i\) with \(z_i\in\operatorname{ann}(n)\). The missing step is
the division \(n=n'r_i\) inside \(N\). It exists in the injective hull.

## 3. The pair is cyclicity of a larger module

**Lemma 3.** Let \(g\in M\setminus N\).

1. \(\operatorname{ann}(g)+I=R\) if and only if \(g\in gI\), if and only if
   \((c,g)R=cR\oplus gR\) in \(M\oplus M\).
2. Some generator \(c'\) of \(N\) and some \(g'\notin N\) have
   \(\operatorname{ann}(g')+\operatorname{ann}(c')=R\) if and only if
   \(N\oplus G\) is cyclic for some cyclic submodule \(G\not\subseteq N\).
3. In a commutative ring with \(N\) essential in \(M\) no \(g\notin N\) has
   \(g\in gI\).

*Proof.* (1) \(1-i\in\operatorname{ann}(g)\) with \(i\in I\) means \(g=gi\).
The last form is the Chinese remainder theorem for the two annihilators.
(2) A pair gives \((c',g')R=N\oplus g'R\). Conversely let \((n,m)\) generate
\(N\oplus G\). Then \(nR=N\), \(mR=G\), so \(m\notin N\), and
\((n,0)=(n,m)e\) gives \(e\in\operatorname{ann}(m)\) with
\(e-1\in\operatorname{ann}(n)\). (3) If \(g=gi\) and \(0\ne gs=ct\) with
\(s,t\in R\), then \(gs=gis=gsi=cti=cit=0\). \(\square\)

By (2) a comaximal pair is cyclicity of a torsion module with two
dimension-one critical factors more than \(N\). The minimality of the normal
form says nothing about such modules, so the pair is a consequence of
torsion cyclicity at the next length, not a reduction of it.

In the domain of [the recovery note](lane-RC2-A-adaptive-recovery.md),
\(R=T[w^{\pm1};\sigma]\), \(M=R/(w-1)R\), \(c=u_1-1\), \(g=1\), a pair
exists: \(c(w-1)=u_1u_2^{-1}-u_1=:a\) and \(c=ar\) with
\(r=w^{-1}(-u_1^{-1}u_2^{-1})+u_1^{-1}\), so \(e=(w-1)r\) has \(ge=0\) and
\(ce=c\). The identity uses that the twist matrix minus the identity is
unimodular.

## 4. Open

1. A pair \(g\in M\setminus N\), \(i\in I\) with \(gi=-g\) in the normal
   form, or a normal form in a simple right Noetherian ring without one.
2. Division of \(n\) by \(r\) inside a 1-critical module for some \(r\) with
   \(r\operatorname{ann}(n)\) outside a prescribed maximal right ideal.
3. A cyclic \(M\) of the normal-form shape in which no generator \(c'\) of
   \(N\) admits a pair. This would separate the pair from cyclicity.
