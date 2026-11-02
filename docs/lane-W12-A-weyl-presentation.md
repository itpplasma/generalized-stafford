# Window presentations of the anchor ring: two obstructions and a one-way reduction of the open anchor of T

**Updated frontier:** [W15-T](lane-W15-T-invariant-ideals.md) classifies all
submodules at x+theta'/(z_1-1), proves that its quotient is 1-critical, and
settles fixed-I there. The open-anchor descriptions below record the earlier
frontier; the endomorphism calculation and the one-way transfer remain valid.

Wave-12 lane evidence (task W12-A-weyl-presentation), 2 November 2026. Independent proof-audit
(note sha256 b0b45d79...a727e): Thm 1.1 (simplicity collapse), Lemma 1.2, Thm 2.1 and Cor 2.2
(commutator/trace obstruction: a window forces 1 in [R,R]), Props 2.3(a)-(c) trace statements,
2.4, 2.5(a)(b), 3.1, 3.2, Thm 3.3, Prop 4.1 (End_T(T/dT) = Q[theta'] for d = x + theta'/(z_1-1)),
Cor 4.2, Lemmas 4.4, 4.5 PASS; Prop 4.3 PASS as a one-way reduction. REPAIRS applied in the
text below: (1) the finite-Krull-dimension / Theorem-A sentence is restricted to the quantum tori
of Prop 2.3(a); (2) "EQUIVALENT-reduced" replaced by "reduced (sufficient condition)": fixed-I at
the Euler/Fuchs anchor implies fixed-I at dT, the converse is not proved. 'Subring' means unital.
Checker: `python3 -I research/lane_W12_A_check.py` (5 exact checks; sanity only).

---

# W12-A: window presentations. Two exact obstructions, a presentation criterion, and the open anchor of T reduced to one ring

Wave-12 lane W12-A-weyl-presentation, 2 November 2026. Mode: DISCOVER (with a FALSIFY pass on the paradigm).
Written proofs, self-audit only. Checker: `python3 -I check_W12A.py` (5 exact checks; sanity only).

Conventions: PLAN.md Section 1. Right modules, products in displayed order. [W6T], [W8T], [W9T] are
docs/lane-W6-T-localization-transfer.md, docs/lane-W8-T-euler-window.md, docs/lane-W9-T-regular-window.md
(audited; PR-33, PR-38, PR-48). T, C, C_b, delta, epsilon, theta' = theta - y_2 x, S_1 = C_b[theta';delta] as there;
delta(z_i) = 1 + z_{i+1} = y_{i+1}. "Fixed-I at I" means: for all f and all t != 0 there is H with I + (f+Ht)R = R.

The paradigm under test: E2 would be removed if every anchor had a *window presentation*, i.e. a subring
R_0 ⊆ R, an element d~ with d~ in I ∩ R_0, an isomorphism of (R_0, d~) with one of

- (Weyl)  (A_1(S'), x),  S' simple, Q ⊆ Z(S'), [x,z] = 1;
- (Euler) (A_1(S')[w^{-1}], w∂ + beta) as in PR-38;
- (Fuchs) ((S' ⊗ L)[∂; d/dz], ∂ + Σ beta_i ⊗ g_i) as in PR-48,

and the sandwich condition (Sand) of PR-33 for R_0 ⊆ R. (Fixed-I at d~R implies fixed-I at every I ⊇ d~R,
and fixed-I at I depends only on the isomorphism class of R/I; both are used freely.)

## 0. Results

(A) **Simplicity collapse (Theorem 1.1).** A simple subring R_0 of any ring R that contains a nonzero right
ideal of R equals R. All three window rings are simple (Lemma 1.2). So the form of (Sand) proposed in the task
("R_0 contains a nonzero right ideal rR", [W8T] Lemma 1.1) is *vacuous* for window rings: it forces R ≅ window
ring. Window presentations of a ring that is not itself a window ring must get (Sand) otherwise, e.g. from a
two-sided localization R = Σ^{-1}R_0 = R_0Σ^{-1} as in T.

(B) **Commutator obstruction (Theorem 2.1).** Every window presentation inside R forces 1 ∈ [R,R]: Weyl and
Fuchs presentations give z in R with [d~, z] = 1; Euler presentations give a unit w of R with
w^{-1} d~ w = d~ + 1, i.e. 1 = [w^{-1}, d~ w]. Hence (Corollary 2.2) **in a ring with a trace** (additive tau with
tau(ab) = tau(ba), tau(1) != 0) **no right ideal has a window presentation**, through any subring, any module
isomorphism, any sub-anchor or any automorphism. Examples: quantum tori k_q[x^±,y^±] (simple Noetherian domains,
centre k, char 0 allowed, k infinite allowed), twisted group algebras, and every skew Laurent ring C[x^±;σ] with
1 ∉ (σ-1)C (Proposition 2.3). The quantum tori of Proposition 2.3(a) have finite Krull dimension (Theorem A covers them); members of (b), (c) are covered only when checked individually. So the
obstruction refutes the paradigm *as a universal producer*, not E2-removal itself. Whether a trace ring exists
with Kdim >= omega+1 (where E2 matters) is OPEN; Proposition 2.5 records exactly which constructions cannot give one.

(C) **Presentation criterion and the endomorphism constraint (Section 3).** A plain Weyl presentation at d
exists iff there is z with [d,z] = 1 whose bicentralizer C_R(d) ∩ C_R(z) contains a simple Q-algebra S'' such
that S''<d,z> satisfies (Sand) (Proposition 3.2). In every presentation the coefficient ring (Weyl) or the
residue centralizer C_{S'}(beta_1,...,beta_s) (Euler, Fuchs) acts on R/d~R by endomorphisms; for Weyl the map
S' -> End_R(R/d~R) is injective (Proposition 3.1). The abstract window (Theorem 3.3) isolates the two
ingredients actually used: a *coefficient frame* (submodule control by right ideals of a simple ring) and a
*leading-coefficient window*; the frame, not the window, is where all three producers spend their hypotheses.

(D) **The open anchor d = x + theta'/(z_1-1) of T (Section 4).**
1. End_T(T/dT) ≅ Q[theta'], a commutative polynomial ring (Proposition 4.1, exact). Hence no Weyl presentation
   with coefficient ring other than Q exists at any anchor d~ with T/d~T ≅ T/dT; and T/dT has no nonzero element
   killed by x, so T/dT ≇ T/xT (Corollary 4.2).
2. The anchor *does* have an Euler presentation, d(z_1-1) = (z_1-1)x + (1+theta') in A_1(S_1)[(z_1-1)^{-1}], and a
   Fuchs presentation ∂ + theta' ⊗ (z-1)^{-1} in (S_1 ⊗ L)[∂], both with (Sand) by E-localization. Each fails PR-38 /
   PR-48 at exactly one hypothesis: ad_{theta'} = delta is not locally finite (Proposition 4.3). So the open anchor
   is reduced (sufficient condition only; the converse transfer is not proved) to fixed-I at a single noncentral Euler (or Fuchs) anchor with transcendental exponent.
3. Partial frame (Lemma 4.4, proved): for any beta and any submodule J of the Fuchs module M = S' ⊗ L, all Taylor
   coefficients at z = 0 of e^{l beta} v (l = log(1-z)) lie in the right ideal J(0) = {u(0) : u ∈ J}. Missing: the
   converse "1 ∈ J(0) implies J = M" and a polar extraction (FIRST GAP below). In the commutative part there is
   no nonunit Darboux element (Lemma 4.5), consistent with a classification J = J_0 ⊗ L, J_0 theta'-stable.

(E) No counterexample to S or fixed-I is found.

## 1. Simplicity collapse

**Theorem 1.1.** Let R be a ring and R_0 ⊆ R a subring that is a simple ring. If rR ⊆ R_0 for some r != 0 in R,
then R_0 = R.

*Proof.* Put K = R_0 r R = {Σ a_i r b_i : a_i ∈ R_0, b_i ∈ R}. Each a r b = a (rb) lies in R_0, since rb ∈ rR ⊆ R_0;
so K ⊆ R_0. K is closed under left multiplication by R_0 and right multiplication by R ⊇ R_0, so it is a
two-sided ideal of R_0, and r = 1·r·1 ∈ K is nonzero. Simplicity gives K = R_0 ∋ 1. But K is a right ideal of R,
so K ⊇ 1·R = R. Hence R ⊆ K ⊆ R_0. QED.

**Lemma 1.2.** Let S' be simple with Q ⊆ Z(S'). The rings A_1(S'), A_1(S')[w^{-1}] and (S' ⊗_Q L)[∂; d/dz]
(L = Q[z]_{(z)}) are simple.

*Proof.* Each is S' ⊗_Q B with B = A_1(Q), A_1(Q)[w^{-1}] = Q[w^±][∂], or L[∂; d/dz]. Each B is simple with centre
Q: B = K[∂; d/dz] for a commutative Q-domain K ∈ {Q[w], Q[w^±], L} that is d/dz-simple (an ideal stable under a
derivation with a slice — d/dw(w) = 1, resp. d/dz(z) = 1 — is 0 or K: if f ≠ 0 has minimal degree/order in it, its
derivative of order equal to that degree is a nonzero constant times a unit, resp. for L use the DVR argument of
[W9T] Lemma 2.2 Step 3), and the derivation is outer (it is nonzero on the commutative K); in characteristic 0
this gives simplicity, and the centre is ker(d/dz) on K = Q. The tensor product over a field of a central simple
algebra with a simple algebra is simple. QED.

**Consequence.** For a window ring R_0 ⊊ R, (Sand) can never come from "R_0 ⊇ rR". In T it comes from Lemma 2.4 of
[W6T] (two-sided E-fractions); E ⊆ R_0 and R_0 contains no right ideal of T. [W8T] Lemma 1.1 remains correct, but
the subrings it covers are non-simple (e.g. idealizers), to which no window producer applies.

## 2. The commutator obstruction

**Theorem 2.1.** If a right ideal I of R has a window presentation (any of the three types, through any subring
R_0 ⊆ R, (Sand) not even needed), then 1 ∈ [R,R]. More precisely, with d~ the presented element:
(Weyl) [d~, z] = 1 for the partner z ∈ R_0; (Fuchs) [d~, z] = 1 for the coordinate z ∈ L ⊆ R_0;
(Euler) w is a unit of R and [d~, w] = w, so 1 = w^{-1}[d~,w] = [w^{-1}d~, w].

*Proof.* Weyl: d~ = x and [x,z] = 1. Fuchs: d~ = ∂ + γ with γ ∈ S' ⊗ L, which commutes with z ∈ L, and
[∂, z] = 1. Euler: d~ = w∂ + beta with beta ∈ S' commuting with w, so [d~, w] = w[∂,w] = w; w is a unit of R_0,
hence of R; then 1 = w^{-1}(d~w - wd~) = (w^{-1}d~)w - w(w^{-1}d~) = [w^{-1}d~, w].
All identities hold in R_0 ⊆ R. QED.

**Corollary 2.2 (trace obstruction).** Suppose R has an additive map tau into an abelian group with
tau(ab) = tau(ba) for all a, b and tau(1) ≠ 0. Then 1 ∉ [R,R], and no right ideal of R has a window
presentation — through any subring, after any ring automorphism, after replacing I by a module-isomorphic
right ideal I' (R/I ≅ R/I'), or by any sub-anchor d~R ⊆ I. (All of these stay inside R.)

**Proposition 2.3 (examples).**
(a) Quantum torus Q_q = k_q[x^±,y^±], yx = qxy, q not a root of unity: tau = coefficient of x^0y^0 is a trace
(x^iy^j x^{-i}y^{-j} = q^{-ij} = x^{-i}y^{-j}x^iy^j). Q_q is a simple Noetherian domain with centre k
(McConnell–Pettit), Kdim 1. k may be any infinite field of characteristic 0.
(b) Twisted group algebras K^α G: tau(Σ a_g g) = a_e (normalized cocycle, α(g,g^{-1}) = α(g^{-1},g)).
(c) Skew Laurent R = C[x^±;σ], C commutative: [R,R] ∩ C = (σ-1)C, and 1 ∈ [R,R] iff 1 ∈ (σ-1)C.
*Proof of (c).* [x, a x^{-1}] = σ(a) - a, so (σ-1)C ⊆ [R,R]. Conversely [R,R] is spanned by commutators of
monomials; the degree-0 ones are [c x^i, c' x^{-i}] = cσ^i(c') - c'σ^{-i}(c) = (σ^i - 1)(σ^{-i}(c)c') ∈ (σ-1)C
(σ^i - 1 = (σ-1)(1 + ... + σ^{i-1}), and similarly for i < 0), and commutators of monomials of total degree ≠ 0
have no degree-0 part. QED. (Checker §2 tests (a) on random elements.)

The quantum tori of (a) have finite Krull dimension, where Theorem A already applies; (b) and (c) are not claimed simple Noetherian of finite Krull dimension in general. So Corollary 2.2 refutes the
*universality of window presentations*, not E2-removal.

**Proposition 2.4 (anchor-level obstruction even with 1 ∈ [R,R]).** In A_1(Q) (char 0), [x^2, y] = 1 has no
solution, and the units are Q^×; so x^2 A_1 has no Weyl/Fuchs presentation with d~ a generator, and no Euler
presentation at all.
*Proof.* Grade A_1 by deg x = 1, deg ∂ = -1, [∂,x] = 1, e = x∂. A_{-2} = Q[e]∂^2, x^2∂^2 = e(e-1),
∂^2x^2 = (e+1)(e+2). Only the degree -2 part of y contributes to degree 0 of [x^2,y]:
[x^2, p(e)∂^2] = p(e-2)e(e-1) - p(e)(e+1)(e+2) = q(e-2) - q(e) with q(e) = p(e)(e+1)(e+2). q(e-2) - q(e) = 1 forces
deg q = 1, impossible for a nonzero multiple of (e+1)(e+2), and q = 0 gives 0. Euler needs a non-central unit. QED.
(R/x^2R is not critical; this only shows the reduction to critical modules / sub-anchors is necessary.)

**Proposition 2.5 (where an E2-relevant trace ring cannot come from).**
(a) If R = C[θ;δ] with C commutative, δ ≠ 0 and C δ-simple, then 1 ∈ [R,R]: [c, c'θ] = -c'δ(c), so δ(C)C ⊆ [R,R],
and δ(C)C is a nonzero δ-stable ideal (δ(cδ(b)) = δ(c)δ(b) + cδ²(b)), hence C. So all differential-operator
testbeds (T included) have 1 ∈ [R,R].
(b) If C is a commutative Q-domain, σ = exp(D) with D ≠ 0 locally nilpotent, and C is σ-simple (equivalently
D-simple), then 1 ∈ (σ-1)C. *Proof.* Take c with D(c) ≠ 0, n maximal with D^n(c) ≠ 0, s = D^{n-1}(c); a := D(s) ≠ 0
and D(a) = 0. aC is D-stable (D(ab) = aD(b)), hence aC = C and a is a unit; s' = s/a has D(s') = 1, D²(s') = 0,
so σ(s') = s' + 1. QED.
(c) If σ acts diagonally on a monomial basis of C with pairwise distinct eigenvalues, every σ-stable subspace is
spanned by monomials (Vandermonde), so σ-simplicity forces the monomials in each stable ideal to be units; with
Nagata-type localizations of polynomial rings this fails (t_1C is stable), and inverting the variables collapses
the Krull dimension. (Recorded as a construction constraint, not a theorem about all diagonal actions.)
So a trace ring with Kdim >= omega+1 needs a σ (or group action) that is neither locally unipotent nor
semisimple — the multiplicative analogue of the non-locally-finite δ of T.

## 3. Presentations, endomorphisms, and the abstract window

**Proposition 3.1.** In a Weyl presentation, left multiplication embeds S' into End_R(R/d~R). In an Euler
presentation, C_{S'}(beta) acts on R/d~R by endomorphisms; in a Fuchs presentation, C_{S'}(beta_1,...,beta_s) does.
*Proof.* If s commutes with d~ then s d~R = d~ sR ⊆ d~R, so r̄ ↦ s r̄ is an R-endomorphism. In the Weyl case S'
commutes with x; in the Euler case C_{S'}(beta) commutes with w, ∂ and beta; in the Fuchs case the common centralizer
commutes with ∂, with L and with every beta_i. For Weyl the kernel of S' -> End is a two-sided ideal of the simple
ring S' not containing 1 (we assume d~R ≠ R; otherwise the anchor is trivial), hence zero. QED.

**Proposition 3.2 (Weyl presentation criterion).** Let R be a Q-algebra and d ∈ R. A Weyl presentation of dR
with d~ = d exists iff there are z ∈ R with [d,z] = 1 and a simple subring S'' ⊆ C_R(d) ∩ C_R(z) with Q ⊆ Z(S'') such
that R_0 = S''<d,z> satisfies (Sand). Then R_0 ≅ A_1(S'').
*Proof.* Necessity is the definition (S' commutes with x and z). Sufficiency: the relations give a surjection
A_1(S'') -> R_0, x ↦ d, z ↦ z; its kernel is an ideal of the simple ring A_1(S'') (Lemma 1.2) not containing 1, so
it is 0. QED. Examples: in A_n, d = ∂_1, z = x_1, S'' = A_{n-1}; in T, d = x, z = z_1, S'' = S_1 ([W6T]); every
d = x + c with c ∈ C[theta'] has partner z_1 (θ' commutes with z_1), so the partner is never the difficulty in T.

**Theorem 3.3 (abstract window).** Let M be a right R-module, S' a simple ring, and Λ a set of additive maps
M -> S'. Suppose:
- (F) frame: for every u ∈ M there is a right ideal J(u) of S' with λ(u) ∈ J(u) for all λ ∈ Λ, and 1 ∈ J(u)
  implies uR = M;
- (W) window: for every m ∈ M and 0 ≠ t ∈ R there are s* ≠ 0 in S' and, for every finite family τ_1..τ_r in S',
  an element h ∈ M and λ_1..λ_r ∈ Λ with λ_i(m + h t) = τ_i s* for all i.
Then for all m and t ≠ 0 some m + ht generates M; if M = R/I this is fixed-I at I.
*Proof.* Write 1 = Σ τ_i s* ρ_i (simplicity). With h, λ_i from (W), u = m + ht has τ_i s* ∈ J(u), so 1 ∈ J(u). QED.

Instances: [W6T] Lemma 3.1 (J(u) = coefficient ideal, Λ = z-coefficients, W by Vandermonde in the nodes);
PR-38 (J = J(uA_w), Λ = slot projections, which lie in J only because Hermite projectors in -e-beta separate slots —
this is where local nilpotence of ad_beta is spent); PR-48 (J = J(v)_0, Λ = all Q-linear functionals on L, which lie
in J only by the unipotent classification Proposition 2.3 — again local nilpotence and (H_res) are spent in (F)).
In all three, (W) is cheap (an infinite central field of nodes and a leading coefficient); (F) is the content.
Under (F) with Λ separating, M's submodule lattice embeds in the right-ideal lattice of S', so critical M of
dimension >= 1 needs a non-artinian S'; by Proposition 3.1, for Weyl frames S' sits inside End_R(M).

## 4. The open anchor d = x + theta'/(z_1 - 1) of T

Write w = z_1 - 1 ∈ E (a unit of C), S_C = C[theta'] = ⊕_j C theta'^j, δ~ = δ - y_2 ε on C. Facts ([W6T] Lemma 2.3 and
direct computation): [theta', c] = δ~(c) for c ∈ C, δ~(z_1) = 0, δ~(z_i) = y_{i+1} (i >= 2), [x, theta'] = 0,
[x, c] = ε(c); so theta' commutes with w, S_C is the Ore extension C[theta'; δ~], and T = ⊕_l S_C x^l (total-degree
filtration as in [W6T] Lemma 2.3).

**Proposition 4.1.** End_T(T/dT) ≅ Q[theta'] (a polynomial ring).

*Proof.* d = x + s_0 with s_0 = theta' w^{-1} = w^{-1}theta' ∈ S_C, and ad_d maps S_C into S_C; hence
T = ⊕_l S_C d^l = ⊕_l d^l S_C and T = S_C ⊕ dT. For s ∈ S_C, sd = ds - [d,s] with [d,s] ∈ S_C, so for r = s + dr',
r ∈ I(dT) iff [d,s] ∈ dT ∩ S_C = 0. Thus I(dT) = C_{S_C}(d) ⊕ dT and End_T(T/dT) ≅ I(dT)/dT ≅ C_{S_C}(d) as rings.
For c ∈ C: [x, cθ'^j] = ε(c)θ'^j and [θ'w^{-1}, cθ'^j] = w^{-1}(θ'c - cθ')θ'^j = w^{-1}δ~(c)θ'^j. So
[d, Σ c_jθ'^j] = Σ (ε + w^{-1}δ~)(c_j) θ'^j, and C_{S_C}(d) = C^V[θ'] with V = wε + δ~
= (z_1-1)∂_1 + Σ_{i>=2} y_{i+1}∂_i. Let c ∈ C ⊆ Q(z_1,...,z_N) with V(c) = 0. In V(c) only the term y_{N+1}∂_N c
involves z_{N+1}, which is transcendental over Q(z_1..z_N); so ∂_N c = 0 and c ∈ Q(z_1..z_{N-1}). Descending,
c ∈ Q(z_1) and (z_1 - 1)c' = 0, so c ∈ Q. Hence C_{S_C}(d) = Q[θ']. QED. (Checker §3: ker V on Q[z_1..z_4]_{<=4} = Q.)

**Corollary 4.2.** (a) If T/d~T ≅ T/dT then a Weyl presentation at d~ has S' = Q: S' embeds in Q[θ']
(Proposition 3.1), and a simple subring of a commutative domain is a field, here inside Q[θ']^× ∪ {0} = Q.
Then R_0/d~R_0 is a simple R_0-module, all the content sits in (Sand) for a copy of A_1(Q) in T, which is not
established (and not excluded) here. (b) T/dT has no nonzero element killed by x; hence T/dT ≇ T/xT.
*Proof of (b).* Under T/dT ≅ S_C, s̄·x = -(θ'w^{-1}s + ε(s))‾. If s ≠ 0 has θ'-degree n with leading coefficient
c_n, then θ'w^{-1}s = w^{-1}θ's has degree n+1 with leading coefficient w^{-1}c_n ≠ 0, while ε(s) has degree <= n.
An isomorphism T/xT -> T/dT would send 1̄ (killed by x) to a nonzero element killed by x. QED.

Compare: at the PR-38/PR-48 anchors x + beta/w with beta ∈ C_b, End contains C_b[...] ⊇ C_{S_1}(beta) ⊇ C_b (Kdim omega);
here the residue centralizer is C_{S_1}(θ') = C_b^δ[θ'] = Q[θ'] (C_b^δ = Q by [W5T] Thm 1.3), matching 4.1.

**Proposition 4.3 (exact reduction).** Fixed-I at dT follows from fixed-I at either of
(i) (Euler) e + beta in R'_0 = A_1(S_1)[w^{-1}], e = w x, beta = 1 + θ';
(ii) (Fuchs) ∂ + θ' ⊗ (z-1)^{-1} in (S_1 ⊗ L)[∂; d/dz].
Both rings satisfy (Sand) in T, and both anchors violate the PR-38 / PR-48 hypotheses only in that ad_{θ'}
(= δ on C_b-coefficients) is not locally finite.
*Proof.* (i) dw = xw + θ' = wx + ε(w) + θ' = e + 1 + θ', and dT = (dw)T as w is a unit. A_1(S_1) with partner
z_1 (equivalently w = z_1 - 1, a rational shift commuting with θ') embeds in T and T is a two-sided
E-localization of R'_0 ([W8T] Theorem 4.1(a),(b), the rational-shift case needing no re-run). (ii) The embedding
phi of [W9T] Theorem 4.1(a) is defined on all of (S_1 ⊗ L)[∂] and sends ∂ + θ' ⊗ (z-1)^{-1} to d (1 ∈ Q \ {0});
(Sand) is [W9T] Theorem 4.1(c). Then PR-33. ad_{θ'}(z_2) = y_3, ad_{θ'}^n(z_2) = y_{n+2}: the span is infinite. QED.

So the open anchor is a *window presentation whose frame (F) is missing*, not an anchor without a presentation.

**Lemma 4.4 (formal frame at a regular point; any beta).** In M = S' ⊗ L with the action of [W9T] Lemma 1.1 for
d = ∂ + beta ⊗ (z-1)^{-1} (beta ∈ S' arbitrary, S' any Q-algebra), let J be a submodule and l = log(1-z) ∈ zQ[[z]],
e^{l beta} = Σ l^k beta^k / k! ∈ S'[[z]]. Then for every v ∈ J all Taylor coefficients of e^{l beta} v at z = 0 lie
in the right ideal J(0) = {u(0) : u ∈ J} of S'.
*Proof.* l' = (z-1)^{-1}, so ∂_z(e^{lβ}m) = e^{lβ}(m' + β(z-1)^{-1}m) = e^{lβ}D(m), D as in [W9T] Lemma 1.1; m·∂ = -D(m),
so D(J) ⊆ J. Hence n!·[z^n](e^{lβ}v) = (e^{lβ}D^n v)(0) = (D^n v)(0) ∈ J(0), using e^{lβ}(0) = 1 and that evaluation
at 0, S' ⊗ L -> S', is a surjective ring map (so J(0) is a right ideal). QED.

For nilpotent ad_beta, [W9T] Proposition 2.3 gives J = J(0) ⊗ L, which supplies both missing items below.

**Lemma 4.5 (no nonunit Darboux element in the commutative part).** Let B = C_b ⊗ L ⊆ T (L = Q[z_1]_{(z_1)}),
V = ∂_z + (z-1)^{-1}δ on B. If v ∈ B is a prime nonunit then V(v) ∉ vB. Hence no principal ideal vA (v ∈ B a
nonunit prime) is a submodule of M — exactly the type of submodule (Remark 2.4 of [W9T]) that would break a
J_0 ⊗ L classification.
*Proof.* B is a localization of the UFD Q[z_1, z_2, ...]; take v a prime polynomial in z_1, z_2..z_N (not a unit of B).
If V(v) = av with a ∈ B, apply ∂/∂z_{N+1}: only (z-1)^{-1}y_{N+1}∂_N v involves z_{N+1}, so (z-1)^{-1}∂_N v = v ∂_{N+1}a,
and v | ∂_N v in B, hence in the polynomial ring (v does not divide the denominator), so ∂_N v = 0. Descending,
v ∈ Q[z_1] is prime with v | (z_1-1)v', so v ~ z_1 - 1, a unit of L. QED.

## 5. Answers to the three questions

(1) A conjugate y with [d,y] = 1 exists for many anchors (all x + c, c ∈ C[θ'], in T; ∂_1 in A_n) but is
impossible in every ring with a trace (Corollary 2.2) and for x^2 in A_1 (Proposition 2.4). Given a partner,
the presentation criterion is Proposition 3.2; its coefficient ring must embed in End_R(R/dR) (Proposition 3.1),
which at the open anchor of T is Q[θ'] (Proposition 4.1). The task's "R_0 contains a right ideal" variant is
vacuous for window rings (Theorem 1.1).

(2) The weakest condition the window argument uses is Theorem 3.3: a coefficient frame (F) plus a cheap window (W).
Exact obstructions to having one of the three known frames: 1 ∉ [R,R] (all three impossible); End_R(M) without
a non-artinian simple subring (Weyl frames impossible for critical M of dimension >= 1). Not every critical cyclic
torsion module over a simple Noetherian ring with infinite centre has a known frame: modules over quantum tori
have none of the three (they are covered by Theorem A instead).

(3) A_2: ∂_1-type anchors are Weyl; Proposition 2.4-type phenomena occur already in A_1. D(X) affine smooth:
coordinate-type anchors are Weyl locally (not developed). Testbed T: the open anchor has End ≅ Q[θ'], no Weyl
presentation at isomorphic anchors with S' ≠ Q, but has Euler and Fuchs presentations whose only missing
hypothesis is local finiteness of ad_{θ'}.

## 6. Self-audit notes

- Theorem 1.1 uses no hypothesis on R; it kills only the "contains rR" route, not (Sand) in general.
- Theorem 2.1 is a two-line identity in R_0; Corollary 2.2 needs only that every presentation lives inside R.
- Lemma 1.2 quotes: tensor of a central simple algebra with a simple algebra over a field is simple; simplicity of
  K[∂;d/dz] for d/dz-simple commutative Q-domains with an outer derivation (char 0). L[∂] centre: elements
  commuting with z have ∂-degree 0, then constants.
- Proposition 4.1: the only computational inputs are δ~(w) = 0 and [x,θ'] = 0; the kernel argument is the
  top-variable trick used for C^δ = Q in [W5T].
- Proposition 2.3(a): simplicity and centre of the quantum torus are standard (McConnell–Pettit 1988); trace check
  in the checker.
