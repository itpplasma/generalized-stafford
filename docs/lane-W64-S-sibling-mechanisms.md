# Sibling mechanisms and patching over locally ad-nilpotent charts

Task W64-S. Mode: DISCOVER. Question: which mechanisms of the three finished
sibling proofs transfer to G3 in a general simple right Noetherian ring, and
does the one mechanism absent from the idea ledger close E1, E2 or the
two-translate step EQ-14?

Result. Of the twenty-one mechanisms below, seventeen are ledger rows or
rest on a commutative associated graded ring, and one (row 21) is proved in
this repository without a ledger row. The remaining three (rows 8 to 10)
form one mechanism, the source-changing patching of Global Stafford. It
transfers as a conditional theorem (Theorem 5). In characteristic \(p\) it needs no central parameter
and no infinite centre. It closes neither E1 nor E2: Proposition 6 shows
that its chart hypothesis is void in the reference finite-centre ring and
cannot be fed by G0.

Notation. Rings are unital, modules are right modules, products keep their
order. S38(\(\Lambda\)) means: every nonzero \(x\in\Lambda\) has
\(u,w,v\in\Lambda\) with \(1=xu+wxv\). Sibling sources:

- S38: `stafford38-paper/human_readable_main.tex`, cited by label.
- GS: `global-stafford/notes/source-changing-descent-2026-09-07.md`
  and `global-stafford/docs/proof.md`, `docs/generic-etale-closure.md`.
- SS: `symplectic-stafford/docs/all-dimensional-symplectic-stafford-2026-09-08.md`
  with Parts I and II, and `docs/formal-proof-route-2026-09-30.md` (FR).

## 1. Proof skeletons

**Stafford38** (\(1=dR+FdS\) in \(A_n(k)\), characteristic zero, fixed
\(F\)).

1. A linear symplectic automorphism makes \(d\) monic of degree \(N\) in
   \(p=\partial_1\) (`prop:monic`). Uses an infinite field and the Bernstein
   filtration.
2. \(F=x_1^N\). With \(E=x_1p\), the products \(p^Nx_1^N=\prod_{r=1}^N(E+r)\)
   and \(x_1^Np^N=\prod_{r=0}^{N-1}(E-r)\) are coprime in \(\mathbb Q[E]\),
   so \(1+u_0x_1\in dA+FdA\) (`lem:euler`, `lem:euler-residue`). Uses
   characteristic zero (distinct integer roots).
3. \(x_1\) is normal in the nonnegative Euler part, hence \(Q=Qx_1\) for
   \(Q=A/(dA+FdA)\) (`prop:x-surjective`).
4. Two length counts at minimal primes of the support of
   \(\operatorname{gr}Q/x_1\operatorname{gr}Q\) contradict each other
   (`lem:page-inequality`, `lem:strict-support-inequality`). Uses the order
   filtration and Gabber involutivity.
5. A closed conical involutive set killed by a symbol with
   \(P(dx_1)\ne0\) and missing \(x_1=0\) is empty
   (`thm:coisotropic-exclusion`). Uses symplectic geometry over an
   algebraically closed field of characteristic zero, reached by flat base
   change (`lem:base-change`).

No pencil and no induction on dimension occur.

**Global Stafford** (\(1=dU+FdV\) in \(D(X)\), \(X\) smooth integral
affine, characteristic zero).

1. Chart input: an étale chart ring is torsion-free of finite right rank
   over a Weyl algebra, and S38 ascends (GS Lemmas 6.1, 6.2). Uses
   smoothness, and Weyl S38 over the central field \(k(t)\).
2. Extraction: S38 at \(e^2\), \(e=chd\), gives the affine identity at
   \(d\) with offset \(B\) (GS §3). Right Ore domain only.
3. Conjugation by \(f^N\) is polynomial in \(N\), so one certificate over
   \(k(t)\) specializes to sources \(F_N=B+f^{N-l-M}T_N\) with
   \(\operatorname{ord}T_N\le M\) independent of \(N\) (GS §2, Theorem
   4.1). Uses characteristic zero and the order filtration.
4. Protection: such a correction keeps every solved chart solved, by a
   finite geometric series (GS Lemmas 1.1, 1.2).
5. Finite induction over the cover and a Bézout relation between powers
   \(f_i^{m_i}\) in \(\mathcal O(X)\) (GS Theorem 5.1).

No dimension count occurs. The merge of charts uses precision, not a pencil.

**Symplectic Stafford, Target A** (\(1=dR+(B+Ha)dS\), simple filtered \(U\),
\(\operatorname{gr}U\) a commutative affine domain of dimension \(D\)).

1. Local package: full-symbol localizations \(T_{\mathfrak p}\), detection,
   finite length at minimal primes (SS Part I, FR items 1 to 5). Uses the
   filtration and the commutative graded ring.
2. Source selection in finite-length tests by escape and rank-maximizing
   pencils (SS Part II.2 to II.4, FR items 6, 7). Uses simplicity and an
   infinite central field.
3. Common ideal \(J=dU+FdK\subseteq dU+(F+\lambda G_0)dU\) for all central
   \(\lambda\), with support in \(Z_d(F)\cup Z_{dL_0}(G_0)\) (SS §1, Lemma
   1.1).
4. Induction on \(h=1,\dots,D+1\) with a carried finite test list and two
   calls at level \(h\) (SS §§2, 3). Uses finite \(D\).
5. A pencil value generating at every minimal prime of \(J\) lowers the
   dimension (SS §4, FR items 8, 12). Uses the infinite central field.

Characteristic zero is a standing hypothesis only. The core theorem of this
repository is this proof with Gabriel strata in place of step 1.

## 2. Transferable mechanisms

Columns: target (E1, E2, EQ-14, K for the \(K_0\) filter, F for a
falsifier), the hypothesis a general simple right Noetherian ring lacks,
and the ledger row.

| # | Mechanism (source) | Target | Missing hypothesis | Ledger |
| --- | --- | --- | --- | --- |
| 1 | Fixed source from coprime products \(dF\), \(Fd\) (S38 `lem:euler-residue`) | EQ-14 | A \(\mathbb Z\)-grading whose degree-zero part sees \(dF,Fd\) as coprime polynomials | PR-84, PR-94, PR-114, PR-38 |
| 2 | Surjectivity of a normal element, then support exclusion (S38 `prop:x-surjective`, §5) | E2 | Commutative graded ring, involutivity | none, excluded in general by DI-82 |
| 3 | Two length counts at minimal primes (S38 §4) | E2 | Filtration with Artinian localizations | core strata, DI-23 |
| 4 | Descent of a fixed source under field extension (S38 `lem:base-change`) | E1 | A source rational over the small field | CF-25, CF-30 |
| 5 | Evolutionary identity for \(d=p^r-\sum a_jx^{m_j}\) (S38 §7) | F control | A Weyl pair \(px=xp+1\), characteristic zero | nearest PR-22, PR-38 |
| 6 | Extraction from a square (GS §3) | offsets, tails | none beyond right Ore domain | EQ-2 (equivalent normalization) |
| 7 | Finite-right-rank ascent (GS Lemma 6.1) | producers | A subring with S38 containing a right multiple of \(d\) | EQ-16, PR-33, PR-95 |
| 8 | Polynomial conjugation by \(f^N\) and integer specialization (GS §2, Theorem 4.1) | E1 | Locally ad-nilpotent \(f\), characteristic zero | **none** |
| 9 | Protection of solved charts by precision (GS Lemmas 1.1, 1.2) | E1 merge | Locally ad-nilpotent commuting \(f,g\) | **none**, nearest PR-67, PR-94, TA-8 |
| 10 | Finite cover induction with Bézout of powers (GS Theorem 5.1) | E2 | A comaximal commuting family with solved charts | **none** in this form, EQ-11 and PR-26 use other charts, BD-17 bounds gluing of marked width |
| 11 | Central parameter field \(k(t)\) for the chart input (GS §4) | E1 | Specialization at integers through conjugation | CF-25 (scalar specialization fails) |
| 12 | Common-tail compression from relative triples (GS `docs/proof.md` §3) | G1 | Prescribed-tail triples | UM-14 |
| 13 | Finite length at minimal primes (SS Part I.5) | E2 | Commutative graded ring | core ingredient 1 |
| 14 | Escape and rank-maximizing pencil (SS Part II.2, FR item 6) | E1 | Infinite central field for the pencil | CF-2, CF-14 (field-free forms) |
| 15 | Chain lemma for Artinian modules (FR item 8) | E1 | Infinitely many central scalars | CF-11, CF-49 |
| 16 | Common ideal with parameter-free certificate (SS (1.6), (1.7)) | E1 | \(t\,dU\subseteq dU\) suffices for the inclusion | CF-18, CF-45, CF-49 |
| 17 | Carried finite test list in a two-call induction (SS §§0, 3) | E2 | A starting bound uniform over right multiples of \(d\) | core ingredient 3, DI-48 |
| 18 | Strict drop when all minimal primes are missed (FR item 12) | E2 | Finite dimension | DI-23, DI-92 |
| 19 | Minimal submodule \(K\) with \(eHtT+K=V\) (FR item 9) | E1 | Finite length and a central pencil | PR-9, CF-2 |
| 20 | Morita transfer between Noetherian domains (SS `docs/domain-morita-transfer-2026-09-07.md`) | producers | An order with G3 | PR-95, DI-90 |
| 21 | Consequence package: stable range two, stably free modules of rank at least two free, \(K_0(R)^+=\{0\}\cup\{\rho>0\}\) (SS `docs/same-divisor-consequences.md` §5, `docs/rank-splitting-and-cancellation-2026-09-07.md`) | K, F | Ore domain, S38 on both sides for cancellation | proved here in [compact corollaries, Cor. 6, 7](compact-corollaries-2026-10-31.md), **no ledger row**, UM-15 is the weaker one-sided form |

Two remarks on the \(K_0\) filter of [W64-K](lane-W64-K-k0-filter.md).

- Row 21 answers its first hard step in the bilateral domain case. An
  invariant that is nonnegative on projective classes and negative on some
  class of positive rank refutes G3 for \(R\) or \(R^{\mathrm{op}}\). In
  a right Ore domain, a stably free nonfree right module of rank at least
  two refutes G3 for \(R\) alone and is invisible to \(K_0\).
- For \(X\) smooth integral affine in characteristic zero, GS Theorem 6.3
  and UM-15 make \(L\otimes_{\mathcal O(X)}D(X)\) a summand of \(D(X)^2\)
  for every line bundle \(L\), whatever number of generators \(L\) needs
  over \(\mathcal O(X)\). Generator counts of the coefficient blocks
  therefore do not survive in differential operator rings. This is a control
  for the target class named in W64-K §1.

## 3. Choice of the transfer

Rows 8 to 10 form one mechanism. It is the only sibling merge of two
partial sources that uses neither a central scalar (E1) nor a dimension
count (E2), and the ledger cites it only as a literature input (W46-W,
W47-G). Section 4 states it in a general ring.

## 4. Patching theorem

Let \(R\) be a right Ore domain. For \(f\in R\) put \(C_f(P)=Pf-fP\),
\(R^f_{\le r}=\ker C_f^{\,r+1}\) and \(\operatorname{ord}_f(P)=\min\{r:
P\in R^f_{\le r}\}\). Call \(f\) locally ad-nilpotent if
\(R=\bigcup_rR^f_{\le r}\). The Leibniz rule gives
\(R^f_{\le r}R^f_{\le s}\subseteq R^f_{\le r+s}\).

**Lemma 1 (commutation).** Let \(P\in R^f_{\le r}\) and \(n\ge0\).
\[
 Pf^n=\sum_{j=0}^{r}\binom nj f^{\,n-j}C_f^{\,j}(P),\qquad
 f^nP=\sum_{j=0}^{r}\binom nj(-1)^jC_f^{\,j}(P)f^{\,n-j}.          \tag{1}
\]
\[
 Pf^n\in f^{\,n-r}R^f_{\le r}\quad(n\ge r).                          \tag{2}
\]
\[
 pR=0\ \Longrightarrow\ C_{f^{p^e}}=C_f^{\,p^e},\ \text{so }f^{p^e}
 \text{ commutes with }R^f_{\le r}\text{ when }p^e>r.               \tag{3}
\]
If \(f\ne0\) is locally ad-nilpotent, \(\{f^n\}\) is a right and left Ore
set, \(C_f\) is locally nilpotent on \(R_f\), and every element of \(R_f\)
is \(f^{-a}P=P'f^{-b}\) with \(P,P'\in R\).

*Proof.* (1) is induction on \(n\) with
\(C_f^{\,j}(P)f=fC_f^{\,j}(P)+C_f^{\,j+1}(P)\) and Pascal's rule. (2) holds
because \(f^{\,r-j}C_f^{\,j}(P)\in R^f_{\le r}\). For (3), \(C_f\) is right
minus left multiplication by \(f\), two commuting operators, and the
binomial coefficients of a \(p\)-power vanish modulo \(p\). (2) and its
mirror give the Ore conditions. \(C_f(f^{-a}P)=f^{-a}C_f(P)\). ∎

**Lemma 2 (protection, any characteristic).** Let \(f,g\in R\) be nonzero,
commuting and locally ad-nilpotent, and \(d,B,F\in R\). Assume

- (a) \(1=dU_g+BdV_g\) with \(U_g,V_g\in R_g\),
- (b) \(F-B=f^LT\), \(T\in R\), \(\operatorname{ord}_fT\le M\) and
  \(L>r:=M+\operatorname{ord}_f(d)+\operatorname{ord}_f(V_g)\),
- (c) \(1\in dR_f+FdR_f\).

Then \(1\in dR_g+FdR_g\).

*Proof.* \(C_f\) is locally nilpotent on \(R_g\) since \(fg=gf\), so Lemma 1
holds in \(R_g\).

1. A common right denominator in (c) gives \(m\ge1\), \(A_0,B_0\in R\) with
   \(f^m=dA_0+FdB_0\).
2. Put \(P=TdV_g\in R_g\), of \(f\)-order at most \(r\), and \(E=f^LP\).
   Then \(dU_g+FdV_g=1+E\).
3. \(E^j\in f^{\,jL-(j-1)r}R_g\) for \(j\ge1\): if \(E^j=f^{a}Q\) with
   \(a\ge L>r\), then \(E^{j+1}=f^LPf^{a}Q\in f^{\,L+a-r}R_g\) by (2).
4. Choose \(j\) with \(jL-(j-1)r\ge m\) and write \((-E)^j=f^mW\),
   \(W\in R_g\). With \(Z=\sum_{i<j}(-E)^i\),
   \((1+E)Z=1-(-E)^j\), hence
\[
 1=d\,(U_gZ+A_0W)+Fd\,(V_gZ+B_0W)\quad\text{in }R_g.\ ∎             \tag{4}
\]

**Lemma 3 (extraction with a prescribed tail).** Let \(d,a\ne0\) and \(B\)
in \(R\). Choose \(a_0\ne0\), \(b_0\) with \(Bd\,da_0=db_0\) (right Ore) and
put \(c=da_0\). Let \(h\ne0\) and \(e=chad\). If \(1=e^2U+We^2V\) in an
overring, then
\[
 1=d\,(a_0had\,eU-b_0had\,V)+(B+Wch\,a)\,d\,(eV).                   \tag{5}
\]

*Proof.* \(d\,a_0had=e\), \(d\,b_0had=Bd\,e\) and \((B+Wcha)d=Bd+We\). The
right side of (5) is \(e^2U-BdeV+BdeV+We^2V\). ∎

This is GS §3 with \(ad\) in place of the second \(d\), which keeps the
source in \(B+Ra\).

**Proposition 4 (source family in characteristic \(p\)).** Let \(pR=0\),
let \(f\ne0\) be locally ad-nilpotent and assume S38(\(R_f\)). For
\(d,a\ne0\) and \(B\) in \(R\) there are \(M,l,e_0\ge0\) such that every
\(N\in p^{e_0}\mathbb N\) with \(N\ge M+l\) admits \(F_N\in B+Ra\) with
\[
 F_N-B=f^{\,N-M-l}T_N,\quad T_N\in R,\ \operatorname{ord}_fT_N\le M,
 \quad 1\in dR_f+F_NdR_f.                                            \tag{6}
\]

*Proof.* Take \(c,a_0,b_0\) from Lemma 3 and \(p^{e_0}\) larger than the
\(f\)-orders of \(c,a,d\).

1. S38(\(R_f\)) at \(x=(cad)^2\ne0\) gives \(1=xu+wxv\). Write
   \(w=f^{-l}P_0\), \(P_0\in R\), and put
   \(M=\operatorname{ord}_f(P_0c)+\operatorname{ord}_f(a)\).
2. For \(N\in p^{e_0}\mathbb N\), \(f^N\) commutes with \(c,a,d\) by (3).
   So \(e_N=cf^Nad\) satisfies \(e_N^2=xf^{2N}=f^{2N}x\), and
   \(1=e_N^2(f^{-2N}u)+w\,e_N^2(f^{-2N}v)\).
3. Lemma 3 in \(R_f\) with \(h=f^N\) gives the last part of (6) for
   \(F_N=B+wcf^Na\).
4. By (2), \(P_0cf^N\in f^{\,N-M_0}R^f_{\le M_0}\) with
   \(M_0=\operatorname{ord}_f(P_0c)\). Hence
   \(F_N-B=f^{\,N-M_0-l}T'a\) with \(T'\in R^f_{\le M_0}\). Then
   \(T_N=f^{\,M-M_0}T'a\) has \(f\)-order at most \(M\) and gives (6). ∎

No central parameter enters. In characteristic zero, GS Theorem 4.1
obtains (6) from S38(\(R_f\otimes_kk(t)\)).

**Theorem 5 (patching, characteristic \(p\)).** Let \(R\) be a right Ore
domain with \(pR=0\). Let \(f_1,\dots,f_s\in R\) be nonzero, pairwise
commuting and locally ad-nilpotent, with

- (Cov) \(\sum_if_i^{\,m_i}R=R\) for all \(m_1,\dots,m_s\ge1\),
- (Chart) S38(\(R_{f_i}\)) for every \(i\).

Then for all \(d\ne0\), \(a\ne0\) and \(B\) in \(R\) there are
\(H,U,V\in R\) with \(1=dU+(B+Ha)dV\).

*Proof.* Induct on \(i\). Let \(B_i\in B+Ra\) have certificates
\(1=dU_j+B_idV_j\) in \(R_{f_j}\) for \(j<i\) (\(B_1=B\)).

1. Proposition 4 at \(f_i\) with offset \(B_i\) gives \(M,l,e_0\).
2. Choose \(N\in p^{e_0}\mathbb N\) with
   \(N-M-l>M+\operatorname{ord}_{f_i}(d)+\max_{j<i}\operatorname{ord}_{f_i}(V_j)\)
   and put \(B_{i+1}=F_N\). The orders are finite because \(f_i\) commutes
   with \(f_j\).
3. \(B_{i+1}\) solves \(R_{f_i}\) by (6) and every \(R_{f_j}\), \(j<i\), by
   Lemma 2.
4. After step \(s\), \(F=B_{s+1}\in B+Ra\) gives
   \(f_i^{\,m_i}=dA_i+FdB_i'\) in \(R\) for each \(i\). With
   \(1=\sum f_i^{\,m_i}r_i\) from (Cov),
   \(1=d\sum A_ir_i+Fd\sum B_i'r_i\). ∎

No hypothesis on the centre, on simplicity of \(R\), on chain conditions or
on Krull dimension is used. (Chart) forces each \(R_{f_i}\) to be simple.

**Characteristic zero (sketched).** For a \(k\)-algebra \(R\) with
\(\operatorname{char}k=0\), the same statement holds with (Chart) replaced
by S38(\(R_{f_i}\otimes_kk(t)\)), by GS Theorems 4.1 and 5.1 read with
\(\operatorname{ord}_f\) for the differential order and \(ad\) for the
second \(d\). GS §§1 to 5 were checked to use \(D_k(A)\) only through
Lemma 1, the right Ore property and the Bézout relation. The transcription
was not rewritten line by line here.

**Proposition 6 (limits).**

- (a) Let \(R\) be right Noetherian and \(f_1,\dots,f_s\) nonzero locally
  ad-nilpotent with (Cov). For every finitely generated \(M\),
  \(\operatorname{Kdim}M=\max_i\operatorname{Kdim}_{R_{f_i}}M_{f_i}\).
  So \(\delta(d)\) is infinite on some chart whenever it is infinite on
  \(R\), and G0 on the charts yields nothing beyond G0 on \(R\).
- (b) Let \(R\) be a simple domain of characteristic \(p\) with finite
  centre, finitely generated as a ring. Every locally ad-nilpotent \(f\) is
  zero or a unit, so \(R_f=R\) and (Chart) is the conclusion.
- (c) In \(R=K[u^{\pm1};\mathrm{Frob}]\), \(K\) the algebraic closure of
  \(\mathbb F_p\) (the ring of CF-13), every locally ad-nilpotent element
  is central.

*Proof.* (a) Localization does not raise the dimension. Conversely
\(N\mapsto(N_{f_i})_i\) is strictly increasing on submodules: if
\(N\subseteq N'\) and \(N_{f_i}=N'_{f_i}\) for all \(i\), each \(x\in N'\)
has \(xf_i^{\,m_i}\in N\), and (Cov) gives \(x\in N\). The deviation of a
finite product of posets is the maximum.
(b) By (3) some \(f^{p^e}\) commutes with a finite generating set, so it
lies in the centre, a finite field. Then \(f^{p^e}=0\) or \(f\) is
invertible.
(c) Some \(g=f^{p^e}\) commutes with \(u\), so
\(g=\sum c_iu^i\in\mathbb F_p[u^{\pm1}]\). For \(n\) prime to \(p\) and
larger than every \(|i|\) in the support, a further power
\(g^{q}=\sum c_iu^{iq}\), \(q\) a power of \(p\), commutes with a generator
\(\omega\) of \(\mathbb F_{p^n}\). Since \(u^j\omega=\omega^{p^j}u^j\), this
forces \(n\mid iq\), so \(i=0\) and \(f^{p^e}\in\mathbb F_p\). Degrees in
\(u\) then give \(f\in K\), and Frobenius is bijective on \(K\) and fixes
\(\mathbb F_p\), so \(f\in\mathbb F_p\). ∎

**Instances.** For a commutative \(\delta\)-simple domain \(A\) and
\(R=A[x;\delta]\), every \(f\in A\) is locally ad-nilpotent and (Cov) is a
principal open cover of \(\operatorname{Spec}A\). In characteristic \(p\)
the centre of such \(R\) contains \(A^p\) and is infinite. No instance of
Theorem 5 with finite centre and a nonunit \(f_i\) is known.

## 5. Open points

- E1: Theorem 5 merges partial sources with the exponent \(N\) in place of
  a central scalar. A ring in cell E1 with a noncentral, nonunit, locally
  ad-nilpotent element is not finitely generated as a ring by Proposition
  6(b), and none is exhibited.
- E2: the patching has no dimension count, but (Chart) needs a producer
  that does not depend on \(\delta\), by Proposition 6(a). Global Stafford
  has one (finite rank over a Weyl algebra). None is known at infinite
  \(\delta\) outside the Nagata ring, where PR-64 already gives G3.
- EQ-14: no sibling mechanism constructs \(h\) with \(A=sA+hsA\) outside a
  grading (row 1) or a filtration (rows 2, 3).

## Cycle record

```text
TASK / MODE / RESULT: W64-S / DISCOVER / one sibling mechanism not in the ledger, transferred as a conditional theorem, no terminal change
CLAIM AND SCOPE: Lemmas 1-3, Proposition 4, Theorem 5 for right Ore domains of characteristic p with commuting locally ad-nilpotent charts; Proposition 6 limits; Section 2 table maps 21 sibling mechanisms to ledger rows
EVIDENCE: written proofs in Section 4, self-audit only; sibling sources read at the cited sections; ledger searched by keyword for each row
FIRST GAP: (R simple right Noetherian in cell E1 or E2) => (R has nonunit commuting locally ad-nilpotent f_1..f_s with (Cov) and S38(R_{f_i})). False for nonunit charts in K[u^{±1};Frob] by Proposition 6(c); unsupported elsewhere
SURVIVING CONDITIONAL SUFFIX: (Cov) and (Chart) give the full affine identity with prescribed tail, any centre, any dimension (Theorem 5); the characteristic-zero form with k(t) charts is sketched
NON-CLAIMS: no progress on G1-G3, E1, E2 or EQ-14; no new positive class exhibited; the characteristic-zero transcription and all proofs here are unaudited; no literature claim
LEDGER: proposed PR row (patching over locally ad-nilpotent charts, CONDITIONAL, SA); proposed DI row (Proposition 6(a), finite covers preserve delta); proposed CF row (Proposition 6(b),(c), charts void at finitely generated finite centre); proposed UM row citing compact corollaries Cor. 6, 7 as the bilateral K_0 and stably-free filter, sharpening UM-15; rows read: EQ-2, EQ-11, EQ-14, EQ-16, PR-26, PR-33, PR-64, PR-67, PR-84, PR-94, PR-95, PR-114, CF-2, CF-11, CF-18, CF-25, CF-30, CF-45, CF-49, DI-23, DI-48, DI-82, DI-92, UM-14, UM-15, TA-8, BD-17
NEXT DISTINCT ACTION: FALSIFY lane: decide whether a simple right Noetherian domain of characteristic p with finite centre can contain a noncentral locally ad-nilpotent nonunit (a directed union whose stages have growing centres); if not, retire rows 8-10 for E1. Separately, independent proof-audit of Lemma 2, Proposition 4 and Theorem 5 before any ledger promotion
```
