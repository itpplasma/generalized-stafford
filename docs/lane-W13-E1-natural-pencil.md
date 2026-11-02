# Natural pencil: a conditional replacement of the infinite centre (wave 13, E1)

Lane W13-E1, 2 November 2026. Independent proof-audit (note sha256 c23f029d...40cf):
Lemma 1.1, Lemma 2.1, Theorem 1 ((Ch) implies A' at I, any centre), Propositions 2 and 3
(R_P, d = w-1: End = F_p[z^±], category centre F_p, (Ch) fails although S holds by PR-49)
PASS. REPAIR (binding): read the test triple "(e', J', g')" as the pair "(e', J') with
J' ⊇ I and Kdim R/J' <= e'; f satisfies it if q_{J'} f is epic in F_{e'}(R/J')". The
proposed row CF-46 is rescoped and merged into CF-45 (it concerns only the natural supply at
one anchor already covered by PR-49, not non-natural endomorphisms). Cross-references: CF-18
(coefficient on g), CF-22 (Lemma S family; the new content is the selection rule), CF-34 and
W4-B (Neumann lemma). E1 is not removed; no new S cell; not formalized.

---

# W13-E1: natural (category-centre) pencils in place of central scalars

Task W13-E1, mode DISCOVER, packet P-C1 (E1). Base `b6727ca5`. Self-audited (SA); no computation.

**Outcome.** E1 is not removed. One mechanism was run: replace the central
scalar of core Section 4, step 5, by a *natural* endomorphism of the category of
subquotients of R/I, placed on the FIRST source. Three results.

1. **Theorem 1 (field-free replacement of the lambda-step).** E1 can be replaced in
   Theorem A' by hypothesis (Ch): the centre Lambda of the subquotient category of
   R/I has infinite image on the top of every e-critical subquotient, e < N. The
   descent inclusion then needs neither centrality in R nor invertibility. Theorem A'
   is the case Lambda ⊇ k infinite. At delta = 1 only simple subquotients matter.
2. **Proposition 2 (exact shape of the supply).** A natural endomorphism is an
   endomorphism of R/I that preserves every submodule and commutes with every map
   between subquotients. It acts on each critical top through the centre of its
   Schur ring.
3. **Proposition 3 (falsifier R_P, d = w-1).** End_R(R/(w-1)R) = F_p[z^{±1}] is
   infinite and commutative, but the only endomorphisms preserving every submodule
   are F_p. So (Ch) fails at a delta = 1 anchor where S is already known (PR-49),
   and the obvious noncommuting supply z is killed by the single submodule mT.

First gap: produce (Ch), or its finite budget form, at a finite-centre anchor
outside Theorem A. No such ring is known to me.

Conventions: core-theorem.md Sections 0-3 (right modules, displayed order,
T, F_e, G_e, germs, P_w, Lemma 3.1-3.3). R is simple and right Noetherian, any
centre k. I is a right ideal with (Reg_I) and N = Kdim R/I a finite integer.
M = R/I, q_J = eta(1+J) is the unit germ of R/J.

## 1. The category centre and its characters

Let 𝒞 = 𝒞(M) be the full subcategory of Mod-R whose objects are subquotients
Y/Y' of M (Y' ⊆ Y ⊆ M), up to isomorphism. It is closed under submodules and
quotients. Its centre Z(𝒞) is the set of natural endomorphisms phi = (phi_X) of
the identity functor of 𝒞: phi_X ∈ End_R(X) and alpha∘phi_X = phi_Y∘alpha for
every R-map alpha : X -> Y in 𝒞. Z(𝒞) is a commutative ring. Central scalars
lambda ∈ k give elements of Z(𝒞), so k -> Z(𝒞).

**Lemma 1.1.** Let phi ∈ Z(𝒞).

(a) phi_M(Y) ⊆ Y for every submodule Y ⊆ M. Also phi_{M/Y} is induced by phi_M.
(b) Write phi_M(1+I) = c+I. Then cI ⊆ I and phi_{R/J}(r+J) = cr+J for every
right ideal J ⊇ I.
(c) Let e >= 0 and let C be an e-critical object of 𝒞. Put chi_C(phi) = F_e(phi_C).
Then chi_C(phi) lies in the centre of E_C = End_{C_e}(F_e C). For X ∈ 𝒞 and
every h ∈ Hom_{C_e}(F_e X, F_e C), h∘F_e(phi_X) = chi_C(phi)∘h.
(d) chi_C : Z(𝒞) -> Z(E_C) is a ring map. For lambda ∈ k it is the core's
phi_lambda, so it is injective on k.

*Proof.* (a) Apply naturality to the inclusion Y -> M and the projection
M -> M/Y. (b) phi_M is R-linear, so phi_M(r+I) = cr+I. For r ∈ I this is 0, so
cI ⊆ I. Then (a) applies to the projection R/I -> R/J. (c) By Gabriel (core
I2), every morphism F_e X -> F_e C is h = F_e(pi)^{-1} F_e(beta) F_e(iota)^{-1}.
Here iota : X' -> X is an inclusion with X/X' in T_{<e}, beta : X' -> C/C' is
R-linear, and pi : C -> C/C' is a projection with C' in T_{<e}. The objects X',
C/C' lie in 𝒞. Naturality for iota, beta and pi, followed by F_e, gives
h∘F_e(phi_X) = F_e(phi_C)∘h. Take X = C and h ∈ E_C: then chi_C(phi) commutes
with E_C. (d) F_e is additive and preserves composition, and (phi psi)_C =
phi_C psi_C. For lambda ∈ k, phi_C is right multiplication by lambda, and
F_e of it is phi_lambda. ∎

**Hypothesis (Ch).** Let Lambda ⊆ Z(𝒞(R/I)) be an additive subgroup. For every
integer 0 <= e <= N-1 and every e-critical subquotient C of R/I, chi_C(Lambda)
is infinite.

If k is infinite, (Ch) holds with Lambda = k by Lemma 1.1(d).

## 2. Theorem 1: the descent with natural parameters

**Lemma 2.1 (natural pencil).** Let e >= 0 and J ⊇ I with Kdim R/J <= e, and
put W = F_e(R/J). Let v, u be germs of W with v epic, v = q_J f and u = q_J g for
some f, g in R. Let Q_1, ..., Q_s be the composition types of W. Each is F_e(C_i)
for an e-critical subquotient C_i of R/J. Put b_i = dim_{E_i} Hom(W, Q_i). For
phi ∈ Lambda with phi_M(1+I) = c+I, the germ q_J(cf+g) is epic unless
chi_{C_i}(phi) ∈ B_i for some i. Here B_i ⊆ Z(E_i) is a set, depending only on
(W, v, u), with |B_i| <= b_i + 1.

*Proof.* By Lemma 1.1(b) and naturality of the unit eta,
q_J cf = eta(phi_{R/J}(f+J)) = G_eF_e(phi_{R/J})(v). For h ∈ Hom(W, Q_i),
Lemma 1.1(c) gives P_{q_J cf}(h) = G_e(h∘F_e phi_{R/J})(v) =
G_e(chi_i(phi)∘h)(v) = chi_i(phi)·P_v(h), with chi_i = chi_{C_i}. So
P_{q_J(cf+g)} = chi_i(phi) P_v + P_u. Here P_v is injective (Lemma 3.2) and
chi_i(phi) is central in E_i. The proof of core Lemma 3.3 (reversed pencil) uses
only that the scalar is central in E_i. It gives at most b_i nonzero bad values of
chi_i(phi), plus possibly the value 0. Lemma 3.2 finishes the proof. ∎

**Theorem 1.** Assume (S), (N), (Reg_I), N = Kdim R/I finite and (Ch). Then for
every x and every t != 0 there is H with I + (x+Ht)R = R.

*Proof.* *Zero offset suffices.* Choose b_0 ∈ S with x b_0 ∈ I (I1). Suppose
I + H t b_0 R = R. Put f = x + Ht. Then f b_0 ≡ H t b_0 modulo I, so I + fR = R.
This is the extension-closure trick of L1b 1.1-1.2.

A *test* is (e', J', g') with J' ⊇ I, Kdim R/J' <= e', and the requirement that
q_{J'} g' be epic in F_{e'}(R/J'). For h = 1, ..., N+1 let P(h) say: for every
t != 0 and every finite list L of tests with all e' <= N-1, there is f = Ht
satisfying L with Kdim R/(I+fR) <= N-h.

*P(1).* If N = 0, then I = R or R/I has finite length. Additive source selection
gives P(1): CF-2, additive-rank note Theorem 2, with q_i = q_{J'} or q_I,
z_i = 0, t_i = t. This uses no centre and no dimension hypothesis. For N >= 1,
add the test (N, I) to L. Then F_N(R/(I+fR)) = 0, so the dimension is < N. This
is interface Proposition 2 written for a general I.

*P(h) => P(h+1), 1 <= h <= N.* Put e = N-h <= N-1, and fix t and L. Copy core
Section 4, steps 1-4, with zero offset. This gives f = Ht satisfying L with
J = I+fR. If Kdim R/J < e we are done. Otherwise choose b ∈ S with fb ∈ I. The
second call P(h) uses tail tb and the extra test (e, J), which is admissible
because e <= N-1. It gives g = H_2 t with Q = I + gbR, Kdim R/Q <= e and
F_e(R/(J+gbR)) = 0. So v = q_Q f is epic in F_e(R/Q), and u = q_Q g. Now:

5'. *(Good natural parameter.)* Apply Lemma 2.1 to (Q, f, g) and to every test
(e', J', g') of L with the pair (f, g); q_{J'} f is epic because f satisfies L.
This gives finitely many pairs (i, B_i), and each set {phi : chi_i(phi) ∈ B_i}
is a union of at most |B_i| cosets of ker chi_i in (Lambda, +). Every chi_i is
a character of an e''-critical subquotient with e'' <= N-1, so by (Ch) it has
infinite image and ker chi_i has infinite index. By B. H. Neumann's lemma (a
group covered by finitely many cosets has one of the subgroups of finite index;
Publ. Math. Debrecen 3 (1954), as used in W4-B Prop. 5.1), these cosets do not
cover Lambda. Choose phi outside all of them, and c with phi_M(1+I) = c+I.

6'. *(Inclusion, no centrality.)* Put f' = cf + g and J' = I + f'R. Then
f'b = c(fb) + gb with c(fb) ∈ cI ⊆ I (Lemma 1.1(b)). Hence gb ∈ J' and Q ⊆ J'.

7'. *(Drop.)* R/J' is a quotient of R/Q, so Kdim R/J' <= e. By the choice of
phi, q_Q f' is epic, so F_e(R/J') = 0 (Lemma 3.1) and Kdim R/J' < e.

8'. *(Form and tests.)* f' = (cH + H_2)t, and f' satisfies L by the choice in 5'.

At h = N+1, I + fR = R. ∎

*Remarks.* (i) Neither invertibility of phi nor phi ∈ Z(R) is used; phi = 0 is a
legitimate candidate. In the core, f + lambda g and lambda^{-1}f + g generate the
same right ideal together with I. (ii) f' = cf + g = f + g + (c-1)Ht is a member
of the annihilator-shift family (CF-22, Lemma S), with Z = (c-1)H. Theorem 1
says that the shifts coming from natural endomorphisms can be selected by a
pencil argument. (iii) *Budget form.* By Neumann's quantitative lemma
(sum of 1/index >= 1 for a finite coset cover; same source), 5' still works when
sum_i |B_i| / [Lambda : ker chi_i] < 1. With Lambda = k = F_q this is a CF-11-type
criterion. (iv) *delta = 1.* With I = dR and delta(d) = 1, (Ch) concerns only
e = 0. It asks that Z(𝒞(R/dR)) map onto an infinite subset of Z(End S) for every
simple subquotient S of R/dR.

*Relation to CF-10 / CF-23.* Lemma C puts the noncentral coefficient on g and
needs Q ⊆ I + cgbR, which O1 shows is not supplied by centrality on R/Q. Here the
coefficient sits on f, the inclusion is automatic for every c ∈ Id(I), and
naturality is used only to make the germ map a pencil. O1's c, a coordinate
projection of S^3 with End S = F_2, is not natural: by Proposition 2 below,
Z(𝒞(S^3)) = Z(End S) = F_2. So O1 does not contradict Theorem 1.

## 3. Proposition 2: what a natural endomorphism is

**Proposition 2.** Let phi ∈ End_R(M).

(a) If phi extends to an element of Z(𝒞(M)), then phi(Y) ⊆ Y for every
submodule Y of M. On every simple subquotient S, phi acts by an element of
Z(End_R S).
(b) If M ≅ S^n is isotypic semisimple, then Z(𝒞(M)) ≅ Z(End_R S).

*Proof.* (a) Lemma 1.1(a), and 1.1(c) with e = 0. (b) Every object of 𝒞 is
isomorphic to S^m with m <= n. A natural phi is determined by phi_S ∈ End S.
Naturality for the endomorphisms of S forces phi_S ∈ Z(End S). Conversely,
z ∈ Z(End S) acting diagonally on every S^m commutes with every map
S^m -> S^{m'}, since such a map is a matrix over End S. ∎

So (Ch) constrains Schur centres along *all* maps between subquotients. At
delta = 0 (PR-9) Theorem 1 is vacuous: N = 0 and P(1) is field-free.

## 4. Proposition 3: the falsifier R_P at d = w-1

Use the audited presentation (lane-L4b §1): K = F_p(mu1,mu2), C = K[u1^{±},u2^{±}],
T = C[z^{±};theta] with theta(u_i) = mu_i u_i and theta|_K = id, and
R = T[w^{±};alpha] with alpha(u^x) = u^{Px}, alpha|_K = sigma, alpha(z) = z, and
P hyperbolic. Let X = R/(w-1)R. Then X ≅ T_T with t·w = alpha^{-1}(t), and its
R-submodules are exactly the alpha-stable right ideals of T (lane-L4b §1).
delta(w-1) = 1 (FA-16).

**Proposition 3.** (a) End_R(X) = {t ↦ ct : c ∈ T^alpha}, and T^alpha = F_p[z^{±1}].
(b) m = (u1-1, u2-1)C and Y = mT form a proper nonzero R-submodule of X.
(c) If c ∈ F_p[z^{±1}] and cY ⊆ Y, then c ∈ F_p. Hence the image of
Z(𝒞(X)) -> End_R(X) is F_p, every character chi_S has image in F_p, and (Ch)
fails at d = w-1 for every Lambda.

*Proof.* (a) Let psi ∈ End_R(X) and c = psi(1). T acts on X by right
multiplication, so psi(t) = ct. Also 1·w = alpha^{-1}(1) = 1, so
c = psi(1·w) = psi(1)·w = alpha^{-1}(c), i.e. c ∈ T^alpha. Conversely, for
c ∈ T^alpha, t ↦ ct is T-linear and c·alpha^{-1}(t) = alpha^{-1}(ct), so it
commutes with w^{±1}. Write c = sum k_{x,l} u^x z^l with k_{x,l} ∈ K (a K-basis
of T). Since alpha(k u^x z^l) = sigma(k) u^{Px} z^l, alpha(c) = c means
k_{Px,l} = sigma(k_{x,l}). So the finite support is P-stable in x. Every x in it
is P-periodic, hence x = 0, because no power of P has eigenvalue 1. Then
sigma(k_{0,l}) = k_{0,l}, so k_{0,l} ∈ K^sigma = F_p (audited P3).

(b) Modulo m every u^y ≡ 1. Hence alpha(u_i) - 1 = u^{Pe_i} - 1 ∈ m, and
alpha(m) ⊆ m because alpha(K) = K; likewise alpha^{-1}(m) ⊆ m. So
alpha(mT) = mT. Further mT = sum_l m z^l, which equals the direct sum of the
m z^l inside T = (direct sum of the C z^l), because m z^l c = m theta^l(c) z^l.
In particular mT ∩ C = m is proper and nonzero.

(c) Write c = sum_l c_l z^l. Then
c(u1-1) = sum_l c_l (mu1^l u1 - 1) z^l. Membership in the direct sum of the
m z^l requires c_l(mu1^l u1 - 1) ∈ m for each l. Evaluating at u = (1,1) gives
c_l(mu1^l - 1) = 0, and mu1^l != 1 for l != 0. So c = c_0 ∈ F_p. The rest
follows from (a), Lemma 1.1(a) and Proposition 2(a). ∎

*Reading.* At w-1 the endomorphism ring is infinite and commutative. Its
generator z is the "locally commuting" parameter one would try. But z moves the
submodule mT to theta(m)T, so z is not natural, and nothing beyond k = F_p
survives. S holds at w-1 by PR-49, so (Ch) is not necessary for S, and the
mechanism of Theorem 1 is strictly weaker than PR-49 at this anchor. The
quantitative form (Remark iii) with Lambda = F_p gives at most a CF-11-type
criterion, which is empty over F_2.

## 5. Cycle record

```text
TASK / MODE / RESULT: W13-E1 / DISCOVER / conditional replacement of E1
  (Theorem 1) plus falsifier obstruction for the natural supply (Prop. 3);
  E1 not removed.
CLAIM AND SCOPE: (S),(N),(Reg_I), finite N, any centre: (Ch) => (A') for I.
  (Ch) = an additive subgroup Lambda of Z(Cat of subquotients of R/I) with
  infinite characters on the tops of all e-critical subquotients, e <= N-1.
  Budget version: sum |B_i|/index < 1. In R_P at w-1, Z(...) acts by F_p only.
EVIDENCE: complete written proofs in Sections 1-4 (SA); core Lemmas 3.1-3.3,
  CF-2 Theorem 2, L1b 1.1-1.2, Neumann (1954), lane-L4b presentation, audited P3.
FIRST GAP: an anchor with Z(R) finite and R/dR not semisimple where the centre
  of the subquotient category has infinite image in Z(End S) for every simple
  subquotient S (delta = 1), or the budget inequality holds uniformly.
SURVIVING CONDITIONAL SUFFIX: (Ch) => S at every such d; the inclusion step
  (core 4.2) is field-free with coefficient on the first source (6').
NON-CLAIMS: no new S cell; no finite-centre ring satisfying (Ch) outside
  Theorem A exhibited; no claim that (Ch) fails at open R_P anchors; Prop. 3
  concerns a cell already covered by PR-49; no novelty claim.
LEDGER: proposed CF-45 (PROVED-POSITIVE, conditional producer: natural pencil,
  Theorem 1); CF-46 (PROVED-OBSTRUCTION: endomorphism/locally commuting supply
  at R_P w-1 reduces to F_p, Prop. 3; reopen with an anchor whose subquotient
  category centre has infinite Schur characters).
NEXT DISTINCT ACTION: compute Z(Cat(R/dR)) at an open R_P anchor (e.g. the
  CF-42 instance d = w^2 + w(u1-3-z) + 1 + z), or prove generally that
  Z(Cat(R/dR)) = Z(R) for regular non-unit d in a simple Noetherian domain
  (which would retire this route).
```

## 6. Proposed ledger rows

| Id | Mechanism | Status | Obstruction or open point; reopen condition | Source |
| --- | --- | --- | --- | --- |
| CF-45 | Natural pencil: a coefficient c from the centre of the subquotient category of R/I, placed on the first source (f' = cf + g); inclusion automatic for c ∈ Id(I); germ map a pencil through central Schur characters; Neumann coset selection | PROVED-POSITIVE (conditional producer) | (Ch): infinite characters on all e-critical tops, e <= N-1 (delta = 1: simple subquotients only); contains Theorem A' (Lambda = k); subfamily of Lemma S; SA | W13-E1 §§1-2 |
| CF-46 | Locally commuting / endomorphism-ring parameter supply for E1 | PROVED-OBSTRUCTION | R_P at w-1: End_R = F_p[z^±] infinite, but only F_p preserves all submodules (mT), so the natural supply is F_p; S holds there by PR-49, so (Ch) is not necessary; reopen with an anchor whose subquotient-category centre has infinite Schur characters; SA | W13-E1 §4 |
