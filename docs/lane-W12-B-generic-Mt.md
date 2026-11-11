# Subspace avoidance in Mt: genericity fails, a W-local Neumann criterion holds

Wave-12 lane evidence (task W12-B-generic-Mt), 2 November 2026. Independent proof-audit
(note sha256 80525b43...b988ce): Lemmas 0.1, 0.2, Props 1.1-1.4, Lemma 1.3, Example 1.5
(generic point over A_1(D): no generic generator, generic freeness fails), Example 1.6
(non-closed bad locus in A_2 at x_1), Lemma 2.0, Theorem 2.1 (W-local Neumann criterion:
fewer than |k| proper closed bad pieces give S), Prop 2.4 and Example 3.2 (finite-field
sharpness) PASS. REPAIR applied below: the Cor 2.2 parenthetical now requires k uncountable and
algebraically closed with dim_k R countable (Lemma 1.3 alone gives E_S algebraic, not finite).
Lemma 2.0 is the classical Neumann covering fact (no novelty). Examples 1.5/1.6 refute methods,
not S. Checker: `python3 -I research/lane_W12_B_check.py` (16 assertions, §3 only).
Correction of 11 November 2026 (found by the audit W21-E-R of lane W21-E): the remark after
Proposition 1.2 asserted that dim_{E_S} Hom(M,S) is always finite, which is false; the remark, the
last clause of Lemma 1.3, the parenthetical of Corollary 2.2 and the Control paragraph are corrected.
Proposition 1.2, Theorem 2.1, Proposition 3.1 and Example 3.2 are unaffected.

---

# W12-B: subspace avoidance in Mt (what Zariski geometry gives, and where it stops)

Task W12-B-generic-Mt. Mode DISCOVER. Packet: wave-12 PACKET.md (EQ-1 clean form of S).
Read-only base: `/home/user/generalized-stafford` (PLAN §§1-5, idea ledger, W4-B, W5-A,
core Lemma 3.4). No independent review. Checker: `python3 -I lane_W12_B_check.py`
(16 assertions, illustrating §3 only).

Conventions: R is nonzero, simple and right Noetherian, k = Z(R) is a field. Modules
are right modules. M = R/I is cyclic, critical and Goldie torsion, q = 1 + I, and
t != 0. For m in M, mR is the submodule m generates. "Generating" means generating M.
Max(M) is the set of maximal submodules. For a simple module S, E_S = End_R(S).
W always denotes a finite-dimensional k-subspace of M. Put

    B(W) = {w in W : wR != M}  (bad locus),   G(W) = W \ B(W)  (good locus).

When k is infinite, W ≅ k^n carries the Zariski topology on k-points: closed sets are
common zero sets of polynomials over k. Its closed subsets satisfy the descending chain
condition, and W is irreducible.

## 0. Outcome in brief

* **The reformulation is exact but adds no leverage by itself (Lemma 0.2).** S at (M,t)
  holds iff some generating W ⊆ Mt has B(W) != W. B(W) is a union of proper subspaces
  W ∩ N, N in Max(M). For any field k, "W ⊆ Mt contains one generator" is S itself.
  So the packet's step (2) ("bad locus proper closed once W contains a generator, so
  reduce to finding one generator") is circular even if the closedness held.
* **Closedness fails (Example 1.6, exact).** In A_2(k), char k = 0, at the anchor
  d = x_1 with t = 1, the 2-dimensional W = span{q, q∂_2} contains the generator q, and
  B(W) = {aq + bq∂_2 : b != 0} ∪ {0}. This set is Zariski-dense and not closed, and
  G(W) = k^× q is not open. So the generic point of W is bad, although W contains a
  generator. This is the module-level form of SJ-10.
* **Generic-point / generic-flatness methods fail in the other direction too
  (Example 1.5, exact).** In the simple Noetherian ring A_1(D), D the Weyl skew field
  (centre k, char 0), there is a W ⊆ M = Mt (t = 1) in which every nonzero k-point
  generates, while the generic point over k(a,b) does not generate. Hence generic
  freeness fails for finitely generated R ⊗_k k[a,b]-modules over a simple right
  Noetherian R with centre k. The generic point of W carries no information either way.
* **Positive tools (proved).**
  - Prop 1.1: each certificate-bounded good set G_F(W) is constructible, and
    G(W) = ∪_F G_F(W) is a directed union. It is countable if dim_k R is countable.
  - Prop 1.2: for a simple type S with dim_k Hom_R(M,S) < ∞, the type-S bad locus
    B_S(W) is a Zariski-closed cone. If Hom(M,S) is 1-dimensional over E_S, then
    B_S(W) is a subspace, for any E_S.
  - Lemma 1.3 (Amitsur-type, self-contained): k uncountable and dim_k R countable
    give E_S algebraic over k. If also k is algebraically closed, then every B_S(W)
    is closed.
  - Prop 1.4: generic freeness implies that G(W) is constructible (conditional).
  - Theorem 2.1 (W-local Neumann, any centre): if B(W) is covered by fewer than κ(k)
    proper subspaces of a generating W ⊆ Mt, then S holds at (M,t). Here
    κ(k) = |k|+1 for finite k and κ(k) = |k| for infinite k. For infinite k this
    localizes and strengthens CF-34.
  - Cor 2.2 (uncountable k): countably many proper closed sets covering B(W) suffice.
* **Where E1/E2 enter.** The *central* half of E1 is free here: scalars vary inside a
  k-space, and k is the centre. The *infinite* half is essential: over finite k every
  subset of W is closed, and the trace bound q is sharp (Example 3.2). E2 reappears
  as **uniformity**. One needs a single finite-dimensional W that is good for all
  (infinitely many) simple types at once. Baire-type arguments fail in countable
  dimension (Prop 2.4), and escape (infinite codimension of each Mt ∩ N) does not
  prevent covers (Prop 2.4(c)).
* **Finite centre (§3).** Counting reduces to the trace bound "at most q traces on a
  generating W" (Prop 3.1). This bound is sharp (Example 3.2: q+1 traces cover W).
  Lang–Weil-type counting needs q → ∞, i.e. base change, and descent is S (W4-B).
  The counting mechanism is therefore blocked at an exact point.

S is NOT proved in any new cell, and no counterexample is given.

---

## 0'. Setup

**Lemma 0.1.** (i) Mt is a k-subspace of M and a left End_R(M)-submodule, and MtR = M.
(ii) w in M fails to generate iff w lies in some N in Max(M).
(iii) For N in Max(M), Mt ∩ N != Mt. Moreover the image of Mt in M/N is (M/N)t, which
is infinite-dimensional over E_{M/N} and over k.

*Proof.* (i) λ in k is central, so (mt)λ = (mλ)t. Similarly φ(mt) = φ(m)t. MtR is a
submodule containing qRtR = qR = M, because RtR = R by simplicity. (ii) M is
Noetherian, so a proper submodule wR lies in a maximal one. (iii) The map M → M/N =: S
is onto and R-linear, so the image of Mt is St. S is a quotient of the torsion module
M, so S lies in T. Core Lemma 3.4 (escape, with g in S nonzero, E = E_S, t' = t) says
gRt ⊆ St lies in no finite-dimensional E_S-subspace. Since E_S ⊇ k, St is also
infinite-dimensional over k. In particular St != 0, so Mt ⊄ N. ∎

**Lemma 0.2 (exact reformulation; any k).** S at (M,t) (some generator of M in Mt)
holds iff there is a W ⊆ Mt with WR = M and B(W) != W. For such W,
B(W) = ∪_{N in Max M} (W ∩ N), and each W ∩ N is a proper subspace of W.
B is monotone: if W ⊆ W', then B(W) = B(W') ∩ W.

*Proof.* (⇒) Let g in Mt generate. M is finitely generated, and MtR = M, so finitely
many w_i in Mt generate. Take W = span(g, w_i). (⇐) This is trivial. The union formula
is Lemma 0.1(ii). W ∩ N = W would give M = WR ⊆ N. ∎

So the subspace-avoidance problem is: **does Mt contain a generating finite-dimensional
W not covered by its traces W ∩ N?**

## 1. Constructibility, closedness, and two exact failures

Assume k is infinite in this section. Fix a basis w_1, …, w_n of W and write
w(c) = Σ c_j w_j for c in k^n.

**Proposition 1.1 (certificate-bounded good sets).** For a finite-dimensional k-subspace
F ⊆ R put G_F(W) = {c : q in w(c)F}. Then G_F(W) is constructible, and G(W) is the
directed union of the G_F(W). If dim_k R is countable, a countable chain F_1 ⊆ F_2 ⊆ …
suffices.

*Proof.* w(c) generates iff q = w(c)r for some r in R, and r lies in some F. Fix a basis
r_1, …, r_p of F. The vectors w_j r_l and q span a finite-dimensional space V ⊆ M. The
condition says that q lies in the span of the vectors Σ_j c_j w_j r_l (l = 1..p). In
coordinates of V this is rank[A(c) | q] = rank A(c), where A(c) has entries linear in c.
The set {c : rank A(c) = ρ} is locally closed (minors), so the condition is a finite
Boolean combination of closed sets. ∎

**Proposition 1.2 (type-wise closedness).** For a simple S put
B_S(W) = {w in W : w in N for some N in Max M with M/N ≅ S}. If
dim_k Hom_R(M,S) < ∞, then B_S(W) is a Zariski-closed cone. If dim_{E_S} Hom_R(M,S) = 1,
then B_S(W) = W ∩ ker φ_0 is a subspace, with no condition on E_S.

*Proof.* w is in B_S(W) iff some nonzero φ: M → S has φ(w) = 0. Such a φ is onto, and
its kernel is maximal with quotient ≅ S. Put H = Hom(M,S) with k-basis φ_1, …, φ_N. The
k-linear map Λ_c: H → S, φ ↦ φ(w(c)), depends linearly on c, and its image lies in
V = span_k{φ_i(w_j)}, which has finite dimension. Thus B_S(W) is the set where the matrix
of Λ_c has rank < N. This is the common zero set of the N×N minors (all of W if
dim V < N), and it is stable under k^×. If H = E_S φ_0, every nonzero φ is eφ_0 with
e in E_S invertible, so ker φ = ker φ_0. ∎

Remark. m_S := dim_{E_S} Hom(M,S) can be infinite although M is Noetherian: M/rad_S M embeds
in a product of copies of S, not in a finite direct sum ([W19-M](lane-W19-M-noncentral-merge.md)
Proposition 3.2(i); [W21-E](lane-W21-E-window-sieve.md) Lemma 3.2(e)). So dim_k H < ∞ iff both
dim_k E_S < ∞ and m_S < ∞. For a 1-critical M, m_S < ∞ iff rad_S M != 0.

**Lemma 1.3 (Amitsur-type, self-contained).** If k is uncountable and dim_k R is
countable, then every E_S is algebraic over k. If k is moreover algebraically closed,
then E_S = k, and B_S(W) is closed by Prop 1.2 for every S with dim_{E_S} Hom(M,S) finite.

*Proof.* S = sR is a quotient of R, so dim_k S is countable. The map E_S → S, e ↦ e(s),
is injective because S is simple, so dim_k E_S is countable. If e in E_S were
transcendental, then k(e) ⊆ E_S and the elements (e − λ)^{-1}, λ in k, would be
k-independent (partial fractions). That is an uncountable independent set, a
contradiction. An algebraic division algebra over an algebraically closed field is k:
k[e] is a finite field extension of k. ∎

**Proposition 1.4 (conditional constructibility).** Suppose generic freeness holds in the
following sense: for every finitely generated k-domain A and every finitely generated
right R ⊗_k A-module C there is 0 != s in A with C_s free over A_s. Then G(W) is
constructible.

*Proof.* Noetherian induction on irreducible closed Z ⊆ W. Let A = k[Z] (a domain), let
w_Z be the universal point in M ⊗ A, and put C = (M⊗A)/w_Z(R⊗A). For c in Z(k), with
maximal ideal m_c and residue field k, C/m_cC = M/w(c)R. If C ⊗_A Frac(A) = 0, then
w_Z r = q s for some r in R⊗A and 0 != s in A, so every point of Z ∩ D(s) is good. If
C ⊗ Frac(A) != 0, take s with C_s free over A_s, of positive rank. Then every fibre
over Z ∩ D(s) is nonzero, so every point there is bad. In both cases Z ∩ D(s) is a
nonempty open, hence dense, subset of Z. Recurse on Z \ D(s). ∎

The hypothesis of Prop 1.4 is false in general.

**Example 1.5 (generic point bad, every rational point good; generic freeness fails).**
Let char k = 0, let D = Frac(A_1(k)) be the Weyl skew field (centre k), and let
y in D be transcendental over k (e.g. the coordinate x). Let R = A_1(D) = D ⊗_k A_1(k),
with generators X, ∂ commuting with D. R is an iterated Ore extension D[X][∂; d/dX], so
it is a Noetherian domain. It is simple with centre k, as the tensor product of the
central simple k-algebra A_1(k) with the central division k-algebra D. Let
M = R/∂R ≅ D[X], with the right action of D and X by multiplication and ∂ acting as
−d/dX. M is cyclic and Goldie torsion (∂ is regular). M is simple, hence critical:
from a nonzero submodule, differentiate a minimal-degree element down to a unit of D.
Left multiplication by D commutes with the action, and End_R(M) = D. Take t = 1 and
W = span_k{1, y} ⊆ M = Mt.

(a) For (a,b) != 0 in k², w = a + by is a nonzero element of D. Its left multiplication
is an automorphism of M sending q = 1 to w, so w generates. Thus G(W) = W \ {0}.

(b) Let K = k(a,b) and let w_η = a + by in M_K = M ⊗_k K ≅ ⊕_i X^i (D⊗K). Then
w_η R_K = (a+by)·M_K, which preserves X-degrees. Choose a left k(y)-basis (d_j) of D.
Then D ⊗ K = ⊕_j (k(y)⊗K) d_j, and left multiplication by a + by acts by the
commutative ring k(y)⊗_k K = S^{-1}k[y,a,b], with S = (k[y]\0)·(k[a,b]\0). The element
a + by is irreducible and divides no f(y)g(a,b) (compare a-degree and y-degree), so it
is not a unit there. Hence (a+by)(D⊗K) != D⊗K, and w_η does not generate M_K.

(c) Put A = k[a,b] and C = (M⊗A)/w(R⊗A). Then C ⊗_A K != 0, while C/m_cC = 0 for every
c in k² \ {0}. If some C_s (s != 0) were free, it would have positive rank, and its
fibres over the nonempty D(s) ∩ (k²\0) would be nonzero. This is a contradiction.
Generic freeness fails, and Prop 1.4's dichotomy "the generic point decides" fails. ∎

(M is simple here, so S is trivial in this example. The example refutes a method, not S.)

**Example 1.6 (bad locus not closed, good locus not open; exact anchor datum).**
Let char k = 0 and R = A_2(k) = A^{(1)} ⊗ A^{(2)}, with A^{(i)} = k[x_i, ∂_i]. Let
d = x_1 (regular), I = x_1R, M = R/I and t = 1.

(a) Structure. M = P ⊗ T, where P = A^{(1)}/x_1A^{(1)} is a simple A^{(1)}-module with
End = k and T = A^{(2)}. Every submodule is P ⊗ J for a unique right ideal J of T.
*Proof:* Given n = Σ p_i ⊗ t_i in a submodule N with p_i k-independent, Jacobson density
(End P = k, dim_k P = ∞) gives α in A^{(1)} with p_1α = p_0 and p_iα = 0 for i ≥ 2. So
p_0 ⊗ t_1 = n(α⊗1) is in N. Put J = {s : p_0 ⊗ s in N}. Then N = P ⊗ J. ∎
Hence the submodule lattice of M is the right-ideal lattice of A_1, and M is 1-critical
(A_1 is a Noetherian domain of Krull dimension 1). M is also cyclic and Goldie torsion.
Moreover (p_0 ⊗ s)R = P ⊗ sT, and more generally (Σ p_i ⊗ s_i)R = P ⊗ Σ s_iT.

(b) Let W = span{q, q∂_2} with q = p_0 ⊗ 1, and let w = aq + bq∂_2 = p_0 ⊗ (a + b∂_2).
Then w generates iff (a + b∂_2)T = T. Right-invertible elements of the domain A_1 have
degree 0, so this holds iff b = 0 and a != 0. Hence

    G(W) = k^× q,     B(W) = {(a,b) : b != 0} ∪ {0}.

B(W) contains k × (k\0), which is Zariski-dense in k² (a polynomial vanishing there
vanishes identically). B(W) != W, so B(W) is not closed and G(W) is not open, although
q in G(W). The generic point p_0 ⊗ (a + b∂_2) over k(a,b) is bad. For b != 0 the
covering traces are W ∩ (P ⊗ (∂_2 + a/b)T), the one-parameter family of maximal
submodules of types S_λ = T/(∂_2 − λ)T. ∎

The other extreme also occurs in the same M. W' = span{p_0 ⊗ x_2, p_1 ⊗ ∂_2}, with
p_1 = p_0∂_1 independent of p_0, has G(W') = {ab != 0}, which is open and dense, because
x_2T + ∂_2T = T. So inside one module the good locus of a finite-dimensional W can be
open dense, or a nonempty nowhere-dense set, depending on W. B(W) in Example 1.6 is
constructible (the image of an algebraic family), so constructibility remains open in
general (Prop 1.1 gives only an ind-constructible union).

## 2. Consequences for the route: what survives and where it stops

**Lemma 2.0 (covering numbers).** A nonzero finite-dimensional vector space V over k is
not a union of fewer than κ(k) proper subspaces, where κ(k) = |k|+1 if k is finite and
κ(k) = |k| if k is infinite.

*Proof.* Finite k: each proper subspace has at most q^{n−1} elements, all containing 0.
So r ≤ q of them cover at most q(q^{n−1}−1)+1 = q^n − q + 1 < q^n elements. Infinite
k, induction on n: for n = 1 the only proper subspace is 0. For n ≥ 2 there are |k|
hyperplanes, so some hyperplane H is none of the fewer than |k| given U_i. Then
H ∩ U_i is proper in H (otherwise U_i = H), and H is not covered, by induction. ∎

**Theorem 2.1 (W-local Neumann criterion; any centre, no dimension hypothesis).** Let
W ⊆ Mt be generating. If B(W) ⊆ U_1 ∪ … (fewer than κ(k) proper subspaces U_i of W),
then Mt contains a generator of M.

*Proof.* By Lemma 2.0 some w in W lies outside every U_i, so w is not in B(W). ∎

For infinite k this localizes CF-34 (finitely many maximal submodules meeting Y). It
suffices that the traces on ONE generating W be fewer than |k|. For example, for
uncountable k, countably many distinct traces suffice. The affine version (W replaced
by x̄ + W) holds with fewer than |k| affine subspaces, for finite k as well.

**Corollary 2.2 (uncountable centre).** Let k be uncountable and W ⊆ Mt generating. If
B(W) ⊆ ∪_{j in J} Z_j with J countable and each Z_j a proper Zariski-closed subset, then
S holds at (M,t). In particular, S holds if M has only countably many simple quotient
types S, each with dim_k Hom(M,S) < ∞ (when k is uncountable and algebraically closed and dim_k R is countable, Lemma 1.3 gives E_S = k, so the condition becomes dim_{E_S} Hom(M,S) < ∞, which is not automatic; slice argument: for each of the countably many f_j only finitely many c make f_j(·,c) vanish identically), and some single
generating W ⊆ Mt satisfies B_S(W) != W for every type S.

*Proof.* k^n over uncountable k is not a countable union of proper hypersurfaces: by
induction on n, a line avoiding containment in each meets each in finitely many points.
Prop 1.2 makes each B_S(W) closed. ∎

*Control.* With finitely many types, each with m_S finite, the uniform W exists. For each type pick w_S in Mt
mapping to an E_S-independent m_S-tuple in (St)^{m_S}, which is possible by Lemma 0.1(iii)
and density. Add these to W. That case is the semilocal head, already covered by PR-9
for any centre. So Cor 2.2 is new only for infinitely many types, and there its
uniform-W hypothesis is the whole difficulty.

**Proposition 2.4 (exact obstructions to the step (2) programme).**
(a) "B(W) is a proper Zariski-closed subset as soon as W contains a generator" is false
    (Example 1.6). So no Zariski-genericity selection inside an arbitrary W ⊆ Mt exists.
    Genericity works only for specially constructed pencils, as in the core Lemmas
    3.3-3.6.
(b) Baire-type arguments fail in countable dimension, for any k. Write Mt = ∪_n W_n
    (W_n finite-dimensional and increasing). The sets W_n are closed in every W_m and
    proper in W_m for m > n, yet they cover Mt. So "each type's bad set is closed and
    eventually proper" cannot give a generator. A proof must exhibit one
    finite-dimensional W that is good for all types at once (Lemma 0.2). That is the
    E2 phenomenon: an unbounded number of independent requirements.
(c) Infinite codimension does not prevent covering. Each Mt ∩ N has infinite
    codimension in Mt (Lemma 0.1(iii)), but pure linear algebra allows covers by such
    subspaces. Take V = ⊕_{i≥1} k e_i and U_n = span(e_1..e_n) ⊕ span(e_{2j} : j > n).
    Each U_n has infinite codimension (it misses e_{2j+1}, j > n), and ∪ U_n = V. So
    escape alone gives nothing, and module structure beyond codimension must enter.
(d) The generic point decides nothing (Examples 1.5 and 1.6). The good set can be open
    with a bad generic point, or nowhere dense with a bad generic point.

**Where the hypotheses enter.** No Noetherian induction on dimension is used, and
centrality is automatic. "Infinite k" is used for every Zariski statement, and over
finite k Theorem 2.1 is the only content. What the descent supplies, and this route
does not, is a mechanism that makes infinitely many simple types satisfiable by one
finite-dimensional W. In Theorem A that is the finite count h = 0..N+1 (E2).

## 3. Finite centre k = F_q

**Proposition 3.1.** If some generating W ⊆ Mt has B(W) covered by at most q proper
subspaces, then S holds at (M,t). (Theorem 2.1 with κ = q+1.)

**Example 3.2 (sharpness).** Let R = K[t^±; Frob] with K = F̄_q, d = t² − 1 and
M = R/dR ≅ S² with S = K and E_S = F_q (W4-B §2). Every nonzero element of R acts
surjectively on S, so Mt = M. W = span{(s,0), (0,s)} generates M, but every element
(as, bs) has F_q-dependent coordinates, so B(W) = W. It is covered by exactly the q+1
traces ker(φ), φ in P¹(F_q). (S holds in this ring by other W, delta = 0.) The checker
verifies that q+1 is the minimum covering number for F_q^2 and F_q^3 (q = 2, 3, 5) and
that the q+1 kernels cover W.

**Proposition 3.3 (counting mechanisms reduce to known equivalences).**
(i) Lang–Weil-type estimates compare |B(W)(F_q)| with q^n only for q ≫ the degree. q is
    fixed by the centre, so enlarging it means passing to R ⊗ F_{q^r}. There good
    points exist for all large r (W4-B Prop 1.1), and descending one is S (W4-B Prop
    2.1, EQUIVALENT).
(ii) Chevalley–Warning produces common zeros, whereas generators form a complement of a
    union. The combinatorial Nullstellensatz needs B(W) ⊆ V(P) with every partial
    degree < q. For the linear traces this is Prop 3.1 again (at most q−1 affine or q
    linear hyperplanes).
(iii) In the P-C1 first gap every nonzero submodule has an infinite head (CF-26). No
    mechanism bounds the trace count on a generating W by q, and Example 3.2 shows the
    bound is not automatic.

---

## Cycle record

```text
TASK / MODE / RESULT: W12-B-generic-Mt / DISCOVER / ROUTE-OBSTRUCTION with tools.
  The subspace-avoidance form of S is exact (Lemma 0.2) but Zariski genericity in Mt
  fails exactly (Examples 1.5, 1.6); surviving tools: type-wise closedness, W-local
  Neumann criterion. S not proved in any new cell; no counterexample.
CLAIM AND SCOPE:
  L0.2 (any k): S at (M,t) iff some generating f.d. W ⊆ Mt has B(W) != W.
  P1.1 (k infinite): G_F(W) constructible; G(W) directed union.
  P1.2 (k infinite): dim_k Hom(M,S) < ∞ => B_S(W) Zariski-closed cone; m_S = 1 => subspace.
  L1.3: k uncountable, dim_k R countable => E_S algebraic; + k alg. closed => E_S = k.
  P1.4 (conditional): generic freeness of f.g. R⊗A-modules => G(W) constructible.
  Ex1.5: A_1(Frac A_1(k)), char 0: generic freeness FAILS; generic point bad while every
    nonzero rational point of W generates.
  Ex1.6: A_2(k), char 0, anchor d = x_1, t = 1, W = span{q, q∂_2}: B(W) dense, not closed;
    G(W) = k^× q not open.
  T2.1 (any centre): B(W) covered by < κ(k) proper subspaces of a generating W ⊆ Mt => S.
  C2.2 (k uncountable): countable closed cover / countably many types with a uniform W => S.
  P2.4: exact failures of closedness, Baire in countable dimension, codimension, generic point.
  §3: finite k: <= q traces suffice, q+1 sharp (Ex 3.2); Lang–Weil = base change (W4-B).
EVIDENCE: proofs in this note; lane_W12_B_check.py (16 assertions, §3 covering numbers).
FIRST GAP: produce ONE finite-dimensional generating W ⊆ Mt not covered by its traces
  when M has infinitely many simple quotient types (infinite head); equivalently a
  uniform witness for all types (Cor 2.2's hypothesis). This is S restated (Lemma 0.2).
SURVIVING CONDITIONAL SUFFIX: (a) uniform-W hypothesis + countably many types (k
  uncountable) => S (C2.2); (b) trace count < κ(k) on one generating W => S (T2.1, any
  centre); (c) generic freeness => constructible good loci (P1.4; hypothesis false in
  general by Ex1.5).
NON-CLAIMS: no new S cell; constructibility of G(W) in general is open (only
  ind-constructible); the finite-type case is PR-9 (control); Ex1.5's module is simple
  (S trivial there; it refutes a method); Amitsur-type Lemma 1.3 is classical in
  substance (Amitsur 1956), proof given here; tensor-product simplicity in Ex1.5 is
  the standard central-simple-algebra fact; no novelty claim.
LEDGER (proposed rows, controller assigns ids):
  SJ-new-a Zariski genericity of generators inside Mt (bad locus closed once W has a
    generator): PROVED-OBSTRUCTION (Ex1.6, A_2 anchor x_1); sharpens SJ-10 to the module
    level; reopen: a structure theorem giving a uniform generating W with B(W) in a proper
    closed set.
  SJ-new-b generic-point / generic-flatness decision for generators: PROVED-OBSTRUCTION
    (Ex1.5, A_1(D)); reopen: strongly Noetherian hypothesis (Artin–Small–Zhang) verified
    for the ring in question.
  SJ-new-c W-local Neumann criterion and type-wise closedness: PROVED-POSITIVE (tools;
    T2.1 localizes CF-34 for infinite k; P1.2, L1.3).
  SJ-new-d countable-union / Baire over uncountable centre in countable dimension:
    PROVED-OBSTRUCTION (P2.4(b)); reopen: a uniform-W theorem for infinite heads.
  CF-new finite-field counting (Lang–Weil, Chevalley–Warning, Nullstellensatz):
    PROVED-OBSTRUCTION as a mechanism; reduces to the trace bound q (sharp, Ex3.2) or to
    base change (EQUIVALENT, CF-30).
NEXT DISTINCT ACTION: test the uniform-W hypothesis on the smallest infinite-head
  critical module with infinitely many types and infinite centre outside Theorem A's
  finite-delta scope (P-Dω testbed T at a residue anchor). Concretely: bound the number
  of distinct traces W ∩ N on an explicit generating W ⊆ Mt and check whether it is
  < |k| (T2.1). A family of traces of size |k| covering W would be the exact local shape
  of a counterexample.
```
