# L1b-FS-delta1: what is left of FS at delta = 1, and why mechanisms (1)-(3) collapse onto it

Wave-2 lane evidence (task L1b-FS-delta1), 1 November 2026. Mode DISCOVER.
Independent proof-audit (note sha256 0772a538...09e9): Proposition A PASS with the
wording repair that its necessity direction is GLOBAL only (over all anchors);
Propositions 1-2 PASS as scoped non-reductions (Proposition 1's domination is by
definition); Proposition 3 is a method-level heuristic only; Theorem B and
Proposition C PASS (1-criticality is not needed for Theorem B; E-independence in
(Q*) is redundant); Proposition D REPAIR applied in the audit note below; the claim
that (Q*) turns infinitely many conditions into one is withdrawn: in a 1-critical D
every nonzero z already has D/zR of finite length. (Q*) is a reformulation
(u_2 = 0 allowed) or a possibly stronger sufficient condition, not a narrower gap.
The real narrowing is Proposition A.

**Audit repair to Proposition D(iii).** The existence of u in P ∩ K^× outside K^σ
holds in every characteristic: if N = σ^{-1} - 1 had N^2 = 0, then in characteristic
p > 0, σ^{-p} = (1+N)^p = 1 contradicts infinite order, and in characteristic != 2,
b = N(c) != 0 gives N^2(c^2) = 2b^2 != 0. Simplicity of R in (iii) is assumed (it
holds when <σ|K, τ> acts faithfully as Z^2) and is not load-bearing.

Original worker preamble: no independent review at writing time. No computation is claimed; every statement below has
a written proof here, or it is cited with its exact source in the repository.

Conventions are those of COMMON.md: right modules, R simple right Noetherian with any
centre, regular = two-sided regular. M = R/dR, q = 1+dR, t = ad, P = Mt = qRt. For an
element u of a module, ann(u) = {r : ur = 0} is a right ideal. For a module D and
s != 0:

- G(D) means: for every x in D there is h in D with D = (x+hs)R;
- G_0(D,s) means: some n in D has D = (ns)R.

G(D) holds for all s iff G_0(D,s) holds for all s (hereditary note, Section 5 trick;
also re-derived in 1.2 below).

**Outcome in one paragraph.** FS is not proved. Three things are shown.

1. The predecessor's first gap ("dim R/dR = 1, not semisimple") is already narrower in
   the repository. The field-free extension closure of
   `docs/hereditary-monoform-obstruction-2026-10-31.md`, Section 2, cuts it down to
   1-critical cyclic subquotients of R/dR that have infinite head (Proposition A).
   The Lemma-G proof I first found for the finite-length-socle case (Proposition F) is
   a special case of that closure. It is recorded only as a cross-check.
2. Mechanisms (1) and (2) of the packet do not reduce the problem. Every annihilator
   certificate is dominated by one canonical submodule y𝔄 (Proposition 1). The
   fixed-ideal two-slot merge is exactly extension closure. On a 1-critical module it
   needs G on a submodule of dimension 1, which is the same problem (Proposition 2).
   Mechanism (3), additive rank (CF-2), cannot reach the remaining condition: that
   condition is an exact equality inside a module of dimension 1 whose finite-length
   obstruction depends on the choice (Proposition 3).
3. A new localisation of the gap on 1-critical modules (Theorem B, Proposition C). A
   comaximal pair u_1, u_2 in Ds generates. For two nonzero elements, comaximality
   forces their germs to be E-independent, where E = End(F_1 D). Conversely,
   E-independence alone makes the obstruction R/(ann u_1 + ann u_2) a module of FINITE
   length. So the infinitely many "type 2" maximal-submodule conditions become one
   finite-length vanishing. That vanishing, chosen within Ds, is the exact remaining
   statement (Q*).

Mechanism (4): no counterexample was constructed. Section 6 records what a
counterexample must look like and checks one covered class explicitly
(Proposition D).

---

## 1. Basic facts used (re-verified)

**1.1 Extension closure** (hereditary note, Section 2; re-verified). Let
0 -> A -> D -> B -> 0 be exact with G(A) and G(B). Fix x and s. Lift a generator of B
to c = x+hs, so D = cR + A. Choose a regular b with cb = 0 (Goldie torsion, I1).
G_0(A, sb) gives n in A with A = (nsb)R. Then w = c + ns = x + (h+n)s satisfies
wb = nsb, so A ⊆ wR, so c ∈ wR and D = wR. The proof uses no field.

**1.2 Zero offset.** The same argument with A = D and B = 0 shows that G_0(D, sb), for
the specific b, implies the offset-x case. Hence G(D) ⟺ G_0(D,s) for all s.

**1.3 Finite length and finite head** (hereditary note, Section 3; re-verified).
Simple torsion modules satisfy G by faithfulness. Finite-length modules satisfy G by
1.1. If D/rad D has finite length, G(D) holds: the radical is superfluous in a finite
module.

**1.4 1-critical modules.** Let D be 1-critical: Kdim D = 1, and D/X has finite length
for every X != 0. Then D has no nonzero finite-length submodule. Indeed, such an X
would make D/X of finite length, hence D of finite length. D is uniform: if
X ∩ X' = 0 with X, X' != 0, then X embeds in D/X', which has finite length. So
η : D -> G := G_1 F_1(D) is injective. Also 𝒮 = F_1(D) is simple in C_1, because a
subobject of F_1(D) lifts to a submodule. E = End(𝒮) is a division ring and acts on
G from the left by R-automorphisms (I2, core Section 3).

## 2. Proposition A (where the gap really is; field-free, any centre)

**Proposition A.** Let d be regular with delta(d) = 1. Suppose that every 1-critical
CYCLIC subquotient D of R/dR with D/rad D of infinite length has SOME nonzero submodule
N with G(N). Then S holds at d for every a != 0 and every B.

*Proof.* R/dR has a finite filtration with critical factors (McConnell–Robson 6.2.3
and 6.2.10; see transfinite-descent Section 2(2)). A 0-critical factor is simple, so it
satisfies G by 1.3. Let F be a 1-critical factor. Choose a nonzero cyclic submodule
D ⊆ F. D is 1-critical and a subquotient of R/dR, and F/D has finite length.

- If D has finite head, G(D) holds by 1.3.
- Otherwise the hypothesis gives N ⊆ D with G(N). Then D/N has finite length, so
  G(D/N) holds, and 1.1 gives G(D).

Then 1.1 gives G(F), and 1.1 again, applied up the filtration, gives G(R/dR). Finally
apply G(R/dR) with x = qBd and t = ad. The generator q(B+Ha)d gives
1 ∈ dR + (B+Ha)dR. ∎

*Status.* This is the sufficiency direction of the repository's hereditary
maximal-counterexample theorem, which proves the necessity direction. It is recorded
because it makes the predecessor's Section 8 gap sharper. The first open case is not
"M of dimension one, not semisimple". It is "a 1-critical cyclic D, all of whose
nonzero submodules have infinite head, with G(N) for no nonzero N ⊆ D". Submodule
descent (G(N) ⇒ G(D)) follows from 1.1 because D/N has finite length.

**Proposition F (cross-check of the finite-length-socle case by Lemma G).** Let Y ⊆ M
have finite length with Y + mR = M. Then some y ∈ Yt ⊆ P has (m+y)R = M,
ann(m) + ann(y) = R and yR = Y.

*Proof (independent of 1.1).*

1. Put 𝔄 = ann(m), and choose a regular b ∈ 𝔄.
2. For a simple S with D_S = End(S), put A_S = {s ∈ S : s𝔄 = 0}. This is a
   D_S-subspace contained in ker(s ↦ sb).
3. The escape lemma (core Lemma 3.4, with W = S and t' = tb != 0) shows that S·t·b is
   infinite-dimensional over D_S. Hence St has infinite dimension modulo A_S.
4. Write Y/rad Y = ⊕_i S_i^{k_i}. In each S_i t, choose k_i vectors that are
   D-independent modulo A_{S_i}. This gives ȳ ∈ (Y/rad Y)t. Lift it to y = ht with
   h ∈ Y.
5. Density shows that ȳ generates the head, so yR = Y by Nakayama.
6. If R/(𝔄 + ann y) were nonzero, it would have a simple quotient S. The image s of 1
   would be nonzero and would lie both in A_S and in ev_y Hom(Y,S), which is the
   D-span of the S-coordinates of ȳ. That span meets A_S only in 0. Hence
   ann m + ann y = R.
7. Write 1 = α + β with α ∈ ann y and β ∈ 𝔄. Then (m+y)α = m. Hence
   (m+y)R ⊇ mR + Y = M. ∎

This also re-proves FS for every finite-length M with Y = M, which covers Theorem 4's
FS content. It adds nothing beyond 1.1 plus 1.3, and it is not claimed as new.

## 3. Mechanism (1): every annihilator certificate is dominated by y𝔄

Let v = m, 𝔄 = ann(v), and z = v + y with y ∈ P. Every second-call variant in the
packet certifies an inclusion zR ⊇ X through elements L with vL = 0. Such variants
include any L in the colon set 𝔄, any test list, tails adw for w in an infinite set,
annihilator shifts (Lemma S) and exact cancellation. For such L, zL = yL.

**Proposition 1.** (i) ∪_{L∈𝔄} zLR ⊆ z𝔄 = y𝔄, so every such certificate is contained
in y𝔄. (ii) zR = M iff the image z̄ generates N_y := M/y𝔄. (iii) In N_y one has
z̄𝔄 = 0, so z̄ corresponds to the homomorphism ι + ψ_y : vR -> N_y, where
ψ_y(v) = ȳ. Generation means that this map from vR ≅ R/𝔄 is onto. (iv) Exact
cancellation and Lemma G at e = 0 are exactly the case y ∈ y𝔄, that is,
ann y + 𝔄 = R. Then N_y = M/yR and ȳ = 0. Lemma S with a fixed L is the case where
y𝔄 is replaced by the smaller yLR.

*Proof.* (i): zL = vL + yL = yL for L ∈ 𝔄, and z𝔄 is the submodule generated by these
elements. (ii): z𝔄 ⊆ zR, so zR = M iff zR maps onto M/z𝔄. (iii): z̄ is killed by 𝔄,
and Hom(R/𝔄, N_y) = {n : n𝔄 = 0}. (iv): y ∈ y𝔄 ⟺ yR = y𝔄 ⟺ 1 ∈ ann y + 𝔄. ∎

*Consequence (exact non-reduction).* Running the second call over infinitely many
tails or colon elements gives no freedom beyond the choice of the single element
y ∈ P. The best inclusion obtainable from annihilators of v is y𝔄. Deciding whether z̄
generates M/y𝔄 is FS itself. So mechanism (1) cannot by itself force exact
cancellation. It needs a producer of y with the property in (iii) or (iv), and none is
known (Section 5).

## 4. Mechanism (2): the fixed-ideal two-slot merge is extension closure

Let I_1 = dR + fdR with R/I_1 of finite length. The finite-length producer (1.3 /
PR-9 / Stafford, field-free) gives H with I_1 + HtR = R, that is, M = mR + (qHt)R.
This is a two-slot statement (CF-1 at delta = 1).

**Proposition 2.** (i) Suppose some submodule A ⊆ M satisfies G and
M = (m + h t)R + A for some h. Then FS holds for (m, t), by 1.1. (ii) Suppose M has no nonzero
finite-length submodule, for example M 1-critical. Then every nonzero A as in (i) has
dimension 1. If m + ht does not already generate, A ≠ 0. If M is 1-critical, A is
again 1-critical with M/A of finite length, so the merge requires G on a 1-critical
module, which is the same problem. (iii) Lemma S and Lemma C give
no other merge: every merge produces some z ∈ m + P, and Proposition 1 applies to it.

*Proof.* (i) is 1.1 with c = m + ht. (ii): a nonzero submodule of a 1-critical module
has finite colength, by 1.4. (iii) is Proposition 1. ∎

So the merge obstruction of Theorem O1 is not the relevant one at delta = 1. O1 lives
at delta = 0, where 1.3 already gives FS. The obstruction at delta = 1 is the absence
of a G-module A of smaller "size" to merge into. In a 1-critical module, every
nonzero submodule has full F_1.

## 5. The localisation of the gap on 1-critical modules

Let D be 1-critical and cyclic, with s != 0. Put U_i = u_iR, K_i = ann(u_i) and
C(u_1,u_2) := R/(K_1 + K_2).

**Theorem B (comaximal pair; field-free, any centre).** Let u_1, u_2 ∈ Ds with
u_1R + u_2R = D and K_1 + K_2 = R. Then u_1 + u_2 ∈ Ds generates D. Moreover:

(a) C(u_1,u_2) ≅ (U_1 ⊕ U_2)/(u_1,u_2)R. The isomorphism is
(u_1a, u_2b) ↦ a − b + (K_1+K_2).

(b) K_1 + K_2 = R iff, for every simple S, A_S(u_1) ∩ A_S(u_2) = 0. Here
A_S(u) := {s ∈ S : s·ann(u) = 0} = ev_u Hom(uR, S).

(c) Allowing u_2 = 0, the criterion is equivalent to G_0(D,s). This part is a
reformulation (EQUIVALENT). It is not a premise.

*Proof.* Write 1 = α + β with α ∈ K_2 and β ∈ K_1. Then (u_1+u_2)α = u_1 and
(u_1+u_2)β = u_2. Ds is an additive group.

(a) The map is well defined, R-linear and surjective. Its kernel is
{(u_1(b+k_2), u_2b)} = (u_1,u_2)R, because (u_1(b+k_2), u_2 b) = (u_1,u_2)(b+k_2).

(b) A nonzero C(u_1,u_2) has a simple quotient S. The image s of 1 then lies in
A_S(u_1) ∩ A_S(u_2). Conversely, such an s ≠ 0 defines a surjection R -> sR = S that
kills K_1 + K_2.

(c) Take u_1 a generator in Ds and u_2 = 0. ∎

**Proposition C (finite conflict, and a necessary condition).** Let u_1, u_2 ∈ D be
nonzero. Via η they are germs in G = G_1(𝒮), and E = End(𝒮) acts on G.

(i) If u_1 and u_2 are E-independent (no e ∈ E with eu_1 = u_2), then C(u_1,u_2) has
FINITE length. Only the finitely many composition types of C(u_1,u_2) can carry a
conflict in (b).

(ii) If u_2 = eu_1 for some e ∈ E, then C(u_1,u_2) has dimension 1. In particular
K_1 + K_2 ≠ R.

So, for nonzero pairs, comaximality forces E-independence of the germs. When E = F_2,
E-independence only says u_1 ≠ u_2.

*Proof.* U_i ⊆ D has finite colength by 1.4. So F_1(U_1 ⊕ U_2) = 𝒮 ⊕ 𝒮, and the germ
of (u_1,u_2) is (ηu_1, ηu_2) ∈ G ⊕ G. By core Lemma 3.2, with the single type 𝒮 and
Hom(𝒮^2, 𝒮) = E^2, this germ is epic iff (α,β) ↦ αu_1 + βu_2 is injective. That is
iff u_1 and u_2 are E-independent.

Epic means F_1 of the cokernel vanishes. By (a) the cokernel is C(u_1,u_2), and it is
finitely generated, so by (2.1) it has finite length. If the germ is not epic, the
cokernel has F_1 ≠ 0, so it has dimension 1 and is nonzero. ∎

**What changed relative to the predecessor's Section 8.** The predecessor's Type-2
conditions were z ∉ X for the infinitely many maximal submodules X not containing m.
In the two-element formulation they become ONE finite-length module C(u_1,u_2), which
must vanish. Its potential conflict types are finitely many. They are determined once
any E-independent pair is fixed (Proposition C(i)).

**(Q\*) The exact remaining statement at delta = 1, any finite centre.** For every
1-critical cyclic D with infinite head (and, by Proposition A, it suffices to treat
those that are subquotients of R/dR) and every s ≠ 0, find u_1, u_2 ∈ Ds with the
following properties. They are E-independent, u_1R + u_2R = D, and the finite-length
module C(u_1,u_2) is 0. By Proposition A and Theorem B, (Q*) implies S at d, and with
u_2 = 0 allowed it is equivalent to G_0(D,s).

**Why the finite-length vanishing is not yet a selection problem (Proposition 3,
obstruction to mechanism (3)).** CF-2 selects f against TESTS (e, V, q, z, c), where
V is a FIXED finite-length object, and it produces epic germs. The condition
C(u_1,u_2) = 0 is different on both counts:

- It is an exact equality (u_1, u_2)R = U_1 ⊕ U_2 in a module of dimension 1. At
  stratum 0, F_0 is the identity on T, and V = U_1 ⊕ U_2 does not have finite length,
  so this is not a test.
- Its finite-length shadow C(u_1,u_2) changes with u_2. Its submodule
  u_1·ann(u_2) ⊆ U_1 is not monotone in u_2. Monotonicity holds for the
  modifications u_2 ↦ u_2 + φ(u_2) with φ ∈ Hom(u_2R, D), which keep
  ann(u_2) ⊆ ann(u_2 + φ(u_2)). But in a monoform D every such nonzero φ is injective
  (hereditary note, assertion 3). If Hom is F_2·ι, these modifications are only
  u_2 ↦ 0 and u_2 ↦ u_2.

Hence neither additive rank selection nor monotone modification reaches (Q*) without a
new input. This is a statement about the method, not a counterexample.

## 6. Mechanism (4): what a counterexample must be, and one covered class

By the hereditary theorem and Proposition A, a failure of FS at delta = 1 needs all of
the following:

- a 1-critical cyclic D with zero socle;
- every nonzero submodule of D has infinite head and fails G;
- (by Proposition C) for some s, no E-independent pair in Ds has C(u_1,u_2) = 0 while
  also generating D.

Candidates not covered by PR-7 or PR-8 need non-field coefficients. An example is
D[u^{±1};φ][x^{±1};σ] with D a division ring that is NOT centrally finite and σ
non-monomial, or σ normalising D without a field crossed-product presentation. No
member was verified simple with finite centre in this cycle, and nothing was computed
there. So no counterexample is claimed.

**Proposition D (anchor x−1 in a skew Laurent extension; illustrative, covered when A
is a skew Laurent ring over a field).** Let A be a ring, σ ∈ Aut(A),
R = A[x^{±1};σ] simple right Noetherian, d = x − 1, M = R/dR. Then:

(i) M ≅ A, with the action g·(Σ_i x^i r_i) = Σ_i σ^{-i}(g) r_i.

(ii) For m ∈ A and a unit u ∈ A, ann(m) + ann(u) = R iff m ∈ Σ_{i≠0} e_i A, where
e_i = σ^{-i}(m) − m u^{-1} σ^{-i}(u). Also uR = M.

(iii) Take A = K[y^{±1};τ], with σ|_K and τ commuting automorphisms of a field K,
σ(y) = y and σ of infinite order. Put m = y − 1 and t = x − 1 (that is, a = 1). Then
M/mR ≅ K is simple, and M has dimension 1 (delta = 1, not semisimple). There is
u ∈ P ∩ K^× with u ∉ K^σ. Then z = m + u generates M, by Lemma G at e = 0.

*Proof.*

(i) The map ε(Σ x^i a_i) = Σ a_i is surjective with kernel (x−1)R, because
x^i − 1 ∈ (x−1)R for all i ∈ Z. It is R-linear: ε(rx) = σ^{-1}(ε(r)).

(ii) uR ∋ u·u^{-1} = 1. Comaximality holds iff some r has u·r = 0 and m·r = m. Write
r = Σ x^i r_i. Then Σ σ^{-i}(u) r_i = 0 forces
r_0 = −u^{-1} Σ_{i≠0} σ^{-i}(u) r_i. Substituting gives
m·r = Σ_{i≠0} e_i r_i, and the r_i with i ≠ 0 are free.

(iii) Submodules of M are the σ-stable right ideals of A. The chain (y−1)^k A gives
infinite length, and Kdim_R M ≤ Kdim_A A = 1. P = {σ^{-1}(g) − g : g ∈ A}.

- In characteristic 2, (σ^{-1} − 1)^2 = σ^{-2} − 1 ≠ 0 on K, because σ has infinite
  order. So some c ∈ K has u := σ^{-1}(c) − c ∉ K^σ. Then u ≠ 0 is a unit, and
  u ∈ P ∩ K^×.
- In other characteristics, the same holds whenever (σ^{-1}−1)(K) ⊄ K^σ.

Choose i with σ^{-i}(u) ≠ u. Since σ(m) = m,
e_i = (y−1)(1 − u^{-1}σ^{-i}(u)), and the second factor lies in K^×. So m ∈ e_i A.
Then (ii) and Lemma G finish. ∎

This class is a field crossed product (PR-7). Proposition D only shows that the
comaximal-pair mechanism of Theorem B operates in a genuinely non-semisimple
delta = 1 module. In that module, comaximality comes from σ moving constants. The
general producer would have to replace this.

## 7. First gap

The first gap is (Q*) in Section 5. Here is the exact implication that is not proved.
Let D be 1-critical and cyclic with infinite head, with E = End(F_1 D) possibly F_2,
and let s ≠ 0. Then D contains u_1, u_2 ∈ Ds with u_1R + u_2R = D and
ann(u_1) + ann(u_2) = R. The last condition is equivalent to the vanishing of the
finite-length module C(u_1,u_2), which Proposition C defines.

No argument in the repository or here produces such a pair without either an infinite
central field (the core pencil) or a coefficient field or division ring that moves
annihilators (PR-7, PR-8, and Proposition D).
