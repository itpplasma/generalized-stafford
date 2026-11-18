# Least colength along right multiples: exact formula, cofinal families and the limits of chain conditions

Task W64-F2. Mode: DISCOVER. Cell: P-C1 and the critical source C (EQ-1) at
a 1-critical module, any centre. Input:
[W64-F](lane-W64-F-fable-attack.md), ledger row EQ-19.

Result. No bound on the least colength \(c\) is proved and no ring with
unbounded \(c\) is found. Three statements sharpen EQ-19.

- \(c(tb)\) has an exact formula (Lemma 1). The jump of W64-F is the
  statement that a minimal element admits no comaximal partner in \(Nt\)
  (Proposition 3), and it holds for every \(b\) with \(tb\ne0\)
  (Proposition 4).
- The supremum in the criterion may be taken over any multiplicative
  family that kills pairs of elements of \(N\) (Theorem 5). If a regular
  \(s\) kills a generator of \(N\) and its powers form a right Ore set, C
  along \(ts^k\) is the boundedness of the single nondecreasing sequence
  \(c(ts^k)\) (Corollary 6).
- A chain of right ideals or submodules attached to the jump sequence must
  pass two filters (Proposition 7). Every chain tested fails one of them
  (Section 5). The first gap is unchanged in substance and is restated in
  Section 6.

## 1. Setting and notation

\(R\) is a nonzero simple right Noetherian ring that is not Artinian.
Modules are right modules. \(N\) is a nonzero cyclic Goldie-torsion module
that is 1-critical. For \(y\in N\) and \(b\in R\),

\[
   \operatorname{ann}(y)=\{r\in R:yr=0\},\qquad
   N[b]=\{n\in N:nb=0\}.                                             \tag{1}
\]

\(\operatorname{ann}(y)\) is a right ideal. \(N[b]\) is an additive subgroup
and in general not a submodule. For \(y\ne0\) and \(0\ne a\in R\),

\[
   \ell(y)=\operatorname{length}(N/yR),\qquad
   c(a)=\min\{\ell(y):0\ne y\in Na\}.                                 \tag{2}
\]

\(T(a)=\{g\in Na: g\ne0,\ \ell(g)=c(a)\}\) is the set of minimal elements
for \(a\). \(C(N,a)\) is \(c(a)=0\). For \(x\in N\) and \(b\in R\) with
\(xb\ne0\),

\[
   \lambda_x(b)=\operatorname{length}\bigl(xR/xbR\bigr)
              =\operatorname{length}\bigl(R/(\operatorname{ann}(x)+bR)\bigr)
              <\infty .                                              \tag{3}
\]

Facts (F1) common regular annihilators of finitely many elements, (F2)
\((Na)R=N\) for \(a\ne0\), (F3) equality of nested submodules of equal
finite colength, and Proposition 1 of W64-F, \(c(xaz)\ge c(a)\) for
\(xaz\ne0\), are used as stated there.

## 2. Statements

**Lemma 1 (exact formula).** Let \(t\ne0\) and \(tb\ne0\). Then

\[
   c(tb)=\min\{\ell(x)+\lambda_x(b): x\in Nt,\ xb\ne0\}.              \tag{4}
\]

If \(R/bR\) has finite length, then \(xb\ne0\) for every \(0\ne x\in N\) and

\[
   c(t)\le c(tb)\le c(t)+\operatorname{length}(R/bR).                 \tag{5}
\]

**Lemma 2 (merge).** If \(g,w\in N\) and
\(\operatorname{ann}(g)+\operatorname{ann}(w)=R\), then
\((g+w)R=gR+wR\).

**Proposition 3 (minimal elements have no comaximal partner).** Let
\(t\ne0\), \(g\in T(t)\) and \(w\in Nt\). If
\(\operatorname{ann}(g)+\operatorname{ann}(w)=R\), then \(w\in gR\).

**Proposition 4 (sharp jump).** Let \(t\ne0\) and \(tb\ne0\), with \(b\)
regular or not. The following are equivalent.

1. \(c(tb)=c(t)\).
2. Some \(g\in T(t)\) has \(\operatorname{ann}(g)+bR=R\).

If they hold for \(g\), then

\[
   Nt\cap N[b]\subseteq gR .                                          \tag{6}
\]

Hence \(c(tb)\ge c(t)+1\) as soon as \(Nt\cap N[b]\) lies in no \(gR\) with
\(g\in T(t)\). Proposition 3 of W64-F is the case
\(g_1,y\in Nt\cap N[b]\), \(y\notin g_1R\).

**Theorem 5 (cofinal families).** Let \(t\ne0\) and let
\(\mathcal B\subseteq R\) be nonempty and closed under products, with

- (B1) \(tb\ne0\) for every \(b\in\mathcal B\),
- (B2) every two elements \(u,v\in N\) satisfy \(ub=vb=0\) for some
  \(b\in\mathcal B\).

Then

\[
   \sup_{b\in\mathcal B}c(tb)<\infty
   \iff c(tb)=0\ \text{for all } b\in\mathcal B
   \implies C(N,t).                                                   \tag{7}
\]

**Corollary 6 (one sequence).** Let \(s\) be regular, let
\(\{s^k:k\ge1\}\) be a right Ore set and let \(n_0s=0\) for a generator
\(n_0\) of \(N\). Then \(c_k=c(ts^k)\) is nondecreasing in \(k\), and

\[
   C(N,ts^k)\ \text{for all }k \iff \sup_k c_k<\infty .               \tag{8}
\]

The same holds for any right Ore set \(\mathcal S\) of regular elements
with \(N\otimes_RR\mathcal S^{-1}=0\) in place of the powers of \(s\).

**Proposition 7 (two filters for chain arguments).** Let
\(t_0=t\), \(t_{j+1}=t_jb_j\) be a sequence of nonzero tails.

1. (Control filter.) In \(R_0=k[x,y]\), \(N_0=R_0/xR_0\), \(t=b_j=y\), the
   ring is Noetherian and \(c(t_j)=j+1\). Lemmas 1 and 2, Propositions 3
   and 4 and Proposition 1 of W64-F hold there. An argument that derives a
   strictly ascending chain from them and from \(c(t_{j+1})>c(t_j)\) alone
   is therefore invalid. Strictness must use (F2) at every step.
2. (Calibration filter.) In every ring of Section 1, with or without C,
   and every tail \(t_j\ne0\), (F1) supplies a regular \(b_j\) with
   \(Nt_j\cap N[b_j]\ne0\). An argument that derives strictness of a chain
   in a Noetherian lattice from \(Nt_j\cap N[b_j]\ne0\) alone is therefore
   invalid.
3. Where C holds for all tails, \(c\equiv0\), every \(b\) with \(tb\ne0\)
   satisfies item 1 of Proposition 4, and item 2 for that \(b\) is
   \(C(N,tb)\) itself. Rings with C carry no selection of \(b\) to read
   off.

**Corollary 8 (additive form).** Put \(U_0=\{a\ne0:c(a)\ge1\}\). Then C
holds at \(N\) for all nonzero tails if and only if \(U_0\cup\{0\}\) is
closed under addition.

## 3. Proofs

*Lemma 1.* Every nonzero element of \(Ntb\) is \(xb\) with \(x\in Nt\) and
\(xb\ne0\). From \(xbR\subseteq xR\subseteq N\),

\[
   \ell(xb)=\ell(x)+\operatorname{length}(xR/xbR),                    \tag{9}
\]

and \(xR/xbR\cong R/(\operatorname{ann}(x)+bR)\) through \(r\mapsto xr\).
This is (4). Let \(R/bR\) have finite length and \(0\ne x\in N\). If
\(xb=0\), then \(xR\cong R/\operatorname{ann}(x)\) is a quotient of
\(R/bR\) and has finite length. Then \(N\) has finite length, because
\(N/xR\) has. This contradicts 1-criticality. So \(xb\ne0\), and
\(\lambda_x(b)\le\operatorname{length}(R/bR)\) because
\(R/(\operatorname{ann}(x)+bR)\) is a quotient of \(R/bR\). Take
\(x\in T(t)\) in (4) for the upper bound in (5). The lower bound is
Proposition 1 of W64-F.

*Lemma 2.* Write \(1=\alpha+\beta\) with \(g\alpha=0\) and \(w\beta=0\).
Then

\[
   (g+w)\beta=g\beta=g(1-\alpha)=g,\qquad
   (g+w)\alpha=w\alpha=w(1-\beta)=w .                                 \tag{10}
\]

*Proposition 3.* By Lemma 2, \((g+w)R=gR+wR\supseteq gR\). If
\(w\notin gR\), then \(g+w\ne0\), \(g+w\in Nt\) and
\(\ell(g+w)<\ell(g)=c(t)\), against (2).

*Proposition 4.* (2 ⇒ 1). \(g=gbr\) for some \(r\), so \(gb\ne0\) and
\(\lambda_g(b)=0\). Formula (4) gives \(c(tb)\le\ell(g)=c(t)\), and
\(c(tb)\ge c(t)\) by Proposition 1 of W64-F.

(1 ⇒ 2). Let \(x\) attain the minimum in (4). Then
\(c(t)\le\ell(x)\le\ell(x)+\lambda_x(b)=c(t)\). So \(x\in T(t)\) and
\(\lambda_x(b)=0\), which is \(\operatorname{ann}(x)+bR=R\) by (3).

(6). Let \(w\in Nt\cap N[b]\). Then \(bR\subseteq\operatorname{ann}(w)\),
so \(\operatorname{ann}(g)+\operatorname{ann}(w)=R\) and \(w\in gR\) by
Proposition 3.

The last claims. If \(c(tb)=c(t)\), then (6) puts \(Nt\cap N[b]\) into one
\(gR\) with \(g\in T(t)\). For W64-F: \(g_1\in gR\) with
\(\ell(g_1)=\ell(g)\) gives \(g_1R=gR\) by (F3), and then \(y\in g_1R\).

*Theorem 5.* Suppose \(c(tb_0)\ge1\) for some \(b_0\in\mathcal B\). Put
\(t'=tb_0\ne0\). Choose \(g_1\in T(t')\). By (F2), \(Nt'\not\subseteq g_1R\).
Choose \(y\in Nt'\setminus g_1R\) and, by (B2), \(b_1\in\mathcal B\) with
\(g_1b_1=yb_1=0\). Then \(b_0b_1\in\mathcal B\), so \(t'b_1\ne0\) by (B1),
and \(c(t'b_1)\ge c(t')+1\) by Proposition 4. Iteration gives
\(c(tb_0b_1\cdots b_j)\ge1+j\) with \(b_0\cdots b_j\in\mathcal B\). So a
bound forces \(c(tb)=0\) on \(\mathcal B\). The converse is trivial. If
\(c(tb)=0\), then \(c(t)\le c(tb)=0\).

*Corollary 6.* Let \(\mathcal S\) be a right Ore set of regular elements.
The \(\mathcal S\)-torsion elements of \(N\) form a submodule: if
\(us=0\) and \(r\in R\), the Ore condition gives \(rs'=sr'\) with
\(s'\in\mathcal S\), so \(urs'=0\). If \(us_1=0\) and \(vs_2=0\), it gives
\(s_2s'=s_1r'\) with \(s'\in\mathcal S\), and \(s_2s'\in\mathcal S\) kills
\(u\) and \(v\), so sums are torsion and (B2) holds on the torsion
submodule. That submodule contains \(n_0\), hence equals \(N\). (B1) holds
because \(\mathcal S\) is regular. Apply Theorem 5 with
\(\mathcal B=\mathcal S\). Monotonicity of \(c_k\) is Proposition 1 of
W64-F.

*Proposition 7.* (1) \(N_0a=\bar a\,k[y]\) with \(\bar a=a(0,y)\), so
\(c(a)=\deg_y\bar a\) and \(c(y^{j+1})=j+1\). The proofs of Lemmas 1, 2,
Propositions 3, 4 and of Proposition 1 of W64-F use neither simplicity nor
(F1), (F2) when the tails are taken outside \(xR_0\). In \(N_0\) one has
\(\lambda_g(b)=\deg_y\bar b\), \(T(a)=k^\times\bar a\), \(Na\subseteq gR\)
and \(N_0[b]=0\) for \(\bar b\ne0\), so (4) reads
\(c(ab)=c(a)+c(b)\). (2) Take \(0\ne w\in Nt_j\) and regular
\(b_j\in\operatorname{ann}(w)\). (3) If \(c\equiv0\), item 1 of
Proposition 4 reads \(0=0\). Item 2 then states that a generator
\(g\in Nt\) of \(N\) has \(gbR=N\), which is \(C(N,tb)\).

*Corollary 8.* \(U_0\cup\{0\}\) is closed under left and right
multiplication by Proposition 1 of W64-F. If it is closed under addition,
it is a two-sided ideal without \(1\), hence zero. Conversely, C gives
\(U_0=\emptyset\).

## 4. Calibration on rings with C

Property C holds for all nonzero tails at \(R_P/(w-1)R_P\) (PR-27, PR-49)
and at the rigid testbed \(X'\) (FA-20). By Proposition 7.3 the function
\(c\) vanishes identically there, every \(b\) keeps \(c(tb)=c(t)\), and
Lemma 2 of W64-F selects nothing. The generator in \(Ntb\) is produced by
[L4c, Theorem 1](lane-L4c-difference-generic-source.md), whose hypotheses
are right Noetherianity of the scalar extensions \(T\otimes_KL\) and
polynomial separation of finite orbits of the automorphism on the central
subfield \(K\) of the coefficient ring. Neither is a consequence of ACC on
right ideals of \(R\). The calibration therefore yields no selection rule
that uses only ACC.

## 5. Chains attached to the jump sequence

Notation: \(B_j=b_0\cdots b_j\), \(t_{j+1}=tB_j\), \(g_j\in T(t_j)\),
\(y_j\in Nt_j\setminus g_jR\), \(g_jb_j=y_jb_j=0\).

| Object | Monotone | Lattice | Verdict |
| --- | --- | --- | --- |
| \(N[tB_j]\) | strictly ascending | additive subgroups of \(N\) | Strict in every ring of Section 1 by filter 2. Not right submodules, so no ACC. Already DI-80 |
| \(\operatorname{ann}(x)\), \(0\ne x\in N\) | none | right ideals | Antichain in a critical module (DI-80) |
| \(tB_jR\) and the minimal cyclic submodules \(g_jR\) | descending in colength | right ideals, submodules | Wrong direction. \(g_{j+1}=xb_j\) with \(x\in Nt_j\) gives \(g_{j+1}R\subseteq xR\) only |
| \(X_m(a)=\{y\in Na:\ell(y)\le m\}R\) | ascending in \(m\), descending in right multiples of \(a\) | submodules of \(N\) | \(X_m(ab)\subseteq X_m(a)\), since \(yb\in Nab\) with \(\ell(yb)\le m\) has \(\ell(y)\le m\). In \(m\) it stabilizes at \(N\) by (F2). No strictness in \(j\) |
| \(Z_m(E)=\sum\{zR:z\in E,\ tz\ne0,\ c(tz)\le m\}\), \(E\) a right ideal | ascending in \(m\) | right ideals | Stabilizes at \(E\) when \(t\) is regular. Gives finitely many generators \(z_i\) of \(E\) with \(c(tz_i)\le m\). No bound on \(c(tz)\) for \(z=\sum z_ir_i\), because \(c\) is not subadditive in a failure (Corollary 8) and grows under right multiplication |
| \(\operatorname{r.ann}(x_j\cdots x_0t)\) for left multiples | ascending | right ideals | Zero in a domain. The left jump condition \(Rx\cap\{h:n_0ht\in T(t)\}=\emptyset\) concerns a left ideal |

The ascending objects attached to right multiples of \(t\) are kernels.
They are stable under left multiplication by the idealizer of
\(\operatorname{ann}(n_0)\) only, and right Noetherianity does not act on
them. The right-sided objects attached to right multiples descend.
Proposition 3 is the one consequence of minimality found here. It
constrains pairs in \(N\oplus N\): for \(g\in T(t)\) and
\(w\in Nt\setminus gR\) the module \((g,w)R\) is a proper submodule of
\(gR\oplus wR\). It does not produce a chain.

## 6. Open

- First gap, in the form of Theorem 5: for \(R,N\) as in Section 1,
  \(t\ne0\) and one family \(\mathcal B\) with (B1), (B2), a bound on
  \(c(tb)\), \(b\in\mathcal B\). By (4) this is a bound on
  \(\min_x[\ell(x)+\lambda_x(b)]\) over \(x\in Nt\) with \(xb\ne0\).
- By (5) a failure needs \(b\) with \(R/bR\) of infinite length, or of
  unbounded finite lengths along the products \(B_j\).
- Corollary 6 asks for one integer sequence. No ring of Section 1 with a
  finite centre, an element \(s\) as in Corollary 6 and a computed
  sequence \(c(ts^k)\) is recorded here.
- A chain argument must take its strictness from Proposition 3, that is
  from the absence of comaximal partners of minimal elements, and must
  live in the lattice of right ideals of \(R\) or of submodules of a
  finitely generated module such as \(N\oplus N\). None was found.

## Cycle record

```text
TASK / MODE / RESULT: W64-F2 / DISCOVER / exact first gap, outcome (c).
  No bound on c and no ring with unbounded c. EQ-19 is sharpened: exact
  formula (4), jump for all b with tb != 0 as a consequence of
  "minimal elements have no comaximal partner", criterion over any
  cofinal multiplicative family, one-sequence form over an Ore set of
  powers. Two filters retire chain arguments that use only the jump or
  only annihilation.
CLAIM AND SCOPE: R simple right Noetherian, not Artinian, any centre.
  N cyclic, Goldie-torsion, 1-critical. t != 0. Lemma 1, Lemma 2,
  Propositions 3, 4, 7, Theorem 5, Corollaries 6, 8 as stated.
  Lemma 1, Lemma 2, Propositions 3 and 4 use no simplicity.
EVIDENCE: written proofs in Section 3, identities (9), (10). The control
  k[x,y], N_0 = k[y] is computed by hand: c(ab) = c(a) + c(b) agrees
  with (4). No computer algebra was needed and none was run. No
  independent audit.
FIRST GAP: R, N as above, t != 0, B a multiplicative family with
  (B1), (B2) ==> sup over b in B of c(tb) is finite. For B = regular
  elements this is the gap of W64-F. It is an open goal, not a premise.
SURVIVING CONDITIONAL SUFFIX: sup over one such family B finite
  ==> C(N,tb) for b in B ==> C(N,t) ==> (CF-26, CF-21) step FS and S at
  delta = 1 for every centre, when the bound holds at the 1-critical
  cyclic subquotients of R/dR. In the cell of Corollary 6 the hypothesis
  is boundedness of the sequence c(t s^k).
NON-CLAIMS: no bound on c in any ring. No counterexample. No statement
  for Krull dimension above one. No ring is shown to satisfy the
  hypotheses of Corollary 6 with finite centre. The table of Section 5
  retires the listed chains only. No novelty or priority claim. Lemma 2
  is the standard comaximal merge (EQ-10).
LEDGER: proposed rows.
  EQ-19 (amend): c(tb) = min over x in Nt, xb != 0 of
    l(x) + length(R/(ann x + bR)). The jump holds for all b with
    tb != 0 and whenever Nt ∩ N[b] lies in no minimal gR. The supremum
    may run over any multiplicative family killing pairs of elements of
    N, e.g. the powers of a regular s in ann(n_0) forming a right Ore
    set. Status EQUIVALENT, SA.
  New SJ row, PROVED-OBSTRUCTION, SA: "ACC on a chain attached to the
    jump sequence t, tb_0, tb_0b_1, ...". Strictness derived from the
    jump alone holds in the Noetherian control k[x,y]. Strictness
    derived from annihilation alone holds where C is true. Kernels
    N[tB_j] ascend strictly but are not submodules (DI-80). X_m, Z_m,
    cyclic submodules and annihilators give no strict ascending chain.
    Reopen input: a right ideal or submodule chain whose strictness
    uses Proposition 3 (no comaximal partner of a minimal element), or
    a computed unbounded sequence c(t s^k).
  Touches EQ-10, DI-80, DI-86, SJ-2, CF-55, FA-20, PR-49, BD-20.
NEXT DISTINCT ACTION: FALSIFY in the cell of Corollary 6. Find a
  finite-centre ring of Section 1 with a regular nonunit s whose powers
  form a right Ore set and an s-torsion cyclic 1-critical N (FA-38
  supplies locally ad-nilpotent nonunits in a finite-centre simple
  domain, of Krull dimension one, so a two-dimensional analogue is
  needed), and compute c(t s^k) for small k from formula (4).
```
