# Noncentral locally ad-nilpotent nonunits in a finite-centre simple Noetherian domain

Task W64-S-F. Mode: FALSIFY. Question: does a simple right Noetherian
domain of characteristic \(p\) with finite centre contain a noncentral
locally ad-nilpotent nonunit, and can such elements feed
[Theorem 5](lane-W64-S-sibling-mechanisms.md#4-patching-theorem) (PR-142)?

Result. Yes (Theorem A). The exclusion "every locally ad-nilpotent element
is central or a unit" is false for simple Noetherian domains with finite
centre, and (Cov) and (Chart) of Theorem 5 hold with nonunit noncentral
charts. The instances found lie in classes already covered (PR-9, PR-139).
Charts never gain an infinite centre (Lemma B), and charts of Krull
dimension one give nothing new (Corollary C).

## 1. Notation

Rings are unital, modules are right modules, products keep their order.
\(C_f(P)=Pf-fP\), \(\operatorname{ord}_f(P)=\min\{r:C_f^{\,r+1}(P)=0\}\).
\(f\) is locally ad-nilpotent if every \(P\) has finite \(f\)-order.
S38(\(\Lambda\)): every nonzero \(x\in\Lambda\) has \(u,w,v\) with
\(1=xu+wxv\).

Fix a prime \(p\), a power \(q\) of \(p\) and an algebraic closure of
\(\mathbb F_q\). Put
\[
 L_e=\mathbb F_{q^{p^e}},\qquad L=\bigcup_{e\ge0}L_e,\qquad
 \sigma(a)=a^q,\qquad R=L[u^{\pm1};\sigma],\quad ua=\sigma(a)u,   \tag{1}
\]
and \(R_e=L_e[u^{\pm1};\sigma]\subseteq R\), so \(R=\bigcup_eR_e\). The
restriction of \(\sigma\) to \(L_e\) has order \(p^e\), so \(\sigma\) has
infinite order on \(L\) and \(L^\sigma=\mathbb F_q\).

## 2. Construction

**Theorem A.** Let \(R\) be as in (1) and
\(\varphi\in\mathbb F_q[u^{\pm1}]\).

1. \(R\) is a domain, a principal right and left ideal ring, simple, of
   characteristic \(p\), with centre \(\mathbb F_q\). It is not finitely
   generated as a ring.
2. \(f=\varphi(u)\) is locally ad-nilpotent, and \(f^{p^e}\) is central in
   \(R_e\).
3. If \(\varphi\) is not a monomial, \(f\) is a nonunit, no power of \(f\)
   is central, and \(\operatorname{ord}_f\) is unbounded on \(L\).
4. If \(\varphi_1,\dots,\varphi_s\in\mathbb F_q[u]\) have no common
   irreducible factor, the \(f_i=\varphi_i(u)\) commute pairwise and
   \(\sum_if_i^{\,m_i}R=R\) for all \(m_i\ge1\).
5. For nonzero \(f=\varphi(u)\), the ring \(R_f\) is a simple principal
   right ideal domain with centre \(\mathbb F_q\), every \(R_f/dR_f\) with
   \(d\ne0\) has finite length, and S38(\(R_f\)) holds by PR-9.

*Proof.* The degree in \(u\) is additive on \(R\) because \(\sigma\) is
injective. So \(R\) is a domain and its units are the monomials \(au^i\),
\(a\ne0\).

1. Principal ideals. \(\sigma\) is bijective, so \(L[u;\sigma]\) has right
   and left division with remainder and is a principal right and left ideal
   domain. \(R\) is its localization at the powers of the normal element
   \(u\), and every one-sided ideal of \(R\) is extended from
   \(L[u;\sigma]\).
2. Simplicity. Let \(I\ne0\) be an ideal and \(P\in I\) nonzero with the
   least number of terms. Multiplying by a unit, \(P=1+\sum_{i\ne0}a_iu^i\).
   For \(b\in L\), \(bP-Pb=\sum_{i\ne0}a_i(b-\sigma^i(b))u^i\in I\) has fewer
   terms, so it is zero. Since \(\sigma^i\ne\mathrm{id}\) for \(i\ne0\),
   every \(a_i=0\) and \(1\in I\).
3. Centre. A central \(\sum a_iu^i\) commutes with \(L\), so \(a_i=0\) for
   \(i\ne0\) as in step 2, and it commutes with \(u\), so
   \(a_0\in L^\sigma=\mathbb F_q\).
4. Not finitely generated. A finite subset lies in some \(R_e\ne R\). This
   also follows from CF-57 and part 3.
5. Part 2. \(\sigma^{p^e}\) is the identity on \(L_e\), so \(u^{\pm p^e}\)
   is central in \(R_e\). The coefficients of \(\varphi\) are central and
   \(u\) commutes with itself, so
   \(f^{p^e}=\varphi^{(p^e)}(u^{p^e})\), with coefficients raised to the
   power \(p^e\), is central in \(R_e\). Since
   \(C_f^{\,p^e}=C_{f^{p^e}}\) (equation (3) of the W64-S note),
   \(C_f^{\,p^e}(R_e)=0\).
6. Part 3. A non-monomial is a nonunit. Let \(n\ge1\). The top and
   bottom degrees of \(f^n\) are \(n\) times those of \(\varphi\) and
   differ, so \(f^n\) has a term \(cu^i\) with \(i\ne0\), \(c\ne0\). Choose
   \(b\in L\) with \(\sigma^i(b)\ne b\). The coefficient of \(u^i\) in
   \(bf^n-f^nb\) is \(c(b-\sigma^i(b))\ne0\). So \(f^n\) is not central. If
   \(\operatorname{ord}_f\le r\) on \(L\), then \(f^{p^e}\) with \(p^e>r\)
   commutes with \(L\) and \(u\), hence is central, a contradiction.
7. Part 4. The \(f_i\) lie in the commutative ring \(\mathbb F_q[u]\). The
   \(\varphi_i^{m_i}\) have no common factor, so
   \(1=\sum\varphi_i^{m_i}\psi_i\) with \(\psi_i\in\mathbb F_q[u]\subseteq R\).
8. Part 5. By part 2 and Lemma 1 of the W64-S note the powers of \(f\) form
   a right and left Ore set. Right ideals of \(R_f\) are extended from
   \(R\), so they are principal, and \(R_f\) is simple as a localization of
   a simple ring. \(R/dR\) has finite length by step 1 (length at most the
   degree span of \(d\)), and \(R_f/dR_f=(R/dR)\otimes_RR_f\) for
   \(d\in R\). A general nonzero element of \(R_f\) is \(df^{-b}\) with
   \(d\in R\) and generates the same right ideal as \(d\). The centre is
   \(\mathbb F_q\) by Lemma B. ∎

Exact check of the stage \(q=p=2\), \(e=2\), \(f=u-1\) over
\(\mathbb F_{16}\): the maximal \(f\)-order of a monomial \(au^i\) is
\(3=p^e-1\), \(f^2\) is central in \(R_1\) and does not commute with
\(\mathbb F_{16}\), \(f^4\) commutes with \(\mathbb F_{16}\) (untracked
script, evidence only).

**Consistency with Proposition 6(c).** Over the algebraic closure \(K\) of
\(\mathbb F_p\) every locally ad-nilpotent element of
\(K[u^{\pm1};\mathrm{Frob}]\) is central. The proof there uses a subfield
of degree prime to \(p\). The field \(L\) has none over \(\mathbb F_q\).

**Mechanism in general form.** Let \(T\) be a ring with \(pT=0\) and
\(\sigma\) an automorphism such that every element of \(T\) is fixed by
some \(\sigma^{p^e}\). Let \(k=Z(T)^\sigma\). In \(T[u^{\pm1};\sigma]\),
\[
 C_{cu^i}(tu^j)=c\,(t-\sigma^i(t))\,u^{i+j}\quad(c\in k),            \tag{2}
\]
and \(1-\sigma^i\) is a multiple of \(1-\sigma\) in the commutative ring
\(\mathbb F_p[\sigma^{\pm1}]\), where \((1-\sigma)^{p^e}=1-\sigma^{p^e}\).
So each \(cu^i\) is locally ad-nilpotent. A finite sum of pairwise
commuting locally ad-nilpotent elements is locally ad-nilpotent, because
the operators \(C_{f_j}\) commute and are locally nilpotent. Hence every
\(\varphi(u)\), \(\varphi\in k[u^{\pm1}]\), is locally ad-nilpotent.

**Example of rank two.** Let \(\ell\ne p\) be a prime,
\(M=\bigcup_{a,b}\mathbb F_{q^{\ell^ap^b}}\), so
\(\operatorname{Gal}(M/\mathbb F_q)=\mathbb Z_\ell\times\mathbb Z_p\), and
let \(\tau,\sigma\) be topological generators of the two factors. Then
\(R'=M[v^{\pm1};\tau][u^{\pm1};\sigma]\) with \(uv=vu\) is a Noetherian
domain. The group \(\mathbb Z^2=\langle\tau,\sigma\rangle\) acts
faithfully on the field \(M\) with fixed field \(\mathbb F_q\), so the
argument of steps 2 and 3 gives simplicity and centre \(\mathbb F_q\). By
(2) with \(T=M[v^{\pm1};\tau]\), \(\sigma(v)=v\), every
\(\varphi(u)\in\mathbb F_q[u^{\pm1}]\) is locally ad-nilpotent, and step 6
shows that nonmonomials are noncentral nonunits. \(R'\) is a simple strong
\(\mathbb Z^2\)-grading over a field and is covered by PR-139.

## 3. Limits on the charts

**Lemma B (centre of a localization).** Let \(R\) be a simple ring and
\(S\) a right Ore set of regular elements. Then \(Z(R_S)=Z(R)\).

*Proof.* Let \(z\in Z(R_S)\) and \(I=\{r\in R:zr\in R\}\).

1. \(I\) is a right ideal. It is a left ideal because
   \(z(tr)=t(zr)\in R\) for \(t\in R\).
2. Write \(z=as^{-1}\), \(a\in R\), \(s\in S\). Then \(zs=a\), so
   \(0\ne s\in I\).
3. \(R\) is simple, so \(1\in I\) and \(z\in R\cap Z(R_S)\subseteq Z(R)\).
4. Conversely \(c\in Z(R)\) commutes with \(s\) and hence with \(s^{-1}\). ∎

So every chart \(R_{f_i}\) of a simple ring with finite centre is simple
with the same finite centre. An infinite-centre producer (G0, PR-1) never
applies to a chart. With DI-93 (charts keep the Krull dimension), the
charts of a ring in cell E1 are in cell E1.

**Corollary C (charts of dimension one).** Let \(R\) be simple right
Noetherian, not Artinian, with a cover as in DI-93 by charts of Krull
dimension one. Then \(\operatorname{Kdim}R=1\), every \(R/dR\) with \(d\)
regular is Artinian and Noetherian, hence of finite length, and PR-9
applies to \(R\) without Theorem 5.

*Proof.* DI-93 gives \(\operatorname{Kdim}R=1\). For regular \(d\),
\(\operatorname{Kdim}R/dR<\operatorname{Kdim}R\). ∎

**Necessary shape of any example.** Let \(R\) be a simple domain with
\(pR=0\) and finite centre, and \(f\) a noncentral locally ad-nilpotent
element.

- \(f\) is transcendental over \(\mathbb F_p\). If \(f^{p^n}=f\), then
  \(C_f=C_f^{\,p^{nk}}\) for all \(k\), which vanishes on each element for
  large \(k\).
- With \(C_e=\ker C_f^{\,p^e}\), the centralizer of \(f^{p^e}\), the chain
  \(C_0\subseteq C_1\subseteq\cdots\) has union \(R\) and is strictly
  increasing infinitely often when \(f\) is a nonunit: if \(C_e=R\), then
  \(f^{p^e}\) is central, hence algebraic over the finite centre and a
  unit. In Theorem A, \(R_e\subseteq C_e\).

## Cycle record

```text
TASK / MODE / RESULT: W64-S-F / FALSIFY / construction: the exclusion is false. L[u^{±1};σ] with L = union of F_{q^{p^e}}, σ = q-Frobenius, is a simple principal ideal domain with centre F_q in which every φ(u), φ in F_q[u^{±1}] nonmonomial, is a noncentral locally ad-nilpotent nonunit
CLAIM AND SCOPE: Theorem A (five parts, including comaximal powers and S38 on the charts), the general skew-Laurent mechanism (2), a rank-two example, Lemma B (Z(R_S) = Z(R) for simple R), Corollary C (dimension-one charts add nothing). Scope: existence and the limits stated. No new positive class
EVIDENCE: written proofs in Sections 2 and 3, self-audit only. Exact finite check of the stage F_16[u^{±1};Frob_2], f = u-1 (orders up to 3, f^2 central in the F_4 stage and not in the F_16 stage). Ledger rows read: PR-9, PR-139, PR-140, PR-142, CF-13, CF-57, DI-93, FA-13, BD-6, BD-11
FIRST GAP: (R simple right Noetherian in cell E1, not covered by a ledger producer) => (R has commuting locally ad-nilpotent nonunits f_i with comaximal powers such that S38(R_{f_i}) follows from a producer that does not already apply to R). Unsupported. In the instances found, R is covered by PR-9 (K1 of FA-13) or PR-139
SURVIVING CONDITIONAL SUFFIX: PR-142 stays CONDITIONAL and is not void at finite centre. A chart producer must work at the same finite centre (Lemma B), in the same Krull dimension (DI-93) and in dimension at least two (Corollary C)
NON-CLAIMS: no progress on G1-G3, E1, E2. No claim that every finite-centre simple Noetherian domain has such f (K[u^{±1};Frob] over the algebraic closure has none, CF-57). No example outside PR-9 and PR-139. No classification of locally ad-nilpotent elements. Proofs unaudited. No literature claim
LEDGER: amend CF-57: reopen condition met by Theorem A, obstruction restricted to finitely generated rings and to Frobenius over the full algebraic closure. Proposed FA row: "exclude noncentral locally ad-nilpotent nonunits in finite-centre simple Noetherian domains", REFUTED by Theorem A. Proposed CF row: Lemma B, charts of a simple ring keep its centre, so infinite-centre producers never feed PR-142 at finite centre, reopen n/a. Proposed DI row: Corollary C, charts of Krull dimension one reduce to PR-9. PR-142: add "non-void at finite centre (Theorem A), all known instances covered"
NEXT DISTINCT ACTION: DISCOVER, one mechanism: for T a finite-centre simple Noetherian domain not covered by a producer, with an automorphism σ of locally p-power order (for example T tensored over F_q with L, σ = id ⊗ Frob_q, R = T ⊗ L[u^{±1};σ]), decide whether S38 of the charts R_{φ(u)} follows from PR-139 or PR-140 for some φ while R itself is outside both. If every such chart producer also applies to R, retire PR-142 for E1 with that proof
```
