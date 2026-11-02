# Unit-end anchors of w-length one in R_P: gauge dichotomy and goodness calculus

Wave-9 lane evidence (task W9-R1-no-dominance), 2 November 2026. Independent
proof-audit (note sha256 9be1e63c...c282): Lemma LL, Proposition D (gauge
dichotomy), Theorem 1 (S at every unit-end anchor u^a p0(z) + u^b p1(z) w up to units,
no degree condition), Theorem 2 (goodness calculus) and Proposition E (S at
1+z+zw+w^2 for every p) PASS at PR-7 level. Repairs: the Riccati equation (5.1) reads
beta alpha^{-1}(beta) + beta z + 1 + z = 0 (harmless); in §6 goodness of the critical
factors 'suffices' (not 'exactly'); M1 and Lemma I are audited (docs/lane-W8-P-end-dominance.md),
so Proposition E is unconditional. The §6(b) remark on principal ideals is unproved.
Checker: `python3 -I research/lane_W9_R1_check.py` (32 identity checks).

---

# Residue (R1) of R_P in chart C2: every unit-end anchor of w-length 1, the goodness calculus, and 1+z+zw+w^2

Wave-9 worker note, task W9-R1-no-dominance, mode DISCOVER, 2 November 2026. No independent review.
Notation as in docs/lane-W7-P2-chart-C2-simple.md (audited, repairs R1-R3 respected) and the wave-8 note
finish-RP.md (UNDER REVIEW; only Lemma I and Theorem M1 are used, both re-checked below).
K = F_p(mu1,mu2), C2 = K[z^{±1}], L2 = K(z), B = ⊕_x u^x L2, R_{C2} = ⊕_n w^n B,
f u^y = u^y τ_y(f) (τ_y(z) = mu^y z, τ fixes K), f w = w σ^{-1}(f) (σ fixes z), u^x w = w u^{P^{-1}x},
alpha(b) = w b w^{-1}. R = R_P = ⊕ C2 u^x w^n. P hyperbolic. For an anchor d we write
d = Σ_{n=0}^r w^n b_n (b_n ∈ T = ⊕ u^x C2); "unit ends" means b_0, b_r ∈ B^× = {u^x f : f ∈ L2^×}.
D = R/dR, τ2(D) its C2-torsion, M_2 = D_{C2} = R_{C2}/dR_{C2}, D̄ = image of D in M_2 ≅ D/τ2(D).
"Prime" means a height-one prime 𝔮 = πC2 of C2 (π ∈ K[z] irreducible, π ≠ z); O_𝔮 its DVR.

## 0. Results

* **Lemma LL (equivariant local lattices).** Every finite-dimensional right R_{C2}-module V has a family
  of O_𝔮-lattices Λ(𝔮), one for each prime 𝔮, with U_x Λ(𝔮) = Λ(τ_x 𝔮), W Λ(𝔮) = Λ(σ^{-1}𝔮), and
  Λ(𝔮) = Λ0_𝔮 for all but finitely many 𝔮 (Λ0 = any C2-lattice).
* **Proposition D (gauge dichotomy, r = 1).** Let Q = R_{C2}/(w + u^y ρ0)R_{C2}, ρ0 ∈ L2^×, e = class 1.
  If Q has a nonzero finite-dimensional quotient, then there are h ∈ L2^× and κ ∈ K^× with
  (eh) w = -(eh) κ u^y. (A partial converse is noted in §2; it is not needed.)
* **Theorem 1 (S at every unit-end anchor of w-length 1).** Let d ∈ R_P be, up to units on both
  sides, d = u^a p0(z) + u^b p1(z) w with p0, p1 ∈ K[z^{±1}] \ 0 and a, b ∈ Z^2 (no condition on the
  degrees). Then G(R/dR) holds, and S holds at d for every a' ≠ 0 and every B'.
  This contains class 𝒮 (W7-P2), the family d_λ (W8-P C'), and all degree-balanced r = 1 anchors of
  residue (R1), e.g. κ u^y σ^{-1}(g) + σ(τ_y g) w with g = 1 + λz (checked exactly for y ≠ 0).
  The task's conjectured dividing line is confirmed: either M_2 is simple, or ρ0 is L2^×-gauge
  equivalent to κ u^y, and then an explicit integral isogeny from R/(w + κ' u^y)R exists.
* **Theorem 2 (goodness calculus; any r).** Call a finitely generated R_{C2}-subquotient Q of M_2 *good*
  if G(X) holds for every lattice X of Q (finitely generated R-submodule X ⊆ Q with X R_{C2} = Q).
  Finite-length Q are good; goodness is closed under extensions; every Q ≅ R_{C2}/(w+b)R_{C2} with
  b ∈ B^× is good. Hence: if a unit-end d (any w-length r) has M_2 filtered by R_{C2}-submodules
  with factors of finite length or of the form R_{C2}/(w+b)R_{C2} (b ∈ B^×), then S holds at d.
  In particular, S holds at d when d̃ = d b_r^{-1} factors in R_{C2} into factors w + b_i (b_i ∈ B^×)
  and unit-end factors whose cyclic modules have no finite-dimensional subquotient (e.g. FL factors).
* **Proposition E (the flagship example).** S holds at d = 1 + z + zw + w^2 for every p. For p = 2,
  d = (w+1)(w+1+z) in R. For p odd, M_2 is simple: it has no nonzero finite-dimensional quotient
  (Lemma LL plus a determinant at the σ-fixed prime 1+z), and M_2 ⊗_B Frac(B) is irreducible (a
  valuation/uniqueness argument for the Riccati equation). The simplicity step uses M1 of W8-P.
* **Residue for r ≥ 2 (first gap).** Unit-end anchors of w-length r ≥ 2 whose M_2 has a subquotient
  that is neither of finite length nor (an extension of) rank-one free factors R_{C2}/(w+b)R_{C2}:
  (a) a factor whose generic fibre over Frac(B) is irreducible of rank ≥ 2 and which has a nonzero
  finite-dimensional quotient; (b) rank-one factors that are not B-free (non-principal
  Φ-stable fractional right ideals of B). The exact missing implication is "such a factor is good".

## 1. Lemma LL

*Proof.* Z^2 acts freely on primes: τ_x𝔮 = 𝔮 forces the finite set of (nonzero) roots of π in K̄ to be
stable under multiplication by mu^{-x}, so mu^x is a root of unity and x = 0 (mu1, mu2 multiplicatively
independent). For a prime 𝔮 and an O_𝔮-lattice Λ, U_x(Λ) is an O_{τ_x𝔮}-lattice and W(Λ) an
O_{σ^{-1}𝔮}-lattice, since U_x is τ_x-semilinear, W is σ^{-1}-semilinear, τ_x(O_𝔮) = O_{τ_x𝔮},
σ^{-1}(O_𝔮) = O_{σ^{-1}𝔮}.

Fix an L2-basis e of V, Λ0 = eC2^n, U_x(e) = eA_x. For the four generators s = ±e1, ±e2, call the edge
(𝔮, τ_s𝔮) good if U_s(Λ0_𝔮) = Λ0_{τ_s𝔮}, i.e. A_s ∈ GL_n(O_{τ_s𝔮}). Only finitely many edges are bad,
and goodness is symmetric (U_{-s} = U_s^{-1}). Each Z^2-orbit O is a copy of the grid Z^2. Only finitely
many orbits contain bad edges, and in each such orbit the bad edges lie in a finite box; the
complement of a box in the grid is connected. Call a vertex far if it lies outside the box. For
𝔮 ∈ O define Λ(𝔮) := U_x(Λ0_{𝔮0}) where 𝔮0 is far and 𝔮 = τ_x𝔮0. If 𝔮0' = τ_v𝔮0 is another far vertex,
a good path outside the box gives U_v(Λ0_{𝔮0}) = Λ0_{𝔮0'}, so U_{x-v}(Λ0_{𝔮0'}) = U_x(Λ0_{𝔮0}). Hence
Λ(𝔮) is well defined, U_xΛ(𝔮) = Λ(τ_x𝔮), and Λ(𝔮) = Λ0_𝔮 at far vertices and on orbits without bad
edges, i.e. for all but finitely many 𝔮.

W-compatibility. σ^{-1}τ_x = τ_{P^{-1}x}σ^{-1} as automorphisms of L2 (both send f(z) to
σ^{-1}(f)(mu^{P^{-1}x}z)), so στ_x = τ_{Px}σ on primes. Put Λ'(𝔮) := W(Λ(σ𝔮)), a 𝔮-lattice. Then
U_xΛ'(𝔮) = W U_{Px}Λ(σ𝔮) = WΛ(τ_{Px}σ𝔮) = WΛ(στ_x𝔮) = Λ'(τ_x𝔮), using W U_x = U_{P^{-1}x} W. Also
Λ'(𝔮) = Λ0_𝔮 for almost all 𝔮 (W(e) = eC with C ∈ GL_n(O_𝔮) for almost all 𝔮). Two U-compatible
families that agree at one prime of an orbit agree on the whole orbit, and every orbit is infinite;
so Λ' = Λ, i.e. WΛ(𝔮) = Λ(σ^{-1}𝔮). ∎

For v ∈ V \ 0 put ν_𝔮(v) := max{k ∈ Z : v ∈ Λ(𝔮)π^k}. Then ν_{τ_x𝔮}(v u^x) = ν_𝔮(v),
ν_{σ^{-1}𝔮}(v w) = ν_𝔮(v) (U_x, W are bijective and map Λ(𝔮)π^k onto Λ(τ_x𝔮)τ_x(π)^k, resp.
Λ(σ^{-1}𝔮)σ^{-1}(π)^k), ν_𝔮(v f) = ν_𝔮(v) + ord_𝔮 f (f ∈ L2^×), and ν_𝔮(v) = 0 for almost all 𝔮
(v = ea with a ∈ L2^n \ 0, and ν_𝔮(v) = min_i ord_𝔮 a_i wherever Λ(𝔮) = Λ0_𝔮).

## 2. Proposition D

Let V ≠ 0 be a finite-dimensional quotient of Q and v0 the image of e, so v0 ≠ 0 and
v0 w = -v0 u^y ρ0. Put f(𝔮) := ν_𝔮(v0), a finitely supported function. For every prime 𝔭:
ν_𝔭(v0 w) = f(σ𝔭), and ν_𝔭(v0 u^y ρ0) = ν_𝔭(v0 u^y) + ord_𝔭 ρ0 = f(τ_{-y}𝔭) + ord_𝔭 ρ0. Hence

    f(σ𝔭) - f(τ_{-y}𝔭) = ord_𝔭 ρ0   for all primes 𝔭.                                   (2.1)

Let h := Π_𝔭 π_𝔭^{-f(𝔭)} ∈ L2^× (π_𝔭 the monic generator; finite product), e' := eh. Then
e' w = e w σ^{-1}(h) = -e u^y ρ0 σ^{-1}(h) = -e' u^y ρ0' with ρ0' = ρ0 σ^{-1}(h)/τ_y(h)
(h^{-1}u^y = u^y τ_y(h)^{-1}). By (2.1), ord_𝔭 ρ0' = ord_𝔭 ρ0 + ord_{σ𝔭} h - ord_{τ_{-y}𝔭} h
= ord_𝔭 ρ0 - f(σ𝔭) + f(τ_{-y}𝔭) = 0 for all 𝔭. So ρ0' = κ z^m, κ ∈ K^×. If m ≠ 0, then
(deg ρ0', ord ρ0') = (m, m) ≠ (0, 0) and W7-P2 Theorem 4 (whose proof uses only
Q ≅ R_{C2}/(w + u^y ρ0')R_{C2}, repair R1) says Q is simple; but Q ≅ B is infinite-dimensional, so V is
a proper nonzero quotient, a contradiction. Hence m = 0. ∎

(Conversely, if div ρ0 = f∘σ - f∘τ_{-y} for a finitely supported f and deg ρ0 = ord ρ0 = 0, then Q is
gauge equivalent to R_{C2}/(w + κu^y); for y = 0 that module has the natural one-dimensional quotient.
Whether every R_{C2}/(w + κu^y), y ≠ 0, has finite-dimensional quotients is not needed and not claimed.
Only the stated direction is used.)

## 3. Theorem 1

Let d be as stated. Units on either side do not change R/dR up to isomorphism. In R_{C2},
d = b_0 + w b_1 with b_0 = u^a p0, b_1 = alpha^{-1}(u^b p1) ∈ B^×, so dR_{C2} = (w + b)R_{C2} with
b = b_0 b_1^{-1} =: u^y ρ0 ∈ B^× (exact equality of right ideals: d̃ = d b_1^{-1} = b + w). So
M_2 = Q as in Proposition D, with generator e = class(1).

*Case A: M_2 has no nonzero finite-dimensional quotient.* M_2 ≅ B (β ↦ eβ), its submodules are eJ
for β-stable right ideals J (W7-P2 §1), and every nonzero proper one has B/J finite-dimensional
and nonzero (W7-P2 Theorem 1, audited). So M_2 is simple. D is finitely generated and Goldie-torsion,
D_{C2} = M_2 has length 1, W6-H Theorem A (C2 version, audited) gives G(D).

*Case B: otherwise.* Proposition D gives e' = eh with e'w = -e'κu^y. Let 𝔞 := {γ ∈ L2 : e'γ ∈ D̄}.
(i) 𝔞 is a C2-submodule of L2 (D̄ is a right R-module and C2 ⊂ R), and 𝔞 ∋ h^{-1} because e = e'h^{-1}
∈ D̄. So 𝔞 ∩ C2 ≠ 0. (ii) Put ζ := τ_{-y}σ^{-1}, an automorphism of L2 preserving C2. For γ ∈ L2,
e'γ (w u^{-y}) = e' w σ^{-1}(γ) u^{-y} = -κ e' u^y σ^{-1}(γ) u^{-y} = -κ e' ζ(γ) (u^y f = τ_{-y}(f)u^y).
Since w u^{-y} and its inverse u^y w^{-1} lie in R and K^× ⊂ C2, ζ(𝔞) = 𝔞. (iii) So 𝔞 ∩ C2 = gC2 is a
nonzero ζ-stable ideal; normalize g ∈ K[z] monic with g(0) ≠ 0. Then ζ(g) = c z^j g with c ∈ K^×, and
j = 0 because ζ(g) ∈ K[z] has degree deg g and constant term σ^{-1}(g(0)) ≠ 0. (iv) y0 := e'g ∈ D̄ and

    y0 w = e' w σ^{-1}(g) = -κ e' u^y σ^{-1}(g) = -κ e' ζ(g) u^y = -κc y0 u^y,

so y0 (w + κ' u^y) = 0 with κ' = κc ∈ K^×. (v) The R-map ψ: R/(w + κ'u^y)R → D/τ2(D) = D̄, 1 ↦ y0, is
well defined, and ψ_{C2} is onto because y0 = e(hg) with hg ∈ L2^× ⊂ B^× generates M_2.
(vi) G(R/(w + κ'u^y)R): for y = 0 this is W4 Theorem W (κ'' = -κ'); for y ≠ 0, w + κ'u^y lies in
C1[w^{±1};alpha] (Γ'-support in the coset <w>), so W5 Corollary 4.1 with Theorem 3.1 gives G (audited
PASS at PR-7 level). (vii) Lemma I (W8-P; proof re-checked: τ2(D) is C2-torsion, so G by W3 Theorem 4;
im ψ is a quotient of a G-module; coker ψ is C2-torsion; extension closure L1b 1.1 twice) gives G(D).

In both cases W3 Proposition 6 gives S at d for all a' ≠ 0 and all B'. ∎

*Explicit form.* In Case B the proof is constructive once f (equivalently h) is known: write
𝔞 ∩ C2 ∋ g via a Bezout identity in C2 among ζ^j-translates of the numerator of h^{-1}, and the
integral representative of y0 is a K-combination of words in w u^{-y}, as in W8-P C'. The checker
verifies this for d = κ u^y σ^{-1}(g) + σ(τ_y g) w, g = 1 + λz, with h = g^{-1}, ζ(g) = 1 + σ^{-1}(λ)mu^{-y}z,
1 = a g + b' ζ(g) and r = a - w u^{-y} κ^{-1} b' ∈ R: r g - 1 ∈ dR_{C2} and r (w + κu^y) ∈ dR_{C2}
(three cases, including y = (1,0), κ = mu1 and y = (-1,2), κ = 1 + mu2; the case y = 0, κ = 1 is d_λ).

## 4. Theorem 2 (goodness)

Every finitely generated R-submodule of a subquotient of M_2 is Goldie-torsion (M_2 ⊗_R Q(R) =
D ⊗_R Q(R) = 0, and C2 \ 0 is a right Ore set of regular elements), and lattices are C2-torsion-free.
For a lattice X of Q, every q ∈ Q has the form q = x c^{-1} (x ∈ X, c ∈ C2 \ 0) by right Ore
localization, so qc ∈ X.

(a) *Finite length.* If Q has finite length, G(X) holds for every lattice by W6-H Theorem A (C2
version), because X_{C2} = Q.
(b) *Extensions.* Let 0 → Q' → Q → Q'' → 0 and X a lattice of Q. X' := X ∩ Q' is finitely generated
(R Noetherian) and X'R_{C2} = Q' (for q ∈ Q', qc ∈ X ∩ Q'), and X/X' embeds in Q'' as a lattice.
G(X'), G(X/X') give G(X) (L1b 1.1).
(c) *Rank-one free factors.* Let Q = R_{C2}/(w+b)R_{C2}, b = u^y ρ0 ∈ B^×, and X a lattice. If Q has no
nonzero finite-dimensional quotient, Q is simple (as in Case A) and (a) applies. Otherwise take e'
from Proposition D; e'c ∈ X for some c ∈ C2 \ 0, so 𝔞_X := {γ : e'γ ∈ X} is a nonzero C2-module, and
steps (ii)-(vii) of Case B run verbatim with D̄ replaced by X (τ2(X) = 0). So G(X).
(d) *Application.* D̄ is a lattice of M_2, and τ2(D) has G (W3 Theorem 4). If M_2 is good, G(D) holds by
extension closure, and S follows. For a factorization d̃ = q (w + b_1) in R_{C2} with q unit-end,
left multiplication by q gives 0 → R_{C2}/(w+b_1) → R_{C2}/d̃ → R_{C2}/q → 0, so induction gives the
factorization statement. A cyclic factor R_{C2}/qR_{C2} without finite-dimensional subquotients has
length ≤ w-length of q (W8-P Corollary M2, which needs M1). ∎

## 5. Proposition E: d = 1 + z + zw + w^2

Here b_0 = 1+z, b_1 = z, b_2 = 1 ∈ F_p[z] ⊂ L2^σ, and z commutes with w. So d̃ = d ∈ S_w := L2[w^{±1};σ^{-1}].

*p = 2.* (w+1)(w+1+z) = w^2 + zw + 1 + z + 2w = d in R. G(R/(w+1)R) is W4 Theorem W, and w+1+z is in
class 𝒮 (W7-P2 Corollary 5). Extension closure gives G(R/dR) and S. (This is already covered by
known results; it is recorded for completeness.)

*p odd, step 1: no nonzero finite-dimensional quotient.* The S_w-module E = S_w/dS_w (basis 1, w over
L2) is isomorphic to the field E_f = K(z)(θ), θ^2 + zθ + 1 + z = 0, with Φ(e) = θσ^{-1}(e) (map
w^j f ↦ θ^j f; σ^{-1} extended to fix θ). E_f is a field because z^2 - 4z - 4 is not a square in
F_p(z) for p odd (its discriminant is 32) and F_p(z) is algebraically closed in K(z). E is
irreducible: a stable line e L2 gives θσ^{-1}(e) = eλ, and taking norms,
(1+z) σ^{-1}(N e) = N(e) λ^2; at the σ-fixed prime 𝔮 = (1+z) this reads 1 = 2 ord_𝔮 λ, impossible.
Now let V ≠ 0 be a finite-dimensional quotient of M_2 and v0 the image of e. The S_w-map E → V,
w^j f ↦ v0 w^j f, is injective (E irreducible, v0 ≠ 0); its image E' is W-stable with W-matrix
C = [[0, -(1+z)], [1, -z]], det C = 1 + z, in the basis (v0, v0w). Lemma LL gives Λ(𝔮) with
WΛ(𝔮) = Λ(𝔮) (σ^{-1}𝔮 = 𝔮). Λ' := Λ(𝔮) ∩ E' is a W-stable O_𝔮-lattice of E', so in an O_𝔮-basis
ε = (v0, v0w)G the matrix C' = G^{-1}Cσ^{-1}(G) lies in GL_2(O_𝔮). But
ord_𝔮 det C' = ord_𝔮(1+z) + ord_{σ𝔮} det G - ord_𝔮 det G = 1. Contradiction.

*Step 2: generic irreducibility.* D_B := Frac(B). v_0 (z-adic order on coefficients) is a valuation
on B with gr a domain (W8-P §2), hence extends to D_B, and α preserves it. gr_k(D_B) = K(u) z̄^k with
z̄ u^x = mu^x u^x z̄, and ᾱ^{-1}(u^x) = u^{P^{-1}x}, ᾱ^{-1}|K = σ^{-1}, ᾱ(z̄) = z̄. Since
M_2 ⊗_B D_B = D_B[w^{±1};α]/d (2-dimensional with basis ē, ēw), a nonzero proper submodule has a
one-dimensional quotient generated by the image of ē, with ē w = ē β, and d gives the Riccati equation

    R(β) := β α^{-1}(β) + zβ + 1 + z = 0,   β ∈ D_B.                                       (5.1)

(i) Values 2v(β), 1 + v(β), 0 force v(β) = 0, and in degree 0: c ᾱ^{-1}(c) = -1 for c = in(β) ∈ K(u).
Write c = A/B coprime in K[u^{±1}]. If a prime π divides A, then ᾱ(π) | B and ᾱ^2(π) | A; the
ᾱ^{2k}(π) are pairwise non-associate (W4 Lemma 2.1 mechanism), which is impossible. So A, B are
monomials, c = k u^x, (I + P^{-1})x = 0 gives x = 0, and kσ^{-1}(k) = -1 forces, by the same argument
over F_p[mu^{±1}], k = ε ∈ F_p with ε^2 = -1. (For p ≡ 3 mod 4 this already ends the proof.)
(ii) Uniqueness: two solutions β, β' with in(β) = in(β') = ε are equal. Otherwise δ = β' - β has
v(δ) = k ≥ 1 and R(β') - R(β) = δα^{-1}(β') + βα^{-1}(δ) + zδ; its degree-k part is
ε(f + ᾱ^{-1}(f)) z̄^k with in(δ) = f z̄^k. Then ᾱ^{-1}(f) = -f, so f = k' u^x as in (i), x = 0,
σ^{-2}(k') = k', k' ∈ F_p (σ^2 is again hyperbolic monomial, fixed field F_p), and 2k' = 0, so f = 0.
(iii) Symmetries. Conjugation by z and α are automorphisms of D_B that commute with α, fix z and
1+z, and fix ε; so z^{-1}βz and α(β) solve (5.1) with initial form ε (α(R(β)) = R(α(β))). By (ii),
zβ = βz and α(β) = β. The centralizer of z in D_B is L2 (embed D_B in the iterated twisted Laurent
series division ring L2((u1;τ1))((u2;τ2)); z commutes with Σ u^x s_x only if (mu^x - 1)s_x = 0). So
β ∈ L2^σ = F_p(z), and (5.1) becomes β^2 + zβ + 1 + z = 0 in F_p(z), impossible for p odd.

*Step 3.* Let N ≠ 0 be an R_{C2}-submodule of M_2. N is B-torsion-free, so N ⊗ D_B is a nonzero
submodule of the irreducible M_2 ⊗ D_B, hence everything; M_2/N is a finitely generated B-torsion
B-module with a bijective semilinear Φ, hence finite-dimensional (W8-P Theorem M1), hence 0 by step 1.
So M_2 is simple; W6-H Theorem A and W3 Proposition 6 give G(R/dR) and S. ∎

The same argument shows, for any unit-end d of any w-length: *if M_2 ⊗_B D_B is irreducible and M_2
has no nonzero finite-dimensional quotient, then M_2 is simple* (conditional on M1).

## 6. Residue (first gap) for r ≥ 2

Every unit-end M_2 has a finite filtration with factors of finite length or 1-critical (Kdim ≤ 1,
W8-P M2). By Theorem 2 the residue is exactly the goodness of 1-critical factors Q of infinite length.
Covered: Q ≅ R_{C2}/(w+b)R_{C2} (b ∈ B^×), and Q containing such a module with finite-length cokernel.
Open: (a) Q with D_B-irreducible generic fibre of rank s ≥ 2 that has a nonzero finite-dimensional
quotient (such Q plausibly exist; e.g. w^2 + w(u1-3) + 1 maps onto the natural one-dimensional module,
but that anchor lies in C1[w] where W5 already gives G); (b) Q of rank one that is not B-free
(Q ≅ (𝔍, x ↦ γα^{-1}(x)) with 𝔍 a non-principal right ideal of B; if 𝔍 is principal the gauge
c^{-1}γα^{-1}(c) is a unit of B and (c) of Theorem 2 applies). The missing implication in (a) is a
rank-s analogue of Proposition D ("a finite-dimensional quotient forces an integral R-element with
G-annihilator generating Q"); the cyclic-vector valuation of Proposition D gives only a tropical
"minimum attained twice" condition when s ≥ 2. Lattice-independence of G (G of one lattice of Q
implies G of all) would also close (a) whenever Q is induced from an anchor with G; I could not prove
it: it amounts to G passing to submodules with C2-torsion cokernel.

## 7. Non-claims

S is not proved for all unit-end anchors of w-length ≥ 2, nor for (R2) (non-unit ends). Theorem 1
rests on W7-P2 Theorems 1, 4 (audited), W6-H Theorem A, W3 Theorem 4 and Proposition 6, W4 Theorem W,
W5 Corollary 4.1 (all audited, some at PR-7 review level), L1b 1.1, and Lemma I of W8-P (unreviewed,
three-line proof re-checked here). Proposition E step 3 and Theorem 2(d) last sentence need W8-P M1
(unreviewed; I re-read its proof and found no gap, but this is not a review). The checker verifies
identities in a generic model only. No novelty claim.
