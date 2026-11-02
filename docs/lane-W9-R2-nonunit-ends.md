# Non-unit w-ends in R_P: injective Phi-modules and one-unit-end dominance

Wave-9 lane evidence (task W9-R2-nonunit-ends), 2 November 2026. Independent
proof-audit (note sha256 b6198de1...88f9): S1-S6 PASS (Lemma 1.1 flatness of
completions, Lemma 1.2 Weierstrass bound, M1' finite dimension for injective
semilinear Phi under hyperbolic N, M2' closing the 'dim B/J < ∞' gap, FL' one-unit-end
dominance, R2-1, Proposition O). Repairs: Lemma 1.2 needs f B̂ (divide v^{-k0}h, then
multiply by v^{k0} on the left); §0 for (R2b): a finitely generated stable lattice
'need not exist' (proved only when an infinite-dimensional torsion subquotient
exists); '(R/tau R)_{C2} has infinite length for every tau in T \ B^x' is only an
example (verified for tau = 1+u1); Proposition O refutes uniform finite length only
when v(b) = 0 at both valuations, and also works for monomial c. Checker:
`python3 -I research/lane_W9_R2_check.py` (10 illustration checks).

---

# Case (P) of R_P, residue (R2): non-unit w-ends. An M1 for injective Phi, and S when one end is a unit

Wave-9 worker note, task W9-R2-nonunit-ends, mode DISCOVER, 2 November 2026. No independent review.
Notation as in docs/lane-W8-P-end-dominance.md (audited PASS with repairs) and docs/lane-W7-P2-chart-C2-simple.md.
K = F_p(mu1,mu2), L2 = K(z), B = L2*Z^2 = ⊕_x u^x L2, R_{C2} = ⊕_n w^n B, with f u^y = u^y tau_y(f) and
b w = w alpha^{-1}(b), where alpha^{-1}(B_x) = B_{P^{-1}x} and alpha^{-1}|_{L2} = sigma^{-1}.
An anchor is d = Σ_{n=0}^{r} w^n b_n with b_n ∈ T ⊂ B and b_0, b_r ≠ 0. M_2 = (R/dR)_{C2} = R_{C2}/dR_{C2}, e = class of 1,
and Phi = right multiplication by w on any R_{C2}-module. v ∈ {v_∞ = -deg_z, v_0 = ord_z} is extended to B by
v(Σ u^x f_x) = min v(f_x). It is a valuation, with in_v multiplicative (W8-P §2, audited). in_v(b) is a
*u-monomial* if all terms of minimal v lie at one u-exponent.

## 0. Results

* **Theorem M1' (injective twisted endomorphisms).** Let X be a finitely generated B-torsion right B-module.
  Let Phi: X → X be an injective additive map with Phi(xβ) = Phi(x)β'(β), where β' is a ring automorphism of B
  with β'(B_x) = B_{Nx} for a hyperbolic N ∈ GL_2(Z). Then dim_{L2} X < ∞. No hypothesis on coker Phi is needed.
  (This contains M1 of W8-P and T1 of W7-P2.)
* **Corollary M2' (one unit end).** Suppose b_r ∈ B^× or b_0 ∈ B^×, with the other end arbitrary. Then M_2 is
  B-torsion-free of B-rank r, and every B-torsion R_{C2}-subquotient of M_2 is finite-dimensional over L2. Hence
  Kdim M_2 ≤ 1, and length(M_2) ≤ r as soon as M_2 has no nonzero finite-dimensional subquotient. For r = 1 with
  b_1 a unit, every Psi-saturated right ideal 0 ≠ J ≠ B has dim B/J < ∞, which closes the FIRST GAP of W8-P (R2).
  For r = 1, every nonzero proper submodule N of M_2 has dim M_2/N < ∞.
* **Theorem FL' (unit-end dominance).** Suppose b_r ∈ B^× and v(b_r) < v(b_n) for all n < r, or b_0 ∈ B^× and
  v(b_0) < v(b_n) for all n > 0, for v = v_∞ or v = v_0. Then length(M_2) ≤ r, G(R/dR) holds, and S holds at d for
  all a ≠ 0 and all B. The other end may be a non-unit.
* **Theorem R2-1 (r = 1, one unit end).** Let d = b_0 + w b_1 with exactly one end b_u a unit and the other end b_n
  a non-unit. Suppose that for v = v_∞ or v = v_0 either
  (i) v(b_u) < v(b_n), or
  (ii) v(b_n) < v(b_u) and in_v(b_n) is a u-monomial.
  Then M_2 is simple, G(R/dR) holds, and S holds for all a ≠ 0 and all B. Case (ii) is the repaired conditional
  of the W8-P audit, which is now unconditional. Case (i) needs NO monomial hypothesis.
  Examples of triangle anchors c0 + c1 w + c2 z (c_i ∈ C1): c1, c2 monomials and c0 arbitrary is covered by (ii)
  at v_∞; c0 = κ0 u^a, c2 = κ2 u^a and c1 arbitrary is covered by (i) at v_∞. The case c1 monomial with c0, c2
  general non-monomials is NOT covered.
* **Proposition O (finite length fails inside (R2)).** For every non-monomial c ∈ C1 = K[u^{±1}], the anchor
  d = w + c (unit end b_1 = 1, non-unit end b_0 = c, v(c) = 0 at both places) has infinitely many pairwise
  non-isomorphic one-dimensional quotients of M_2. So M_2 has infinite length. S holds there anyway by
  W5 Corollary 4.1 (z-free anchors). The finite-length route therefore cannot settle all of (R2), even for r = 1
  with one unit end.
* **Residue.** (R2a) One unit end without unit-end dominance and outside (ii). The missing input is a bound on the
  finite-dimensional subquotients, exactly as in (R1). (R2b) Both ends non-units. Then there is no finitely
  generated Phi^{±1}-stable B-lattice, and B-torsion subquotients need not be finitely generated over B. If
  d = τ d' with τ ∈ T \ B^×, the subquotient (R/τR)_{C2} ≅ (B/τB) ⊗_B R_{C2} has infinite length. So no
  finite-length statement can hold in (R2b). The first gap is stated in Section 6.

## 1. Completions, flatness, and the length invariant

Fix a primitive η ∈ Z^2, a primitive ξ with η·ξ = 0, and ζ with η·ζ = 1. Put s = u^ξ and v = u^ζ (they commute,
because the u's commute). Let A = L2[s^{±1}; tau_ξ], a skew Laurent ring over a field, hence a Noetherian PID.
Since v s = s v and v g = gamma(g) v with gamma = tau_ζ^{-1} on L2 (gamma fixes s), we have B = ⊕_k v^k A = A[v^{±1}; gamma].
B̂_η (as in W8-P §1: formal sums whose support meets every half-plane {η·x < k} in a finite set) equals
A((v;gamma)) = {Σ_{k≥k0} v^k a_k : a_k ∈ A}. For irrational η, every f ≠ 0 is a unit of B̂_η (W8-P §1).
Put X̂_η := X ⊗_B B̂_η.

**Lemma 1.1 (flatness).** For rational η, B̂_η is flat as a left B-module.

*Proof.* Let R0 = A[v; gamma] = ⊕_{k≥0} v^k A. It is right Noetherian (Hilbert basis theorem for an automorphism).
v is normal and regular, with v R0 = R0 v.
(a) *AR.* Let R* = ⊕_n v^n R0 t^n ⊂ R0[t] (t a central indeterminate). With y = vt we get v^nR0t^n = y^nR0 and
y r = gamma~(r) y, where gamma~ is conjugation by v on R0. So R* ≅ R0[y; gamma~] is right Noetherian. For finitely
generated right R0-modules N ⊆ M, M* = ⊕ Mv^n t^n is a finitely generated R*-module and N* = ⊕ (N ∩ Mv^n) t^n
is a submodule, generated in degrees ≤ c. Hence N ∩ Mv^n ⊆ N v^{n-c} for n ≥ c.
(b) The v-adic completion M ↦ M̂ = lim M/Mv^n is exact on finitely generated right R0-modules: the sequences
0 → N/(N∩Mv^n) → M/Mv^n → M''/M''v^n → 0 are exact, the transition maps on the left are onto
(Mittag-Leffler), and by (a) the filtration N ∩ Mv^n is cofinal with Nv^n.
(c) The natural map M ⊗_{R0} R̂0 → M̂ is an isomorphism for M = R0^k. Both functors are right exact and every
finitely generated M is finitely presented, so it is an isomorphism for every finitely generated M. By (b),
Tor_1^{R0}(M'', R̂0) = 0 for finitely generated M''. Tor commutes with direct limits, so R̂0 = A[[v;gamma]] is left
flat over R0.
(d) {v^n} is a two-sided Ore set in R0 and in R̂0. B = R0[v^{-1}], and B ⊗_{R0} R̂0 ≅ R̂0[v^{-1}] = B̂_η as
(B, R̂0)-bimodules. For a right B-module X, X ⊗_B B̂_η ≅ X ⊗_{R0} R̂0, which is exact in X. ∎

**Lemma 1.2 (Weierstrass bound).** Let f ∈ B \ {0}, with η-initial form v^{k0} φ, φ ∈ A, of s-length ℓ = len_η(f).
Then length_{B̂_η}(B̂_η / f B̂_η) ≤ ℓ.

*Proof.* D_v := L2((v;gamma)) ⊂ B̂_η is a division ring, and f B̂_η is a right D_v-subspace. So it suffices to show
dim_{D_v} B̂_η/fB̂_η ≤ ℓ, since a chain of B̂_η-submodules is a chain of D_v-subspaces. Right multiplication by a
unit s^{-j0} lets us assume that the s-support of φ is [0,ℓ]. Write f = v^{k0} F with F = Σ_{i≥0} v^i F_i ∈ R̂0
and F_0 = φ. Every gamma^{-n}(φ) has the same s-support with unit end coefficients. So every a ∈ A has
a = gamma^{-n}(φ) q + ρ with ρ ∈ V := ⊕_{0≤j<ℓ} s^j L2 (reduce the top and bottom s-degree). The degree-n coefficient
of Fq (q = Σ v^k q_k) is gamma^{-n}(φ) q_n + Σ_{i≥1} gamma^{-(n-i)}(F_i) q_{n-i}. Solving degree by degree gives, for
every h ∈ R̂0, h = Fq + ρ with ρ ∈ V[[v]]. (A truncated exact instance is part (4) of the checker.) For
h ∈ B̂_η write h = h' v^{-m} with h' ∈ R̂0. Then h = F q v^{-m} + ρ v^{-m}, and ρ v^{-m} ∈ V((v)), because gamma
preserves V. Since V((v)) = Σ_{j<ℓ} s^j D_v (s and v commute), B̂_η = fB̂_η + Σ_{j<ℓ} s^j D_v. ∎

**Definition.** For a finitely generated B-torsion X and rational η, put m_η(X) := length_{B̂_η}(X̂_η).
(i) m_η(X) < ∞, and m_η(X) = 0 unless η ∈ E := ∪ E_{f_i}, a finite set. Here X is a quotient of ⊕ B/f_iB
(x_i f_i = 0), Lemma 1.2 applies, and (B/fB)^∧_η = 0 for η ∉ E_f.
(ii) m_η is additive on short exact sequences of finitely generated torsion modules (Lemma 1.1).
(iii) If m_η(X) = 0 for all rational η, then dim_{L2} X < ∞. Indeed X̂_η = 0 also for irrational η, and the
reduction step of W8-P §1 (audited; the spanning bound is |x| ≤ D^2) gives finite dimension.

## 2. Proof of Theorem M1'

Let X^tw be X with the action x*β := x β'^{-1}(β). Then Phi: X^tw → X is B-linear and injective, so
0 → X^tw → X → C → 0 is exact, with C = X/Phi(X) finitely generated and torsion. Now β'^{-1} maps B_x to B_{N^{-1}x}
and extends termwise to a ring isomorphism B̂_η → B̂_{N^Tη}, since (N^Tη)·(N^{-1}x) = η·x. The map
x ⊗ ŝ ↦ x ⊗ β̂'^{-1}(ŝ) is a well-defined bijection X^tw ⊗_B B̂_η → X ⊗_B B̂_{N^Tη}, semilinear along that ring
isomorphism. (It is well defined because (x*β) ⊗ ŝ = xβ'^{-1}(β) ⊗ β̂'^{-1}(ŝ) is mapped consistently, and the
inverse is built the same way.) Hence m_η(X^tw) = m_{N^Tη}(X), and additivity gives

  m_η(X) = m_{N^Tη}(X) + m_η(C) ≥ m_{N^Tη}(X)   for every rational η.

Suppose m_{η0}(X) > 0. Applying the inequality at η = (N^T)^{-k}η0 gives m_{(N^T)^{-k}η0}(X) ≥ m_{η0}(X) > 0 for
all k ≥ 0. N hyperbolic means its eigenvalues λ, λ' are irrational quadratic units with |λ| > 1 > |λ'|. No power
N^j (j ≠ 0) has a rational eigenvector: λ^j rational would be an integer equal to its conjugate λ'^j. So the
directions (N^T)^{-k}η0 are pairwise distinct, which contradicts (i). Hence m_η(X) = 0 for all η, and (iii)
gives dim X < ∞. ∎

(For bijective Phi, C = 0 and this reproves M1. With X = B/J and Phi induced by a β-stable J, it reproves T1.)

## 3. Proof of Corollary M2'

Case b_r ∈ B^×. Put d̃ = d b_r^{-1} = Σ w^n b̃_n, b̃_r = 1 (exact right associate). Let F := Σ_{j<r} e w^j B.
* F ≅ B^r: a nonzero element of dR_{C2} has w-length ≥ r (extreme components are products of nonzero elements
  of the domain B), while Σ_{j<r} w^j β_j has w-length < r.
* F w ⊆ F, since e w^r = -Σ_{n<r} e w^n b̃_n. So Phi|_F is injective with β' = alpha^{-1} (N = P^{-1}).
* M_2 = Σ_{j∈Z} e w^j B = ∪_k F w^{-k}, an increasing union of copies of F with twisted action. So M_2 is
  B-torsion-free of rank r.
Let N'' ⊊ N' be R_{C2}-submodules with Y = N'/N'' B-torsion, and let X be the image of N' ∩ F in Y. X is finitely
generated (B is Noetherian), torsion, and Xw ⊆ X, and Phi is injective on Y. By M1', dim X < ∞. Phi is
sigma^{-1}-semilinear and injective on a finite-dimensional L2-space, so Phi(X) = X. Since N' ∩ Fw^{-k} =
(N' ∩ F)w^{-k}, we get Y = ∪_k X w^{-k} = X. So Y is finite-dimensional.
Case b_0 ∈ B^×: the same with Phi^{-1} (F w^{-1} ⊆ F, because e = -Σ_{n≥1} e w^n b̃_n with b̃_n = b_n b_0^{-1}),
β' = alpha and N = P.
Chains: every strict step of a chain of submodules either drops B-rank (at most r times) or has a nonzero
B-torsion, hence finite-dimensional, factor.
For r = 1 and b_1 a unit, take a submodule N ≠ 0 with N ∩ eB = eJ (W8-P §6). Then X = (eB+N)/N ≅ B/J. By the above,
M_2/N = X is finite-dimensional, and B = bB + J. Every Psi-saturated J ≠ 0 arises from such an N
(N = ∪_k {e w^{-k}β : alpha^{-k}(β) ∈ J}). ∎

## 4. Proof of Theorem FL'

Case b_r ∈ B^×, v(b_r) < v(b_n) for n < r. Put v_n = v(b̃_n) > 0 and s = min_{n<r} v_n/(r-n) > 0. By W8-P §2 base
change (audited) we may assume s ∈ Z. Let F_O = Σ_{j<r} e w^j B_O t^{-js}. Then Phi(F_O) ⊆ F_O t^s: for j+1 < r
this is immediate, and for j = r-1,
e w^r B_O t^{-(r-1)s} ⊆ Σ_{n<r} e w^n b̃_n B_O t^{-(r-1)s} ⊆ Σ_n e w^n B_O t^{v_n-(r-1)s}, with v_n - (r-1)s ≥ -ns + s.
Only β ∈ B, v(β) ≥ k ⇒ β ∈ B_O t^k is used, never the invertibility of b̃_n.
Now let V = N'/N'' ≠ 0 be finite-dimensional, with π: N' → V. By §3, π(N' ∩ F) = V. Since ∪_k F_O t^{-k} = F
and N' ∩ F = ∪_k (N' ∩ F_O)t^{-k}, Λ := π(N' ∩ F_O) spans V. It is finitely generated over O: N' ∩ F_O is a
B_O-submodule of a finitely generated module over the Noetherian ring B_O, and its image lies in Λ_U t^{-m} for a
U-stable lattice Λ_U (W7-P2 Lemma 3). So Λ is a lattice, and W(Λ) ⊆ Λ t^s with s > 0. The determinant test
(W8-P §2, W7-P2 Lemma 2) gives a contradiction. Hence M_2 has no nonzero finite-dimensional subquotient, and
length(M_2) ≤ r by M2'. W6-H Theorem A (C2 version) gives G(R/dR), and W3 Proposition 6 gives S.
The case b_0 ∈ B^× is the same with w ↦ w^{-1} (P ↦ P^{-1}, again hyperbolic). ∎

## 5. Proof of Theorem R2-1 and Proposition O

By M2' (r = 1), every nonzero proper submodule has a finite-dimensional cokernel, and M_2 is torsion-free. So M_2
is simple iff it has no nonzero finite-dimensional quotient V. Normalize to w + b (b_1 unit, b = b_0 b_1^{-1}) or
w^{-1} + c (b_0 unit, c = b_1 b_0^{-1}; R/(1+wc)R ≅ R/(w^{-1}+c)R by left multiplication by w^{-1}). In both cases
the non-unit is b (resp. c), v(b) = v(b_n) - v(b_u), and in_v(b) is a u-monomial iff in_v(b_n) is one.
Let V = v0 B with v0 w = -v0 b, and Λ_v = v0 B_O, a lattice as in W7-P2 §5. Then W(Λ_v) = v0 b B_O.
(i) v(b) > 0: b ∈ B_O t, so W(Λ_v) ⊆ Λ_v t, and the determinant test is violated. This is FL' for r = 1.
(ii) v(b) < 0 and b = u^x f(1+ε), v(f) = v(b), ε ∈ B_O t: L := v0 u^x f B_O = Λ_v t^{v(b)} and W(Λ_v) ⊆ L ⊆ W(Λ_v) + Lt.
By Nakayama over O, W(Λ_v) = Λ_v t^{v(b)}, so deg det ≠ 0, which contradicts W7-P2 Lemma 2.
So M_2 is simple. W6-H Theorem A and W3 Proposition 6 finish the proof. ∎
(The W8-P audit's hypothesis "in_v monomial and v ≠ 0" is needed only for sign (ii). For sign (i) the one-sided
inclusion suffices.)

*Proposition O.* For M ∈ Z[P] with det M ≠ 0 and κ ∈ K^×, let V_{M,κ} = eL2 with e u^x = e mu^{Mx} and e w = eκ.
It is an R_{C2}-module (W8-P Prop. C, audited; checker (1)). With c = Σ c_x u^x, c_x ∈ K, we get
e(w + c) = e(κ + Σ c_x mu^{Mx}). Here Σ c_x mu^{Mx} ≠ 0, because x ↦ Mx is injective. So κ_M := -Σ c_x mu^{Mx}
makes V_{M,κ_M} a one-dimensional quotient of M_2 (checker (2)). Isomorphic V's force M - M' ∈ ZI (W8-P Prop. C),
and infinitely many classes of Z[P]/ZI contain an M with det ≠ 0 (take bP + aI, b varying, a chosen with
det ≠ 0; checker (3)). So M_2 has infinite length. d = w + c is a z-free segment anchor, so S holds by W5
Corollary 4.1. ∎

## 6. Residue and first gap

(R2a) One unit end, with neither (unit-end dominance) nor (non-unit-end dominance with a monomial initial form)
at v_∞ or v_0. Example: c0 + c1 w + c2 z with c1 monomial and c0, c2 non-monomial; here v_∞(b) = -1 with a
non-monomial initial form, and v_0(b) = 0. By M2' the only missing input is the exclusion (or an isogeny
treatment) of finite-dimensional quotients. Proposition O shows that this cannot be done uniformly.
FIRST GAP (R2a): for b ∈ B with v(b) < 0 and a non-monomial in_v(b), the index of W on Λ_v = v0 B_O is not
determined by v(b); "W(Λ_v) ⊇ Λ_v t^{-s}" is unsupported.
(R2b) Both ends non-units. FIRST GAP: "there is a finitely generated B-submodule F ⊆ M_2 with F w ⊆ F (or
F w^{-1} ⊆ F) and M_2 = ∪ F w^{∓k}". Without such an F, M1' does not apply. It is false in general, because
horizontal left factors give induced B-torsion subquotients of infinite length. The natural repair is a
filtration of R/dR whose factors are horizontal (W6-H) or one-unit-end anchors. That requires factoring d in R up
to C2-isogeny, which is not achieved here.

## 7. Non-claims

S is not proved at all (R2) anchors: (R2a) and (R2b) remain open. FL' and R2-1 inherit the review levels of
W6-H Theorem A, W3 Proposition 6, W7-P2 Lemmas 2–3 and W8-P §1–2 (audited). Lemmas 1.1 and 1.2 are standard
(Artin–Rees for a normal element, flatness of the completion, Weierstrass division) and are proved here in full;
no literature citation is relied on. The checker only illustrates identities. No novelty claim.
