# Non-unit-end residues in R_P: goodness reduction, orbit ideals and an explicit (R2b) anchor

Wave-10 lane evidence (task W10-R2-residues), 2 November 2026. Independent
proof-audit (note sha256 08674955...58ee): completed goodness calculus, Theorem GT
(S at d from goodness of N_d = M_2/tau_B(M_2)), Lemma J (orbit ideals) PASS; Theorem G1,
Corollary G2 (S at the explicit both-ends-non-unit anchor d̂ of infinite length) and
Proposition V (generic-fibre invariants; no w-length-one isogeny partner for (R2a))
PASS with text repairs: (R-a) alpha^{-1}(beta) = 1 + u^{(1,-1)} z (P^{-1}e1 = (1,-1));
(R-b) R1 Theorem 2(c) is audited (docs/lane-W9-R1-unit-end-r1.md); (R-c) the appeal to
(U) in Step 2 is unnecessary; (R-d) for (1+u1 z) + w(1+u2) the edge function is
delta_{±e1} - delta_{±e2} (O(b) unchanged, nonzero for every k). Checker:
`python3 -I research/lane_W10_R2_check.py` (14 illustrations).

---

# Residues (R2a), (R2b) of R_P: torsion goodness, orbit ideals, and gauge obstructions

Wave-10 worker note, task W10-R2-residues, mode DISCOVER, 2 November 2026. No independent review.
Notation as in docs/lane-W9-R2-nonunit-ends.md and docs/lane-W8-P-end-dominance.md (both audited PASS with
repairs). K = F_p(mu1,mu2), C2 = K[z^{±1}], L2 = K(z), T = ⊕_x u^x C2, B = T_{C2} = ⊕_x u^x L2,
R_{C2} = ⊕_n w^n B, b w = w alpha^{-1}(b), alpha^{-1}(B_x) = B_{P^{-1}x}, P hyperbolic. D_B = Frac(B).
An anchor d ∈ R has d = Σ_{n=0}^r w^n b_n in R_{C2} with b_n ∈ T (W8-P). D = R/dR, tau2(D) its C2-torsion,
M_2 = D_{C2} = R_{C2}/dR_{C2}. v ∈ {v_∞, v_0} as in W8-P §2, in_v and "u-monomial" as in W9-R2.
G(X): for all x ∈ X and t ≠ 0 there is h ∈ X with X = (x+ht)R.

## 0. Results

* **Goodness calculus, completed (Section 1).** For a finitely generated R-Goldie-torsion right
  R_{C2}-module Q, a *lattice* is a finitely generated R-submodule X ⊆ Q with X R_{C2} = Q, and Q is *good*
  if G(X) holds for every lattice X (definition of the R1 note, Theorem 2). New: (Q) goodness passes to
  quotients; (C) Q is good as soon as every lattice contains a lattice with G; (T) **every finitely
  generated B-torsion R_{C2}-module is good** (input: G at all horizontal anchors, W7-H Corollary Q).
  Hence (U) if Q' ⊆ Q, Q' is good and Q/Q' is B-torsion, then Q is good.
* **Theorem GT (reduction).** S holds at an anchor d (all a ≠ 0, all B) as soon as the B-torsion-free
  quotient N_d := M_2/tau_B(M_2) is good. N_d is good if it has a finite filtration by R_{C2}-submodules
  each of whose factors contains a good submodule with B-torsion cokernel. In particular, for every (R2b)
  anchor the whole B-torsion part (all horizontal subquotients) is disposed of; the residue lives in the
  generic fibre E_d = D_B[w^{±1};alpha]/dD_B[w^{±1};alpha].
* **Lemma J (orbit ideals).** Let epsilon ∈ B^×, Psi(x) = epsilon alpha^{-1}(x), and let beta ∈ B \ 0 have a
  u-monomial initial form for v_∞ or for v_0. Then Σ_{k∈Z} Psi^k(beta) B = B.
* **Theorem G1 (w-length one, any ends).** Let d = b_0 + w b_1 with b_0, b_1 ∈ T \ 0 (units or not), and
  b := b_0 b_1^{-1} ∈ D_B. Suppose b = delta^{-1} epsilon alpha^{-1}(delta) with epsilon ∈ B^× and
  delta = beta gamma^{-1}, where gamma ∈ B \ 0 is arbitrary and beta ∈ B \ 0 has a u-monomial initial form
  for v_∞ or v_0. Then G(R/dR) holds and S holds at d for all a ≠ 0 and all B.
  Polynomial form (gamma = 1): **if beta d ∈ (w + epsilon) R_{C2}** for such beta and epsilon, then S at d.
  (beta = gamma = 1 is the R1 Theorem 1 case b ∈ B^×.)
* **Corollary G2 (an explicit new (R2b) anchor).** For P = [[2,1],[1,1]], beta = 1 + u1 z and
  x = mu1^2 u^{(-2,-1)}(u2 - mu2^2) + mu2 u^{(-1,-2)}(u2 - 1) z,  y = mu1^2 u^{(-2,-1)}(u2 - mu2^2) + u^{(-1,-1)}(u2 - 1) z,
  the anchor d̂ = x + w y ∈ R satisfies beta d̂ = (1 + w) alpha^{-1}(beta) y exactly (checker). Both w-ends are
  non-units, NP(d̂) is the unit square in (z,w), d̂ has no non-unit factor of w-length 0 in R, and M_2(d̂)
  has infinite length. S holds at d̂ for all a ≠ 0 and all B.
* **Proposition V (gauge invariants and the (R2a) obstruction).** For w-length one, v_∞(b), v_0(b), the
  Newton orbit sum O(b) and O(in_v b) are invariants of the generic fibre. Consequences: (i) an (R2a)
  anchor is never C2-isogenous (in the sense of Lemma I, with a partner of w-length one) to a unit-end,
  FL' or R2-1 anchor, and no nonzero submodule of its M_2 has a unit gauge, so Theorem G1 cannot apply;
  (ii) if v_∞(b) + v_0(b) ≠ 0 (e.g. c0 + c1 w + c2 z, c1 monomial, c0, c2 non-monomial: (v_∞, v_0) = (-1, 0)),
  it is not isogenous to any segment (window) anchor of w-length one either; (iii) an (R2b) anchor with
  O(b) ≠ 0 (e.g. (1 + u1 z) + w(1 + u2)) is outside Theorem G1.
* **Residue.** (R2a) entirely, and (R2b) beyond Theorem GT plus G1. Exact first gaps in Section 6.

## 1. Goodness calculus

All modules below are finitely generated right R_{C2}-modules in which every element is killed by a nonzero
element of R (R is a Noetherian domain). This holds for subquotients of M_2 (each element is killed by a
nonzero element of R_{C2}, hence, clearing C2-denominators, of R) and for B-torsion modules (killed by a
nonzero element of T ⊂ R, see (T)). Lattices are then finitely generated Goldie-torsion R-modules.
Inputs: (F1) W3 Theorem 4: G holds for finitely generated Goldie-torsion C2-torsion modules. (F2) L1b 1.1:
G is closed under extensions. (F3) G passes to quotients (lift x, keep h).

*(L) Lattice facts.* If X ⊆ X' are lattices of Q, then X'/X is C2-torsion: x' ∈ X R_{C2} has the form
x c^{-1} (x ∈ X, c ∈ C2 \ 0, right Ore with common denominators), so x'c ∈ X. Hence G(X) ⇒ G(X') by
(F1), (F2). If X, Y are lattices, X ∩ Y is a lattice: it is finitely generated (R Noetherian), and for
q ∈ Q, qc ∈ X and (qc)c' ∈ Y, with qcc' ∈ X because X is an R-module.

*(C) Cofinality.* Q is good iff every lattice X contains a lattice X0 with G(X0): then G(X) by (L).

*(E) Extensions* (R1 Theorem 2(b), re-checked). For 0 → Q' → Q → Q'' → 0 and a lattice X of Q, X ∩ Q' is
a lattice of Q' (for q ∈ Q', qc ∈ X ∩ Q') and the image of X is a lattice of Q''. (F2) gives G(X).

*(Q) Quotients.* Let Q be good and X'' a lattice of Q'' = Q/Q'. Lift generators of X'' to x_1..x_m ∈ Q and
let Y' be a lattice of Q' (Q' is finitely generated, R_{C2} being Noetherian). Then X := Σ x_iR + Y' has
X R_{C2} ⊇ Q' and X R_{C2} maps onto X''R_{C2} = Q'', so X is a lattice of Q, and its image is X''. G(X)
gives G(X'') by (F3).

*(H) Horizontal cyclic modules.* Let beta ∈ T \ 0 and Q = R_{C2}/beta R_{C2}, q0 = class of 1. For a
lattice X there is s ∈ C2 \ 0 with q0 s ∈ X. X0 := q0 s R is a lattice (s is a unit of R_{C2}) and
X0 ≅ R/(R ∩ s^{-1}beta R_{C2}). In B = T_{C2}, s^{-1}beta = beta' c^{-1} with beta' ∈ T \ 0, c ∈ C2 \ 0, so
s^{-1}beta R_{C2} = beta' R_{C2} and X0 ≅ (R/beta'R)/tau2(R/beta'R). beta' is a horizontal anchor, so
G(R/beta'R) (W7-H Corollary Q, audited, conditional on the audited W6-H Theorem B), and G(X0) by (F3).
By (C), Q is good.

*(T) Torsion goodness.* Let Y be a finitely generated B-torsion R_{C2}-module with generators y_i. If
y_i beta_i = 0 with beta_i = t_i c_i^{-1} ∈ B \ 0, then y_i t_i = 0 with t_i ∈ T \ 0. So Y is a quotient of
⊕_i R_{C2}/t_iR_{C2}, which is good by (H) and (E). By (Q), Y is good.

*(U)* If Q' ⊆ Q is good and Q/Q' is B-torsion, Q is good by (T) and (E).

(B \ 0 is a right Ore set in R_{C2}, since alpha preserves B; so tau_B(Q) := {q : q beta = 0 for some
beta ∈ B \ 0} is an R_{C2}-submodule: q beta = 0 ⇒ (qw)alpha^{-1}(beta) = 0 and (qw^{-1})alpha(beta) = 0.)

## 2. Theorem GT

*Proof.* (i) If M_2 is good then G(D): tau2(D) has G by (F1), D̄ = D/tau2(D) ⊆ M_2 is a lattice, and (F2)
gives G(D). W3 Proposition 6 gives S at d for all a ≠ 0 and all B.
(ii) tau_B(M_2) is finitely generated and B-torsion, hence good by (T); by (E), M_2 is good iff N_d is good.
(iii) Let 0 = N^0 ⊂ ... ⊂ N^k = N_d be a filtration whose factors F_i contain good submodules F_i' with
F_i/F_i' B-torsion. Each F_i is good by (U), and N_d by (E). ∎

*Remarks.* (a) Every f.g. B-torsion-free module with irreducible generic fibre is good iff ONE nonzero
submodule is good (by (U); all nonzero submodules have B-torsion cokernel). (b) N_d = R_{C2}/(R_{C2} ∩ dD_B[w^{±1}])
depends only on the right ideal dD_B[w^{±1};alpha]. (c) Goodness does NOT obviously pass to submodules
with B-torsion cokernel; only the upward direction (U) is available. This is why Theorem G1 has to find a
good submodule inside N_d, not a good overmodule.

## 3. Lemma J

*Proof.* Psi is an additive bijection of B (inverse x ↦ alpha(epsilon^{-1}x)) with
Psi(xb) = Psi(x) alpha^{-1}(b). Put J* := Σ_{k∈Z} Psi^k(beta) B. Then Psi(J*) = J*, J* ≠ 0, and V := B/J* is a
finitely generated B-torsion module (cyclic with nonzero annihilator, B an Ore domain) carrying the bijection
Phi(x̄) = class of Psi(x), Phi(x̄b) = Phi(x̄) alpha^{-1}(b). By W8-P Theorem M1 (audited PASS), dim_{L2} V < ∞.
Setting v·w := Phi(v) makes V a right R_{C2}-module ((vb)w = (vw)alpha^{-1}(b) is exactly the semilinearity).
Suppose V ≠ 0. By W7-P2 Lemma 3 (audited) V has an O-lattice Λ (O = O_∞ resp. O_0, uniformizer t = z^{-1}
resp. z) with U_x(Λ) = Λ for all x; also U_x(Λt) = Λ tau_x(t) = Λt.
Claim: right multiplication by beta is injective on V. Let 0 ≠ v ∈ V and choose k with v' = v t^k ∈ Λ \ Λt.
Then v beta = v' (t^{-k} beta) = v' beta~ t^{-k}, where beta~ = Σ u^x tau_x(t^{-k}) t^{k} f_x differs from
beta = Σ u^x f_x only by factors mu^{±kx} ∈ K^× on the terms, so in_v(beta~) is again a u-monomial, at x0
say, with v(f_{x0}) = m < v(f_x) (x ≠ x0). U_{x0}(v') ∈ Λ \ Λt, hence U_{x0}(v') f~_{x0} ∈ Λt^m \ Λt^{m+1}, while
every other term U_x(v') f~_x lies in Λ t^{m+1}. So v' beta~ ≠ 0, and v beta ≠ 0.
But class(1) · beta = class(beta) = 0, since beta = Psi^0(beta) ∈ J*, and class(1) ≠ 0. Contradiction.
So V = 0, i.e. J* = B. ∎

## 4. Theorem G1

Let E := D_B[w^{±1};alpha]/(w+b)D_B[w^{±1};alpha], a one-dimensional right D_B-space with basis ē and
ē w = -ē b. Since d b_1^{-1} = w + b, dD_B[w^{±1}] = (w+b)D_B[w^{±1}]. Let N be the image of R_{C2} → E,
1 ↦ ē. Its kernel I = R_{C2} ∩ dD_B[w^{±1}] contains dR_{C2}, and I/dR_{C2} is B-torsion (x = dy with
y = y'' c^{-1}, y'' ∈ R_{C2}, c ∈ B \ 0, gives xc ∈ dR_{C2}). So N ≅ N_d, and by Theorem GT it suffices to
show N is good.

*Step 1 (the B-hull of N).* Identify E with D_B via ē x ↔ x. Then N = Σ_k ē w^k B = ē 𝔑 with
𝔑 = Σ_{k∈Z} pi_k B, where ē w^k = ē pi_k. From ē w = -ē b and ē w^{-1} = -ē alpha(b)^{-1}: if ē w^k = ē f, then
ē w^{k+1} = ē w alpha^{-1}(f) = -ē b alpha^{-1}(f) and ē w^{k-1} = -ē alpha(b)^{-1} alpha(f).

*Step 2 (case gamma = 1).* Let b = beta^{-1} epsilon alpha^{-1}(beta). By induction, pi_k = ± beta^{-1} Psi^k(beta)
with Psi(x) = epsilon alpha^{-1}(x): if f = ±beta^{-1}Psi^k(beta), then
b alpha^{-1}(f) = ±beta^{-1} epsilon alpha^{-1}(beta) alpha^{-1}(beta)^{-1} alpha^{-1}(Psi^k beta) = ±beta^{-1}Psi^{k+1}(beta), and
alpha(b)^{-1} alpha(f) = ±beta^{-1} alpha(epsilon)^{-1} alpha(beta) alpha(beta)^{-1} alpha(Psi^k beta) = ±beta^{-1}Psi^{k-1}(beta).
Hence 𝔑 = beta^{-1} Σ_k Psi^k(beta) B = beta^{-1} B by Lemma J, so q := ē beta^{-1} ∈ N. Now
q w = ē w alpha^{-1}(beta)^{-1} = -ē beta^{-1} epsilon alpha^{-1}(beta) alpha^{-1}(beta)^{-1} = -q epsilon, i.e. q(w+epsilon) = 0.
So qR_{C2} is a quotient of Q_epsilon := R_{C2}/(w+epsilon)R_{C2}, which is good by R1 Theorem 2(c) (re-checked:
either Q_epsilon is simple, or Proposition D gives e' = eh with e'w = -e'kappa u^y, and for any lattice X the
C2-module {g ∈ L2 : e'g ∈ X} is nonzero and zeta-stable, giving y0 ∈ X with y0(w + kappa'u^y) = 0 that generates
Q_epsilon; then W4 Theorem W / W5 Corollary 4.1 and Lemma I give G(X)). By (Q), qR_{C2} is good; N/qR_{C2} is
B-torsion (E is one-dimensional and q ≠ 0; D_B is flat over B), so N is good by (U).

*Step 3 (general gamma).* q1 := ē gamma ∈ N, and q1 w = -q1 b1 with b1 = gamma^{-1} b alpha^{-1}(gamma)
= beta^{-1} epsilon alpha^{-1}(beta). Steps 1-2 applied to N1 := q1 R_{C2} (generator q1, gauge b1) show that N1 is
good. N/N1 is B-torsion, so N is good by (U). Theorem GT gives G(R/dR) and S. ∎

*Polynomial form.* With gamma = 1: b = beta^{-1} epsilon alpha^{-1}(beta) ⟺ beta b_0 = epsilon alpha^{-1}(beta) b_1
⟺ beta d = beta b_0 + w alpha^{-1}(beta) b_1 = (w + epsilon) alpha^{-1}(beta) b_1. Conversely beta d = (w+epsilon)y with
y ∈ R_{C2} forces y = alpha^{-1}(beta) b_1 (compare w-degrees). epsilon may be any u^y rho0, rho0 ∈ L2^×.

## 5. Corollary G2 (the explicit anchor d̂)

The checker solves beta x = alpha^{-1}(beta) y for x, y ∈ T of z-degree ≤ 1 (beta = 1 + u1 z,
alpha^{-1}(beta) = 1 + u^{(-1,2)} z, P = [[2,1],[1,1]], generic mu) and verifies exactly
beta d̂ = (1+w) alpha^{-1}(beta) y for d̂ = x + w y (x, y as in Section 0). in_{v_∞}(beta) = u1 z and
in_{v_0}(beta) = 1 are u-monomials, so Theorem G1 (polynomial form, epsilon = 1) gives S at d̂. The identity
has coefficients in Z[mu^{±1}], so it holds over every F_p.

*Not a product with a horizontal factor.* Units of T are K^× u^a z^l. Write x = x0 + x1 z, y = y0 + y1 z
(left coefficients in C1): x0 = y0 = mu1^2 u^{(-2,-1)}(u2 - mu2^2), x1 = mu2 u^{(-1,-2)}(u2-1),
y1 = u^{(-1,-1)}(u2-1); right coefficients use x1 z = z theta^{-1}(x1), theta^{-1}(u2 - 1) = mu2^{-1}(u2 - mu2).
The w-length is additive in the domain R, so a nontrivial factorization has a factor t ∈ T \ T^×.
(a) d̂ = d1 t: then x = e0 t, y = e1 t. If t has z-length 0, t = c z^k right-divides the right coefficients
x0 and theta^{-1}(x1), and gcd(u2 - mu2^2, u2 - mu2) = 1, so t is a unit. If t has z-length 1, e0, e1 are
z-monomials whose C1-parts left-divide the left coefficients of x resp. y; gcd(u2 - mu2^2, u2 - 1) = 1 makes
them units, so y ∈ T^× x, i.e. y = kappa u^a x; x0 = y0 forces kappa u^a = 1, but x1 ≠ y1.
(b) d̂ = t d1 = t e0 + w alpha^{-1}(t) e1: if t = c z^k, c left-divides x0, x1, so t is a unit. If t has
z-length 1, e0, e1 are z-monomials right-dividing x resp. y, hence units by the gcds above, so
y ∈ alpha^{-1}(x) T^×; but the u-support of y0 is {(-2,-1),(-2,0)} (difference e2) and that of the z^0-part of
alpha^{-1}(x) has difference P^{-1}e2 = (-1,2) ≠ ±e2. Contradiction.
*Infinite length.* q = ē beta^{-1} generates a submodule qR_{C2} ⊆ N isomorphic to Q_1 = R_{C2}/(w+1)R_{C2} (it is a
quotient of Q_1 ≅ B, both have rank one, and the kernel is B-torsion inside the torsion-free Q_1, so zero), and Q_1 maps onto the pairwise
non-isomorphic simple modules V_{M,-1} (W8-P Proposition C). So N, and M_2(d̂), have infinite length; the
finite-length route (Theorem A in chart C2) does not apply. Previously named classes (horizontal, segment,
unit-end, FL', R2-1, R1 Theorem 1, products of these) do not contain d̂. Whether A/d̂A is simple or
R/d̂R chart-filtered was not checked (non-claim).

## 6. Proposition V and the residue

*Invariants.* v (= v_∞ or v_0) extends to D_B and alpha preserves it, so v(delta^{-1} b alpha^{-1}(delta)) = v(b).
The u-Newton polygon is additive on B \ 0 (B is a crossed product of Z^2 over a field, so initial parts in
every direction multiply without cancellation); let ℓ_x be the edge-length function of NP(x) on primitive
vectors. It extends to a homomorphism on D_B^× (group of fractions of the Ore monoid B \ 0), and
ℓ_{alpha^{-1}(x)} = (P^{-1})_* ℓ_x. P^{-1} has no finite orbit on primitive vectors (hyperbolic), so the orbit sums
O(x) := (Σ_{g∈𝒪} ℓ_x(g))_𝒪 are well defined, O(alpha^{-1}x) = O(x), and O(delta^{-1} b alpha^{-1}(delta)) = O(b).
For x ∈ B \ 0, O(x) ≥ 0 with O(x) = 0 iff x ∈ B^×. The same holds for in_v in gr_v D_B (a twisted group
algebra of Z^3 over K, graded domain). One-dimensional D_B[w^{±1};alpha]-modules E_b, E_b' are isomorphic iff
b' = delta^{-1} b alpha^{-1}(delta); so these are invariants of E_b. If psi: R/d'R → D/tau2(D) has psi_{C2} onto
and both M_2 have rank one (w-length one), the kernel of psi_{C2} is B-torsion and E_{b'} ≅ E_b.

*Consequences (normalize an (R2a) anchor to unit top end, b = b_0 b_1^{-1} ∈ B \ B^×; failure of FL' and
R2-1 means v(b) ≤ 0 at both v, and in_v(b) non-monomial wherever v(b) < 0).* O(b) > 0, so b has no unit
gauge (excludes unit-end partners and all submodules of M_2 of the form used in Theorem G1). FL' and R2-1
partners have v(b') > 0 at some v, or v(b') < 0 with O(in_v b') ≤ 0; both differ from b. A segment anchor
of w-length one, c'_0 z^{l0} + c'_1 z^{l1} w (c'_i ∈ C1), has b' with (v_∞, v_0)(b') = (l1 - l0, l0 - l1), so
v_∞ + v_0 = 0; for c0 + c1 w + c2 z, (v_∞, v_0)(b) = (-1, 0). For (R2b), (1 + u1 z) + w(1 + u2) has
ℓ_b = δ_{e1} + δ_{-e1} - δ_{P^{-1}e2} - δ_{-P^{-1}e2}; the columns of P^k are (F_{2k+1}, F_{2k}) with F_{2k+1} ≠ 0, so
±e1 and ±e2 lie in four distinct orbits and O(b) ≠ 0. ∎

**FIRST GAP (R2a).** "For an (R2a) anchor of w-length one, M_2 (torsion-free of rank one, M2') is good."
By Proposition V no unit, FL', R2-1 or (if v_∞ + v_0 ≠ 0) segment partner of w-length one exists, and no
submodule has a unit gauge. What is known about a nonzero finite-dimensional quotient V (v0 w = -v0 b):
with Λ_v = v0 B_O and the residue K[u^{±1}]-module Λ̄ = Λ_v/Λ_v t of dimension n = dim V, Lemma 2 of W7-P2 forces
length_O(Λ_v / v0 b t^{-v(b)} B_O) = n|v(b)|, so by Nakayama in_v(b) must act non-invertibly on Λ̄ whenever
v(b) ≠ 0. This is a constraint, not an exclusion: characters chi of Z^2 with in_v(b)(chi) = 0 can exist (e.g.
c2 = 1 + u1, chi(e1) = -1). Missing: either the exclusion of such V (making M_2 simple), or an isogeny from an
anchor of w-length ≥ 2, or a new good class with (v_∞ + v_0)(b) ≠ 0.

**FIRST GAP (R2b).** After Theorem GT the residue is the goodness of B-torsion-free modules with irreducible
generic fibre. For rank one this is: "if E_b, b = b_0 b_1^{-1}, is not of the form delta^{-1} epsilon alpha^{-1}(delta)
with epsilon ∈ B^× and delta ∈ 𝓜_v (B \ 0)^{-1} (𝓜_v = elements of B \ 0 with u-monomial in_v), then N_d is good". Two sub-cases: O(b) ≠ 0 (no unit gauge
exists at all, e.g. (1 + u1 z) + w(1 + u2)); O(b) = 0 but no admissible delta (Lemma J needs the numerator beta
to have a u-monomial initial form; for beta = 1 + u1 with no monomial initial form, B/J* ≠ 0 is not excluded:
it would be a finite-dimensional R_{C2}-module with a vector killed by every Psi^k(beta)). For rank ≥ 2 the
analogue of Step 2 needs a rank-r version of Lemma J (orbit submodules of D_B^r).

## 7. Non-claims

S is not proved at all (R2a) or (R2b) anchors. Theorem GT, Lemma J and Theorem G1 rest on W3 Theorem 4 and
Proposition 6, L1b 1.1, W7-H Corollary Q with W6-H Theorem B (PR-7 level), W8-P Theorem M1, W7-P2 Lemma 3,
and R1 Theorem 2(c) (UNDER REVIEW; I re-read its proof, Proposition D and Lemma I, and found no gap, but that
is not a review). Lemma J uses only beta's initial form at ONE valuation. Proposition V excludes partners
of w-length one only; partners of w-length ≥ 2 are not excluded. The checker certifies the identity of
Corollary G2 exactly (generic mu, integer coefficients) and illustrates the rest; the non-factorization of d̂
is proved in Section 5 from the gcd data the checker confirms. No novelty claim.

Checker: `python3 -I check_W10R2.py` (14 checks, sympy; sha256 17707084...26a6).
