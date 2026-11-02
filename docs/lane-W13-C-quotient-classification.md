# One-dimensional quotients of K_0 at the CF-42 instance in R_P (lane W13-C)

Lane W13-C-quotient-classification, 2 November 2026. Independent proof-audit (note sha256
32ee1bdc...e1aa; checkers 318d6f79...6b51, f4999f97...d6e7): Theorem A (classification of
one-dimensional R_{C2}-modules S_{C,kappa}, C in Z[P]), Theorem B (proof), Corollary C and the
length-2 equivalence PASS; added (audited): every 2-dimensional quotient of M_2 is simple.
REPAIRS (binding): (1) the Theorem B statement in §0 reads: "if C in ZI (S ≅ N0^kappa,
kappa not of the form sigma^{-1}(k)/k), every class of Ext^1(N0,S) is represented by (A, c)
with A: Z^2 -> K additive satisfying (R_A) and c in K modulo (1 - kappa sigma^{-1})K; classes
with A != 0 exist only for kappa ~ theta^{-1}, theta in F_p a root of theta^2 - 3theta + 1
(p = 5 or p ≡ ±1 mod 5); no nonzero class (with A = 0 or A != 0) is killed in Ext^1(M_2,S)."
(2) Remark D reads: "The v_0-reduction, if it exists as a lattice reduction (not proved here),
sends a f.d. quotient V of M_2 to a K-finite quotient of M̄; but M̄ has K-finite quotients of
unbounded dimension (finite alpha-orbits of torsion points), e.g. M̄/M̄(u1-1,u2-1) of dimension
2 with (w-1)^2 = 0, whose constant-form lift (the non-split N0-by-N0 extension) is not a
quotient of M_2 (W12-C Theorem 2). So this necessary condition gives no bound on dim V." The
v_inf "slope-0" sentences and §5(i) are heuristic/unaudited. S at d remains undecided.
Checkers: `python3 -I research/lane_W13_C_check_symbolic.py`, `python3 -I
research/lane_W13_C_check_fp.py` (identity checks and illustrations only).

---

# W13-C: one-dimensional quotients of K_0 at the CF-42 instance, and why the v_0-reduction cannot bound the rest

Wave-14 worker note, task W13-C-quotient-classification, mode FALSIFY, 2 November 2026. No independent review.
Checkers (python3 + sympy, exact): `lane_W13_C_check_symbolic.py` (15 PASS), `lane_W13_C_check_fp.py` (8 PASS).

Notation and conventions are those of docs/lane-W12-C-designed-counterexample.md (audited) and W7-P2:
P = [[2,1],[1,1]], any prime p, K = F_p(mu1,mu2), sigma(mu^m) = mu^{Pm}, L2 = K(z), B = L2*Z^2,
R_{C2} = ⊕ w^n B; for a right R_{C2}-module V on an L2-space: (e f)u^x = (e u^x) tau_x(f), (e f)w = (e w) sigma^{-1}(f),
tau_y(z) = mu^y z, u^x w = w u^{P^{-1}x}. d = w^2 + w(u1-3-z) + 1 + z, M_2 = R_{C2}/dR_{C2}, N0 the natural module,
K_0 = ker(M_2 → N0). F = F_p[mu^{±1}]. "f.d." = finite-dimensional over L2.
Facts used from W12-C (audited): Theorem 2 (Hom(M_2,N0) = F_p, Hom(K_0,N0) = 0), (F1), (F2); from W7-P2 (audited):
Lemma 2 (deg = ord_0 = 0 for one-dimensional modules); H^1(Z^2, Z[Z^2] ⊗ M) = 0 (Z^2 of type FP, one-ended), as in W12-C.

## 0. Results

* **Theorem A (one-dimensional modules).** Every one-dimensional right R_{C2}-module is isomorphic to some
  S_{C,κ} := e L2, e u^x = e mu^{Cx}, e w = e κ, with C ∈ M_2(Z), CP = PC (i.e. C = aI + b(P - I), a, b ∈ Z), κ ∈ K^×.
  S_{C,κ} ≅ S_{C+mI, κ} (gauge e z^m) and S_{C,κ} ≅ S_{C, κσ^{-1}(k)/k} (k ∈ K^×).
* **Theorem B (no one-dimensional S).** Let S be a one-dimensional R_{C2}-module, S ≇ N0. Then Hom(M_2, S) = 0 and
  Hom(K_0, S) = 0. More precisely: if C ∉ ZI then Ext^1(N0, S) = 0; if C ∈ ZI (S ≅ N0^κ := S_{0,κ}, κ not of the
  form σ^{-1}(k)/k) then Ext^1(N0,S) ≠ 0 can happen (only for κ ~ θ^{-1}, θ ∈ F_p a root of θ^2 - 3θ + 1, i.e.
  p = 5 or p ≡ ±1 mod 5), but no non-zero class is killed in Ext^1(M_2, S).
* **Corollary C.** Every nonzero f.d. quotient of K_0 (if one exists) has all simple quotients of dimension ≥ 2.
  Equivalently: M_2 has length 2 iff Hom(K_0, S) = 0 for every simple f.d. S with dim_{L2} S ≥ 2.
* **Remark D (the proposed mechanism cannot bound dimensions).** The v_0-reduction of a f.d. quotient V of M_2 is a
  K-finite quotient of M̄ = C1[w^{±1};α]/d̄, d̄ = w^2 + w(u1-3) + 1; but M̄ has nonzero K-finite quotients at every
  finite α-orbit of closed points of Spec C1 (e.g. M̄/M̄(u1-1,u2-1), dimension 2, w acting with (w-1)^2 = 0), and
  the dimension-2 quotient at u = 1 does NOT lift (W12-C Theorem 2). So the reduction loses exactly the z-direction
  information that decides the question; it yields no bound on dim V.
* **Exact obstruction (FIRST GAP).** No classification of simple f.d. R_{C2}-modules of dimension ≥ 2 is available.
  The missing input is a constant-form theorem: every f.d. R_{C2}-module V is ≅ V_0 ⊗_K L2 with V_0 a K-finite
  C1[w^{±1};α]-module (a positive-characteristic analogue of the Schäfke–Singer theorem for two multiplicatively
  independent q's). Theorem A is its rank-one case.

S at d remains undecided; no counterexample is claimed.

## 1. Proof of Theorem A

Let V = e L2, e u^x = e λ_x, e w = e ρ (λ_x, ρ ∈ L2^×); a gauge e' = e h gives λ'_x = λ_x τ_x(h)/h, ρ' = ρσ^{-1}(h)/h.
*Step 1 (λ constant).* Commutativity gives λ_x τ_x(λ_y) = λ_y τ_y(λ_x), so x ↦ div_{G_m}(λ_x) is a 1-cocycle of Z^2
in Div(G_m) for the action by τ (on closed points of G_m: a ↦ mu^{-x}a). The action on closed points of G_m is free
(if π(mu^x z) ∝ π(z) for an irreducible π ≠ z of degree r, comparing constant/leading terms gives mu^{rx} = 1, so x = 0),
so Div(G_m) is a direct sum of copies of Z[Z^2] and H^1(Z^2, Div(G_m)) = 0. Choose h with div h correcting the
cocycle; then λ'_x has trivial divisor on G_m, λ'_x = c_x z^{n_x}, and n_x = deg λ'_x = 0 by W7-P2 Lemma 2. So
λ_x = c_x ∈ K^× after gauge, and x ↦ c_x is a homomorphism (constants are τ-fixed).
*Step 2 (ρ constant).* The relation u^x w = w u^{P^{-1}x} on e gives (W7-P2 (∗)) ρ σ^{-1}(c_{Py}) = c_y τ_y(ρ). Hence
τ_y(ρ)/ρ ∈ K^× for all y: div_{G_m} ρ is Z^2-invariant with finite support, hence 0 (free action, infinite orbits);
ρ = κ z^k and k = deg ρ = 0 (Lemma 2). So ρ = κ ∈ K^× and σ^{-1}(c_{Py}) = c_y, i.e. σ(c_y) = c_{Py}.
*Step 3 (c monomial).* K^× = F_p^× × mu^{Z^2} × (free abelian group on the normalized irreducible non-monomial
elements of F). σ permutes the third factor's basis with infinite orbits (a σ^k-semi-invariant Laurent polynomial is
a monomial, W12-C (F1)). The supports of c_{e1}, c_{e2} are finite; σ(c_y) = c_{Py} makes the union of all supports a
finite σ-stable set, hence empty. So c_y = ζ_y mu^{Cy}, ζ: Z^2 → F_p^×, C ∈ M_2(Z), with ζ_{Py} = ζ_y and CP = PC.
ζ∘(P - I) = 1 and det(P - I) = -1 give ζ = 1. The commutant of P in M_2(Z) is {aI + b(P-I)}. Gauges: h = z^m
shifts C by mI (e z^m u^x = e mu^{Cx} mu^{mx} z^m); h = k ∈ K^× changes κ by σ^{-1}(k)/k. The relations hold for every
such (C, κ) (checker (1); a non-commuting C fails). ∎

## 2. Theorem B, part 1: Hom(M_2, S) = 0

Let S = S_{C,κ}, v = e f, 0 ≠ f ∈ L2. Then (checker (2))
  v d = e Δ_{C,κ}(f),  Δ_{C,κ}(f) = κσ^{-1}(κ)σ^{-2}f + κ mu^{Ce1} τ_1σ^{-1}f - (3+z) κσ^{-1}f + (1+z) f.
Expand f at ∞: f = Σ_{k≤n} g_k z^k, g_n ≠ 0, g_k ∈ K. The z^{n+1}-coefficient is g_n - κσ^{-1}(g_n), so v d = 0 forces
κ = g_n/σ^{-1}(g_n); gauge by k = g_n (which keeps C) makes κ = 1 and g_n = 1. With κ = 1 the z^n-coefficient is
(checker (3)) A^C_n(1) + (1 - σ^{-1})g_{n-1} = (mu^a - 1) + (1 - σ^{-1})g_{n-1}, a := Ce1 + n e1. By (F1), g_{n-1} ∈ F,
and by (F2) every element of (1 - σ^{-1})F has constant term 0; mu^a - 1 has constant term -1 unless a = 0. So
Ce1 = -n e1; with C = xI + y(P - I), Ce1 = (x + y, y), so y = 0, C = -nI, and S ≅ S_{0,1} = N0.
Hence Hom(M_2, S) ≠ 0 implies S ≅ N0 (and then Hom = F_p, W12-C). Illustration: checker_fp (b). ∎

## 3. Theorem B, part 2: Hom(K_0, S) = 0

From 0 → K_0 → M_2 → N0 → 0 and Hom(M_2,S) = 0 (§2): Hom(K_0, S) ≅ ker(Ext^1(N0, S) → Ext^1(M_2, S)). A class
is in the kernel iff the extension E = e2 L2 ⊕ e1 L2 (e2 spanning S, e1 lifting the generator of N0) contains
v = e1 + e2 g (g ∈ L2) with v d = 0 (the image of v in N0 must be a nonzero element of ker Δ = F_p, normalized to 1).
Write e1 u^x = e1 + e2 δ_x, e1 w = e1 + e2 c; gauge e1 → e1 + e2 h changes δ_x by mu^{Cx}τ_x(h) - h and c by
κσ^{-1}(h) - h.
*Cohomology of the u-part.* L2 = ⊕_k K z^k ⊕ PP, PP the principal parts at closed points of G_m. With the action
f ↦ mu^{Cy}τ_y(f), Kz^k is the character χ_k(y) = mu^{(C+kI)y}, and PP is a direct sum of induced modules (free
action, §1), so H^1(Z^2, PP) = 0 = H^0(Z^2, PP). For a nontrivial character H^0 = H^1 = 0 (Koszul: if χ(e_i) ≠ 1 put
h = δ_{e_i}/(χ(e_i) - 1)). Z^2 is of type FP, so cohomology commutes with the direct sum.
**(a) C ∉ ZI.** All χ_k are nontrivial, so after gauge δ = 0; then e1 u^x w = e1 + e2 c and
e1 w u^{P^{-1}x} = e1 + e2 mu^{Cy}τ_y(c) (y = P^{-1}x) give c ∈ H^0 = 0, and the remaining gauge is h ∈ H^0 = 0.
So Ext^1(N0, S) = 0 and Hom(K_0, S) = 0.
**(b) C ∈ ZI.** After the z^m gauge C = 0, S = N0^κ, and κ is not σ-twisted-trivial (otherwise S ≅ N0). Only χ_0 is
trivial: after gauge δ_x = A_x ∈ K with A: Z^2 → K additive, and the w-relation gives c + κσ^{-1}(A_{Py}) = A_y + τ_y(c);
so τ_y(c) - c ∈ K for all y, whence c ∈ K (components in Kz^k, k ≠ 0, and in PP vanish), and
  (R_A)  κσ^{-1}(A_{Py}) = A_y,  equivalently σ(A) = σ(κ)·P A for A = (A_1, A_2) (P symmetric).
Remaining gauge: h ∈ K (c ↦ c + (T - 1)h, T := κσ^{-1}).
*The quotient condition.* Checker (5): v d = e2 [Tc - c + A_1 - cz + Δ_κ(g)], Δ_κ(g) = T^2 g + κτ_1σ^{-1}g - (3+z)Tg + (1+z)g
(§2 with C = 0). So v d = 0 iff Δ_κ(g) = cz + c - Tc - A_1. Note ker(1 - T) on K is 0 (y = κσ^{-1}y would make κ trivial).
Expand g at ∞ (degree n): if n ≥ 1 the z^{n+1}-coefficient gives (1 - T)g_n = 0, impossible; so n ≤ 0, the
z^1-coefficient gives c = (1 - T)g_0, and the z^0-coefficient (A^κ_0 = (1 - T)^2, checker (6)) gives
  (1 - T) g_{-1} = -A_1.                                                                                   (†)
If A = 0, the gauge h = g_0 makes c = 0: the class is 0. So a nonzero class in the kernel needs A ≠ 0.
*Solving (R_A).* If A_1 = 0 then (R_A) gives A_2 = 0; so A_1 ≠ 0. If A_1, A_2 are F_p-independent, r = A_2/A_1 ∉ F_p
satisfies σ(r) = (1 + r)/(2 + r). Write r = a/b in lowest terms in the UFD F; gcd(a+b, a+2b) = gcd(a, b) = 1, so
σ(a) = ε(a+b), σ(b) = ε(a+2b) with ε = c'mu^m a unit. Let Q = conv(N(a) ∪ N(b)); since a = 2(a+b) - (a+2b),
b = (a+2b) - (a+b), conv(N(a+b) ∪ N(a+2b)) = Q, hence PQ = m + Q. A polygon or segment Q would give a finite P-stable
set of edge directions, impossible for hyperbolic P; so Q is a point, a, b are monomials at the same exponent, r ∈ F_p:
contradiction. So A_2 = λA_1 with λ ∈ F_p, and (R_A) gives λ^2 + λ - 1 = 0 and
κ = θ^{-1} A_1/σ^{-1}(A_1) with θ = 2 + λ (θ^2 - 3θ + 1 = 0). Gauge e2 → e2 A_1: κ = ξ := θ^{-1} ∈ F_p^×, A_1 ∈ F_p^×
(ξ ≠ 1, and ξ is twisted-nontrivial: σ^{-1}(k)/k ∈ F_p^× forces k monomial and then = 1). Checker (4): the module E
with these data satisfies all relations, and fails them for a wrong λ or ξ. θ ∈ F_p iff p = 5 or p ≡ ±1 mod 5
(checker_fp (a)); for other p case (b) has A = 0 and we are done.
*The obstruction.* Now T = ξσ^{-1}, (†) has the unique solution g_{-1} = γ := -A_1/(1 - ξ) ∈ F_p^× (checker_fp (d)),
after the gauge c = 0, g_0 = 0. The z^{-1}-coefficient requires
  A^ξ_{-1}(γ) + (1 - ξσ^{-1}) g_{-2} = 0,  A^ξ_{-1}(γ) = γ(ξ^2 - 3ξ + 1) + γξ mu1^{-1}   (checker (6)).
(F1) holds verbatim for 1 - ξσ^{-1} (ξ a constant: the extremal denominator factor in its σ-orbit survives), so
g_{-2} ∈ F. On the infinite σ-orbit O of m0 = (-1, 0) the coefficient of (1 - ξσ^{-1})y at P^j m0 is y_j - ξ y_{j+1},
so Φ(f) := Σ_j ξ^j f_{P^j m0} vanishes on (1 - ξσ^{-1})F (telescoping, finite support). (0,0) ∉ O, so
Φ(A^ξ_{-1}(γ)) = γξ ≠ 0: no g_{-2} ∈ K, hence no g ∈ K((1/z)) ⊇ L2. Checker_fp (c) verifies Φ on random images and
the non-solvability on a box. So the kernel is 0 and Hom(K_0, S) = 0. ∎

## 4. Corollary C and Remark D

*C.* By W12-C Corollary 3 (audited), M_2 has length 2 iff K_0 has no nonzero f.d. quotient; such a quotient has a
simple f.d. quotient S, S ≇ N0 (Theorem 2 of W12-C), dim S ≥ 2 (Theorem B). ∎
*D.* (u1 - 1, u2 - 1) is α-stable (α(u^x - 1) = u^{Px} - 1), so M̄(u1-1, u2-1) is an A-submodule of M̄
(m w = w α^{-1}(m)); the quotient is free of rank 2 over C1/(u-1) = K, with ē w^2 = ē(2w - 1), i.e. (w - 1)^2 = 0.
Every finite α-orbit of closed points (e.g. all points with coordinates in F̄_p^×, and u = mu^{C} for C ∈ Z[P])
gives such a quotient. Any f.d. quotient V of M_2 reduces to a K-finite quotient of M̄ of the same dimension
(lattice π(ēB_O + ēwB_O), W12-C §5), but the converse fails already in dimension 2 at u = 1 (the lift is the
non-split N0-by-N0 quotient excluded by W12-C Theorem 2, whose obstruction sits in the z^{-1}-coefficient). The
slope-0 part at v_∞ (d = z[(1 - w) + z^{-1}d̄]) shows V ⊗ K((1/z)) is a quotient of a B̂-rank-one module with
w ≡ 1 mod 1/z on its generator; this is again no dimension bound (B̂ has f.d. quotients of every dimension at
periodic characters). The two local pieces must be glued; the gluing is the constant-form statement below.

## 5. What is missing (exact)

For dim S ≥ 2 the proof of §1 needs: (i) a u-stable K[z^{±1}]-lattice (this exists: transport along the free
Z^2-orbits, using that the complement of a finite set in Z^2 is connected, as in the H^1 argument); (ii) u-stable
lattices at 0 and ∞ (W7-P2 Lemma 3); (iii) the resulting vector bundle on P^1_K with Z^2-action split
equivariantly into a constant one. (iii) is where rank one is special: for rank one, Lemma 2 forces degree 0; in
higher rank the Harder–Narasimhan pieces are constant (H^0 of the top-slope twist is a u-stable K-form), but the
equivariant extension classes between pieces lie in ⊕_k H^1(Z^2, Hom ⊗ Kz^k) and are not shown to be constant.
Given the constant form, the test of §2–3 becomes a finite computation for each simple K-finite
C1[w^{±1};α]-module V_0 (top-coefficient argument at ∞ plus orbit functionals); that classification is also open.

## 6. Cycle record

TASK / MODE / RESULT: W13-C-quotient-classification / FALSIFY / partial classification: all one-dimensional S
classified and excluded (Theorems A, B); the v_0-reduction is shown not to bound dimensions (Remark D); exact
obstruction isolated (simple S of dimension ≥ 2; missing constant-form theorem). No counterexample; S at d undecided.
CLAIM AND SCOPE: R_P with P = [[2,1],[1,1]], every prime p, the single anchor d = w^2 + w(u1-3-z) + 1 + z.
Theorem A holds for every R_{C2}-module of dimension one (any anchor); Theorem B is for this d.
EVIDENCE: proofs §1–4; lane_W13_C_check_symbolic.py (module relations for S_{C,κ} and for the extension E, the v·d
formulas, z-coefficient recursions, A^ξ_{-1}); lane_W13_C_check_fp.py (θ ∈ F_p criterion, F_p linear-algebra
non-solvability on boxes, orbit functional on random images). Box searches are illustrations only.
FIRST GAP: "Hom(K_0, S) = 0 for every simple f.d. R_{C2}-module S with dim_{L2} S ≥ 2" — not proved; no
classification of such S; the needed input is an equivariant constant-form theorem for f.d. R_{C2}-modules.
SURVIVING CONDITIONAL SUFFIX: if every simple f.d. R_{C2}-module of dimension ≥ 2 has Hom(K_0, S) = 0 (in
particular if K_0 has no such quotient), then K_0 is simple, M_2 has length 2, and S holds at d for all a ≠ 0, B
(W12-C Corollary 3, W10-R1 §5, W6-H Theorem A C2 version, W3 Proposition 6).
NON-CLAIMS: no claim that K_0 is simple or that M_2 has infinite length; no classification of f.d. modules of
dimension ≥ 2; the constant-form statement is not claimed (not even for B-modules); no claim for other P (Theorem
B uses det(P - I) = -1, the commutant of P, and the specific coefficients); no novelty claim (the rank-one
argument imitates the Schäfke–Singer/difference-Galois pattern and W12-C's computations).
LEDGER: CF-44 refine: one-dimensional S ≇ N0 excluded (Theorem B), including the twisted-trivial
S = N0^{θ^{-1}} with nonzero Ext^1 for p = 5, p ≡ ±1 mod 5; reopen condition becomes 'a simple f.d. S of dimension ≥ 2
with Hom(K_0,S) ≠ 0'. Proposed new row: 'v_0-reduction to the z-free module M̄ as a dimension bound for f.d.
quotients of M_2: DEFEATED (M̄ has K-finite quotients at every finite α-orbit; the u = 1 quotient of dimension 2
does not lift); reopen with an argument that couples the v_0 and v_∞ lattices (constant form)'.
NEXT DISTINCT ACTION: prove the constant-form theorem for f.d. R_{C2}-modules (equivariant splitting of the
u-stable bundle on P^1_K, using w as well as u), or, more narrowly, for f.d. quotients of M_2 (cyclic, with the
slope-0 structure at ∞); then classify simple K-finite C1[w^{±1};α]-modules of dimension ≥ 2 against §2–3.
