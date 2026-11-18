# Minimal colength along right multiples of the tail

Task W64-F. Mode: DISCOVER. Cell: P-C1 and the critical source C (EQ-1) at
a 1-critical module, any centre.

Result. Property C at a 1-critical module \(N\) and a tail \(t\) holds as
soon as the least colength of the cyclic submodules generated from \(Ntb\)
stays bounded over regular \(b\) (Theorem 4). A failure of C therefore
forces this least colength to increase without bound along right multiples
of the tail, with an explicit right ideal on which it increases
(Proposition 3). G3 is neither proved nor refuted. The first gap is the
bound itself.

## 1. Setting

\(R\) is a nonzero simple right Noetherian ring that is not Artinian.
Modules are right modules. Regular means two-sided regular. \(N\) is a
nonzero cyclic Goldie-torsion module that is 1-critical: every
quotient by a nonzero submodule has finite length. For \(y\in N\) put
\(\operatorname{ann}(y)=\{r\in R: yr=0\}\) and, for \(y\ne0\),

\[
   \ell(y)=\operatorname{length}(N/yR)<\infty .                      \tag{1}
\]

For \(0\ne a\in R\) the additive group \(Na=\{na:n\in N\}\) is nonzero,
since the annihilator of \(N\) is a proper two-sided ideal. Put

\[
   c(a)=\min\{\ell(y): 0\ne y\in Na\}\in\mathbb Z_{\ge0}.            \tag{2}
\]

Property \(C(N,a)\) says that \(Na\) contains a generator of \(N\), that
is \(c(a)=0\). For \(N=R/I\) it reads \(I+HaR=R\) for some \(H\) (EQ-1).
An element \(g\in Na\setminus0\) is *minimal for \(a\)* if
\(\ell(g)=c(a)\).

Three standard facts are used.

- (F1) Finitely many elements of \(N\) have a common regular right
  annihilator ([core theorem](core-theorem.md), I1).
- (F2) \((Na)R=N\) for \(a\ne0\): write \(1=\sum_i r_iar_i'\) by
  simplicity, so \(n=\sum_i (nr_i)a\,r_i'\).
- (F3) If \(Y\subseteq Y'\) are submodules of \(N\) of the same finite
  colength, then \(Y=Y'\).

## 2. Statements

**Proposition 1 (monotonicity).** If \(x,a,z\in R\) and \(xaz\ne0\), then
\(c(xaz)\ge c(a)\).

**Lemma 2 (recovery at equal colength).** Let \(t\ne0\) and \(b\) be
regular. The following are equivalent.

1. \(c(tb)=c(t)\).
2. Some \(g\) minimal for \(t\) satisfies \(g\in gbR\), equivalently
   \(\operatorname{ann}(g)+bR=R\).

**Proposition 3 (jump).** Let \(t\ne0\) with \(c(t)\ge1\). Let \(g_1\) be
minimal for \(t\). Then \(Nt\not\subseteq g_1R\), and for every
\(y\in Nt\setminus g_1R\) and every regular
\(b\in\operatorname{ann}(g_1)\cap\operatorname{ann}(y)\),

\[
   c(tb)\ge c(t)+1 .                                                  \tag{3}
\]

Such \(b\) exist by (F1).

**Theorem 4 (criterion).** Let \(t\ne0\). If \(c(tb)\) is bounded over
regular \(b\), then

\[
   c(tb)=0\ \text{for every regular } b,
   \quad\text{in particular } C(N,t).                                  \tag{4}
\]

Hence \(C(N,tb)\) holds for every regular \(b\) exactly when
\(\sup_b c(tb)<\infty\), and \(C(N,a)\) holds for every \(a\ne0\) exactly
when \(c\) is bounded on \(R\setminus0\).

**Corollary 5 (shape of a failure).** Put
\(U_j=\{a\ne0:c(a)>j\}\). Each \(U_j\) is closed under left and right
multiplication with nonzero result. If \(C(N,t)\) fails, then
\(tR\cap U_j\ne\emptyset\) for every \(j\), although \(1\notin U_0\) and
\(1\) is a finite sum of elements \(x_it z_i\in U_0\).

## 3. Proofs

*Proposition 1.* \(N xaz\subseteq (Na)z\). A nonzero element of \(Nxaz\) is
\(y z\) with \(0\ne y\in Na\), and \(yzR\subseteq yR\) gives

\[
   \ell(yz)\ge\ell(y)\ge c(a).                                         \tag{5}
\]

*Lemma 2.* The strategy is to compare \(gR\) and \(gbR\) by (F3).

(2 ⇒ 1). \(gb\ne0\) and \(gbR=gR\), so \(c(tb)\le\ell(gb)=\ell(g)=c(t)\).
Proposition 1 gives the reverse inequality.

(1 ⇒ 2). Choose \(0\ne y'\in Ntb\) with \(\ell(y')=c(tb)=c(t)\). Write
\(y'=gb\) with \(g\in Nt\), \(g\ne0\). Then

\[
   c(t)\le \ell(g)\le \ell(gb)=c(t),                                   \tag{6}
\]

the first inequality by (2), the second because \(gbR\subseteq gR\). So
\(g\) is minimal for \(t\) and \(gbR=gR\) by (F3). Finally
\(g=gbr\) for some \(r\) is the same as \(1-br\in\operatorname{ann}(g)\).

*Proposition 3.* The strategy is Stafford's recovery equation (PR-89)
applied to a minimal element supplied by Lemma 2, followed by the
minimal-colength exchange of
[W23-C, Section 1](lane-W23-C-function-field-dichotomy.md).

1. \(g_1R\ne N\) since \(c(t)\ge1\), and \((Nt)R=N\) by (F2). Hence
   \(Nt\not\subseteq g_1R\).
2. Suppose (3) fails for some \(y\) and \(b\). Proposition 1 gives
   \(c(tb)=c(t)\). Lemma 2 gives \(g\) minimal for \(t\) and \(r\in R\)
   with \(g=gbr\).
3. For \(w\in\{g_1,y\}\) one has \(wb=0\), hence

\[
   (g+w)\,br=gbr+wbr=g .                                               \tag{7}
\]

4. So \(gR\subseteq(g+w)R\). The element \(g+w\) lies in \(Nt\) and is
   nonzero by (7), so \(\ell(g+w)\ge c(t)=\ell(g)\). With (F3),
   \((g+w)R=gR\). Hence \(w\in gR\).
5. For \(w=g_1\): \(g_1R\subseteq gR\) with equal colength, so
   \(g_1R=gR\). For \(w=y\): \(y\in gR=g_1R\), contradicting the choice
   of \(y\).

*Theorem 4.* Suppose \(c(tb_0)\ge1\) for a regular \(b_0\). Proposition 3
at the tail \(tb_0\ne0\) gives a regular \(b_1\) with
\(c(tb_0b_1)\ge c(tb_0)+1\). The new tail is nonzero with \(c\ge1\), so the
step repeats. Products of regular elements are regular, hence
\(c(tb_0b_1\cdots b_j)\ge 1+j\) for all \(j\) and \(c(tb)\) is unbounded
over regular \(b\). This proves (4). The two equivalences follow, since
\(c(a)=0\) is \(C(N,a)\).

*Corollary 5.* Closure is Proposition 1. The intersections are nonempty by
Theorem 4, and \(c(1)=0\) because \(N\) is cyclic. The sum is (F2), with
\(c(x_itz_i)\ge c(t)\ge1\).

## 4. Control: a commutative module

Let \(R_0=k[x,y]\) for a field \(k\) and \(N_0=R_0/xR_0\cong k[y]\). This
ring is not simple and is outside the setting. For \(a\notin xR_0\) put
\(\bar a=a(0,y)\). Then \(N_0a=\bar a\,k[y]\) and

\[
   c(a)=\deg_y\bar a,\qquad c(ab)=c(a)+c(b).                           \tag{8}
\]

The least colength is unbounded on every \(aR_0\), and \(N_0a\) is
contained in the single minimal submodule \(\bar aN_0\). Step 1 of
Proposition 3 fails there, and it is the only step of that proof that
uses simplicity.
In the simple case the jump (3) is forced on the specific right ideal
\(\operatorname{ann}(g_1)\cap\operatorname{ann}(y)\), not on all
multiples.

## 5. Open

- The first gap: for \(R,N\) as in Section 1 and \(t\ne0\), a bound on
  \(c(tb)\) over regular \(b\). By Theorem 4 this is equivalent to \(C(N,tb)\)
  for every regular \(b\).
- By Lemma 2 a bound \(c(tb)\le c(t)\) at one regular \(b\) in each
  \(\operatorname{ann}(g_1)\cap\operatorname{ann}(y)\) is the comaximality
  \(\operatorname{ann}(g)+bR=R\) for a minimal \(g\). The exchange form
  EQ-5 and EQ-10 asks for it at a fixed tail. Here \(b\) may be any
  regular element of a prescribed annihilator and \(g\) any minimal
  element.
- Modules of Krull dimension above one need the pair (dimension of
  \(N/yR\), length of its top stratum) in place of (1). Equal pairs give
  recovery only modulo lower dimension. Not attempted.

## Cycle record

```text
TASK / MODE / RESULT: W64-F / DISCOVER / conditional. C at a 1-critical
  module follows from bounded least colength along regular right multiples
  of the tail. A failure forces a strict jump on an explicit right ideal.
  No proof and no counterexample of G3.
CLAIM AND SCOPE: R simple right Noetherian, any centre. N cyclic,
  Goldie-torsion, 1-critical. t != 0. Proposition 1 (two-sided
  monotonicity of c), Lemma 2 (c(tb)=c(t) iff a minimal g has
  ann(g)+bR=R), Proposition 3 (jump (3)), Theorem 4.
EVIDENCE: written proofs in Section 3, equations (5)-(7). No computer
  algebra was needed: the only identity is (7). Control (8) by direct
  computation in k[y]. No independent audit.
FIRST GAP: R simple right Noetherian, N 1-critical Goldie-torsion, t != 0
  ==> sup over regular b of c(tb) is finite. Equivalent to C(N,tb) for
  all regular b. It is an open goal, not a premise.
SURVIVING CONDITIONAL SUFFIX: c(tb) bounded over regular b ==> C(N,t)
  ==> (CF-26, CF-21) step FS and S at delta = 1 for every centre, when
  the bound holds at the 1-critical cyclic subquotients of R/dR.
NON-CLAIMS: no bound on c is proved in any ring. No statement for Krull
  dimension above one. No new cell of G3, G2 or G1. The control ring is
  not in the class. No novelty or priority claim.
LEDGER: touches EQ-1, EQ-5, EQ-10, CF-26, CF-55 (its minimal-colength
  attempt at a fixed tail is extended across right multiples), PR-89
  (recovery equation (7)), SJ-2, BD-20 (a proof must use fullness: step 1
  of Proposition 3). Would add one CONDITIONAL row: "least colength
  bounded along regular right multiples gives C at 1-critical modules,
  and a failure forces the jump (3)". Reopen input: a bound on c(tb), or
  a ring with unbounded c.
NEXT DISTINCT ACTION: compute c(tb) on the rigid testbed FA-20 and on
  R_P at w-1, where C holds and c vanishes identically, to read off
  which b in ann(g_1) ∩ ann(y) realize ann(g)+bR=R. Then test whether
  that selection uses only ACC on right ideals of R.
```
