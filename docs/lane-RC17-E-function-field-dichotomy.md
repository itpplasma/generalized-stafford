# Function fields of 1-critical modules at finite centre: dimension cost and layered anchors

**Question.** Let R be simple right Noetherian of Krull dimension 2 with finite
centre. Can the function field E(C) of a 1-critical cyclic torsion module C be
algebraic over F_p? If E(C) contains a transcendental element, does it
organize the places of C and produce a generator, as central parameters do in
the characteristic-zero proofs?

**Answer.** Partial.
- Every known module with algebraic E(C) lives in Krull dimension at least 3. A
  fixed commutative point of height 2 costs one dimension (Theorem 1).
- Rank-one anchors of layered rings have a transcendental element in E(C)
  unless one hyperbolic rank-2 layer has a finite-codimensional stable right
  ideal (Theorem 5). That case is the wall (W).
- A transcendental endomorphism gives a generator by a Chinese-remainder pencil
  under a finiteness condition (R2). Power and Frobenius pencils fail (Section 3).

Results of task RC17-E. CC marks a step checked line by line by the
controller. No step has had an independent audit.

## 0. Setting

R is simple, right Noetherian and not Artinian. Modules are right modules, and
Kdim is right Krull dimension. For a 1-critical C,

    E(C) = lim_{0 != C' ⊆ C} Hom_R(C', C),                                  (0.1)

the endomorphism ring of C modulo modules of finite length. A nonzero element
of E(C) is injective on its domain, because C has no nonzero submodule of
finite length. A *place* of C is a maximal submodule P, with S_P = C/P.

For R = T[w^{±1};α] with wt = α(t)w, the *anchor* is X = R/(w−1)R. It is T_T
with t·w = α^{-1}(t), and its submodules are the right ideals I of T with
α(I) = I. If T is an Ore domain, every R-map from a submodule into X is left
multiplication by some q ∈ Frac(T) with α(q) = q. For 1-critical X this gives
E(X) = Frac(T)^α.

## 1. Dimension cost of a fixed point

**Theorem 1.** Let R be right Noetherian and F ⊆ R be a commutative Noetherian subring with R flat as a
left F-module. Let n be a maximal ideal of F with dim F_n ≥ 2, and let l ∈ n
satisfy l·r = 0 ⇒ r = 0 in R. If R/nR has infinite length, then Kdim R ≥ 3. (CC; independent audit PASS, RC18-H)

*Proof.*
1. r ↦ l^i r induces R/lR ≅ l^iR/l^{i+1}R. The chain R ⊋ lR ⊋ l²R ⊋ … has all
   factors isomorphic to N = R/lR, so Kdim R ≥ Kdim N + 1.
2. Put I_k = n^k + lF and N_k = I_kR/lR. Flatness gives I_kR ≅ I_k ⊗_F R, hence
   N_k/N_{k+1} ≅ (I_k/I_{k+1}) ⊗_F R.
3. I_k/I_{k+1} ≅ (F/n)^{r_k} with r_k < ∞. If r_k = 0, Nakayama in
   F̄ = (F/lF)_n gives n^kF̄ = 0, so dim F̄ = 0. Krull's principal ideal theorem
   gives dim F̄ ≥ dim F_n − 1 ≥ 1. Hence r_k ≥ 1.
4. N_k/N_{k+1} ≅ (R/nR)^{r_k} is Noetherian of infinite length, so its Kdim is
   at least 1. This holds for every k, so Kdim N ≥ 2 and Kdim R ≥ 3. ∎

**Corollary 2.** Let R = C*Γ be a right Noetherian crossed product over a
commutative Noetherian domain C. Let m be a maximal ideal of height at least 2
whose stabiliser Γ_m contains an element x of infinite order. Then
Kdim R ≥ 3. (CC)

*Proof.* Take F = C. R = ⊕_g C ḡ is free over C, and each 0 ≠ l ∈ m is regular.
Since x̄m = mx̄, left multiplication by x̄ − 1 is an endomorphism λ of
R/mR = ⊕_g (C/m)ḡ. It maps the line at g onto the line at xg with a unit twist.
1. λ is injective: in each coset ⟨x⟩s the top x-exponent of the support of r
   moves up by one and cannot cancel.
2. 1̄ ∉ im λ: the image of an element supported in ⟨x⟩ has at least two support
   points, the top one shifted up and the bottom one kept.

So λ^k(R/mR) strictly decreases, R/mR has infinite length, and Theorem 1
applies. ∎

| Ring | Fixed point | Kdim | E of its anchor |
| --- | --- | --- | --- |
| FA-20: R' = T[w^{±1};α'] over C = K[u_1^{±1},u_2^{±1}] | m = (u_1−1, u_2−1), α'(m) = m | 3 or 4 | F_p (W23-C Theorem 3) |
| R_P (FA-12) | the same m, w acts by P | 3 or 4 | – |
| CF-16 ring k[u^{±1}]*⟨v_1,v_2,t⟩ | m fixed by σ | ≥ 3 | F_p |
| R_loc = K*(Z² ⋊_V Z), K = k(u_1,u_2) | augmentation ideal n of F = k[v_1^{±1},v_2^{±1}] | 3 | F_p |

For R_loc, Theorem 1 applies directly with F = k[v_1^{±1}, v_2^{±1}], l = v_1 − 1
and R/nR = ⊕_m t^m K, on which left multiplication by t − 1 is injective and not
onto. Its anchor X_loc = R_loc/(t−1)R_loc is cyclic, torsion and 1-critical
(Lemma 3 below and the chain n^kA_loc), and E(X_loc) = F_p. R_loc is a field
crossed product with faithful action, which PR-7 covers.

*Control.* In R_H every maximal ideal of F_p[q^{±1}][z^{±1}] meets F_p[q]∖0,
which consists of units of K_H. So nR_H = R_H, and Theorem 1 says nothing. This
agrees with Kdim R_H = 2 (RC14-G Corollary 6).

## 2. Layered anchors

**Lemma 3 (hyperbolic rank-2 layer).** Let A = Q*Z² with Q a division ring,
α ∈ Aut A with α(Q) = Q and α(Q·m_a) = Q·m_{Ma}. Suppose no eigenvalue of
M ∈ GL_2(Z) is a root of unity. Then every nonzero α-stable right ideal L of A
has dim_Q(A/L) < ∞. This is the proof of RC14-P Theorem 8, which uses only the
isomorphism A/L ≅ (A/L)^α and the action of M on supports. The exceptional
rays form a finite set of rational rays permuted by M^T, and hyperbolicity
makes it empty.

**Theorem 4 (two-ended layer).** Let T = D[z^{±1};θ] with D a division ring and
α ∈ Aut T. Let hT be a nonzero proper α-stable right ideal with normalised
generator h = c_0 + c_1z + … + z^m, c_0 ≠ 0. Then α(D) = D, α(z) = λz^ε with
ε = ±1, and q = z^m c_0^{-1} satisfies α(q) = q^ε. (CC)

*Proof.*
1. Units of T are dz^k. If α(d) = d'z^k with k ≠ 0 and d ≠ −1, then
   α(1+d) = 1 + d'z^k is not a unit. So α(D) = D, and surjectivity gives
   α(z) = λz^{±1}.
2. ε = 1. α(h) has degrees 0 to m and top coefficient N_m = λθ(λ)⋯θ^{m−1}(λ).
   Uniqueness of the normalised generator gives α(h) = hd with d ∈ D^×, so
   α(c_0) = c_0d and N_m = θ^m(d). Then
   α(q) = N_m z^m (c_0d)^{-1} = z^m d d^{-1} c_0^{-1} = q.
3. ε = −1. α(h) = h d z^{-m}. Comparing degrees 0 and −m gives
   α(c_0) = θ^m(d) and M_m = c_0d, where (λz^{-1})^m = M_m z^{-m}. Then
   α(q) = M_m z^{-m} θ^m(d)^{-1} = c_0 d d^{-1} z^{-m} = q^{-1}. ∎

So q (if ε = 1) or q + q^{-1} (if ε = −1) is α-fixed and transcendental over
F_p. Left multiplication by an α-fixed element of T commutes with
t ↦ α^{-1}(t), so it is an actual endomorphism of X. For ε = 1 every submodule of
X is gT with g ∈ T^α = D^α[q_0^{±1};θ_0], and J ↦ JT is a lattice isomorphism.
This is hypothesis (B1) of UM-33. If T^α is commutative, UM-31 gives the δ=1
normal form at X.

**Theorem 5 (layered inverse theorem).** Let T_0 be a division ring and
T_i = T_{i−1}*G_i with G_i ≅ Z or Z², T = T_n. Let α ∈ Aut T satisfy α(T_i) = T_i
for every i, and let α be hyperbolic on every rank-2 layer. Put
A_i = Frac(T_{i−1})*G_i. If X = T[w^{±1};α]/(w−1) is not simple, then
- (a) some rank-1 layer has a transcendental q ∈ A_i^α, and F_p[q] ⊆ E(C) for
  every 1-critical submodule C of X, or
- (b) some rank-2 layer A_i has a nonzero proper α-stable right ideal. It has
  finite codimension over Frac(T_{i−1}) by Lemma 3.

If (b) occurs at i = 1 with T_0 a field and T_1 = T_0[u_1^{±1},u_2^{±1}]
commutative and normalised by all G_j and by w, then Kdim R ≥ 3.

*Proof.*
1. Descent. Let I ⊆ T_i be nonzero, proper and α-stable. If IA_i = A_i, a common
   right denominator gives 0 ≠ c ∈ I ∩ T_{i−1}, and I ∩ T_{i−1} is again
   nonzero, proper and α-stable. T_0 has no such ideal, so the descent stops at
   some i ≥ 1 with IA_i ≠ A_i.
2. At that layer Theorem 4 gives (a) if G_i ≅ Z, and Lemma 3 gives (b) if
   G_i ≅ Z².
3. For f ≠ 0, f(q) acts injectively on J_{f(q)} = {t : f(q)t ∈ T}. X is uniform,
   so C ∩ J_{f(q)} ∩ f(q)^{-1}C is a nonzero submodule of C and gives a nonzero
   element of E(C).
4. In the case i = 1 the ideal has finitely many minimal primes, maximal of
   height 2 and permuted by α. Some α^k fixes one of them, and Corollary 2
   applies to R = T_1*Γ with w^k ∈ Γ_m. ∎

*Placement.*
- The anchor P of R_H satisfies (a) at layer 1, with h = z − q_1 and
  q = −q_1^{-1}z = −T, the τ-fixed element of UM-30.
- For u ∈ S_H^×, R_H/(w−u)R_H ≅ R_H/(w'−1)R_H with w' = u^{-1}w. The twist
  α' = Inn(u^{-1})∘α is layered with the same hyperbolic M, and the top layer has
  no finite-dimensional modules (RC14-P §6). So (b) cannot occur, and each such
  anchor is simple or has transcendental E on every 1-critical submodule
  (DI-130 at these anchors).
- FA-20's X' has Frac(T)^{α'} = F_p, so (b) holds at its commutative bottom
  layer, as Corollary 2 requires.

## 3. From E(C) to corrections

**B1 (integrality).** A φ ∈ E(C) has a largest domain dom φ, because two
representatives agree where both are defined. Put D_0 = C,
D_{k+1} = {x ∈ dom φ : φ(x) ∈ D_k} and C_∞ = ∩_k D_k. Then φ is an endomorphism
of some nonzero submodule iff C_∞ ≠ 0, and then φ ∈ End_R(C_∞). Call such φ
*integral*. Only integral φ give pencils s(φ)v of unbounded degree. When
rad C = 0, C_∞ can be zero. (CC)

**B2 (places over closed points).** Let φ ∈ End_R(C) be transcendental in E(C).
Call a place P *isolated* if no other place Q has C/Q ≅ C/P. For isolated P,
φ^{-1}(P) ∈ {P, C}, so φ(P) ⊆ P and φ induces φ_P ∈ End(S_P). Either φ_P is
algebraic with minimal polynomial π, and P ⊇ π(φ)C lies over the closed point π
of Spec F_p[X], or φ_P is transcendental. Since π(φ)C ≅ C has finite colength,
only finitely many isolated places lie over each π. (CC)

**B3 (Chinese-remainder pencil).** Let aR + vR = C. Let Σ(a,v) be the set of
places that are not φ-stable, together with the φ-stable places P with v̄ ≠ 0
and ā ∈ F_p[φ_P]·v̄ in S_P. Assume

    (R2)  Σ(a,v) is finite, consists of φ-stable places, and fewer than
          p^{deg π} of its places lie over each closed point π.

Then some s ∈ F_p[X] makes a + s(φ)v a generator of C. (CC)

*Proof.* At a φ-stable place with v̄ ≠ 0 the bad s satisfy
s(φ_P)v̄ = −ā. Nonzero elements of F_p[φ_P] are invertible in the division
ring End(S_P), so the bad s form at most one class modulo π, or at most one
value at a generic place. If v̄ = 0, then ā ≠ 0 and no s is bad. Choose s by the
Chinese remainder theorem outside the bad classes, then outside the finitely
many generic values. ∎

UM-31 is the case of one place mL per closed point, where (R2) holds. (R2) is
the rigidity statement that would replace Gabber involutivity, or the
hyperbolic escape of UM-34. The thick bad sets of DI-128 are failures of (R2).

**B4 (power and Frobenius pencils fail).** At a closed place, φ_P lies in a
finite field F_{p^d}, so k ↦ φ_P^k and k ↦ φ_P^{p^k} are periodic. If φ_P = 1 and
ā = −v̄ ≠ 0, then a + φ^k(v) and a + φ^{p^k}(v) lie in P for every k. In R_H's P
with φ = T the place e(T−1)R of UM-30 has φ_P = 1. Frobenius powers only
permute the conjugates of φ_P and cannot replace a central parameter. (CC)

**C1 (finite function field and the RC16 remainder).** Suppose E(C) is finite
and M ⊋ C is not isomorphic to C, while every element of M∖C generates a copy
of C (RC16 §6). Then Hom(C, M/C) is infinite. (CC)

*Proof.* End(C) ⊆ E(C) is finite. If Hom(C,M) were finite, M would be the finite
union of C and the images f(C). Each has infinite index, because nonzero
modules over the infinite simple ring R are infinite. Neumann's lemma forbids
this. The exact sequence 0 → End(C) → Hom(C,M) → Hom(C,M/C) finishes. ∎

If M/C = S is simple, then S is the type of infinitely many places of C, or
End(S) is infinite.

## 4. First gap and open questions

- **(W)** Let A = Q*Z² with Q a division ring and α hyperbolic, and suppose A has
  a nonzero proper α-stable right ideal. Does every layered
  R = T[w^{±1};α] with A as a layer have Kdim R ≥ 3? Theorem 1 proves this when
  A contains a commutative F as in its hypothesis. It is open for a nontrivial
  commutator class that still allows finite-dimensional modules, and for
  coefficients not normalised by the upper layers. With (W), every layered
  rank-one anchor at Kdim 2 is simple or has transcendental E.
- **(R2)** for an integral transcendental φ beyond UM-31.
- Outside the layered class there is no reduction: general 1-critical cyclic C,
  irreducible layers of rank at least 3 (R_3 of the catalogue), and R_ι (FA-44),
  whose Krull dimension is unknown.

## Cycle record

```text
TASK / MODE / RESULT: RC17-E / DISCOVER / partial, exact wall (W)
CLAIM AND SCOPE: Theorem 1 and Corollary 2 for any ring with a flat commutative subring, Theorems 4 and 5 for layered rank-one anchors, B1-B4 and C1 general
EVIDENCE: proofs above, controller-checked (CC), with an exhaustive finite-field check of Theorem 4 (1036 configurations, 0 failures) and of step 3 of Theorem 1 at FA-20's point, run by the executor in scratch
FIRST GAP: (W), then (R2)
NON-CLAIMS: no decision of the dichotomy for general C, no Kdim-2 module with algebraic E, no counterexample, no audit
LEDGER: FA-47, DI-138, DI-139, DI-140, DI-130 updated
NEXT DISTINCT ACTION: decide (W) for a hyperbolic rank-2 layer with nontrivial commutator class and a finite-dimensional periodic module
```
