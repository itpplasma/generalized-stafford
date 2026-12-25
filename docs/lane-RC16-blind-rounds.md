# Blind rounds on G1 and G2 at finite centre

Research note, 25 December 2026. Task RC16. Each round was one blind
Generator: a fresh context with the gap stated without history, seven
excluded mechanisms, and three test rings. These were \(R_H\) of the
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

## Cycle record

```text
TASK / MODE / RESULT: RC16-A1, A2, A3 / DISCOVER, DISCOVER, FALSIFY / no rung moved
CLAIM AND SCOPE: Lemmas 1, 3, 4 and Corollary 6 as stated, Proposition 5 for regular coefficients and torsion-free polycyclic groups
EVIDENCE: controller hand checks (CC), one symbolic check by the A1 agent
FIRST GAP: control of infinitely many places (A1, A2), an invariant of rank-one projectives that is not additive (A3)
NON-CLAIMS: no proof of G1 or G2, no counterexample, no audit
LEDGER: DI-134, DI-135, FA-45
NEXT DISTINCT ACTION: round RC16-B (zero-free element, maximal right ideals, root-existence falsifier)
```
