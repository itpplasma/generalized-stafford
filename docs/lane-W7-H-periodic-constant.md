# Periodic theta-difference modules are constant: all horizontal anchors of R_P

Wave-7 lane evidence (task W7-H-periodic-rank2), 1 November 2026. Independent
proof-audit (note sha256 11471d52...a15f): Theorem P PASS (Section 2: local orbit
invariants, unique Phi-stable reflexive lattice, Swan freeness; Section 3: bounded
supports) with repairs R1 (optional: replace Swan by the double dual over K[u1,u2]
and Seshadri/Quillen--Suslin), R2 (cite Bourbaki for reflexive-lattice facts), R3 (the
real eigencovectors with |lambda+| > 1 > |lambda-| exist: P' in GL_2(Z) without
root-of-unity eigenvalues has positive discriminant). Corollary Q PASS conditional on
the audited W6-H Theorem B and its inputs at PR-7 review level. No strong constancy
S ≅ W ⊗_K L1 is claimed. Related literature (Schäfke--Singer; Adamczewski--Dreyfus--
Hardouin--Wibmer) is a recollection; no novelty is claimed. Scripts (illustration
only): `research/lane_W7_H/`.

---

# Periodic difference modules over (L1, theta) are constant-torsion

Wave-7 worker note, task W7-H-periodic-rank2, mode DISCOVER, 1 November 2026. Packet P-C1.
No independent review. Conventions follow PLAN.md Section 1 and the W6-H note
(`wave6/H/horizontal-anchors.md`): right modules, products in the order written.

Setting (re-verified against L4 §2 and W3): K = F_p(mu1,mu2), C1 = K[u1^{±1},u2^{±1}],
L1 = Frac C1. theta(u^x) = mu^x u^x, and theta fixes K. alpha(mu^m u^x) = mu^{Pm} u^{Px},
with P ∈ GL_2(Z) hyperbolic (no eigenvalue is a root of unity), so alpha|K = sigma.
alpha and theta commute, and alpha fixes z. A_T = L1[z^{±1}; theta], with
ℓ z = z theta^{-1}(ℓ). C2 = K[z^{±1}]. S^{(n)} is S with the action s*a = s alpha^n(a).

## 0. Result

**Theorem P.** Let S be a right A_T-module with dim_{L1} S = r < ∞. Suppose S ≅ S^{(n0)}
as A_T-modules for some n0 ≠ 0. Then S has an L1-basis e_1..e_r such that the K-span W of
{e_i z^k : 1 ≤ i ≤ r, k ∈ Z} is finite-dimensional over K. In particular every e_i is
killed by a nonzero element of C2, so S satisfies (b').

Theorem P assumes neither simplicity of S nor the absence of a psi-stable line. It closes
the FIRST GAP of W6-H: every composition factor of A_T/τA_T is aperiodic, type (a), or
satisfies (b'). Corollary Q states the consequence for anchors.

**Corollary Q (conditional on W6-H Theorem B).** Let d = g0 τ with τ ∈ T be a horizontal
anchor of R_P. Then G(R/dR) holds, so S holds at d for all a ≠ 0 and all B. Indeed each
composition factor of A_T/τA_T is either aperiodic or, by Theorem P, satisfies (b'), and
W6-H Theorem B applies.

Throughout, Phi(s) := s z. Phi is a theta^{-1}-semilinear bijection:
Phi(sℓ) = Phi(s) theta^{-1}(ℓ). Fix an A_T-isomorphism psi: S → S^{(n0)}. Then
psi(sℓ) = psi(s) alpha'(ℓ) with alpha' := alpha^{n0}, and psi Phi = Phi psi, because
alpha fixes z. Phi is K-linear because theta fixes K. P' := P^{n0} is again hyperbolic.

## 1. Two support facts

(F1) Every theta-orbit of prime ideals of the UFD C1 is infinite. This is W6-H Lemma 4.1(i)
with m = 1. It uses only the multiplicative independence of mu1 and mu2.

(F2) No theta-orbit of primes has a finite alpha'-orbit. Suppose alpha'^k(π) ~ theta^j(π)
for some k ≥ 1 and a prime π, where ~ means "associate". Then supp alpha'^k(π) = P'^k supp π,
supp theta^j(π) = supp π, and associates differ by a unit c·u^v, whose effect on supports
is a translation. So P'^k supp π = supp π + v. Hence P'^k permutes the finite nonempty set
of nonzero differences of supp π (π is not a unit, so |supp π| ≥ 2). Then some power of P'
fixes a nonzero vector, which contradicts hyperbolicity. This is the mechanism of W6-H
Lemma 4.1(iii).

## 2. A canonical Phi- and psi-stable C1-lattice

For a height-one prime π of C1, O_π denotes the DVR C1_(π) ⊂ L1. A *π-lattice* is a
finitely generated O_π-submodule of S that spans S. Since theta^{-1}(O_π) = O_{theta^{-1}π},
Phi maps π-lattices to theta^{-1}π-lattices. Likewise, psi maps π-lattices to
alpha'π-lattices.

Let e be any L1-basis, Λ0 = eC1^r and A0 the matrix of Phi in e. Then
Phi((Λ0)_π) = e A0 O^r_{theta^{-1}π}. This equals (Λ0)_{theta^{-1}π} unless theta^{-1}π lies
in the finite set Bad = {ρ : A0 ∉ GL_r(O_ρ)}.

*Orbit test.* Let O = {π_j = theta^j π_0 : j ∈ Z} be a theta-orbit. Its primes are pairwise
distinct by (F1), and theta^{-1}π_j = π_{j-1}. Choose J such that π_j ∉ Bad for |j| ≥ J - 1.
Put L^+ = Phi^J((Λ0)_{π_J}) and L^- = Phi^{-J}((Λ0)_{π_{-J}}). Both are π_0-lattices. They
do not depend on J once J is large, and they do not change if Λ0 is replaced by another
lattice, because two lattices agree at almost all primes. Write inv(O) = 0 iff L^+ = L^-.
If O meets no bad prime, then inv(O) = 0.

*Lemma 2.1.* inv(O) = 0 for every orbit O.

*Proof.* psi(Λ0) is a lattice, and psi(Λ0)_{alpha'π} = psi((Λ0)_π). The orbit alpha'(O)
is {alpha'π_j}, in the same order, because alpha' theta = theta alpha'. Compute inv(alpha'O)
with psi(Λ0) and use psi Phi^{±J} = Phi^{±J} psi. This gives L'^± = psi(L^±). So
inv(alpha'O) = 0 iff inv(O) = 0. The set Z of orbits with inv ≠ 0 is therefore finite,
since it consists of orbits meeting Bad. It is also mapped into itself by alpha', which
acts injectively on orbits. So alpha' permutes Z. Any O ∈ Z then has alpha'^k O = O for
some k ≥ 1, which (F2) excludes. Hence Z = ∅. ∎

*Construction.* For each orbit O that meets Bad, set L_{π_j} := Phi^{-j}(L^+). Then
L_{π_j} = (Λ0)_{π_j} for |j| ≥ J, using L^+ = L^- for negative j. For every other prime,
set L_π := (Λ0)_π. Then Phi(L_π) = L_{theta^{-1}π} for every π. Define
Λ := {s ∈ S : s ∈ L_π for all π}.

*Lemma 2.2.* (i) Λ is a finitely generated C1-module with Λ_π = L_π for all π. It is
reflexive, hence projective of rank r, hence free (Swan). (ii) Phi(Λ) = Λ. (iii) Λ is the
only C1-lattice Λ' = ∩_π Λ'_π with Phi(Λ') = Λ'. (iv) psi(Λ) = Λ.

*Proof.* (i) The L_π differ from (Λ0)_π at finitely many π. So c L_π ⊆ (Λ0)_π ⊆ c^{-1}L_π
for some c ∈ C1 \ 0 and all π. Then Λ ⊆ ∩_π c^{-1}(Λ0)_π = c^{-1}Λ0, using C1 = ∩ O_π
(UFD). So Λ is finitely generated, because C1 is Noetherian.

For Λ_π ⊇ L_π, take s ∈ L_π and write s = λ/c'' with λ ∈ Λ0 and c'' ∈ C1. Let s0 be a
product of high powers of the finitely many primes π' ≠ π that divide c'' or where
L ≠ Λ0. Then s0 is a unit at π, and s s0 ∈ L_{π'} for every π'. So s ∈ Λ O_π.

Λ = ∩ Λ_π is reflexive. A reflexive module over the 2-dimensional regular ring C1 is
projective (Serre's S2 together with Auslander–Buchsbaum). Finitely generated projective
modules over the Laurent polynomial ring C1 = K[u1^{±1},u2^{±1}] are free (R. Swan,
Projective modules over Laurent polynomial rings, Trans. AMS 237 (1978); external premise,
hypotheses exactly met).

(ii) Phi(Λ) = {y : y ∈ Phi(L_π) for all π} = {y : y ∈ L_{theta^{-1}π} for all π} = Λ.

(iii) If Λ' is a second such lattice, the set D = {π : Λ'_π ≠ Λ_π} is finite. It is also
stable under theta^{±1}, because Phi transports both families. So D = ∅ by (F1).

(iv) psi(Λ) is again a reflexive C1-lattice, because alpha'(C1) = C1 and
psi(Λ)_{alpha'π} = psi(Λ_π). It is Phi-stable, since psi Phi = Phi psi. Now apply (iii). ∎

## 3. Bounded supports and the proof of Theorem P

Let e be a C1-basis of Λ. Write Phi(e) = eA and psi(e) = eB. Since Phi^{-1}(e) = e theta(A^{-1})
and psi^{-1}(e) = e alpha'^{-1}(B^{-1}), Lemma 2.2(ii) and (iv) give A, B ∈ GL_r(C1). For
k ∈ Z let A_k be the matrix of Phi^k, so Phi^k(e) = eA_k with A_k ∈ GL_r(C1) and
Phi^k(ec) = eA_k theta^{-k}(c).

Comparing psi Phi^k(e) = e B alpha'(A_k) with Phi^k psi(e) = e A_k theta^{-k}(B) gives

    (*)  B alpha'(A_k) = A_k theta^{-k}(B)   for all k ∈ Z.

*Determinant.* det A = c u^y because units of C1 are monomials. The determinant of (*) at
k = 1 gives sigma'(c) u^{P'y} = c u^y · theta^{-1}(det B)/det B. The last factor lies in
K^× because theta^{-1} rescales monomials. So P'y = y, hence y = 0, and det A ∈ K^×. Then
det A_k ∈ K^× for all k, as A_k is a product of theta-twists of A^{±1}.

*Widths.* For a matrix X over C1, let Σ(X) ⊂ Z^2 be the union of the supports of its
entries. Then Σ(XY) ⊆ Σ(X) + Σ(Y), Σ(theta^j X) = Σ(X), and Σ(alpha'X) = P'Σ(X). Let
ℓ_± be real left eigenvectors of P' with eigenvalues λ_±, where |λ_+| > 1 > |λ_-|. They
are linearly independent. Let w_±(Σ) = max ℓ_± - min ℓ_± on Σ. Then w_± is additive on
sumsets, monotone, and w_±(P'Σ) = |λ_±| w_±(Σ). Put c_± = w_±(Σ(B)) + w_±(Σ(B^{-1})).

Rewriting (*) as alpha'(A_k) = B^{-1} A_k theta^{-k}(B) gives P'Σ(A_k) ⊆ Σ(B^{-1}) + Σ(A_k) + Σ(B),
so |λ_+| w_+ ≤ w_+ + c_+ and w_+(Σ(A_k)) ≤ W_+ := c_+/(|λ_+| - 1). Rewriting (*) as
A_k = B alpha'(A_k) theta^{-k}(B^{-1}) gives Σ(A_k) ⊆ Σ(B) + P'Σ(A_k) + Σ(B^{-1}), so
w_-(Σ(A_k)) ≤ W_- := c_-/(1 - |λ_-|). Both bounds are uniform in k.

*Position.* det A_k is a nonzero constant, so the exponent 0 occurs in some product term
of the Leibniz expansion. Hence 0 = x_1 + ... + x_r with x_i ∈ Σ(A_k). With
m_± = min ℓ_± on Σ(A_k) this gives r m_± ≤ 0 ≤ r(m_± + w_±), so m_± ∈ [-W_±, 0]. Therefore

    Σ(A_k) ⊆ Ω := {x : |ℓ_+(x)| ≤ W_+, |ℓ_-(x)| ≤ W_-}   for all k ∈ Z.

Ω is bounded, so it contains finitely many lattice points.

*Proof of Theorem P.* e_i z^k = Phi^k(e_i) = Σ_j e_j (A_k)_{ji} lies in V_Ω := ⊕_j e_j·K[Ω ∩ Z^2],
a finite-dimensional K-space. So W = span_K{e_i z^k} ⊆ V_Ω is finite-dimensional. W is
stable under Phi^{±1} and under right multiplication by K, and K commutes with z. So W is a
C2-module of finite K-dimension, hence torsion: e_i·χ(z) = 0, where χ ≠ 0 is the
characteristic polynomial of Phi|W. ∎

*Proof of Corollary Q.* W6-H Theorem B. Every composition factor of A_T/τA_T is
finite-dimensional over L1 and is either aperiodic (a) or periodic. A periodic factor
satisfies (b') by Theorem P. ∎

## 4. Remarks

- Theorem P supersedes W6-H Proposition F, and the periodic half of W6-H Theorem C, which
  is the case r = 1. It does not use W5 Theorem 1.3, W5 Lemma 1.2, PR-7, Lemma D or W5
  Theorem 3.1. Its inputs are (F1) and (F2), which are elementary support facts, and the
  external premise of Swan's theorem together with the standard fact that reflexive
  modules over a 2-dimensional regular ring are projective.
- The mechanism is the following. Periodicity together with hyperbolicity forces trivial
  local invariants at every height-one prime of the torus (Section 2), and bounded
  supports at infinity in both hyperbolic directions (Section 3). Geometrically, the
  Phi-orbit of e_i consists of global sections of a theta-equivariant vector bundle on a
  complete toric surface, a finite-dimensional K-space.
- Sanity script (illustration, not a proof): `check_periodic_support.py`. It verifies (*)
  and Σ(A_k) ⊆ Ω exactly for a gauge transform of a constant module (k ≤ 6). It also shows
  linear support growth for the non-constant A = [[0,1],[1,u1]], which by Theorem P cannot
  be periodic. Run it with `python3 -I check_periodic_support.py`. It uses QQ(mu) as a
  characteristic-0 stand-in.

## 5. Non-claims

- Corollary Q is only as strong as W6-H Theorems A and B, Lemmas 3.1–3.3 and their inputs
  (W3 Theorem 4 via W3 Lemma 3 at PR-7 review level, and L1b 1.1). Those are under review.
- Case (P), non-horizontal non-segment anchors, and the general S in R_P are not claimed.
- No explicit (H, U, V) certificate is given.
- No novelty is claimed. The argument parallels known "consistent systems are constant"
  results for pairs of independent difference operators (Schäfke–Singer, and
  Adamczewski–Dreyfus–Hardouin–Wibmer). None of these is used, and their applicability
  here was not verified.
