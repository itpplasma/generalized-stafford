# Unit-end anchors of higher w-length in R_P: seeds, saturation and rank reduction

Wave-10 lane evidence (task W10-R1-rank-s), 2 November 2026. Independent proof-audit
(note sha256 edc8df1a...0d81): (T) seed-torsion criterion, (S) saturation, T1, Lemma B0
and Corollary B PASS ('Phi-stable' means Phi(Λ) = Λ). (RR) rank reduction: core PASS,
REPAIR: the reduced anchors d'' have w-length exactly s (Q_i B-torsion-free), and for
r = 2 they include the both-ends-non-unit residue (R2b), which the §0/§6(i) text omits.
(O) rate obstruction: instance computation PASS ((r_+, r_-) = (-1, 0) proved by strict
domination for d = w^2 + w(u1-3-z) + 1 + z); REPAIR: the claim needs F Phi-stable (use
F = Σ_j F_y w^j, 0 <= j < |b|) and Q B-torsion-free. Irreducibility of E_d and infinite
length of M_2 for the instance remain unproved. Checker:
`python3 -I research/lane_W10_R1_check.py` (13 illustrations, char-0 specialization).

---

# Residue (R1), w-length r >= 2: seed-torsion goodness, saturation, rank reduction, and a rate obstruction

Wave-10 worker note, task W10-R1-rank-s, mode DISCOVER, 2 November 2026. No independent review.
Notation as in docs/lane-W9-R1-unit-end-r1.md (audited; integrated version of the W9-R1 note), W7-P2, W8-P,
W9-R2. R = R_P, C1 = K[u^{±1}], C2 = K[z^{±1}], L2 = K(z), B = L2*Z^2, R_{C2} = ⊕ w^n B, D_B = Frac B,
Phi = right multiplication by w. For an R_{C2}-module Q, a *lattice* is a finitely generated R-submodule
X ⊆ Q with X R_{C2} = Q. Q is *good* if G(X) holds for every lattice X. (Coordinator note: goodness of the
factors of M_2 is SUFFICIENT for S at d, not necessary; only the lattice D̄ of M_2 is needed. Nothing below
claims necessity.) All modules Q below are finitely generated R_{C2}-subquotients of some M_2 = R_{C2}/dR_{C2}, so all
their lattices are finitely generated Goldie-torsion R-modules (W9-R1 §4).

## 0. Results

* **Theorem T (seed-torsion criterion).** For γ = z^a w^b with b ≠ 0 let R_γ = ⊕_k C1 γ^k (a skew Laurent
  subring of R) and T_γ(Q) = {q ∈ Q : q d' = 0 for some 0 ≠ d' ∈ R_γ}. Then T_γ(Q) is an R-submodule of Q.
  Put N_γ(Q) := T_γ(Q) R_{C2}. If Σ_γ N_γ(Q) = Q (finitely many γ suffice), then Q is good.
  Inputs: W5 Corollary 4.1 (G(R/d'R) for every 0 ≠ d' ∈ C1[(z^a w^b)^{±1}], b ≠ 0; PR-7 review level),
  W3 Theorem 4, L1b 1.1.
* **Lemma S (saturation).** For every R_{C2}-submodule Q' ⊆ Q: N_γ(Q') = N_γ(Q) ∩ Q'. Hence for each γ the class
  {Q : N_γ(Q) = Q} is closed under submodules and quotients, and for B-torsion-free Q and a submodule
  Q' with Q/Q' finite-dimensional over L2, N_γ(Q') ≠ 0 iff N_γ(Q) ≠ 0. Two Phi-stable finitely generated
  B-lattices of the same D_B[w^{±1}]-module are commensurable (common sublattice of finite L2-codimension; M1).
* **Corollary T1.** A 1-critical Q with N_γ(Q) ≠ 0 for some γ is good. More generally Q is good as soon as
  Q / Σ_γ N_γ(Q) is good.
* **Corollary B (rank one, residue type (b)).** Let Q be a B-torsion-free R_{C2}-module of B-rank one,
  E = Q ⊗_B D_B. If E contains SOME Phi-stable B-lattice that is free over B (equivalently, Q is commensurable
  with a free one), then Q is good. In particular (b) is closed whenever Q** (the reflexive hull) or any
  commensurable lattice is free. The W9-R1 §6(b) remark is supplied with a proof (Lemma B0): a Phi-stable
  principal lattice jB has Phi(j) = j b' with b' ∈ B^×.
* **Proposition RR (rank reduction).** Let d have unit ends and w-length r. Let 0 = E_0 ⊂ ... ⊂ E_k = E_d be a
  composition series of E_d = M_2 ⊗_B D_B as D_B[w^{±1};α]-module, s_i = rank(E_i/E_{i-1}), F_i = M_2 ∩ E_i.
  Then for each i and each lattice X of Q_i = F_i/F_{i-1} and each 0 ≠ q ∈ X there is 0 ≠ d'' ∈ R of
  w-length ≤ s_i with q d'' = 0, and G(R/d''R) ⇒ G(X). Consequently:
  if E_d is reducible (k ≥ 2), S at d follows from G at finitely many anchors of w-length ≤ r - 1
  (with arbitrary, possibly non-unit, ends).
  For r = 2: S at a unit-end anchor with reducible E_d follows from G at w-length ≤ 1 anchors; those with two
  unit ends are covered by W9-R1 Theorem 1, those with one unit end are the (R2a)/R2-1/FL' territory of W9-R2.
* **Proposition O (rate obstruction to seeds).** If N_γ(Q) ≠ 0 for some γ = z^a w^b (b ≠ 0), then E = Q ⊗ D_B
  contains a nonzero Phi-stable subspace F such that, for v ∈ {v_∞, v_0}, every 0 ≠ y ∈ F has forward and
  backward Phi-rates (defined in §5) with r_+^v(y) + r_-^v(y) = 0; if E is irreducible this holds for every
  0 ≠ y ∈ E. Example: for d = w^2 + w(u1 - 3 - z) + 1 + z (unit ends,
  not end-dominant, M_2 maps onto the natural module L2, so M_2 is not simple), the class ē has
  (r_+, r_-) = (-1, 0) at v_∞. Hence, IF E_d is D_B-irreducible, N_γ(M_2) = 0 for every γ: no seed reaches M_2.
  This is an exact obstruction to the seed method, not to S (if M_2 has finite length, Theorem A applies).

## 1. Theorem T

*R_γ is a subring normalized by z and w.* For c ∈ C1: γ c = z^a α^b(c) z^{-a} γ and z^a C1 z^{-a} = C1 (z u^x z^{-1} =
mu^x u^x, z fixes K), so R_γ = C1[γ^{±1}; φ_γ] is a skew Laurent ring over the Noetherian domain C1, hence a
Noetherian domain, hence right Ore. z γ z^{-1} = γ and w γ w^{-1} = γ (z, w commute), z C1 z^{-1} = C1,
w C1 w^{-1} = C1. So z^{±1} R_γ z^{∓1} = R_γ = w^{±1} R_γ w^{∓1}.

*T_γ(Q) is an R-submodule.* It is the R_γ-torsion part of Q, an additive subgroup (right Ore), stable under
R_γ. If q d' = 0 then (q z)(z^{-1} d' z) = 0 and (q w)(w^{-1} d' w) = 0 with z^{-1}d'z, w^{-1}d'w ∈ R_γ \ 0;
likewise for z^{-1}, w^{-1}. R is generated as a ring by C1 ⊂ R_γ, z^{±1}, w^{±1}.

*Every finitely generated R-module Y that is R_γ-torsion has G.* Y is a quotient of ⊕_i R/d_iR with
0 ≠ d_i ∈ R_γ = C1[γ^{±1}] (Γ'-support in the coset <γ>, γ ∉ <z>). W5 Corollary 4.1 gives G(R/d_iR); a finite
direct sum has G (L1b 1.1, the modules being Goldie-torsion); G passes to quotients (lift x, use the same h).

*Proof of Theorem T.* By Noetherianity Q = Σ_{j=1}^m N_{γ_j}(Q). Let X be a lattice, X_j := X ∩ T_{γ_j}(Q),
finitely generated R-modules (R Noetherian), R_{γ_j}-torsion, hence G(X_j), hence G(X') for X' := Σ_j X_j
(quotient of ⊕ X_j). For t ∈ T_{γ_j}(Q) there is c ∈ C2 \ 0 with tc ∈ X (right Ore, X R_{C2} = Q), and
tc ∈ T_{γ_j}(Q) because T_γ(Q) is R-stable and C2 ⊂ R. So X_j R_{C2} ⊇ T_{γ_j}(Q), X' R_{C2} = Q, and X/X' is
finitely generated with (X/X')_{C2} = 0, i.e. C2-torsion: G by W3 Theorem 4. Extension closure gives G(X). ∎

## 2. Lemma S and Corollary T1

N_γ(Q') ⊆ N_γ(Q) ∩ Q' is clear. Conversely let x ∈ N_γ(Q) ∩ Q', x = Σ t_i r_i (t_i ∈ T_γ(Q), r_i ∈ R_{C2}).
A common right denominator gives r_i = s_i c^{-1} (s_i ∈ R, c ∈ C2 \ 0), so xc = Σ t_i s_i ∈ T_γ(Q) (R-stable)
and xc ∈ Q'. Thus x = (xc)c^{-1} ∈ (T_γ(Q) ∩ Q')R_{C2} = N_γ(Q'). ∎
Closure: for ONE γ, N_γ(Q) = Q gives N_γ(Q') = Q' for every submodule Q' (for a sum over several γ,
closure under submodules is not claimed; only the one-γ form is used below). Quotients:
the image of T_γ(Q) lies in T_γ(Q/Q').
Commensurable: if Q is B-torsion-free and Q/Q' finite-dimensional, N_γ(Q') is the kernel of N_γ(Q) → Q/Q';
a nonzero R_{C2}-submodule of a B-torsion-free module contains a copy of B, hence is infinite-dimensional.
For two Phi-stable f.g. B-lattices Q1, Q2 of E: Q1 ∩ Q2 is f.g. and Phi-stable and Q1/(Q1∩Q2) embeds in
E/Q2, which is B-torsion; it is an R_{C2}-module f.g. over B, so finite-dimensional by W8-P Theorem M1. ∎

*Corollary T1.* If Q is 1-critical and N := N_γ(Q) ≠ 0, then N_γ(N) = N (Lemma S), so N is good
(Theorem T), Q/N has Krull dimension 0, i.e. finite length, so good (W9-R1 Theorem 2(a)), and Q is good by
extension closure (W9-R1 Theorem 2(b)). The general statement is the same argument with N = Σ N_γ(Q)
(apply Theorem T to N, whose T_γ contain those of Q). ∎

## 3. Corollary B (rank one)

*Lemma B0.* Let P' = jB ⊆ E be Phi-stable, j ≠ 0. Then Phi(j) = j b' with b' ∈ B^×, and
P' ≅ R_{C2}/(w - b')R_{C2}.
*Proof.* Phi(j) ∈ P' gives Phi(j) = jb'; Phi^{-1}(j) = jb'' gives j = Phi(jb'') = j b' α^{-1}(b''), so
b'α^{-1}(b'') = 1 (E is D_B-torsion-free of rank one, jβ = 0 ⇒ β = 0). In the Noetherian domain B a right
invertible element is a unit. The map R_{C2} → P', 1 ↦ j, kills w - b'; R_{C2}/(w - b')R_{C2} ≅ B (W7-P2 §1
injectivity) maps onto P' ≅ B by β ↦ jβ, an isomorphism. ∎ (This proves the W9-R1 §6(b) remark: a
Phi-stable PRINCIPAL lattice has a unit gauge. Whether every Phi-stable rank-one lattice is commensurable
with a principal one is NOT proved.)

*Proof of Corollary B.* Let P' ⊆ E be a Phi-stable free lattice; by Lemma B0, P' ≅ R_{C2}/(w + u^y ρ0)R_{C2}
(every unit of B is u^y f). Q ∩ P' has finite L2-codimension in Q and in P' (Lemma S).
(i) P' has no nonzero finite-dimensional quotient: by W7-P2 Theorem 1 every nonzero proper submodule of P' has
finite-dimensional nonzero cokernel, so P' is simple, Q ∩ P' = P', and Q ⊇ P' with Q/P' finite-dimensional:
Q is good (finite length extensions, W9-R1 Theorem 2(a),(b)).
(ii) Otherwise W9-R1 Proposition D gives h ∈ L2^×, κ ∈ K^× with (jh)(w + κu^y) = 0. So jh ∈ T_w(P') and jh
generates P' over B (h ∈ B^×), hence N_w(P') = P'. By Lemma S, N_w(Q ∩ P') = Q ∩ P', so Q ∩ P' is good
(Theorem T), and Q is good since Q/(Q ∩ P') is finite-dimensional. ∎

## 4. Proposition RR

F_i = M_2 ∩ E_i are R_{C2}-submodules (E_i Phi-stable D_B-subspaces of E_d ⊇ M_2 ≅ B^r). Q_i = F_i/F_{i-1}
embeds in E_i/E_{i-1}, is B-torsion-free, f.g. over B, and spans E_i/E_{i-1} (x ∈ E_i ⇒ xβ ∈ M_2 for some
β ≠ 0). Let X be a lattice of Q_i and 0 ≠ q ∈ X.
(1) qR_{C2} ⊗ D_B is a nonzero Phi-stable subspace of the irreducible E_i/E_{i-1}, hence all of it; so
Q_i/qR_{C2} is B-torsion, f.g. over B, with bijective Phi: finite-dimensional by M1. Hence (X/qR)_{C2} =
Q_i/qR_{C2} has finite length and G(X/qR) holds (W6-H Theorem A, C2 version).
(2) q, qw, ..., qw^{s_i} are D_B-dependent in E_i/E_{i-1}: Σ_n q w^n β_n = 0, β_n ∈ D_B not all 0. Bring
the β_n to a common right denominator in B and then the B-coefficients to a common right denominator in C2:
β_n = t_n c^{-1}, t_n ∈ T = ⊕ u^x C2 ⊂ R. Then d'' := Σ_{n=0}^{s_i} w^n t_n ∈ R \ 0, q d'' = 0, w-length ≤ s_i.
(3) qR is a quotient of R/d''R, so G(R/d''R) ⇒ G(qR); with (1) and L1b 1.1, G(X).
If k ≥ 2, every s_i ≤ r - 1; all Q_i good ⇒ M_2 good (W9-R1 Theorem 2(b),(d)) ⇒ G(R/dR) ⇒ S at d
(W3 Proposition 6). Only the lattices induced from D̄ are actually needed. ∎
Remark. For s_i = 1 one may choose q to improve d'': if Phi(q) = qβ with β ∈ B then d'' = wc - t with
c ∈ C2 \ 0 (a unit end). Whether some q ∈ X has Phi(q) ∈ qB is the rank-one question of §3 again.
If k = 1 (E_d irreducible), every nonzero submodule of M_2 has finite-dimensional cokernel (M1), so M_2 is
either of finite length (G by Theorem A) or 1-critical of infinite length; Proposition RR gives nothing then.

## 5. Proposition O (rate obstruction)

Let v ∈ {v_∞, v_0} on D_B (α-invariant valuation with value group Z, W8-P §2), 𝒪 its valuation ring,
t ∈ {z^{-1}, z} a normal uniformizer (t u^x t^{-1} ∈ K^× u^x). For a f.g. 𝒪-lattice Λ (f.g. 𝒪-submodule
spanning a finite-dimensional D_B-space F) put |y|_Λ = max{k : y ∈ Λt^k}; then |yβ|_Λ = |y|_Λ + v(β) and two
lattices give norms differing by a bounded amount. Define r_±(y) = lim_{n→∞} |y w^{±n}|_Λ / n when it exists
(independent of Λ).
*Claim.* If F carries an 𝒪-lattice Λ with Λγ = Λ, γ = z^a w^b (b ≠ 0), then for every 0 ≠ y ∈ F,
r_+(y) = -a v(z)/b and r_-(y) = +a v(z)/b; in particular r_+(y) + r_-(y) = 0.
*Proof.* z commutes with w, so y γ^n = y w^{bn} z^{an}, and |yγ^n|_Λ = |y|_Λ (Λγ^{±1} = Λ). Hence
|y w^{bn}|_Λ = |y|_Λ - an v(z) for all n ∈ Z, and |y w^{bn+j}|_Λ = |y w^j|_Λ - an v(z) (0 ≤ j < b). ∎
*Seeds give such lattices.* Let 0 ≠ y ∈ T_γ(Q), y d' = 0 with d' = Σ_{k=k0}^{k1} γ^k c_k, c_k ∈ C1, c_{k0}c_{k1} ≠ 0.
γ normalizes 𝒪 (v is α-invariant and z u^x z^{-1} ∈ K^× u^x), and every nonzero c ∈ C1 is a unit of 𝒪 (v(c) = 0).
Put Λ_y := Σ_{k0≤k<k1} yγ^k 𝒪, a f.g. right 𝒪-module spanning F_y := Σ_k yγ^k D_B. From
yγ^{k1} = -Σ_{k<k1} yγ^k c_k c_{k1}^{-1} and yγ^{k0} = -Σ_{k>k0} yγ^k c_k c_{k0}^{-1} we get Λ_yγ = Λ_y.
If E is D_B-irreducible, Σ_{0≤j<b} F_y w^j is Phi-stable (F_y w^b = F_y γ z^{-a} = F_y) and nonzero, hence = E,
and Λ_E := Σ_{0≤j<b} Λ_y w^j (w normalizes 𝒪) is an 𝒪-lattice of E with Λ_E γ = Λ_E (γ commutes with w).
**Proposition O (exact form).** If E = Q ⊗_B D_B is D_B-irreducible and some 0 ≠ y ∈ E has
r_+^v(y) + r_-^v(y) ≠ 0 for v = v_∞ or v = v_0, then N_γ(Q) = 0 for every γ = z^a w^b, b ≠ 0. Without
irreducibility: N_γ(Q) ≠ 0 forces a nonzero γ-stable subspace F_y ⊆ E on which all rates satisfy r_+ + r_- = 0. ∎

*Example.* d = w^2 + w(u1 - 3 - z) + 1 + z ∈ R_P: b_2 = 1, b_1 = u1 - 3 - z, b_0 = 1 + z, unit ends;
v_∞(b_n) = (-1, -1, 0), v_0(b_n) = (0, 0, 0): no end dominance (W8-P FL, W9-R2 FL' do not apply).
Natural quotient: 1·(w^n u^x f) = f in L2, so 1·d = 1 + 1 - 3 - z + 1 + z = 0, and M_2 → L2, class(1) ↦ 1,
is onto: M_2 is not simple. Rates at v_∞ for Λ0 = ē𝒪 + ēw𝒪 (a lattice of E_d): write ēw^n = ē p_n + ēw q_n;
p_{n+1} = -b_0 α^{-1}(q_n), q_{n+1} = α^{-1}(p_n) - b_1 α^{-1}(q_n); induction gives v(q_n) = -(n-1),
v(p_n) ≥ -(n-1) for n ≥ 1 (the term b_1α^{-1}(q_n) strictly dominates). Backward: ēw^{-n} = ē p'_n + ēw q'_n with
p'_{n+1} = α(q'_n - b_1 b_0^{-1} p'_n), q'_{n+1} = -α(b_0^{-1}p'_n), giving v(p'_n) = 0, v(q'_n) = 1 for n ≥ 1.
So r_+(ē) = -1, r_-(ē) = 0 at v_∞, sum -1 ≠ 0. By Proposition O, IF E_d is irreducible, N_γ(M_2) = 0 for all γ.
*Irreducibility is not proved.* A rank-one quotient of E_d is a solution β ∈ D_B of
βα^{-1}(β) + βb_1 + b_0 = 0; at v_0 this forces v_0(β) = 0 and c = in_0(β) ∈ L1 = K(u1, u2) with
c α^{-1}(c) + c(u1 - 3) + 1 = 0, i.e. a rank-one quotient of the z-free anchor w^2 + w(u1-3) + 1 over L1. A
divisibility argument gives c = κu^y α^{-1}(D)/D (D ∈ C1) and excludes monomial c; the general case is open.
Nor is infinite length of M_2 known: the only one-dimensional quotients of type V_{M,κ} with monomial gauge are
the natural one. If M_2 has finite length, G(R/dR) holds by Theorem A.

## 6. Residue after this note (unit ends)

By Corollary T1, Corollary B and Proposition RR, S at a unit-end anchor d of w-length r follows unless one of:
(i) G fails to be known at some anchor of w-length < r (any ends) produced in Proposition RR — i.e. the
    unit-end residue for length r is reduced to all anchors of length < r plus case (ii);
(ii) E_d is D_B-irreducible, M_2 has infinite length, and N_γ(M_2) = 0 for all γ (Proposition O shows the last
    condition is forced by a rate mismatch r_+ + r_- ≠ 0 at v_∞ or v_0, so seeds cannot be the universal tool);
(iii) rank-one factors whose generic line has no Phi-stable free lattice (they also fall under (i) for r ≥ 2).
FIRST GAP: in case (ii), "a 1-critical M_2 of infinite length with irreducible generic fibre is good". The
seed mechanism can only produce Phi-stable subspaces with r_+ + r_- = 0; infinite length is plausibly tied to
such a "constant" part (Proposition C of W8-P, Proposition O of W9-R2), but no proof is given.

## 7. Non-claims

The goodness of every 1-critical factor is NOT proved; type (a) is reduced, not closed; type (b) is closed only
when a commensurable free lattice exists. No counterexample to S is claimed: Proposition O obstructs a method.
Irreducibility and infinite length of the example are not proved. Theorem T rests on W5 Corollary 4.1 (PR-7
review level), W3 Theorem 4, L1b 1.1; Corollary B on W9-R1 Proposition D (audited) and W7-P2 Theorem 1;
Proposition RR on W8-P M1 and W6-H Theorem A. The checker verifies identities and valuations in a generic
model only. No novelty claim.
