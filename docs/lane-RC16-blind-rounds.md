# Blind rounds on G1, G2 and G3 at finite centre

Research note, 25 December 2026. Task RC16. Round A had three packets and
round B four. Each packet came from one blind Generator: a fresh context
with the gap stated without history, at most seven excluded mechanisms,
and three test rings. These were \(R_H\) of the
[test-ring catalogue](test-ring-catalogue.md), a skew Laurent ring over a
commutative domain (control) and a commutative negative control. CC marks a
statement checked by hand by the controller. There is no independent audit.
No rung moved.

**Notation.** \(R\) is simple, right Noetherian and not Artinian. Modules
are finitely generated right modules. A place of a module is a maximal
submodule, and \(\operatorname{rad}N\) is the intersection of the places of
\(N\). For a place \(P\) of \(C\) put \(S_P=C/P\) and
\(\pi_P:C\to S_P\).

## 1. Round A1: the first generator for G1

**Lemma 1 (CC).** Let \(C_1\) be cyclic torsion and let
\(M_2/\operatorname{rad}M_2\) have finite length. Then \(C_1\oplus M_2\) is
cyclic.

*Proof.*
1. Write \(C_1=R/I\) with \(I\ne0\) and pick \(0\ne f\in I\).
2. \(L=M_2/\operatorname{rad}M_2\) has finite length, and \(L=L\,RfR\)
   because \(RfR=R\). So \(L=\sum_{i\le k}x_ifR\).
3. [Stafford 1982, Proposition 1.3](https://doi.org/10.1007/BFb0092926),
   with \(a_i=x_if\) and tail \(f\), gives a generator
   \((x_1+\sum_{i\ge2}x_if\lambda_i)f\) of \(L\). A lift \(m\in M_2\)
   satisfies \(mfR+\operatorname{rad}M_2=M_2\), hence \(mfR=M_2\), since the
   radical of a finitely generated module is superfluous.
4. \((\bar1,m)fR=0\oplus M_2\) because \(\bar1f=0\). So
   \((\bar1,0)\in(\bar1,m)R\), and \((\bar1,m)\) generates. \(\square\)

**Proposition 2 (CC).** Let \(E\) be a right ideal, \(a\in E\) regular,
\(b\in E\), \(W=aR+bR\), with \(L=E/W\) of finite length. Let \(\xi\in\operatorname{Ext}^1(L,W/aR)\)
be the class of \(E/aR\). Suppose
\(W/aR=C_1\oplus C_2\) such that the \(C_1\)-component of \(\xi\) vanishes
and the extension \(M_2\) of \(L\) by \(C_2\) given by the other component
has a top of finite length. Then \(E/aR\cong C_1\oplus M_2\) is cyclic, so
\(E=aR+gR\) for some \(g\in E\). The proof is the pushout followed by
Lemma 1. \(C_1\) is cyclic and torsion as a summand of
\(W/aR\subseteq R/aR\).

**Two extreme cases.**

- \(C_1=W/aR\), so \(\xi=0\). For simple \(L\) this holds exactly when
  some \(e\in E\setminus W\) satisfies
  \(e\operatorname{ann}(e+W)\subseteq aR\), that is, when \(E/aR\) has a
  simple submodule outside \(W/aR\) (CC). So this case needs a simple
  submodule of \(R/aR\).
- \(C_2=W/aR\), the finite-top case. The agent checked the following
  symbolically for \(N=1,\dots,6\).
  - Take \(R=C[w^{\pm1};\sigma]\) with \(C=k[s^{\pm1},t^{\pm1}]\),
    \(k=\mathbb F_p(q_1,q_2)\), \(\sigma(s)=q_1s\) and \(\sigma(t)=q_2t\).
  - Put \(E=(s-1)R+(t-1)R\) and \(a=(s-1)+(t-1)w\). Then
    \(E=aR+(s-1)R\), so \(E/aR\) is cyclic.
  - For \(\mathfrak m_N=(s-1,t-q_2^{-N})\), some
    \(x_N=\sum_{k\le N}c_kw^k\) with all \(c_k\ne0\) has
    \(x_Na=0\) in \(R/\mathfrak m_NR\).
  - So \(E/aR\) maps onto infinitely many pairwise non-isomorphic simple
    modules. A finite top is therefore not necessary for cyclicity.

**First gap.** Anchors for which \(\xi\) vanishes on a cyclic summand that
carries the infinite top. This is again control of infinitely many places
(DI-128, DI-131).

## 2. Round A2: the extension class for G2

Setting: \(0\to C\to M\to S\to0\) does not split, \(C=cR\) is essential
and 1-critical, and \(S\) is simple. \(B\) is the set of places \(P\) of
\(C\) with \(M/P\cong C/P\oplus S\).

**Lemma 3 (CC, any ring).**
1. The places of \(M\) are \(C\) and the \(Q\) with \(Q+C=M\). For these,
   \(Q\cap C\in B\), and every \(P\in B\) arises this way.
2. \(\operatorname{rad}M=\bigcap_{P\in B}P\).
3. If \(\bigcap_{P\in B}P\ne0\), then \(M/\operatorname{rad}M\) has finite
   length and \(M\) is cyclic.

*Proof.* (1) \(C/(Q\cap C)\cong M/Q\) is simple, and \(Q/(Q\cap C)\)
complements \(C/(Q\cap C)\) in \(M/(Q\cap C)\). (2)
\(\operatorname{rad}M=C\cap\bigcap_QQ=\bigcap_Q(Q\cap C)\). (3) \(C\) is
1-critical, so \(C/\operatorname{rad}M\) has finite length, and a module
with a top of finite length is cyclic. \(\square\)

Since \(\operatorname{rad}M\supseteq\operatorname{rad}C\), the hard case is
\(\operatorname{rad}M=0\). This is stronger than \(\operatorname{rad}C=0\).

**Product form.** If \(\operatorname{rad}M=0\), complements over the
places in \(B\) give an embedding
\(\Phi:M\to\prod_{P\in B}S_P\) that restricts to the residue maps on
\(C\). Put \(z=\Phi(y)\) for a lift \(y\) of a generator \(s\) of \(S\).
Then \(y+n\), \(n\in C\), generates \(M\) exactly when
\(z_P+\pi_P(n)\notin\operatorname{Hom}(S,S_P)\,s\) for every \(P\in B\).

In the commutative model \(k[x,y]\) with \(C=k[t^2,t^3]\) and
\(M=k[t]\), this is root existence. Every \(t+f\) with \(f\in C\) vanishes
somewhere, so \(M\) is not cyclic.

**Obstruction (CC).** \(B\) can be dense in simple rings.

- In \(R_H\) put \(u=wy^{-1}\). Then \(uz=zu\), so left multiplication by
  \(u\) is an automorphism of \(X=R_H/(z-1)R_H\), and \(w-y=(u-1)y\). The
  pair \(C=(u-1)X\subset M=X\) is an instance with \(M\) cyclic and
  \(\operatorname{rad}M=\operatorname{rad}X=0\).
- In \(C_0[w^{\pm1};\sigma]\), with \(C_0\) a commutative Noetherian
  \(\sigma\)-simple domain, Shapiro's lemma gives
  \(\operatorname{Ext}^1(S_p,S_q)=0\) for points in different orbits. So
  every place from another orbit lies in \(B\).

So the genericity cannot come from the extension class alone.

**First gap.** An element of \(z+\Phi(C)\) with no zero on a dense \(B\),
that is, a failure of root existence in simple rings.

## 3. Round A3: the \(K_0\) filter as a falsifier for G1

**Lemma 4 (CC).** Let \(A\) be commutative, finitely generated over a
finite field, with \(\operatorname{Kdim}A\ge1\), and let any group \(G\)
act on it. Then no crossed product \(A*G\) is simple.

*Proof.* At most \(|A/\mathfrak m|^n\) maximal ideals have a residue field
isomorphic to \(A/\mathfrak m\), where \(n\) is the number of algebra
generators. So the orbit \(G\mathfrak m\) is finite. The intersection
\(I\) of the orbit is \(G\)-invariant and proper, and it is nonzero because
\(A\) is not Artinian. So \(I(A*G)\) is a proper nonzero ideal.
\(\square\)

This extends the finite-field case of
[L4 §1.3](lane-L4-rp-candidate.md#13-crossed-products-over-a-finite-field-are-never-simple).

**Proposition 5.** Let \(A\) be regular Noetherian and \(G\) torsion-free
polycyclic. Then \(K_0(A*G)=H_0(G;K_0(A))\). This is the twisted
Bass–Heller–Swan formula for regular rings, applied along a series with
infinite cyclic factors. It is a literature premise: the agent checked its
applicability, and the source was not re-read here. Consequently \(K_0=\mathbb Z\) for every such
crossed product over a field or over a Laurent polynomial ring over a
field, \(R_H\) included. The four skew Laurent steps of \(R_H\) give the
coinvariants of the trivial action on \(\mathbb Z\) (CC).

**Corollary 6 (CC).** Let \(R\) be such a ring with Krull dimension 2.
- Every projective right ideal \(P\) is stably free.
- Stafford's bound \(\operatorname{sr}(R)\le3\) and Bass cancellation give
  \(P\oplus R^2\cong R^3\).
- If \(\operatorname{sr}(R)\le2\), then \(P\oplus R\cong R^2\), and \(P\) is
  two-generated.

So the filter of [W64-K](lane-W64-K-k0-filter.md) never fires in such
rings. A projective counterexample to G1 there needs stable range 3.

With commutative regular coefficients, \(R=A[w^{\pm1};\tau]\) can keep the
point class \(c_1(L)^2\) in \(K_0\). Rank-one projectives absorb it
anyway, because G1 holds by PR-139, consistent with FA-42.

**Residue.** \(R_X=\mathcal O(X_K)*G\) with \(K=\mathbb F_p(q_1,q_2)\) and
a surface \(X\) with \(c_1(L)^2\ne0\) in \(\mathrm{CH}_0(X_K)\). Its
simplicity is open, and it would still need an invariant of rank-one
projectives that is not additive.

## 4. Round B1: one element of the top annihilator (G2)

Setting as in §2, with \(I=\operatorname{ann}(c)\),
\(J=\operatorname{ann}(s)\), and \(yj=c\beta(j)\) for \(j\in J\).

**Lemma 7 (CC, any ring).** For \(m\in y+C\), \(mR\cap C=mJ\). So \(m\)
generates \(M\) exactly when \(mj=c\) for some \(j\in J\), and some element
of \(y+C\) generates \(M\) exactly when
\[
1-\beta(j)\in Rj+I\quad\text{for some }j\in J .
\]

*Proof.* \(mr\in C\) iff \(sr=0\). If \(c\in mJ\), then \(C\subseteq mR\)
and \(mR=M\), because \(mR+C=M\). For fixed \(j\), some \(n\in C\) has
\((y+n)j=c\) iff \(c-yj\in Cj=cRj\) iff \(1-\beta(j)\in Rj+I\). \(\square\)

If \(R=Rj+I\) for some \(j\in J\), that is \(C\otimes_RR/Rj=0\), then every
extension of \(S\) by \(C\) is cyclic. Simplicity gives only
\(R=RJ=\sum_{k\le K}Rj_k\), and \(K\ge2\) because right Noetherian rings
are Dedekind-finite.

**Obstruction (CC).** The uniform condition \(R=Rj+I\) fails in a ring
where \(M\) is cyclic with \(\operatorname{rad}M=0\).
- \(R=\mathbb Q[a^{\pm1},b^{\pm1}][w^{\pm1};\sigma]\) with
  \(\sigma(a)=2a\) and \(\sigma(b)=3b\) is simple with centre
  \(\mathbb Q\) and Kdim 2.
- \(X=R/(b-1)R=\bigoplus_i\mathbb Q[a^{\pm1}]w^i\), \(C=(a-1)X\),
  \(S=X/C\) and \(M=X\). Then
  \(J=\{\sum_kf_kw^k:f_k(1,1)=0\}\).
- For \(j=fw^k\), surjectivity of \(x\mapsto xj\) needs \(f(a,1)\) to be a
  unit, so \(f(1,1)\ne0\). If the \(w\)-degrees of \(j\) span
  \(k_0<k_1\), every preimage of a vector supported in a long window
  \(W\) is supported in a window of length \(|W|-(k_1-k_0)\), so over
  \(\mathbb Q(a)\) some such vector has no preimage. So \(Cj\ne C\) for
  every \(j\in J\).
- \(\operatorname{rad}M=0\), because the maximal submodules \((a-\lambda)X\),
  \(\lambda\in\mathbb Q^\times\), intersect in 0.
- Lemma 7 holds with \(y=\bar1\) and \(j=a-1\).

**First gap.** One \(j\in J\) with \(1-\beta(j)\in Rj+I\), that is, a
compression of \(RJ=R\) to a single term, measured by the class of \(yj\)
in \(C\otimes_RR/Rj\).

## 5. Round B2: maximal right ideals of one simple module (G1)

For a right ideal \(L\) and \(u\in R\) put \((u:L)=\{s:us\in L\}\), the
annihilator of \(u+L\in R/L\).

**Lemma 8 (CC, any ring).** Let \(L=l_1R+l_2R\) and \(1=l_1p+uq\). Put
\(Q=q(1+l_2)\). Then
\[
(u:L)=Ql_1R+(1-Qu)R .
\]

*Proof.*
1. \(uQl_1=(1-l_1p)(1+l_2)l_1=l_1+l_2l_1-l_1p(1+l_2)l_1\in L\).
2. \(u(1-Qu)=-l_2u+l_1p(1+l_2)u\in L\).
3. Let \(us=l_1a+l_2b\). Since \(uQ+l_1p(1+l_2)=1+l_2\),
   \(s=(1-Qu)(s-Qb)+Ql_1\bigl(a+p(1+l_2)b\bigr)\). \(\square\)

The agent confirmed the identity of step 3 in the free algebra.

**Corollary 9 (CC).** Let \(L=l_1R+l_2R\) be maximal. Every maximal right
ideal \(\operatorname{ann}(t)\), \(0\ne t\in R/L\), is two-generated if the
following holds.

(CS) Every coset \(u+L\) with \(u\notin L\) contains some \(v\) with
\(lR+vR=R\) for a generating pair \((l,l')\) of \(L\).

Stable range at most 2, applied to the unimodular row \((l_1,u,l_2)\),
gives (CS). Schanuel's lemma gives
\(\operatorname{ann}(t)\oplus R\cong L\oplus R\) for every \(t\).

**\(R_H\) (CC).** Take \(L=(z-1)R_H+(w-y)R_H\).
- \(w\equiv y\), \(sw\equiv y\tau^{-1}(s)\) and \(w^{-1}\equiv(yx)^{-1}\)
  modulo \(L\), so every \(t\ne0\) is the class of some \(u\in S_H\).
- The classes \(e_{ij}\) of \(x^iy^j\) in \(S_H/(z-1)S_H\) satisfy
  \(e_{ij}z=q_1^iq_2^je_{ij}\). The eigenvalues are pairwise distinct, so a
  polynomial \(F(z)\) isolates one unit term of \(u\), and
  \(1=(z-1)p+uq\).
- Lemma 8 makes every \(\operatorname{ann}(t)\) two-generated. For
  \(u=1+x\) the certificate is \((z-1)(1+q_1x)+(1+x)(q_1-z)=q_1-1\).

This lies inside UM-34 (G2 in \(R_H\)). Only the explicit generators are
new.

**First gap.** (CS) without stable range 2. In \(C=R/lR\) of Kdim 1, the
coset \(\bar u+\bar l'R\) must contain a generator of \(C\), which is
control of infinitely many places of \(C\). A two-generated maximal right
ideal for each simple module is still needed as the starting point.

## 6. Round B3: uniform annihilators as a source of roots (falsifier for G2)

Setting as in §2. In the commutative model of §2,
\(\operatorname{ann}(t+f)=\operatorname{ann}(1)\) for every \(f\in C\),
because \(k[t]\) is a domain. So every \(t+f\) generates a copy of \(C\),
and none generates \(M\). The round tried to transplant this mechanism into
a simple ring.

**Lemma 10 (CC).** Let \(R\) be simple, \(C\subseteq M\) with \(C\)
infinite, \(y\in M\), and \(I_1,\dots,I_k\) nonzero right ideals. Then
\(y+C\not\subseteq\bigcup_j\{m:mI_j=0\}\).

*Proof.*
1. Each \(A_j=\{m:mI_j=0\}\) is an additive group, so \(C\) is a finite
   union of cosets of the groups \(C\cap A_j\).
2. By Neumann's lemma some \(C_0=C\cap A_j\) has finite index in \(C\).
3. For \(0\ne i\in I_j\) the map \(c\mapsto ci\) kills \(C_0\), so \(Ci\)
   is finite.
4. \(RiR=R\) gives \(1=\sum_{l\le L}a_lib_l\). Then
   \(C\subseteq\sum_l(Ci)b_l\) is finite, a contradiction. \(\square\)

With \(I=\operatorname{ann}(c)\) the lemma says that some \(y+n\) is not
of the form \(\theta(c)\) with \(\theta\in\operatorname{Hom}(C,M)\). Simple
modules over \(R\) are infinite and infinite-dimensional over their
endomorphism rings. So \(y+C\) also avoids every finite union of proper
submodules and the zeros at every finite set of places (CC, as in CF-34).

**Remainder (open).** Suppose \(M\not\cong C\) and every element of
\(M\setminus C\) generates a copy of \(C\). Then \(M\) is not cyclic. Such
an \(M\) needs an infinite \(\operatorname{Hom}(C,M)\) and zeros at
infinitely many places. By Lemma 10, no finite family of nonzero right
ideals has a member inside \(\operatorname{ann}(g)\) for every \(g\) in a
coset \(y'+C\).

## 7. Round B4: G3 as a prescribed right factor

In Krull dimension 2 the identity \(1=dU+(B+Ha)dV\) at every anchor is
equivalent to the following statement.

(G\(_0\)) For every 1-critical cyclic torsion module \(D\) with
\(D/\operatorname{rad}D\) of infinite length and every \(s\ne0\), some
\(n\in D\) has \(nsR=D\).

Sufficiency is
[Proposition A of L1b](lane-L1b-fs-delta1.md#2-proposition-a-where-the-gap-really-is-field-free-any-centre).
For necessity, suppose (G\(_0\)) fails at \(D=R/J\) and \(s\). Then
\(dR+HsdR\subseteq J+HsR\ne R\) for every regular \(d\in J\) and every
\(H\). Moreover \(nsR=D\) holds exactly when \(nR=D\) and
\(\operatorname{ann}(n)+sR=R\).

The agent's mechanism, descent of the identity to corners \(eTe\) and its
Morita invariance, is Theorem 4 of the
[corner-transfer note](corner-transfer-torsion-absorption-2026-10-31.md)
(TA-2). Its conditional proof rested on an error in the brief, which
credited UM-13 with the identity for every \(a\ne0\). UM-13 needs a regular
tail. At the anchors \(\operatorname{diag}(d,1)\) and
\(\operatorname{diag}(d,d)\) of \(M_2(R)\), the \((1,1)\) entry reduces to
the identity in \(R\) only if the second column of the tail vanishes, by
simplicity. Such a tail, for example \(se_{11}\), is a zero divisor. For a
diagonal regular tail the entry has two independent corrections and
follows from Stafford's Proposition 1.3 (CC). For this reason rank room
gives G2 but not G3, as UM-4 records.

In \(R_H\) with \(X=R_H/(z-1)R_H\) the agent found \(n=\bar x\) for
\(s=w-y\), from
\[
(1-q_2)zx=(z-1)x(1-wy^{-1})+x(w-y)(q_1^{-1}z-1)y^{-1}\quad\text{(CC)},
\]
and \(n=\bar1\) for \(s=(1+x+y)(1+w)\). \(X\) already satisfies
(G\(_0\)) (RC12-H §3), so these are illustrations only.

**First gap.** (G\(_0\)) itself, unchanged.

## 8. Conclusion

Seven blind packets in two rounds moved no rung.

| Packet | Rung | First gap |
| --- | --- | --- |
| A1 | G1 | an anchor whose class splits off a cyclic summand carrying the infinite top |
| A2, B1 | G2 | an element of \(y+C\) without zeros on a dense \(B\), equivalently one \(j\in J\) with \(1-\beta(j)\in Rj+I\) |
| B2 | G1 | the coset condition (CS) without stable range 2 |
| B4 | G3 | (G\(_0\)), unchanged |
| A3 | G1, falsifier | an invariant of rank-one projectives that is not additive, and stable range 3 |
| B3 | G2, falsifier | \(M\not\cong C\) with every element outside \(C\) generating a copy of \(C\) |

The positive packets stop at one missing input. Simplicity supplies a
finite sum, \(RsR=R\), \(RJ=R\) or a unimodular row of length 3, and
nothing at finite centre compresses it to a single term. The falsifiers
show that a counterexample needs stable range 3 (A3) and cannot draw its
non-generation from a uniform annihilator (B3).

Blind rounds on these formulations stop here. A further round needs a new
input. The cleanest candidate is stable range 2 for simple right
Noetherian rings of Krull dimension 2 with finite centre. It gives (CS),
hence two generators for every maximal right ideal of a simple module that
has one two-generated maximal right ideal (Corollary 9). It also gives two
generators for projective right ideals of the crossed products of
Corollary 6. G3 for \(R\) and \(R^{\mathrm{op}}\) implies it in two-sided Ore
domains (UM-16). It is not recorded here, and a literature check comes
first.

## Cycle record

```text
TASK / MODE / RESULT: RC16-A1..A3, RC16-B1..B4 / DISCOVER and FALSIFY / no rung moved
CLAIM AND SCOPE: Lemmas 1, 3, 4, 7, 8, 10 and Corollaries 6, 9 as stated, Proposition 5 for regular coefficients and torsion-free polycyclic groups
EVIDENCE: controller hand checks (CC), computations by the agents as reported
FIRST GAP: one-term compression of a finite unimodular sum at finite centre (A1, A2, B1, B2, B4)
NON-CLAIMS: no proof of G1, G2 or G3, no counterexample, no audit, no literature check of stable range 2
LEDGER: DI-134, DI-135, DI-136, DI-137, FA-45, FA-46
NEXT DISTINCT ACTION: literature check of stable range 2 at finite centre in Krull dimension 2, then an attack on it
```
