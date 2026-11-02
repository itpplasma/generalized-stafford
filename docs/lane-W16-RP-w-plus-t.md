# R_P anchors d = w + t: Lemma 1 in every characteristic and a filtration obstruction (lane W16)

Lane W16-RP-w-plus-t, 2 November 2026. Independent proof-audit (note sha256 4428b4cd...f3e1,
checker ff9576df...92fb): Lemma 1 (all characteristics; generalizes the correct char-2
statement of the W3-B note), Corollary 1.1, Theorem O and Proposition N PASS. REPAIRS
(binding): (1) in Lemma 1(c), Corollary 1.1 and the scope paragraph read "T a right Ore domain
(so that D_T exists; in R_P, T is a Noetherian domain)" and take L >= 0; "S at (d,a,B) says
that the class of f d generates 𝔇 for some H". (2) 𝒰 is "the set of anchors w + t (t in T) in
(R2a) with t not z-free", uncovered by the explicit-condition producers only (segment window,
FL', R2-1, unit-end, unit-gauge, finite-T/T-torsion filtrations); for t in B^× in row 3 the
covering result is PR-42, not PR-40. On 𝒰, S still follows whenever M_1 or M_2 has finite
length (W6-H Theorem A; W9-R1 Theorem 2(a) with GT); that is undecided, including at d_*.
(3) Theorem O excludes only factors finite over T or T-torsion; read "horizontal (T-torsion)
factors (PR-31/32, W7-H Corollary Q)" instead of "horizontal anchors (PR-30..32)", and it does
not exclude finite length of M_1 or M_2. (4) Proposition N: title "M_2 is not simple at d_*";
"killed by u1 - 1" holds for the generator 1 only; "finite-length pieces do not suffice" is
withdrawn. Checker: `python3 -I research/lane_W16_check_lemma1.py`.

---

# W16-RP-w-plus-t: the normal form modulo w + t, the coverage of these anchors, and why the finite-T producer cannot reach the open ones

Wave 14 lane, 2 November 2026. Mode REPAIR (Lemma 1 of W3-B), then DISCOVER (anchors d = w + t).
Base: `generalized-stafford` main `0b5715d`. Worker note, no independent review.
Checker: `python3 -I check_lemma1.py` (in this directory; exact arithmetic over Z and F_2; ALL PASS).

**Notation.** As in the L4 note §2 and W9-R1/W10-R2. K = F_p(mu1,mu2), C1 = K[u1^±,u2^±],
C2 = K[z^±], T = ⊕ u^x C2 (quantum torus, K central), R = R_P = T[w^±;alpha] with w s = alpha(s) w,
so s w = w alpha^{-1}(s); alpha(mu^m u^x z^l) = mu^{Pm} u^{Px} z^l. D_T = Frac(T) (T is a two-sided
Noetherian domain). T_C1 = T localized at C1 \ 0 = K(u1,u2)[z^±;theta], a skew Laurent ring over a
field (left and right PID, units K(u)^× z^l). For s ∈ T_C1 \ 0, ℓ_z(s) = (top z-degree) − (bottom
z-degree). Every t ∈ T \ 0 is written t = Σ_{l=l0}^{l1} c_l z^l with c_l ∈ C1, c_{l0}, c_{l1} ≠ 0, so
ℓ_z(t) = l1 − l0. "u-monomial" = element of K^× u^x. G(X): for every x ∈ X and s ≠ 0 in R some h ∈ X
has X = (x + hs)R. Throughout d = w + t with t ∈ T \ 0 (w-length one, unit w-coefficient) and D = R/dR.

## 0. Results

* **Lemma 1 (repaired, every characteristic).** The W3-B statement holds with
  Q_{k-1} = −Q_k·alpha^k(t); char 2 is used only to drop this sign. Equivalently D ≅ 𝔇 :=
  ∪_L P_L^{-1} T ⊂ D_T (P_L = alpha^L(t)···alpha(t)), with w acting by Φ(x) = −t·alpha^{-1}(x).
  Checked on the three committed W3-B certificates with d = w + t (rows 12, 13, 17).
* **Corollary 1.1.** D is finitely generated over T iff t ∈ T^×. So among the anchors w + t, the
  finite-T producer PR-49 applies directly only to t ∈ T^× (already covered by PR-28 and PR-42).
* **Coverage (§2).** Not all anchors w + t are covered. The open ones form exactly the class
  𝒰: l0 ≤ 0 ≤ l1, l0 < l1, c_{l1} not a u-monomial if l1 > 0, c_{l0} not a u-monomial if l0 < 0.
  This is the w-length-one part of residue (R2a) of P-C1. Example: (u+1)(z+1) + w (W3-B rows 0-3).
* **Theorem O (obstruction).** If ℓ_z(t) ≥ 1, then no nonzero R-submodule of D is finitely generated
  over T. More precisely, every R-subquotient F of D that is not T-torsion is infinitely generated
  over T. So D has no finite filtration whose factors are each finitely generated over T or T-torsion.
  PR-49, the horizontal anchors (PR-30..32) and chart torsion (PR-26), combined in any finite
  filtration with extension closure, cannot prove S at any d ∈ 𝒰. The proof uses Lemma 1.
* **Proposition N (finite length fails inside 𝒰).** For every p, d_* = w − 1 + (1 − u1)z lies in 𝒰,
  and R/d_*R maps onto the R-module C2^triv (finite over T). So M_2(d_*) has a one-dimensional quotient
  and is not simple. The simplicity route of R2-1/W6-H Theorem A therefore cannot cover 𝒰 either.

## 1. Lemma 1

**Lemma 1.** Let T be any ring with an automorphism alpha and R = T[w^±;alpha], w s = alpha(s) w. Let
t ∈ T and d = w + t. Write r ∈ R as r = Σ_n w^n r'_n with r'_n ∈ T (w on the left), and let L ∈ Z
with r'_n = 0 for n < −L. Put Q_L = 1, Q_{k-1} = −Q_k alpha^k(t) (k ≤ L) and Φ_L(r) = Σ_n Q_{−n} r'_n.
(a) r − w^{−L} Φ_L(r) ∈ dR. (b) If t is regular in T, then w^{−L}T ∩ dR = 0, so Φ_L(r) = 0 iff r ∈ dR.
(c) Φ_L is right T-linear, Φ_{L+1}(r) = −alpha^{L+1}(t) Φ_L(r), and for T a domain the maps
w^{−L}s ↦ (−1)^L P_L^{−1}s induce an isomorphism of right R-modules D ≅ 𝔇 = ∪_L P_L^{−1}T ⊂ D_T, with
x·w = Φ(x) := −t alpha^{−1}(x) and x·w^{−1} = −alpha(t)^{−1} alpha(x).

*Proof.* Since s w^{j} = w^{j} alpha^{−j}(s), d·w^{m−1}y = w^m y + w^{m−1} alpha^{−(m−1)}(t) y. Hence
w^m y ≡ −w^{m−1} alpha^{1−m}(t) y mod dR for every m ∈ Z and y ∈ T. With m = 1 − k this says
w^{−(k−1)}y ≡ w^{−k}(−alpha^k(t)y). Iterating from exponent −n down to −L gives w^n r'_n ≡
w^{−L} Q_{−n} r'_n, for n ≥ −L of either sign; summing proves (a). (b) If d y = w^{−L}s with y = Σ_{j=a}^{b}
w^j y_j, y_a, y_b ≠ 0, then d y has the term w^{b+1}y_b in degree b+1 and w^a alpha^{−a}(t)y_a ≠ 0 in degree
a < b+1; a single w-degree is impossible, so y = 0 and s = 0. Given (a), Φ_L(r) = 0 iff r ∈ dR. (c) Linearity
is clear; the transition is (a) applied to w^{−L}s. With P_L = alpha^L(t)P_{L−1}, P_L^{−1}alpha^L(t) = P_{L−1}^{−1}, so
the maps are compatible; they are injective by (b) and surjective by (a). For the action:
w^{−L}s·w = w^{−L+1}alpha^{−1}(s) ↦ (−1)^{L−1}P_{L−1}^{−1}alpha^{−1}(s). On the other side,
alpha^{−1}(P_L) = alpha^{L−1}(t)···alpha(t)·t = P_{L−1}t, so −t alpha^{−1}((−1)^L P_L^{−1}s) =
(−1)^{L+1} t (P_{L−1}t)^{−1} alpha^{−1}(s) = (−1)^{L−1}P_{L−1}^{−1}alpha^{−1}(s). ∎

*Where the characteristic enters.* Only the sign (−1)^{L−k} in Q_k. In char 2 it disappears and one gets
the W3-B form Q_{k−1} = Q_k alpha^k(t). In odd characteristic the W3-B form is false: the checker shows
1 ≡ w^{−1}(−alpha(t)) over Z, not w^{−1}alpha(t).

*Scope.* Any ring T, any automorphism alpha, any t (regular t for (b), a domain T for (c)). In R_P
everything holds, and T is a Noetherian domain.

*Use for S (the W3-B reduction, exact).* For f = B + Ha, 1 ∈ dR + f dR iff some V = Σ w^n V_n has
Σ_n Φ_L(f d w^n) V_n = Φ_L(1) = Q_0 (for L large). Given a solution of Φ_L(fdV) = Q_0 s with s ∈ K^×,
U := −(fdV − s)/d is computed by left division. This is a right-T-linear system in the V_n, hence
K-linear in their K-coordinates. By (c), S at (d, a, B) says that the class of f d generates 𝔇 as an
R-module. This is the analogue of L4 Lemma 3.1 (where t = −1 and 𝔇 = T).

*Corollary 1.1.* If t ∈ T^×, every P_L is a unit and 𝔇 = T. If D is finitely generated over T, the
ascending union stabilizes: P_{L+1}^{−1} ∈ P_L^{−1}T, so alpha^{L+1}(t)^{−1} = P_L P_{L+1}^{−1} ∈ T and t ∈ T^×. ∎

**Checks (exact).** `check_lemma1.py`, with the group law reimplemented from the L4 closed form and
checked against generator rewriting (A). (B) Over Z (so signs and every characteristic): for 25 random
(t, r, y), the explicit division r = dY + w^{−L}rho is re-multiplied, rho = Φ_L(r), and Φ_L(dy) = 0.
(C) The committed certificates d = w+1 (a = w+1, B = u, |U| = 1310), d = 1+u+w (a = w+1, B = 0,
|U| = 7460) and d = 1+z+w (a = w+1, B = 0, |U| = 24). Over F_2: dU + fdV = s with the new
multiplication, Φ_L(dU) = 0 and Φ_L(fdV) = Q_0 s. These are three PASS. Φ_L(dU) = 0 is a nontrivial
test of (a)+(b), since dU has thousands of terms.

## 2. Which anchors w + t are covered

Write t = Σ_{l0}^{l1} c_l z^l. Moving z across u-monomials only rescales by mu-powers, so u-monomiality of
an extreme coefficient does not depend on the side. Here v_∞(t) = −l1, v_0(t) = l0, and v(1) = 0.

| t | covered by | reason |
| --- | --- | --- |
| l0 = l1 (one z-degree, incl. z-free t, t ∈ T^×) | PR-28 (window theorem); also PR-42, PR-49 if t ∈ T^× | the <z,w>-support {(0,1),(l0,0)} lies in a coset of <(l0,−1)> |
| l1 < 0 or l0 > 0 | PR-40 (R2-1 (i)/FL') | v(1) < v(t) at v_∞ resp. v_0 |
| l1 > 0, c_{l1} u-monomial; or l0 < 0, c_{l0} u-monomial | PR-40 (R2-1 (ii)) | v(t) < 0 with monomial in_v(t) |
| t ∈ B^× (t = u^a p(z)) | PR-42 | contained in the three rows above |
| remaining: class 𝒰 | open | (R2a), w-length one |

So 𝒰 is the set of t with l0 ≤ 0 ≤ l1, l0 < l1, every extreme coefficient c_{l_i} with l_i ≠ 0 non-monomial
(c_0 arbitrary nonzero when l0 = 0 or l1 = 0). The other producers do not reach 𝒰. W10-R2 Proposition V
excludes unit gauges (PR-45, R1 Theorem 1) and every w-length-one isogeny partner (PR-37). PR-43 and PR-47
need two unit ends in B. PR-26 (chart filtrations) and PR-49 are excluded by Theorem O. PR-46 (seed
torsion) was not tested on 𝒰. W3-B certificates in 𝒰: rows 0-3 only (d = (u+1)(z+1)+w, c_1 = c_0 = 1+u1).
Rows 4-7 (mu1+u+zw = z(w + z^{−1}(mu1+u1))) and 8, 9, 11-14 lie in row one. Rows 10, 15-17 (1+z+w) lie in
row three.

## 3. Theorem O

**Theorem O.** Let d = w + t with ℓ_z(t) ≥ 1. Let Y' ⊂ Y ⊆ D be R-submodules such that F = Y/Y' is not
T-torsion. Then F is not finitely generated as a right T-module. Consequently D has no finite chain of
R-submodules whose factors are each finitely generated over T or T-torsion.

*Proof.* Identify D = 𝔇 ⊂ D_T (Lemma 1(c)). Localization at the right Ore set T \ 0 is exact on right
T-modules, kills T-torsion modules, and sends 𝔇 (which contains T) to D_T, a one-dimensional right
D_T-space. F ⊗_T D_T ≅ Y_T/Y'_T ≠ 0 forces Y'_T = 0. Since 𝔇 ⊂ D_T is T-torsion-free, Y' = 0 and F = Y.
Suppose Y ≠ 0 is finitely generated over T. Then Y T_C1 ⊂ D_T is a finitely generated right T_C1-module.
Writing its generators with a common left denominator, y_i = s^{−1}a_i (D_T is also the left quotient ring),
gives Y T_C1 = s^{−1}(Σ a_i T_C1) = β T_C1 with β ∈ D_T^×, since T_C1 is a right PID. Y is an R-submodule, so
Φ(Y) = Y, and Φ(x c) = Φ(x) alpha^{−1}(c). Also alpha^{±1}(C1) = C1, so alpha^{±1}(T_C1) = T_C1. Hence
t alpha^{−1}(β) T_C1 = Φ(Y T_C1) = β T_C1, i.e. ε := β^{−1} t alpha^{−1}(β) ∈ T_C1^× = K(u)^× z^Z.
Now ℓ_z is additive on T_C1 \ 0: top and bottom terms multiply without cancellation, since z^a f · z^b g =
z^{a+b} theta^{−b}(f) g with f, g ∈ K(u)^×. So ℓ_z extends to a homomorphism D_T^× → Z, and ℓ_z∘alpha^{−1} = ℓ_z
because alpha fixes z and preserves K(u). Therefore 0 = ℓ_z(ε) = −ℓ_z(β) + ℓ_z(t) + ℓ_z(β) = ℓ_z(t), a
contradiction.
For the consequence: in such a chain the D_T-dimensions of the localized factors add up to 1. So some
factor F has F ⊗ D_T ≠ 0. It is not T-torsion, hence by the first part not finitely generated over T. ∎

*Remarks.* (1) The proof only used that Y T_C1 is finitely generated. Equivalently, for ℓ_z(t) ≥ 1 the
chart-C1 module M_1 = (R/dR)_{C1} has no nonzero R_{C1}-submodule finite over T_C1. Theorem O is the
chart-C1 counterpart of W10-R2 Proposition V, with ℓ_z in place of O(b). (2) Conversely, for ℓ_z(t) = 0
and t = κu^x z^l, 𝔇 = T. For t = c z^l with c ∈ C1 non-monomial, the existence of a finite-T lattice is
not decided here; PR-28 covers those anchors. (3) The conditional producer in the positive direction:
if some nonzero finitely generated T-submodule 𝔉 ⊂ D_T has t alpha^{−1}(𝔉) = 𝔉, then G(D) and S at d hold.
The proof: X = 𝔉 ∩ 𝔇 ≠ 0 is an R-submodule finite over T, so G(X) by PR-49. 𝔇/X is finitely generated
and T-torsion, a quotient of ⊕ R/β_iR with β_i ∈ T, so G holds by W7-H Corollary Q with L1b 1.1 and
quotients. Then L1b 1.1 and W3 Proposition 6 give S. By Theorem O this hypothesis is never met when
ℓ_z(t) ≥ 1, so the reduction yields no new anchor.

## 4. Proposition N

C2^triv := K[z^±] with f·g = fg (g ∈ C2), f·u^x = tau_x(f) (z ↦ mu^x z), f·w = sigma^{−1}(f). This is a
right R-module: the relations s u^x = u^x tau_x(s), s w = w alpha^{−1}(s), u^x w = w u^{P^{−1}x} hold because
sigma^{−1}tau_x = tau_{P^{−1}x}sigma^{−1}; the checker (D) verifies the action on 300 random pairs of group elements.
It is cyclic, generated by 1, finite over T, and T-torsion (killed by u1 − 1). For d_* = w − 1 + (1 − u1)z:
1·d_* = 1 − 1 + z − z = 0 over Z. So R/d_*R → C2^triv, 1 ↦ 1, is onto, and after inverting C2 \ 0,
M_2(d_*) maps onto the one-dimensional L2-space C2^triv ⊗ L2. M_2(d_*) is rank one over B, hence
infinite-dimensional over L2, so it is not simple and has a nonzero finite-dimensional quotient.
d_* ∈ 𝒰: l0 = 0, l1 = 1, c_1 = 1 − u1 is non-monomial, c_0 = −1. For p = 2, d_* = w + 1 + (1 + u1)z.
The same argument applies to every d = w + t with t|_{u=1} = −1 (evaluate u ↦ 1 in Σ u^x f_x(z)). The
analogous z-free Proposition O of W9-R2 concerned covered anchors. This is the first instance inside 𝒰.
By Theorem O, this finite-over-T quotient is T-torsion and carries none of the generic rank.

## 5. First gap after this lane

For d ∈ 𝒰, S at d follows from goodness of the B-torsion-free rank-one module N_d = M_2 (W10-R2 Theorem GT).
N_d has no unit gauge (Proposition V), no finitely generated T-lattice (Theorem O), and may have
finite-dimensional quotients (Proposition N). The exact missing implication is: "a rank-one B-torsion-free
R_C2-module with b = t ∈ 𝒰 is good". A proof must build H through the generic chart-C2 fibre (or by direct
certificates). Finite-T, T-torsion and finite-length pieces do not suffice.

## Non-claims

S is not proved at any new anchor. No claim on PR-46 seeds in 𝒰. No claim that M_2(d) has finite-dimensional
quotients for all of 𝒰, or that they are classified. Proposition N shows only non-simplicity at d_*-type
anchors. Theorem O rests on Lemma 1, exactness of Ore localization, and T_C1 being a right PID. Its
consequence for the producers uses only their stated scopes: PR-49 for modules finite over T, W7-H
Corollary Q, L1b 1.1, W3 Proposition 6 (all audited or at PR-7 level as recorded). Certificate checks are
finitely many identities. No novelty claim.

## Cycle record

TASK / MODE / RESULT: W16-RP-w-plus-t / REPAIR then DISCOVER / Lemma 1 repaired and checked; coverage of w+t
anchors determined; route-changing obstruction (Theorem O) plus non-simplicity example (Proposition N); no new S cell.
CLAIM AND SCOPE: (i) Lemma 1 in every characteristic (sign −1 in the recursion; char 2 only drops it), any T,
alpha; D ≅ 𝔇 ⊂ D_T; D finite over T iff t ∈ T^×. (ii) In R_P, anchors w + t are covered exactly outside 𝒰
(l0 ≤ 0 ≤ l1, l0 < l1, non-monomial nonzero-degree extreme coefficients). (iii) For ℓ_z(t) ≥ 1, no non-T-torsion
subquotient of R/(w+t)R is finite over T. So filtrations through PR-49, horizontal and chart-torsion producers
never reach 𝒰. (iv) d_* = w − 1 + (1 − u1)z ∈ 𝒰 has M_2 non-simple (one-dimensional quotient), every p.
EVIDENCE: written proofs §§1-4. `check_lemma1.py` ALL PASS: law vs generator oracle; Lemma 1 over Z on random
inputs with explicit re-multiplied division; three committed W3-B certificates (rows 12, 13, 17): dU + fdV = s,
Φ_L(dU) = 0, Φ_L(fdV) = Q_0 s over F_2; the C2^triv module and 1·d_* = 0.
FIRST GAP: for d ∈ 𝒰, "N_d = M_2(d) (rank one, B-torsion-free, no unit gauge, no finite-T lattice) is good".
SURVIVING CONDITIONAL SUFFIX: if a nonzero finitely generated T-submodule 𝔉 ⊂ D_T with t alpha^{−1}(𝔉) = 𝔉 exists,
S holds at w + t (Remark 3). This is vacuous on 𝒰 by Theorem O. Theorem GT: goodness of N_d ⇒ S.
NON-CLAIMS: see the section above. No S at any 𝒰 anchor beyond W3-B rows 0-3. No classification of finite-dimensional
quotients. PR-46 untested on 𝒰.
LEDGER: proposed new row (e.g. CF-47, PROVED-OBSTRUCTION): "finite-T/T-torsion filtrations of R/(w+t)R, ℓ_z(t) ≥ 1"
(Theorem O; reopen with a producer for subquotients infinite over T). FA-12 evidence: Lemma 1 of W3-B repaired
(sign) and checked against certificates. 𝒰 and d_* named as the w-length-one (R2a) residue with a non-simple M_2.
NEXT DISTINCT ACTION: FALSIFY at d_* (p = 2: w + 1 + (1+u1)z), where both finite-length and finite-T routes provably
fail: exact W3-B-type certificates for a = u+1, w+1 and B ∈ {0, u}. In parallel (different mechanism), classify
finite-dimensional quotients of M_2 on 𝒰 via determinant rigidity of finite-dimensional R_C2-modules (Lemma LL lattice;
det W has z-degree 0) as input to a goodness proof.
