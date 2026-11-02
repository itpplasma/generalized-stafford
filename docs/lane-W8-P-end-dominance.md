# End dominance, an infinite-length chart and C2-isogenies in R_P

Wave-8 lane evidence (task W8-P-finish-RP), 1-2 November 2026. Independent
proof-audit (note sha256 baa04eea...05eb): M1, M2, FL, Proposition C, Lemma I and
Corollary C' PASS with repairs: (i) M1's final spanning bound is |x| <= D^2 (not D);
(ii) FL's base change to mu^{1/q}, z^{1/q} is justified by R'_{C2} ≅ R_{C2} ⊗_{L2} L2'
as left R_{C2}-modules (free, exact), with the W7-P2 lemmas carrying over and q = r!
making s an integer; (iii) for non-unit ends with r = 1 the needed hypothesis is
'in_v(b_0) a monomial and v(b_0) != 0', NOT end dominance. Lemma I: G passes from
D/tau2(D) to D by W3 Theorem 4 plus extension closure, and psi is R-linear because
r = m + c w lies in R_P. Checker: `python3 -I research/lane_W8_P_check.py` (10 checks;
identities only).

---

# Case (P) of R_P in chart C2: torsion Phi-modules, end-dominant anchors, and a finite-length counterexample

Wave-8 worker note, task W8-P-finish-RP, mode DISCOVER, 1 November 2026. No independent review.
Notation and conventions: docs/lane-W7-P2-chart-C2-simple.md (audited; repairs R1, R2 respected),
W3, W6-H. K = F_p(mu1,mu2), L2 = K(z), B = L2*Z^2 = ⊕_x u^x L2, R_{C2} = ⊕_n w^n B,
f u^y = u^y tau_y(f), f w = w sigma^{-1}(f), b w = w alpha^{-1}(b) (alpha^{-1}(u^x f) = u^{P^{-1}x} sigma^{-1}(f)).
P hyperbolic. For an anchor d = Σ c_{l,n} z^l w^n (c in C1) we have the EXACT identity
d = Σ_{n=0}^{r} w^n b_n in R_{C2}, b_n = Σ_l alpha^{-n}(c_{l,n}) z^l ∈ T ⊂ B (alpha fixes z).
"Unit ends": b_0, b_r ∈ B^× (= {u^x f : f ∈ L2^×}). Then dR_{C2} = d̃R_{C2} with the right associate
d̃ = d b_r^{-1} = Σ w^n b̃_n, b̃_n = b_n b_r^{-1}, b̃_r = 1 (exact equality, no left unit; cf. repair R1),
and M_2 := (R/dR)_{C2} = ⊕_{j<r} e w^j B is free (Phi := right multiplication by w).

## 0. Results

* **Theorem M1 (torsion Phi-modules are finite-dimensional).** Let X be a finitely generated
  B-torsion right B-module and Phi: X → X an additive bijection with Phi(xb) = Phi(x)β(b), where β is
  a ring automorphism of B with β(B_x) = B_{P^{-1}x}. Then dim_{L2} X < ∞. (T1 of W7-P2 is X = B/J.)
* **Corollary M2.** If d has unit ends, every strictly descending chain of R_{C2}-submodules of M_2
  has at most r steps that drop B-rank; every other step has a nonzero finite-dimensional factor.
  So Kdim M_2 ≤ 1, and M_2 has length ≤ r as soon as M_2 has no nonzero finite-dimensional subquotient.
* **Theorem FL (end dominance).** Let d have unit ends. Let v be v_∞ = -deg_z or v_0 = ord_0
  (extended to B by v(Σ u^x f_x) = min_x v(f_x)). Suppose that for v_∞ or for v_0 one end is the strict
  unique minimum: v(b_0) < v(b_n) for all 1 ≤ n ≤ r, or v(b_r) < v(b_n) for all 0 ≤ n < r. Then M_2 has
  no nonzero finite-dimensional subquotient, so length(M_2) ≤ r, G(R/dR) holds (W6-H Theorem A, C2
  version) and S holds at d for all a ≠ 0 and all B (W3 Proposition 6).
  In R_P terms: deg b_n = max{l : c_{l,n} ≠ 0}, ord b_n = min{l : c_{l,n} ≠ 0}; the condition says
  that the largest (or the smallest) z-exponent of NP(d) is attained only in the bottom row n = 0, or
  only in the top row n = r. For r = 1 this is exactly class 𝒮 (T4 of W7-P2 is the case r = 1).
  Examples with r ≥ 2: z^2 + w + w^2 (deg of rows 2,0,0) and 1 + w + z w^2 (deg 0,0,1) are covered;
  1 + z + z w + w^2 (deg 1,1,0; ord 0,1,0) is not.
* **Proposition C (finite length of M_2 is FALSE in case (P)).** Let λ ∈ K \ F_p, g = 1 + λz and
  d_λ = sigma^{-1}(g) + sigma(g) w. Then d_λ has a 2-dimensional Newton polygon (unit square), unit ends,
  w-length 1, and M_2 has infinitely many pairwise non-isomorphic one-dimensional quotients, hence
  infinite length. So the finite-length route cannot settle all unit-end anchors, not even for r = 1.
* **Lemma I (C2-isogeny transfer).** Let D be finitely generated Goldie-torsion, τ2(D) its C2-torsion
  submodule, D' with G(D'), and ψ: D' → D/τ2(D) an R-map with ψ_{C2} surjective. Then G(D).
* **Corollary C'.** S holds at d_λ for all a ≠ 0 and all B (explicit ψ from R/(w+1)R, W4 Theorem W).
* **Residue (Section 6).** (R1) unit ends without end dominance at both ∞ and 0 (this contains the
  degree-balanced r = 1 anchors outside the isogeny family); (R2) non-unit w-ends. For (R2) with r = 1
  the exact missing implication is stated (M1 for an injective but non-surjective Phi).

The final theorem "S at every regular anchor of R_P" is NOT achieved.

## 1. Proof of Theorem M1

*Completions.* For a unit vector η ∈ S^1 let B̂_η be the set of formal sums Σ_x u^x f_x (f_x ∈ L2) whose
support meets every half-plane {η·x < k} in a finite set. It is a ring containing B: in a product,
(u^x f)(u^y g) = u^{x+y} tau_y(f) g, and for fixed x+y the pairs with both factors in the supports are
finitely many because η·x, η·y are bounded below. If f ∈ B has a monomial η-initial form u^a c
(all other support points y satisfy η·(y-a) ≥ δ > 0), then f = u^a c(1+ε) with ε ∈ B supported in
{η·y ≥ δ}, and Σ_k (-ε)^k converges in B̂_η, so f is a unit of B̂_η. For irrational η every f ≠ 0 has a
monomial initial form; for rational η this fails only if η is the inner normal of an
edge of NP(f) (a finite set E_f).

Put X̂_η := X ⊗_B B̂_η. If X = B/fB then X̂_η = B̂_η/fB̂_η = 0 for η ∉ E_f. A finitely generated torsion X
(generators x_i, x_i f_i = 0, f_i ≠ 0) is a quotient of ⊕ B/f_iB, so by right exactness of ⊗,
Z(X) := {η : X̂_η ≠ 0} ⊆ ∪ E_{f_i} is a finite set of rational directions.

*Invariance.* β maps degree x to P^{-1}x, and η·x = (P^Tη)·(P^{-1}x), so β extends termwise to a ring
isomorphism β̂: B̂_η → B̂_{P^Tη}. The map x⊗s ↦ Phi(x)⊗β̂(s) is well defined
(Phi(xb)⊗β̂(s) = Phi(x)⊗β(b)β̂(s)) and has the inverse built from Phi^{-1}, β̂^{-1}. Hence
X̂_η ≅ X̂_{P^Tη} and Z(X) is a finite P^T-stable set of rational directions. Then P^{kT}η = cη for some
k ≥ 1 and primitive integral η; c is a positive integer whose inverse is an integer, so c = 1 and P^k
has eigenvalue 1, contradicting hyperbolicity. So X̂_η = 0 for every η ∈ S^1.

*Reduction.* Present X = B^m/N with generators e_i. X̂_η = 0 gives e_i = Σ_j n_j s_j (n_j ∈ N,
s_j ∈ B̂_η). Truncating s_j at η-level K (finitely many terms below K) gives g_i := Σ_j n_j s_j^{<K} ∈ N
with g_i = e_i + h_i, h_i ∈ B^m supported in {η·y ≥ 1} for K large. The finitely many support points
keep η'·y > 1/2 for η' in an open arc U_η. Compactness yields finitely many such families and
D := max |y| over all their h-supports. Let ξ ∈ B^m and let (i, x) be a term of ξ of maximal norm
|x| = ρ > D^2. Take η' = -x/ρ and a family with η' ∈ U. Then ξ - g_i u^x c (c the coefficient) removes
the term and adds terms at x+y with |x+y|^2 = ρ^2 - 2ρ η'·y + |y|^2 < ρ^2 - ρ + D^2 < ρ^2. Induction on
the finite multiset of squared norms shows that X is spanned over L2 by the images of e_i u^x,
|x| ≤ D. ∎

*Corollary M2.* For submodules N_1 ⊊ N_0 of M_2 ≅ B^r of equal B-rank (rank over the Ore division ring
Frac B), N_0/N_1 is finitely generated over B (B Noetherian), B-torsion, and Phi-stable with Phi
bijective (R_{C2}-submodules are w^{±1}-stable), with β = alpha^{-1}. M1 gives dim N_0/N_1 < ∞. ∎

## 2. Lattices (reused from W7-P2) and base change

From W7-P2 (audited): Lemma 2 (every one-dimensional R_{C2}-module has deg ρ = ord_0 ρ = 0) and
Lemma 3 (every finite-dimensional R_{C2}-module has a U-stable O-lattice, O = O_∞ or O_0; t = z^{-1}
resp. z). B_O := ⊕ u^x O = {v ≥ 0} is a Noetherian ring (iterated skew Laurent over O), v is a valuation
on B (gr_v B is a twisted group algebra of Z^3 over K, a domain), alpha^{±1} preserve v, B_O t^k = t^k B_O,
and β' B_O ⊆ B_O t^{v(β')} for β' ∈ B, with equality for units.

*Determinant test.* If V ≠ 0 is a finite-dimensional R_{C2}-module with an O-lattice Λ and
W(Λ) ⊇ Λ t^{-s} for some s > 0, then for an O-basis E, W(E) = EC, the inclusion gives
C^{-1}t^{-s} ∈ M_n(O), so deg det C ≥ ns > 0, contradicting Lemma 2 for Λ^nV.
Symmetrically W(Λ) ⊆ Λ t^{-s} with s < 0 is impossible.

*Base change for rational exponents.* For q ≥ 1 let K' = F_p(mu1', mu2') with mu_i'^q = mu_i
(again purely transcendental, mu' multiplicatively independent), z' = z^{1/q}, L2' = K'(z'),
sigma'(mu'^m) = mu'^{Pm}, tau'_y(z') = mu'^y z'. These extend sigma, tau, and define B' ⊇ B and R'_{C2}
of the same type, so W7-P2 Lemmas 2 and 3 hold for them verbatim. B' = ⊕_i B ℓ_i is free as a left
B-module (ℓ_i an L2-basis of L2'), so - ⊗_B B' is exact; for a finite-dimensional subquotient V of M_2,
V' = V ⊗_{L2} L2' is a finite-dimensional R'_{C2}-subquotient of M_2' = R'_{C2}/dR'_{C2} with the same
dimension, and v' = q v. So exponents in (1/q)Z become integers.

## 3. Proof of Theorem FL

Case v(b_0) < v(b_n) for n = 1..r. Put v_n := v(b̃_n) - v(b̃_0) = v(b_n) - v(b_0) > 0 and
s := min_{1≤n≤r} v_n / n > 0. After base change (Section 2) assume s ∈ Z. Let
F_O := Σ_{j<r} e w^j B_O t^{js}, a finitely generated B_O-submodule with F_O L2 = M_2 (F_O L2 =
∪_k F_O t^{-k} is B-stable and contains the e w^j).

Claim: F_O t^{-s} ⊆ Phi(F_O). Since Phi(e w^{j}β t^{js}) = e w^{j+1} alpha^{-1}(β) t^{js},
Phi(F_O) = Σ_{n=1}^{r} e w^n B_O t^{(n-1)s}, which contains the summands j = 1..r-1 of F_O t^{-s}.
For j = 0: e = -Σ_{n=1}^{r} e w^n b̃_n b̃_0^{-1}, and b̃_0^{-1} B_O t^{-s} = B_O t^{-v(b̃_0)-s}, so
e B_O t^{-s} ⊆ Σ_{n=1}^{r} e w^n B_O t^{v_n - s} ⊆ Σ_n e w^n B_O t^{(n-1)s}, because v_n ≥ ns. ∎

Now let N'' ⊊ N' be submodules with V = N'/N'' finite-dimensional, π: N' → V. Put Λ := π(N' ∩ F_O).
(i) N' ∩ F_O is a finitely generated B_O-module; its generators lie in Λ_U t^{-m} for a U-stable lattice
Λ_U of V (Lemma 3), which is B_O-stable, so Λ is a finitely generated O-module. (ii) Every n ∈ N' has
n t^k ∈ F_O ∩ N' for large k, so Λ spans V: Λ is a lattice. (iii) Phi(N' ∩ F_O) = N' ∩ Phi(F_O) ⊇
N' ∩ F_O t^{-s} = (N' ∩ F_O) t^{-s}, hence W(Λ) ⊇ Λ t^{-s}. The determinant test gives V = 0.

Case v(b_r) < v(b_n) for n < r: the same with the roles of the ends exchanged (Phi^{-1}, or the
contracting version W(Λ) ⊆ Λ t^{s}, s > 0, obtained from F_O = Σ_{j<r} e w^j B_O t^{-js} and
e w^r = -Σ_{n<r} e w^n b̃_n). The v_0 versions are identical with O = O_0.

So M_2 has no nonzero finite-dimensional subquotient. By Corollary M2 every strict chain drops rank
at each step, length(M_2) ≤ r. W6-H Theorem A (C2) gives G(R/dR); W3 Prop. 6 gives S. ∎

Remarks. (a) For r = 1 the condition is v(b_0) ≠ v(b_1) at ∞ or at 0, i.e. class 𝒮 of W7-P2 (the
invariant (deg p0 - deg p1, ord p0 - ord p1) of repair R1). (b) Pure nonzero slope is a special case.
(c) Only the lower Newton polygon's first or last slope sign is used; mixed-sign polygons are not
covered, because a finite-dimensional V could carry slopes of both signs with total degree 0.

## 4. Proposition C (counterexample to finite length)

Let λ ∈ K \ F_p, g = 1 + λz, p0 = sigma^{-1}(g), p1 = sigma(g), d = p0 + p1 w. Support {(0,0),(1,0),
(0,1),(1,1)} in (z,w): 2-dimensional; b_0 = p0, b_1 = sigma^{-1}(p1) = g are units of B.

For M ∈ Z[P] ⊂ M_2(Z) and κ ∈ K^× let V_{M,κ} = e L2 with e·u^x = e mu^{Mx}, e·w = eκ (extended
semilinearly: U_x(eh) = e mu^{Mx} tau_x(h), W(eh) = eκ sigma^{-1}(h)). The cocycle condition holds since
tau fixes K, and W U_x = U_{P^{-1}x} W holds iff P^{-1}M = MP^{-1}, true for M ∈ Z[P] (checker (5)).
The vector e g satisfies (e g)·d = e(g p0 + κ sigma^{-1}(g p1)) = 0 for κ = -1 (checker (4)), so
M_2 → V_{M,-1}, class(1) ↦ e g, is a nonzero map onto the simple module V_{M,-1}.
Isomorphism: an iso V_{M,κ} → V_{M',κ'} sends e to e h, h ∈ L2^×, and forces tau_x(h)/h = mu^{(M-M')x}
∈ K^× for all x. Writing h = z^n a/b with a, b coprime, a(0) = b(0) = 1, the roots of a and b form
finite sets stable under multiplication by all mu^x, hence empty; so h = k z^n and M - M' = nI. Since
P ∉ QI, the classes of Z[P]/ZI are infinite (checker (6)). A finite-length module has only finitely
many isomorphism types of simple quotients, so M_2 has infinite length. ∎

## 5. Lemma I and Corollary C'

*Lemma I.* τ2(D) is C2-torsion, so G(τ2 D) (W3 Theorem 4). im ψ is a quotient of D', so G(im ψ).
coker ψ is a quotient of D/τ2D whose C2-localization is coker(ψ_{C2}) = 0, so it is C2-torsion and G
holds. Extension closure (L1b 1.1) twice gives G(D/τ2 D) and G(D). ∎

*Corollary C'.* In R_{C2}: g d = (w+1) h with h = sigma^{-1}(g) g (checker (1)). Put
m = sigma^{-1}(λ/(λ - sigma λ)), c = sigma(λ)/(λ - sigma λ) ∈ K and r := m + c w ∈ R. Then
(checker (2),(3)): g r - 1 = (w+1)k with k = g m - 1 ∈ K[z], and r(w+1) = d q with
q = h^{-1}(1 + k(w+1)) ∈ R_{C2}. Hence r(w+1) ∈ dR_{C2} ∩ R, whose image in D = R/dR is C2-torsion,
so y := class(r) ∈ D/τ2D satisfies y(w+1) = 0 and ψ: R/(w+1)R → D/τ2D, 1 ↦ y, is well defined.
Under the isomorphism D_{C2} → R_{C2}/(w+1)R_{C2} (left multiplication by g, using gdR_{C2} =
(w+1)R_{C2}), y goes to class(g r) = class(1), a generator, so ψ_{C2} is onto. W4 Theorem W gives
G(R/(w+1)R). Lemma I gives G(R/dR), and S at d for all a, B. ∎

## 6. Residue (first gaps)

(R1) Unit ends, no end dominance at ∞ and at 0. Known: Kdim M_2 ≤ 1 (M2); for r = 1 these are the
degree-balanced anchors u^a p0 + u^b p1 w with (deg, ord) of p0 and p1 equal. Exact missing step: a
bound on finite-dimensional subquotients, or an isogeny (Lemma I) to an anchor with G. Proposition C
shows the bound fails in general; the expected dividing line for r = 1 is whether ρ0 (with
M_2 ≅ R_{C2}/(w + u^y ρ0)R_{C2}) is B^×-gauge equivalent to κ u^{y'} (κ ∈ K^×): if not, the divisor of
ρ0 has a nonzero orbit sum over the group generated by sigma and z ↦ mu^x z, and an orbit-lattice
version of the determinant test (as in W7-H) would exclude finite-dimensional quotients; if yes, an
explicit integral representative as in Corollary C' reduces to w - κ u^{y'} (W4, or W5 for y' ≠ 0). Neither
half is proved here beyond the family d_λ.

(R2) Non-unit w-ends (e.g. c0 + c1 w + c2 z, c_i ∈ C1 non-monomial). For r = 1 with b_1 unit, b := b̃_0:
M_2 = ∪_k e w^{-k}B (torsion-free of B-rank 1, not finitely generated), and proper nonzero submodules
correspond bijectively to proper nonzero right ideals J of B with Ψ^{-1}(J) = J, Ψ(x) = b alpha^{-1}(x)
(N ∩ eB = eJ; Phi(eβ) = -e Ψ(β)). If B/J is finite-dimensional then M_2/N = (eB+N)/N is
finite-dimensional, and then the lattice test with Nakayama excludes it whenever in_v(b) is a monomial
(b = u^x f(1+ε), ε ∈ B_O t, so W(v0 B_O) = v0 B_O t^{v(b)}) and v(b) ≠ 0. FIRST GAP: dim B/J < ∞. The
completion argument of M1 gives only Z(B/J) ⊆ ∪_{k≥0} P^{kT}E_b (Ψ̂ is onto at η' = P^Tη when b is a
unit of B̂_{η'}), not Z = ∅, because Ψ is injective but not surjective. A different chart choice does
not help: chart C1 makes all ends units but has infinite length (W6-P Prop. 5); a third chart K[γ^{±}]
with γ = z^a w^b, b ≠ 0, is not commutative over K.

## 7. Non-claims

S is not proved at every case-(P) anchor. No claim on (R1), (R2) beyond Section 6. Theorem FL rests on
W7-P2 Lemmas 2, 3 (audited) and W6-H Theorem A (PR-7 review level). Corollary C' rests on W4 Theorem W.
The checker verifies identities only. No novelty claim; the completion/compactness argument is the
standard tropical argument behind T1.
