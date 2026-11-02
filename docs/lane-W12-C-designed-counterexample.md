# The R_P rate-obstruction instance: irreducible generic fibre and no self-extension of its natural quotient

Wave-12 lane evidence (task W12-C-designed-counterexample), 2 November 2026. Independent
proof-audit (note sha256 00fd7833...55173): Theorem 1 (E_d is D_B-irreducible for
d = w^2 + w(u1-3-z) + 1 + z, P = [[2,1],[1,1]], every prime p), Theorem 2 (Ext^1(N0,N0) = 0
over R_{C2} in the stated sense, no non-split quotient, Hom(K_0, N0) = 0) and Corollary 3
PASS. Editorial repairs applied below: the scope sentence "Steps 0-3 hold for every hyperbolic
P" is withdrawn (unproved for negative eigenvalues); the principal-parts step cites
H^1(Z^2, Z[Z^2]) = 0 (Z^2 one-ended), not Shapiro. S at d remains undecided; no counterexample
is claimed. Checkers: `python3 -I research/lane_W12_C_check_irreducibility.py` (5 PASS),
`python3 -I research/lane_W12_C_check_selfext.py` (9 PASS).

---

# W12-C: the R_P rate-obstruction instance — irreducible generic fibre, and no self-extension of its natural quotient

Wave-12 worker note, task W12-C-designed-counterexample, mode FALSIFY, 2 November 2026. No independent review.
Checkers (python3 + sympy): `check_irreducibility.py` (5 PASS), `check_selfext.py` (9 PASS), in this directory.

Notation and conventions are those of docs/lane-W8-P-end-dominance.md (line 21) and docs/lane-W10-R1-rank-s.md:
R = R_P with P = [[2,1],[1,1]] (the testbed matrix of all R_P scripts), any prime p; K = F_p(mu1,mu2), sigma(mu^m) = mu^{Pm};
C1 = K[u^{±1}], L1 = K(u1,u2), L2 = K(z), B = L2*Z^2, R_{C2} = ⊕_n w^n B, with
f u^y = u^y tau_y(f), tau_y(z) = mu^y z, f w = w sigma^{-1}(f), b w = w alpha^{-1}(b), alpha(u^x f) = u^{Px} sigma(f).
The instance is d = w^2 + w b_1 + b_0, b_1 = u1 - 3 - z, b_0 = 1 + z (unit ends), M_2 = R_{C2}/dR_{C2} (free over B on ē, ēw),
E_d = M_2 ⊗_B D_B, Phi = right multiplication by w.

## 0. Results

* **Theorem 1 (irreducible generic fibre).** For every prime p, E_d is D_B-irreducible: E_d has no
  Phi-stable D_B-line. This removes the hypothesis 'IF E_d is irreducible' from Proposition O of W10-R1 at this instance.
  Consequently (Proposition O with the audit's REPAIR: F = Σ_j F_y w^j is Phi-stable, and M_2 is B-free hence B-torsion-free),
  **N_γ(M_2) = 0 for every γ = z^a w^b, b ≠ 0**, and (W10-R1 §4 remark, W8-P M1) every nonzero R_{C2}-submodule of M_2 has
  finite L2-codimension. So d lies in residue (ii) of W10-R1 §6 **unless M_2 has finite length**, in which case S holds at d
  (W10-R1 §5 last line: G(R/dR) by W6-H Theorem A, C2 version; W3 Proposition 6).
* **Theorem 2 (the natural quotient does not repeat).** Let N0 = L2 be the natural quotient of M_2 (ē ↦ 1) and
  K_0 = ker(M_2 → N0). Then Hom_{R_{C2}}(M_2, N0) = F_p, End(N0) = F_p, Ext^1_{R_{C2}}(N0, N0) ≅ K/(1 - sigma^{-1})K ≠ 0,
  and **no non-split extension of N0 by N0 is a quotient of M_2**; equivalently Hom(K_0, N0) = 0.
* **Corollary 3 (exact remaining question at the instance).** M_2 has finite length iff M_2 has a simple submodule; M_2 has
  length 2 iff K_0 is simple iff K_0 has no nonzero finite-dimensional quotient. By Theorem 2, N0 is not such a quotient.
  OPEN: a simple finite-dimensional R_{C2}-module S ≇ N0 with Hom(K_0, S) ≠ 0 (equivalently, by the long exact sequence,
  a class in ker(Ext^1(N0,S) → S/Sd) or a vector s ∈ S, s d = 0, not coming from N0).
* **No counterexample.** Nothing here refutes S or G2; the designed-counterexample programme (Section 4) did not produce
  a ring satisfying the candidate filter outside the audited producers.

## 1. Proof of Theorem 1

**Step 0 (lines).** A Phi-stable line is y D_B with y = ē β + ē w s. If s = 0 then y w = ē w alpha^{-1}(β) ∉ ē β D_B. So s = 1:
y w = ē(-b_0) + ē w(alpha^{-1}(β) - b_1) = y λ forces λ = alpha^{-1}(β) - b_1 and
(R)  β alpha^{-1}(β) - β b_1 + b_0 = 0,  β ∈ D_B, β ≠ 0 (β = 0 would give b_0 = 0).

**Step 1 (reduction at v_0).** v_0 = ord_z extended to B by the minimum over u-coefficients is an alpha-invariant valuation
with gr_{v_0} B = K[u^{±1}][z^{±1}; twist] a domain (W8-P §2), extended to D_B; the degree-0 part of gr D_B is L1 = K(u1,u2)
(commutative: K is central in T), and alpha^{-1} induces on it the monomial automorphism s := alpha^{-1}|: u^x ↦ u^{P^{-1}x},
mu^m ↦ mu^{P^{-1}m}. With k = v_0(β): the three terms of (R) have values 2k, k, 0 (v_0(b_1) = 0 since in_0(b_1) = u1 - 3 ≠ 0,
= u1 for p = 3). k > 0 or k < 0 leaves a unique minimum, impossible; so k = 0 and c := in_0(β) ∈ L1^× satisfies
(R0)  c s(c) - c g + 1 = 0,  g := u1 - 3.

**Step 2 (Laurent normal form).** L1 = Frac(A), A = F_p[mu^{±1}, u^{±1}] a UFD. Write c = A1/D in lowest terms.
(R0)·D s(D): A1 s(A1) - A1 g s(D) + D s(D) = 0. So A1 | D s(D), hence A1 | s(D); write s(D) = A1 E. Dividing by A1:
s(A1) - g A1 E + D E = 0, so E | s(A1); also E | s(D), and gcd(s(A1), s(D)) = 1, so E is a unit. Hence c = ε s(D)/D with
ε ∈ A^× = F_p^× · {monomials}, and (R0) becomes the linear equation
(L)  ε s(ε) s^2(D) - ε g s(D) + D = 0,  0 ≠ D ∈ A.

**Tropical lemma.** If X_1 + X_2 + X_3 = 0 in A with all X_i ≠ 0, then for every linear form φ on R^4 the maximum of
h_i(φ) := max φ(supp X_i) is attained at least twice. (For φ injective on the union of the supports, the term attaining the
maximum has a unique top monomial, which must cancel against a monomial of another term with the same exponent; such φ are
dense and the h_i are continuous.) Newton polytopes multiply: N(XY) = N(X) + N(Y); and N(s^k D) = L^k N(D), L = P^{-1} ⊕ P^{-1}
on exponents (m, x), so h_{s^k D}(φ) = h_D((L^T)^k φ).

**Step 3 (no mu).** Let ψ be an eigenvector of P^{-T} with eigenvalue λ (P^{-1} hyperbolic, λ ≠ ±1 real; for our P, λ > 0;
the case λ < 0 is handled the same way and also gives zero width), φ = (ψ, 0), m_ε the mu-exponent of ε, s_0 = ψ(m_ε),
X = s_0 + (λ-1) h_D(φ), Y = -s_0 + (λ-1) h_D(-φ). The three terms of (L) have φ-values differing by (λ+1)X, X, 0
(relative to the third), so 'maximum twice' forces X = 0; likewise Y = 0; hence (λ-1)·width_φ(N(D)) = X + Y = 0. ψ has
irrational slope, so the mu-exponent is constant on supp D: D = mu^{m0} D_1, D_1 ∈ F_p[u^{±1}]. Absorb mu^{m0} into ε.
Then the three terms of (L) have mu-exponents (1+P^{-1})m_ε, m_ε, 0, pairwise distinct unless m_ε = 0 (P^{-1} has no
eigenvalue 0, 1, -1); distinct mu-exponents cannot cancel, so m_ε = 0 and ε = κ u^{x}, κ ∈ F_p^×.

**Step 4 (normalisation).** Replacing D by u^v D replaces x by x - (P^{-1} - I)v; det(P^{-1} - I) = -1 for P = [[2,1],[1,1]],
so x = 0: κ^2 s^2(D) - κ (u1 - 3) s(D) + D = 0, D ∈ F_p[u^{±1}] \ 0.

**Step 5 (forced parallelogram).** Let ψ be an eigenvector of P^{-T} for λ > 1 with c_1 := ψ(e1) > 0 (ψ(e1) ≠ 0 by irrationality),
x = h_D(ψ), y = h_D(-ψ). The φ-values of the three terms are (λ²x, β_+ + λx, x) and (λ²y, β_- + λy, y) with
(β_+, β_-) = (c_1, 0) for p ≠ 3 and (c_1, -c_1) for p = 3. Case analysis of 'maximum twice': x ∈ {c_1/(λ(λ-1)), -c_1/(λ-1)},
y = 0 (in both characteristics); x + y = width ≥ 0 gives min_{supp D} ψ = 0, max_{supp D} ψ = c_1/(λ(λ-1)) > 0.
For the eigenvalue μ ∈ (0,1) with eigenvector ψ', c_1' = ψ'(e1) > 0, the same analysis gives min ψ' = 0, max ψ' = c_1'/(1-μ).
So supp D lies in the parallelogram {0 ≤ ψ ≤ c_1/(λ(λ-1)), 0 ≤ ψ' ≤ c_1'/(1-μ)} and contains a point with ψ > 0. Exact
enumeration (check_irreducibility.py (1); explicitly ψ = (1, -φ_g), ψ' = (1, φ_g - 1), φ_g the golden ratio, widths 2φ_g - 3 and
φ_g) shows the only lattice point of the parallelogram is 0. Contradiction. The same holds with P in place of P^{-1}
(convention check). ∎

Independent sanity checks (not part of the proof): no nonzero solution D on the box [-3,3]^2 for p ∈ {2,3,5,7}, all κ, both
signs, both conventions; none on [-1,1]^4 with mu-variables and every monomial ε in [-1,1]^4 for p ∈ {2,3}.

## 2. Proof of Theorem 2

N0 = e L2 with e·u^x = e, e·w = e, (ef)·u^x = e tau_x(f), (ef)·w = e sigma^{-1}(f) (well defined: tau_x sigma^{-1} = sigma^{-1} tau_{Px}).
For f ∈ L2, (ef)·d = e Δ(f) with Δ(f) = sigma^{-2}f + tau_1 sigma^{-1} f - (3+z) sigma^{-1} f + (1+z) f, and on z-expansions at ∞
(coefficients in K, sigma acting coefficientwise, tau_1(z^k) = mu1^k z^k):
Δ(Σ g_k z^k) = Σ_k z^k [A_k(g_k) + (1 - sigma^{-1}) g_{k-1}],  A_k = sigma^{-2} + (mu1^k - 3) sigma^{-1} + 1.
Facts on F = F_p[mu^{±1}] ⊂ K used below: (F1) if (1 - sigma^{-1}) y ∈ F with y ∈ K then y ∈ F (a denominator factor q,
taken extremal in its sigma-orbit, which is infinite because a sigma^k-semi-invariant Laurent polynomial is a monomial —
P^k permutes edge vectors of its Newton polygon — would survive in one term only); (F2) Im(1 - sigma^{-1}) ∩ F =
{f : constant term 0 and coefficient sum 0 on every sigma-orbit of exponents} (sigma permutes monomials; orbits ≠ {0} are infinite).

**Hom(M_2, N0) = ker Δ = F_p.** If deg_z g = n ≠ 0 (top coefficient at ∞), the z^{n+1} coefficient gives g_n ∈ F_p^×, then the
z^n coefficient requires γ(mu1^n - 1) ∈ Im(1 - sigma^{-1}), whose constant term is -γ ≠ 0: impossible by (F2). So n = 0,
g_0 = γ ∈ F_p (z^1 coefficient), and g - γ ∈ ker Δ has negative degree, hence is 0. End(N0) = L2^Γ = K^sigma = F_p (L4 P3).

**Ext^1(N0, N0).** An extension is e2 L2 ⊕ e1 L2 with e1·γ = e1 + e2 δ(γ), δ a crossed homomorphism of Γ = Z^2 ⋊_P Z into L2.
H^1(Z^2, L2) = K^2 (represented by constants): L2 = K ⊕ ⊕_{k≠0} K z^k ⊕ (principal parts), tau_1 - 1 is invertible on Kz^k
(k ≠ 0), and Z^2 permutes the closed points ≠ 0 freely (mu1, mu2 independent transcendentals), so the principal parts form an
direct sum of copies of Z[Z^2]-type permutation modules with H^1 = 0 (H^1(Z^2, Z[Z^2]) = 0 since Z^2 is one-ended; Shapiro does not apply directly). After a coboundary, δ(u_i) = A_i ∈ K; the relation w u^x = u^{Px} w gives
(tau_i - 1) c ∈ K for c = δ(w), hence c ∈ K and sigma^{-1}(2A1 + A2) = A1, sigma^{-1}(A1 + A2) = A2; the F_p-span of A1, A2 is then
a finite sigma-stable set, so A_i ∈ K^{sigma^k} = F_p and (P^T - I)A = 0, A = 0 (det(P - I) = -1). Remaining gauge: f ∈ K.
So Ext^1 = K/(1 - sigma^{-1})K, classes c ∈ K (e1·u = e1, e1·w = e1 + e2 c); it is nonzero (1 ∉ Im by (F2)).

**No non-split quotient.** A quotient V of M_2 that is a non-split extension of N0 by N0 has generator v = e1 γ' + e2 g with
γ' ∈ ker Δ = F_p^×, normalised to 1. Direct computation (check_selfext.py (2)): v·d = e2 [sigma^{-1}(c) - c - zc + Δ(g)]. So
Δ(g) = (1 - sigma^{-1})c + zc with [c] ≠ 0. Degrees at ∞: deg g ≥ 2 fails as above (constant term of γ(mu1^n - 1)); deg g = 0 gives
(1 - sigma^{-1}) g_0 = c, a coboundary; deg g < 0 gives c = 0. So g = γz + g_0 + g_{-1}z^{-1} + ..., γ ∈ F_p^×, and the z^1, z^0
coefficients give c = γ(mu1 - 1) + (1 - sigma^{-1})g_0 and g_{-1} = κ0 + γ(mu1 - 1), κ0 ∈ F_p. The z^{-1} coefficient requires
A_{-1}(g_{-1}) ∈ Im(1 - sigma^{-1}). Exactly (check_selfext.py (4)):
A_{-1}(g_{-1}) = (γ - κ0) + (κ0 - γ) mu1^{-1} + γ mu1 - 3γ mu1 mu2^{-1} + γ mu1^2 mu2^{-3} + γ mu2^{-1};
the constant term forces κ0 = γ, and then the exponent (0,-1) is alone in its sigma-orbit among the support (the orbit of e1 is
{(F_{2k+1}, ±F_{2k}),...} with positive first coordinate), with coefficient γ ≠ 0. By (F1), (F2) no g_{-2} ∈ K exists, so no g ∈ K((1/z)),
a fortiori none in L2. Finally Hom(K_0, N0) = ker(Ext^1(N0,N0) → Ext^1(M_2,N0) = L2/Δ(L2)) because Hom(N0,N0) → Hom(M_2,N0) is an
isomorphism (both F_p); the kernel is exactly the classes just excluded. ∎

## 3. Corollary 3 (proof)

By Theorem 1 every nonzero submodule N of M_2 spans E_d, so M_2/N is B-torsion and finite-dimensional over L2 (W8-P M1). A strictly
descending chain therefore has finite-dimensional, strictly growing quotients M_2/N_i; M_2 has finite length iff such dimensions are
bounded iff M_2 has a minimal nonzero submodule. K_0 ≠ 0 is simple iff it has no nonzero proper submodule iff (M1 again) it has no
nonzero finite-dimensional quotient; any such quotient has a simple finite-dimensional quotient S, and S ≇ N0 by Theorem 2. ∎

## 4. Designed-counterexample programme: what was examined and why it stops

The PACKET asked to design a ring defeating S from the obstruction shape. The constraints in the ledger (finite centre most
plausible; not crossed product with faithful action, not filtered, no semilocal head, not finite-stage, no two comaximal commutative
charts; infinitely many maximal submodules meeting Mt, CF-34; infinite length; Kdim ≥ 1) already exclude the routine designs:
(1) Ore extensions over division rings (free skew field, Cohn) have finite-length cyclic torsion modules (L4 K1/K4) or are not simple;
(2) universal 'Bergman-style' adjunctions forcing Mt into maximal submodules do not preserve right Noetherianity, and no Noetherian
closure of such a construction is known to me; (3) Frobenius/Lang-type 'no rational point' designs are exactly the equivariant-point
obstructions of L4 Lemma 3.2 / 4.1, which are H-dependent and escaped by noncentral coefficients (CF rows already recorded).
The only candidate in reach that meets the filter is the R_P instance above. Theorems 1–2 show it is a genuine residue-(ii) anchor
only if K_0 has a finite-dimensional simple quotient S ≇ N0; the natural candidate S = N0 (the 'constant part' predicted by the rate
mismatch) is excluded. A counterexample at d would additionally need the all-H obstruction for the 1-critical factor, which no
mechanism here produces.

## 5. Cycle record

TASK / MODE / RESULT: W12-C-designed-counterexample / FALSIFY / no counterexample; two rigorous facts at the R_P
rate-obstruction instance d = w^2 + w(u1-3-z) + 1 + z (Theorem 1 irreducibility of E_d, all p; Theorem 2 no self-extension of the
natural quotient); S at d remains undecided.
CLAIM AND SCOPE: R_P with P = [[2,1],[1,1]], any prime p, this single anchor d. Steps 0–3 are written for this P (the extension to hyperbolic P with negative eigenvalues is unproved);
Steps 4–5 (normalisation, finite lattice check) use det(P - I) = ±1 and positive eigenvalues, i.e. this P.
EVIDENCE: proofs above; check_irreducibility.py (exact Q(√5) parallelogram + independent F_p brute force), check_selfext.py
(module relations, v·d formula, coefficient recursion, exact obstruction polynomial).
FIRST GAP: 'K_0 = ker(M_2 → N0) has no finite-dimensional simple quotient S ≇ N0' (then M_2 has length 2 and S holds at d);
equivalently ker(Ext^1(N0,S) → S/Sd) = 0 and Hom(M_2,S) = Hom(N0,S)-image for every simple finite-dimensional S. Not proved;
no classification of simple finite-dimensional R_{C2}-modules is available.
SURVIVING CONDITIONAL SUFFIX: if every simple finite-dimensional quotient of K_0 is ≅ N0, then K_0 is simple (Theorem 2), M_2 has
length 2 and S holds at d for all a ≠ 0, B (W10-R1 §5, W6-H Theorem A C2 version, W3 Proposition 6).
NON-CLAIMS: no counterexample to S, G1, G2; no claim of infinite or finite length of M_2; no claim for other P; Theorem 2 concerns
self-extensions of N0 only; the denominator/orbit facts (F1),(F2) are elementary and proved inline; no novelty claim.
LEDGER: CF-42 (instance): 'IF E_d is irreducible' is now proved (Theorem 1), so the seed obstruction is unconditional at this
instance. Proposed new row: 'Natural-quotient repetition at the CF-42 instance: Hom(K_0, N0) = 0 (no non-split N0-by-N0 quotient);
PROVED-OBSTRUCTION to unipotent (w-Jordan) infinite-length mechanisms; reopen with a simple finite-dimensional S ≇ N0 having
Hom(K_0,S) ≠ 0'.
NEXT DISTINCT ACTION: classify finite-dimensional simple R_{C2}-modules S with s·d = 0 or Ext^1(N0,S) → S/Sd non-injective, using
the v_0-reduction (W-stable lattice π(ēB_O + ēwB_O) reduces any finite-dimensional quotient V of M_2 to a quotient of the z-free
module C1[w^{±1};α]/(w^2 + w(u1-3) + 1)) together with d = z·[(1 - w) + z^{-1}(w^2 + w(u1-3) + 1)] at v_∞ (slope-0 part ≈ w - 1).
