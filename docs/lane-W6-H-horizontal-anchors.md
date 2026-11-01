# Horizontal anchors of R_P: finite-length transfer and the rank-one classification

Wave-6 lane evidence (task W6-H-horizontal), 1 November 2026. Independent proof-audit
(note sha256 d07bedee...a5ce): Theorem A (finite-length transfer), Lemmas 3.1-3.2,
Theorem B, Lemma 4.1 / Theorem C, Corollary D (including every g0(c0+c1z) and the
dichotomy, which is not exclusive) and Proposition F PASS at PR-7 review level.
Repairs: Lemma 3.3 needs Y finitely generated over T (automatic for the Y_j of
Theorem B). **Proposition E is FALSE as stated** (first bad step: N_c is not stable
under z; N_c z = N_{c'} with c' = c c0/sigma^{-1}(c0)): the failure of (B') holds only
for constants c0 in F_p^x (e.g. d = z-1, where S holds by W3 Corollary 5); for c0 = 1+mu1
the module A/(z-c0)A is simple and (B') holds. Theorem 3.1 of the window note cannot
reach EVERY horizontal anchor (it does reach those with simple M). Remark 5.2 and its
Section 0 restatement are heuristic.

---

# Horizontal anchors of R_P: finite-length transfer, induced filtrations, rank-one classification

Wave-6 worker note, task W6-H-horizontal, mode DISCOVER, 1 November 2026. Packet P-C1.
No independent review. Conventions as in PLAN.md Section 1: right modules, products in
the order written. G(X) means that for every x in X and every t != 0 there is h in X
with X = (x+ht)R.

Notation follows W3 (`docs/lane-W3-A-two-charts.md`) and L4. K = F_p(mu1,mu2).
T = ⊕_l C1 z^l = C1[z^{±1}; theta], where C1 = K[u^{±1}] and theta(u^x) = mu^x u^x.
R = R_P = ⊕_n w^n T = ⊕_n T w^n, and alpha = conjugation by w. alpha fixes z, acts on C1 by
u^x ↦ u^{Px} and on K by sigma, and commutes with theta. C2 = K[z^{±1}].
L1 = Frac C1 = K(u1,u2). A = R_{C1} = L1 * <z,w>. A_T = T_{C1} = L1[z^{±1}; theta], so
A = ⊕_n A_T w^n and w^n a = alpha^n(a) w^n. K is central in A_T, because theta fixes K
and L1 is commutative.

## 0. Results

The inputs are W3 Theorem 4 (two-chart torsion splitting, audit PASS), W3 Lemma 2
(comaximality, PASS), L1b 1.1 (extension closure, re-verified there) and the
equivalence G(R/dR) <=> (S at d for all a != 0 and all B) of W3 Proposition 6 (PASS).
Nothing else is used: no PR-7 genericity polynomial, no W4 §3 Q2, no Lemma D, and no
W5 Theorem 3.1.

**Theorem A (finite-length transfer).** Let D be a finitely generated Goldie-torsion
right R_P-module such that the A-module D_{C1} = D ⊗_R A has finite length. Then G(D).
The same holds with C1 replaced by C2 (finite length of D_{C2} over R_{C2}).

**Theorem B (horizontal anchors).** Let d be regular with Gamma'-support in a coset
g0<z>. Then d = g0 τ with τ ∈ T. Put V = A_T/τA_T, a finite-dimensional L1-space.
Suppose every composition factor S of the A_T-module V is either

 (a) *aperiodic*: S^{(n)} is not isomorphic to S for all n != 0, where S^{(n)} is S
     with the action s*a = s alpha^n(a); or
 (b') *constant-torsion*: some nonzero s ∈ S is killed by a nonzero element of C2.

Then G(R/dR) holds, and hence S holds at d for every a != 0 and every B.

**Theorem C (rank one).** Every composition factor S with dim_{L1} S = 1 satisfies (a)
or (b'). More precisely, let S = e L1 with e z = e lambda, and let
B = {theta^{-1}(g)/g : g ∈ L1^×}. If S is periodic, then lambda ∈ K^× · B. If
lambda ∈ K^× · B, then S satisfies (b') with a vector killed by z - k, k ∈ K^×. (The
converse "lambda ∈ K^×B ⇒ periodic" is false in general and is not claimed:
sigma^{-n}(k)/k need not lie in B ∩ K^× ⊆ <mu1,mu2>.)

**Corollary D.** S holds in R_P (all a, B) at every horizontal anchor d = g0 τ such
that every composition factor of A_T/τA_T is one-dimensional or aperiodic. This
includes every horizontal anchor of z-length at most 1 (d = g0(c0 + c1 z), c_i ∈ C1).
It also includes every τ that factors in A_T into z-linear factors, and every
c0 + c1 z + c2 z^2 except when A_T/τA_T is an irreducible, periodic rank-2 module
without a constant-torsion vector. For d = c0 + c1 z there is an explicit dichotomy:
either A/dA is simple, or -c0/c1 ∈ K^× B and R/dR is chart-filtered.

**Proposition E (method obstruction).** Property (B') of W5 Theorem 3.1 FAILS for
M = A/(z-c)A, c ∈ K^×, although S holds at d = z - c (d ∈ C2, W3 Corollary 5). So (B')
is not necessary for S. More generally, every periodic factor gives K-families of
proper submodules (Remark 5.2). Hence Theorem 3.1 as stated cannot reach the
horizontal case, and the weakening proposed in the task ("bad set in a proper closed
subvariety") is not needed for the cases settled here.

**Proposition F (partial periodic higher rank).** Let S be periodic, with an
A_T-isomorphism psi: S -> S^{(n0)}, n0 != 0. If (S, psi) has a psi-stable L1-line, then
S satisfies (b').

The residue is stated in Section 6.

## 1. Two facts from W3 and L1b

**Fact 1 (C2-generation; the proof of W3 Theorem 4).** Let X be a finitely generated
Goldie-torsion R_P-module, x ∈ X and t != 0. Then there is h ∈ X with
X_{C2} = (x+ht)R_{C2}.

*Source.* This is the first half of the proof of W3 Theorem 4, read verbatim. Take
generators x_1..x_n and z_0 = x. Common regular annihilators b_i exist (Goldie). W3
Lemma 3 for chart C2 at anchor b_i with tail t and offset 0 gives H_i, and then
z_i = z_{i-1} + x_i H_i t with x_i, z_{i-1} ∈ z_i R_{C2}. That half never uses the
C1-torsion hypothesis, which enters only in the last two sentences of the proof. ∎

**Fact 2.** G holds for every finitely generated Goldie-torsion module that is
C1-torsion or C2-torsion (W3 Theorem 4). A finitely generated module that is both
C1-torsion and C2-torsion is zero (W3 Lemma 2: xi = xi(c1R + c2R) = 0). G is closed
under extensions of Goldie-torsion modules (L1b 1.1).

## 2. Theorem A

*Proof.* Induct on the length ℓ of D_{C1}.

ℓ = 0: D is C1-torsion (D is finitely generated and D_{C1} = 0). Apply Fact 2.

ℓ >= 1: Let D' be the C1-torsion submodule. It is a submodule because C1 is right Ore
in R (W3 §1), it is finitely generated (R is Noetherian), and G(D') holds by Fact 2.
Put D'' = D/D'. It is C1-torsion-free, and D''_{C1} = D_{C1} by exactness of
localization. By extension closure it suffices to prove G(D'').

Choose a simple A-submodule S0 ⊆ D''_{C1}, and let Y = {y ∈ D'' : y/1 ∈ S0}. Then
Y_{C1} = S0: if s ∈ S0, write s = (y/1)c^{-1} with y ∈ D'' and c ∈ C1 \ {0}; then
y/1 = sc ∈ S0, so y ∈ Y. By exactness, (D''/Y)_{C1} = D''_{C1}/S0 has length ℓ - 1, and
G(D''/Y) holds by induction. It remains to show G(Y), i.e. the case of a
C1-torsion-free module Y with Y_{C1} simple.

Fix x ∈ Y and t != 0. Fact 1 gives h with Y_{C2} = (x+ht)R_{C2}.
- If x + ht = 0, then Y_{C2} = 0, so Y is C2-torsion and G(Y) holds by Fact 2.
- If x + ht != 0, then (x+ht)/1 != 0 in Y_{C1}, because Y is C1-torsion-free. Its
  A-submodule is then all of Y_{C1}, by simplicity. So Q = Y/(x+ht)R satisfies
  Q_{C1} = 0 and Q_{C2} = 0. Q is finitely generated, so it is C1-torsion and
  C2-torsion, hence Q = 0 by Fact 2. So Y = (x+ht)R.

Both cases give G(Y). Extension closure gives G(D''), and then G(D).

The C2 version is the same proof with the charts exchanged: Theorem 4 and Lemma 2 are
symmetric, and Fact 1 holds for chart C1 by W3 Lemma 3 for C1. ∎

*Remark 2.1.* For D = R/dR with A/dA simple, Theorem A reproves W5 Corollary 4.2 (e.g.
d = 1+u1+z) without W5 Theorem 3.1. It therefore avoids PR-7 genericity, W4 §3 and
Lemma D. The dichotomy "x+ht = 0 or x+ht generates" replaces every Zariski argument.

## 3. Horizontal anchors: the induced filtration

Let d = g0 τ as in Theorem B. The supports are written as d = Σ c_g g with g ∈ g0<z>,
and c g0 z^l = g0 (g0^{-1} c g0) z^l with g0^{-1} c g0 ∈ C1. Left multiplication by
g0^{-1} is an isomorphism R/dR ≅ R/τR, so we may assume d = τ ∈ T.

**Lemma 3.1 (induced filtration).** Let 0 = V_0 ⊂ ... ⊂ V_m = V be a composition series
of the A_T-module V = A_T/τA_T. (It exists because V is finite-dimensional over L1;
the dimension is the z-length of τ, by Lemma 2.1 of W5 with gamma2 = z.) Put
X_j = {x ∈ T/τT : x/1 ∈ V_j} and D_j = X_j ⊗_T R. Then:
0 ⊆ D_0 ⊆ ... ⊆ D_m = R/τR is a filtration by R-submodules; D_0 is C1-torsion; and for
j >= 1 the factor F_j = Y_j ⊗_T R, with Y_j = X_j/X_{j-1}, has
(F_j)_{C1} ≅ S_j ⊗_{A_T} A, where S_j = V_j/V_{j-1}. Moreover Y_j embeds in S_j as a
T-submodule with Y_j L1 = S_j.

*Proof.* R = ⊕_n T w^n is free as a left T-module, so - ⊗_T R is exact. Also
(T/τT) ⊗_T R = R/τR. X_0 is the C1-torsion submodule of T/τT, and it is finitely
generated. Its generators x_k satisfy x_k c_k = 0, so the generators x_k ⊗ 1 of D_0 are
C1-torsion, and D_0 is C1-torsion (Ore). As in Section 2, (X_j)_{C1} = V_j, so
(Y_j)_{C1} = S_j. Further, (Y ⊗_T R) ⊗_R A = Y ⊗_T A = (Y ⊗_T A_T) ⊗_{A_T} A
= Y_{C1} ⊗_{A_T} A. Y_j is C1-torsion-free, because X_{j-1} is saturated: if x c ∈ X_{j-1}
with c ≠ 0, then x/1 ∈ V_{j-1}. So Y_j embeds in (Y_j)_{C1} = S_j and spans it. ∎

**Lemma 3.2 (aperiodic ⇒ simple induced module).** If S is a simple A_T-module
satisfying (a), then S ⊗_{A_T} A is a simple A-module.

*Proof.* A = ⊕_n A_T w^n is free as a left A_T-module. So M := S ⊗_{A_T} A = ⊕_n S ⊗ w^n,
and (s⊗w^n)a = s alpha^n(a) ⊗ w^n. Each summand is therefore an A_T-submodule
isomorphic to S^{(n)}. Twisting is an autoequivalence with (S^{(n)})^{(m)} = S^{(n+m)}.
An isomorphism S^{(n)} -> S^{(m)} is also an isomorphism S^{(n-m)} -> S (substitute
alpha^{-m}(a) for a). By (a), the S^{(n)} are pairwise non-isomorphic simple modules.

Let N ≠ 0 be an A-submodule. As an A_T-submodule of a semisimple module, N is the sum
of its simple submodules. By Schur, the image of any map S^{(n)} -> M lies in the
summand S ⊗ w^n, so a simple submodule of type n equals that summand. Hence
N = ⊕_{n∈I} S⊗w^n with I ≠ ∅. Since N w^{±1} ⊆ N and (S⊗w^n)w = S⊗w^{n+1}, we get I = Z,
so N = M. ∎

**Lemma 3.3 (constant torsion ⇒ chart-filtered).** Let Y ⊆ S be a T-submodule with
Y L1 = S, where S is a simple A_T-module satisfying (b'). Then Y ⊗_T R has a
filtration whose factors are a C2-torsion module and a C1-torsion module. In
particular G(Y ⊗_T R) holds.

*Proof.* Let s ≠ 0 with s q = 0, q ∈ C2 \ {0}. Then W := s K[z^{±1}] is
finite-dimensional over K, of dimension at most the z-width of q. For x ∈ Z^2,
u^x z^l = z^l theta^{-l}(u^x) = z^l mu^{-lx} u^x. Since K commutes with z and with u^x,
we get s u^x z^l = (s z^l mu^{-lx}) u^x ∈ W u^x, so s u^x K[z^{±1}] ⊆ W u^x is
finite-dimensional over K. A K[z^{±1}]-module of finite K-dimension is torsion. Hence
s u^x is C2-torsion, and so is every s f with f = Σ f_x u^x ∈ C1 (sum of torsion
elements over a commutative domain; f_x ∈ K commutes with z).

Since Y L1 = S, there is f ∈ C1 \ {0} with s f ∈ Y (clear a common denominator). Then
ξ := s f is a nonzero element of Y killed by some q' ∈ C2 \ {0}. So ξT is a quotient
of T/q'T, and ξT ⊗_T R ⊆ Y ⊗_T R (exactness) is a quotient of R/q'R, which is
C2-torsion (W3 Corollary 5(i)). Also (Y/ξT)_{C1} = S/ξA_T = 0 because S is simple, so
Y/ξT is C1-torsion, and (Y/ξT) ⊗_T R is C1-torsion (generators as in 3.1). W3
Theorem 4 then gives G. ∎

*Proof of Theorem B.* Use Lemma 3.1. D_0 is C1-torsion, so G(D_0) holds by Fact 2. For
j >= 1 with S_j of type (a), (F_j)_{C1} is simple (Lemma 3.2) and Theorem A applies.
For S_j of type (b'), Lemma 3.3 applies to Y_j ⊆ S_j. All F_j are finitely generated
Goldie-torsion, being subquotients of R/dR. Extension closure up the filtration gives
G(R/dR), and S at d follows from W3 Proposition 6 (b) => (a). ∎

## 4. Rank one, and periodic modules with a stable line

For a rank-one S = eL1, e z = e lambda, we have e ℓ z = e z theta^{-1}(ℓ)
= e lambda theta^{-1}(ℓ). The change of basis e' = eg gives
e' z = e' lambda theta^{-1}(g)/g. So the isomorphism classes are L1^×/B, where
B = {theta^{-1}(g)/g}. In S^{(n)} the same e satisfies e*z = e z = e lambda
= e * alpha^{-n}(lambda), so S^{(n)} has class alpha^{-n}(lambda) B.

**Lemma 4.1 (divisor bookkeeping).** Let theta' = theta^m with m ≠ 0, and
B_m = {theta'^{-1}(g)/g}. Normalize each prime (irreducible non-unit) pi of the UFD
K[u^{±1}] so that the lex-least exponent in supp(pi) is 0 with coefficient 1. Then:
(i) theta' maps normalized primes to normalized primes, and every theta'-orbit of
    prime classes is infinite.
(ii) The units of K[u^{±1}] that lie in B_m are contained in <mu1,mu2> ⊆ K^×.
(iii) If alpha^{N}(lambda)/lambda ∈ B_m for some N ≠ 0, then lambda ∈ K^× B_m.

*Proof.* (i) theta'(Σ pi_x u^x) = Σ mu^{mx} pi_x u^x has the same support and the same
lex-least coefficient 1, so normalization is preserved. Suppose theta'^j(pi) ~ pi with
j ≠ 0. The supports agree up to translation, hence agree exactly, so
mu^{jm x} pi_x = c pi_x for all x ∈ supp pi. Then mu^{jm(x-x')} = 1, and since mu1, mu2
are multiplicatively independent, x = x'. So pi is a monomial, a contradiction.

(ii) Write g = k u^x Π pi^{a_pi} with normalized pi. Then
theta'^{-1}(g)/g = mu^{-mx} Π (theta'^{-1}pi / pi)^{a_pi}, and by (i) the product is a
ratio of normalized primes. It is a unit only if its divisor vanishes, and a product of
normalized primes with zero divisor equals 1. So the unit is mu^{-mx}.

(iii) Put gamma = alpha^N. Gamma is a ring automorphism of K[u^{±1}] commuting with
theta', so it permutes theta'-orbits O of prime classes. Let s_O(f) = Σ_{pi∈O} ord_pi(f)
(orbit sum). Coboundaries have s_O = 0, since theta' permutes O. The hypothesis then
gives s_{gamma^{-1}O}(lambda) = s_O(lambda), so O ↦ s_O(lambda) is finitely supported
and gamma-invariant. If s_O(lambda) ≠ 0, the gamma-orbit of O is finite, so
gamma^k(pi) ~ theta'^j(pi) for some k ≥ 1 and j. Comparing supports gives
M' supp(pi) = supp(pi) + v with M' = P^{Nk}. So M' permutes the finite set of nonzero
differences x - x' (which is nonempty, since pi is not a monomial), and some power of
M' fixes a nonzero vector. But P is hyperbolic, so P^r has no eigenvalue 1 for r ≠ 0.
This is a contradiction, so all s_O(lambda) = 0.

On each infinite orbit {theta'^j pi_0}, a finitely supported divisor Σ e_j [theta'^j pi_0]
with Σ e_j = 0 equals div(theta'^{-1}(g)/g) for g = Π (theta'^j pi_0)^{a_j},
a_j = Σ_{i<j} e_i (a finite product). So lambda = k u^v b with b ∈ B_m (exactly, by
normalization). Since alpha^N(B_m) = B_m (alpha commutes with theta), the hypothesis
gives σ^N(k)/k · u^{(P^N - I)v} ∈ B_m. By (ii) this forces (P^N - I)v = 0, so v = 0.
Hence lambda ∈ K^× B_m. ∎

*Proof of Theorem C.* If S is periodic, alpha^{-n0}(lambda)/lambda ∈ B for some n0 ≠ 0,
and Lemma 4.1 (m = 1, N = -n0) gives lambda = k b, b = theta^{-1}(g)/g. Then e' = e g^{-1}
satisfies e' z = e' k, i.e. e'(z - k) = 0, so (b') holds. The same computation
shows that lambda ∈ K^× B alone already gives (b'). So every rank-one S is aperiodic
(type (a)) or satisfies (b'). ∎

*Proof of Corollary D.* Theorems B and C. For d = c0 + c1 z with c0 c1 ≠ 0, V is
spanned by e = class(c1), with e z = e lambda, lambda = -c0/c1 (from
class(c1 z) = -class(c0)). If lambda ∉ K^× B, then S = V is aperiodic, so A/dA is simple
(Lemma 3.2). Otherwise V satisfies (b') and R/dR is chart-filtered (Lemmas 3.1, 3.3).
If c0 c1 = 0, d is a unit times an element of C1, which is chart-covered. ∎
(Example: d = 1+u1+z has lambda = -(1+u1). The orbit sum of the prime 1+u1 is 1, so
lambda ∉ K^×B and A/dA is simple, in agreement with W5 4.2.)

*Proof of Proposition F.* psi is alpha^{n0}-semilinear over L1 and bijective, and
L1^{alpha^{n0}} = F_p by W5 Lemma 1.2 (gamma = w^{n0}, b = n0 ≠ 0). By W5 Theorem 1.3,
(S, psi) has finitely many psi-stable lines. psi commutes with Phi_z (right
multiplication by z) because alpha fixes z. If psi(v) = vc, then
psi(vz) = vcz = (vz)theta^{-1}(c), so Phi_z permutes the psi-stable lines. Hence
v z^m = v lambda for some m ≥ 1 and some stable line vL1. Comparing
psi(v z^m) = vcz^m = v lambda theta^{-m}(c) with psi(v lambda) = v c alpha^{n0}(lambda)
gives alpha^{n0}(lambda)/lambda = theta^{-m}(c)/c ∈ B_m. Lemma 4.1(iii) gives
lambda = k theta^{-m}(g)/g. Then v' = v g^{-1} satisfies v' z^m = v' k. So v' is killed
by z^m - k ∈ C2 \ {0}, which is (b'). ∎

(Proposition F uses W5 Theorem 1.3 and Lemma 1.2, which are recorded in the ledger
under PR-28/PR-29 at review level MR. Theorems A, B, C and Corollary D do not use
them.)

## 5. Why (B') cannot be the route for (H)

**Proposition E.** Let c0 ∈ K^× and M = A/(z-c0)A. Then (B') fails for M.

*Proof.* By W5 Lemma 2.1 with gamma2 = z and gamma1 = w, M = 1̄·Bw with
Bw := L1[w^{±1}; alpha] acting freely: M ≅ Bw as a right Bw-module. Right multiplication
by z is 1̄ b z = 1̄ c0 theta^{-1}(b), where theta acts on coefficients and fixes w. For
c ∈ K^× put y_c = 1̄ w - 1̄ c, which lies in Xi = (1̄ K + 1̄ w K). Let N_c = 1̄(w-c)Bw.
Because theta^{-1}(w-c) = w-c, N_c is stable under z^{±1}. Since A = Σ_l Bw z^l, N_c is
the A-submodule generated by y_c. It is proper, since w - c is not a unit of Bw (units
are monomials). Suppose N_c = N_{c'}. Then w - c' = (w-c)e with e ∈ L1^×. But
(w-c)e = alpha(e) w - ce, so alpha(e) = 1, e = 1 and c = c'. So infinitely many
distinct proper submodules are generated by elements of the 2-dimensional K-space Xi,
and (B') fails. ∎

Since d = z - c0 ∈ C2, S holds at d (W3 Corollary 5). So (B') is not necessary for S.

*Remark 5.2.* The same happens at every periodic simple factor S. Right
multiplication by k ∈ K is A_T-linear on S (K is central in A_T), so
E = End_{A_T}(S) ⊇ K. An isomorphism psi: S ≅ S^{(n0)} yields endomorphisms of
M = S ⊗ A that shift w-degree by n0. The lattice of A-submodules of the isotypic part
then contains the right ideals (t - c) of a skew Laurent ring over E ⊇ K, a K-family.
(This remark is heuristic; Proposition E is the proved instance.) The present note
does not use (B') at all.

## 6. Residue (first gap) and what is not covered

FIRST GAP for (H): G(Y ⊗_T R) where Y ⊆ S is a T-lattice in a simple A_T-module S of
L1-rank ≥ 2 that is periodic (S ≅ S^{(n0)}, n0 ≠ 0), has no psi-stable line for any
isomorphism psi: S → S^{(n0)} (any n0), and has no nonzero C2-torsion vector. The
unsupported implication is "periodic ⇒ constant-torsion (b')" in rank ≥ 2. It holds in
rank 1 (Theorem C) and whenever (S, psi) has a stable line (Proposition F). I neither
know an example of such an S nor have a proof that none exists. A natural route: for a
minimal psi-stable subspace W, some Phi_z^m fixes W (finitely many psi-stable
subspaces); then End_psi(W) is a finite field (a division algebra finite over F_p), and
one would try to show that Phi_z^m acts on W through a finite group after a finite
extension of constants. This route is not carried out.

Horizontal anchors whose composition factors are all one-dimensional or aperiodic are
fully covered. This includes the whole family c0 + c1 z of the task.

## 7. Non-claims

- S is not proved for all horizontal anchors (see §6), nor for case (P).
- Theorem A depends on W3 Lemma 3 through W3 Theorem 4 (PR-7 self-audit level, as
  recorded for PR-26). It does not depend on W5 Theorem 3.1, the Q2 parametrization of
  W4 §3, or Lemma D.
- No explicit certificate (H, U, V) is computed. H is existential (Fact 1).
- No novelty claim. The induced-module and Schur arguments are standard.
  Lemma 4.1 is the divisor / Newton-support argument of W5 4.2 and Lemma 1.2,
  generalized.
