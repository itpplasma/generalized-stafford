# Finite centre via Galois descent: base change works, descent is S restated

Wave-4 lane evidence (task W4-B-galois-descent), 1 November 2026. Independent
proof-audit (sha256 b59e742f...ba2f): Props 1.1/1.3 (base change: for all large n
every datum is solvable over R ⊗ F_{q^n}; an extension of interface Prop 6a),
2.1, 3.1-3.2 ('orderable' should read 'left-orderable'), 5.1, 6.1 and Lemma 7.1
PASS. **Correction (first bad bridge):** the worker's claim 'End_R(R/(w-1)R) = F_p
in R_P' is FALSE: w and z commute, so End_R(R/(w-1)R) = T^alpha = F_p[z^±] and
Aut = F_p^x z^Z; wherever the text below says the automorphism/idealizer supply is
'vacuous' or 'only scalars' in R_P, read 'monomials c z^l'. Prop 5.1 overlaps but
is NOT subsumed by the semilocal-head producer PR-9. Checker part 3 is a tautology.
Checker: `python3 -I research/lane_W4_B_check.py` (78 assertions).

---

# W4-B: Galois descent for the finite-centre gap

Task: W4-B-galois-descent. Mode: DISCOVER. Packet: P-C1 (E1 replacement).
Source of the idea: wave-3 consultation (`wave3/fable/ANSWER.md`, Lemmas L1-L3 and
mechanism F1/(F1*)). It was unreviewed, and every claim from it is re-checked here.
Read-only base: `generalized-stafford` at `65cebc3`.

Conventions follow PLAN §1 and COMMON.md. R is simple and right Noetherian with
centre k = F_q. I is a right ideal containing a regular element, with Kdim(R/I) a
finite integer (Fin_I). x is in R, t is a nonzero element of R, M = R/I, q = 1+I and
x̄ = qx. Y = x̄ + Mt is the marked coset, and Gen_Y(M) is the set of elements of Y
that generate M. For a finite extension k'/k write R' = R ⊗_k k', M' = M ⊗_k k',
Y' = x̄ + M't and G = Gal(k'/k). S at (I,x,t) means Gen_Y(M) ≠ ∅.

## 0. Outcome in brief

* **L2 is correct (PASS with a scope repair).** It needs only (Reg_I) and (Fin_I),
  not finite Kdim R. It gives more than stated: a solution exists over F_{q^n} for
  EVERY n > deg D, where D is a denominator read off from a generic certificate. So
  solutions exist in all large degrees, including coprime ones. The same argument
  gives a module version (Cor. 1.3).
* **L2 is an equivalence, not a reduction.** S at (I,x,t) holds iff the G-set
  Gen_Y(M') has a G-fixed point. A generator y' = y_0 + Σ_{i≥1} y_i ω_i of M' is an
  n-slot merge with k'-scalars (Prop. 2.1). Galois descent is therefore exactly the
  E1 scalar shortage, restated.
* **F1/(F1*) is vacuous (Prop. 3.1).** For ANY generator z' in Y', the coset
  satisfies Y' = z'(1 + R't). So (F1*), "M' = z'(1+r't)R' for the chosen r'", is
  literally S at the datum. The sufficient condition "1 + r't is a unit" depends on
  having many units. It is empty in the designated testbed: in R_P ⊗ F_{p^n} every
  unit is c·u_g (Prop. 3.2).
* **The other mechanisms are blocked at exact points.**
  - Lang / H^1 twisting needs a group acting transitively on Gen_Y(M'). Elements in
    one Aut-orbit have equal annihilators, and Aut can be k'^× (Prop. 4.1).
  - Several coprime n: the set-theoretic inference is refuted (CF-12 data, plus the
    linear avoidance model of Part 2 of the checker).
  - Norm/fold: an exact criterion for products (Prop. 6.1). The only uniform repair
    is the automorphic-idealizer case, which is vacuous when End_R(R/dR) = k (R_P at
    w−1), and products leave the affine slice when B ≠ 0.
* **Two field-free by-products.**
  - Prop. 5.1 (Neumann coset lemma): S holds at (I,x,t) whenever only finitely many
    maximal submodules of M meet Y. So a counterexample needs infinitely many
    "rational directions". This is likely subsumed by the semilocal-head producer.
  - Lemma 7.1 (Morita form of internal scalar extension): if a finite subfield
    L ⊇ k of R has degree n, then R ⊗_k L is Morita equivalent to C_R(L). With a
    normalizing unit it is ≅ M_n(C_R(L)). Example: K[t^±;Frob] ⊗ F_{q^n} ≅
    M_n(K[t^{±n};Frob^n]). Scalar extension can thus create rank room, but not in R_P.

S for finite centre is NOT proved. No counterexample is given.

---

## 1. Verification of L2

**Proposition 1.1 (L2, repaired scope).** Let R be simple and right Noetherian with
Z(R) = k = F_q. Let I have (Reg_I) and (Fin_I), x ∈ R and 0 ≠ t ∈ R. Then there
are 0 ≠ D ∈ k[s] and, for every n > deg D, an element H_n ∈ R ⊗_k F_{q^n} with

    I R_n + (x + H_n t) R_n = R_n,     R_n = R ⊗_k F_{q^n}.

Finite Kdim R is not needed.

*Proof.* (a) R(s) := R ⊗_k k(s) is simple, with centre k(s). Take a nonzero ideal J
and choose 0 ≠ w = Σ_{i≤m} r_i ⊗ f_i in J with the f_i k-independent and m
minimal. Since R r_1 R = R, some Σ_j (a_j⊗1) w (b_j⊗1) has the form
1⊗f_1 + Σ_{i≥2} r'_i ⊗ f_i. This element is nonzero and lies in J. For every r in R,
its commutator with r⊗1 is Σ_{i≥2}[r,r'_i]⊗f_i. That commutator is shorter, so it
vanishes, and hence r'_i ∈ Z(R) = k. So J contains 1⊗f with 0 ≠ f ∈ k(s), which is
a unit. The centre is computed the same way, coefficientwise in a k-basis of k(s).

(b) R[s] is right Noetherian (Hilbert basis theorem). R(s) is its localization at
the central set k[s]\0, so every right ideal of R(s) is extended from R[s], and R(s)
is right Noetherian. A regular d of R stays regular in R(s), because R(s) is free on
both sides over R. So I R(s) has (Reg_I).

(c) Fin_I upstairs. The right ideal of R(s) in question is IR(s), and its quotient
is (R/I) ⊗_k k(s). The contraction N ↦ N ∩ (R/I)[s] is a strictly increasing map
from submodules of (R/I)⊗k(s) to R[s]-submodules of (R/I)[s], since N = (N ∩ M[s])·k(s).
Hence Kdim_{R(s)}((R/I)⊗k(s)) ≤ Kdim_{R[s]}((R/I)[s]) = Kdim_R(R/I) + 1, by
[MR] 6.5.4 (module form; numbering to be verified, as already cited in
finite-centre-interface §6b). This is finite. Here delta rises by at most one.
Whether it actually rises is irrelevant to L2. (Prop. 6b of the interface note
gives a sufficient condition for a rise. Its converse is not proved there or here.)

(d) Theorem A' over R(s), with hypotheses (S),(N),(Z) by (a),(b) and (Reg_I),(Fin_I)
by (b),(c), gives H ∈ R(s) and u_j, v ∈ R(s), i_j ∈ I with
1 = Σ i_j u_j + (x+Ht)v. Choose a common central denominator D ∈ k[s]\0, so that
H = H_1/D, u_j = U_j/D, v = V/D with H_1, U_j, V ∈ R[s]. Multiplying by D² gives
the identity

    D² = Σ_j i_j U_j D + (D x + H_1 t) V     in R[s] ⊆ R(s).

(e) Let ζ generate F_{q^n} with n > deg D. The minimal polynomial of ζ has degree n,
so it does not divide D, and D(ζ) ≠ 0. The map R[s] → R_n given by id_R ⊗ (s ↦ ζ)
is a ring homomorphism, because it is a tensor product of k-algebra maps and s is
central. Applying it and dividing by the central unit D(ζ)² gives the claim with
H_n = H_1(ζ)/D(ζ). ∎

**Remarks.**

* R_n is simple with centre F_{q^n}, by the proof of (a). It is right Noetherian
  because it is a finite free right R-module, and Kdim_{R_n}(M⊗F_{q^n}) ≤ Kdim_R M.
  So R_n is again an instance of the finite-centre problem. L2 does NOT use Theorem A
  over R_n, which would be circular.
* "S at (I,x,t) iff marked cyclicity descends from R_n" is a tautological
  equivalence. The direction "descent ⇒ S" is the only content.
* The consultation's sentence "Kdim R(s) ≤ Kdim R + 1" is also true (same contraction
  argument together with [MR] 6.5.4). It is simply not needed.

**Corollary 1.2 (all large degrees).** For each datum the set of n with Gen_Y(M_n) ≠ ∅
contains every n > deg D, in particular pairs of coprime degrees. (Section 5 shows
why this alone gives nothing.)

**Corollary 1.3 (module version, same proof).** Let M be a finite Goldie-torsion
R-module with Kdim M a finite integer. Then for every x ∈ M and 0 ≠ t, and every
n > n_0(M,x,t), the module M ⊗ F_{q^n} is cyclic over R_n with a generator in
x + (M⊗F_{q^n})t.

*Proof.* Apply C.1 over R(s) to M ⊗ k(s), whose Kdim is ≤ Kdim M + 1 by (c). Let
m_1, …, m_r generate M. Write the generator as y/D and m_j ⊗ 1 = (y/D)(w_j/D'), with
y ∈ M[s], w_j ∈ R[s], and D, D' central. Clear the denominators and specialize as in
(e). ∎

## 2. What descent has to do: an n-slot merge with k'-scalars

Fix a k-basis ω_0 = 1, ω_1, …, ω_{n−1} of k'. Then M' = ⊕ M ω_i and
M't = ⊕ (Mt) ω_i, because right multiplication by t is k'-linear. So (M't)^G = Mt
and Y'^G = Y, and G acts on Gen_Y(M'). Since R' is faithfully flat over R, an element
y ∈ M generates M over R iff it generates M' over R'. Hence

    S at (I,x,t)  ⟺  Gen_Y(M')^G ≠ ∅.

**Proposition 2.1.** Write y' ∈ Y' as y' = y_0 + Σ_{i≥1} y_i ω_i, with y_0 ∈ Y and
y_i ∈ Mt. If y' generates M', then y_0R + y_1R + … + y_{n−1}R = M. The converse
fails in general.

*Proof.* Suppose a proper submodule N of M contains every y_i. Then y' ∈ N ⊗ k',
which is a proper submodule of M'.

For the failure of the converse, use the ring R = K[t^±;σ] of the CF-3 note §1 with
q = 2 and d = t² − 1. There M = R/dR ≅ S², with S = K and End_R(S) = k. A vector of
S² generates iff its coordinates are k-independent, and by the same density argument
(CF-4 note §2) a vector of (S⊗k')² generates M' iff its coordinates are
k'-independent. Every nonzero element of R acts surjectively on S, so Mt = M and
Y = M. Take 0 ≠ s ∈ S, y_0 = (s,0) and y_1 = (0,s). Then y_0R + y_1R = M. However,
y' = y_0 + y_1ω_1 = (s⊗1, s⊗ω_1) has k'-dependent coordinates, so it does not
generate M'. ∎

So a solution over R' is a merge of the n slots (y_0, y_1, …, y_{n−1}) using the
irrational scalars ω_i. Descent asks for a merge with scalars in k, which is precisely
the E1 shortage (finite-centre interface Prop. 1(iii)). L2 relocates P-C1 and does
not lower its difficulty. Recommended ledger status: EQUIVALENT.

**CF-15.** In a simple ring every nonzero module is faithful, because its annihilator
is a proper two-sided ideal. So CF-15's reopen condition is formally met. The
reopened statement for marked cyclicity at finite delta is, by L2, equivalent to S.
It is a reformulation and gives no new leverage.

## 3. Mechanism F1 is vacuous

**Proposition 3.1.** Let z' ∈ Y' generate M'. Then Y' = z'(1 + R't). Consequently,
for any target y ∈ Y (rational), there is r' with z'(1+r't) = y. The statement (F1*)
"M' = z'(1+r't)R'" is then equivalent to y ∈ Gen_Y(M), so the existence of a suitable
r' is equivalent to S at (I,x,t).

*Proof.* Take y ∈ Y'. Then y − z' ∈ M't = (z'R')t, since z' generates. So
y − z' = z'r't for some r'. ∎

The consultation's construction (choose r' to kill the irrational components of H')
is this proposition with y = x̄ + qH_0t. It produces no constraint on r', so it
cannot be a descent step. What remains is the sufficient condition that 1 + r't is a
unit of R', or more generally that z'u ∈ Y for a unit u. Its strength depends
entirely on the unit group.

**Proposition 3.2 (units in the testbed).** In R_P ⊗_{F_p} F_{p^n} every unit has the
form c·u_g with c ∈ F_{p^n}(μ_1,μ_2)^× and g ∈ G. In particular, 1 + r't is a unit
only if r't = c u_g − 1. The unit route therefore covers only tails t that
right-divide a binomial c u_g − 1. It is not a mechanism for general data in R_P.

*Proof.* R_P = K*G with K = F_p(μ_1,μ_2) and G = Z^3 × Z poly-Z (lane L4 §2). Since
F_p is algebraically closed in K, K ⊗_{F_p} F_{p^n} = F_{p^n}(μ) is a field, and
R_P ⊗ F_{p^n} = F_{p^n}(μ) * G with the same action on μ and trivial action on
F_{p^n}. G is orderable, so unique products give a domain whose units are the
trivial units, by the same argument as (P1) in lane L4. ∎

Contrast: in K[t^±;Frob] the extension is a matrix ring (Lemma 7.1), so units are
plentiful there. That ring has delta = 0 for all anchors, however (CF-3 note §1),
and S already holds in it.

## 4. Lang / H^1 twisting: the exact missing property

The standard twisting argument runs as follows. Suppose a group Γ, with compatible
G-action, acts transitively on Gen_Y(M'). Then y'^σ = γ_σ y' defines a cocycle.
If H^1(G,Γ) = 0, which is Lang's theorem for connected algebraic Γ over a finite
field, then βy' is rational for some β ∈ Γ.

**Proposition 4.1.** (i) If γ ∈ Aut_{R'}(M') maps y_1 to y_2, then
ann(y_1) = ann(y_2). Hence transitivity of any group of R'-automorphisms on
Gen_Y(M') forces all generators in Y' to share one annihilator.
(ii) If End_R(M) = k, then Aut_{R'}(M') = k'^×. The subgroup preserving Y' is
{λ : x̄(λ−1) ∈ M't}, a subgroup of a finite cyclic group.

*Proof.* (i) is clear. (ii) M is finitely presented, so
End_{R'}(M') = End_R(M) ⊗ k' = k'. ∎

End_R(R/dR) = F_p occurs in the designated testbed: R_P at d = w−1 (lane L4,
End_R(T) = T^α = F_p) and CF-16. The right action of U(R') is the other natural
group. It is controlled by Prop. 3.2, and it is not transitive on generators unless
the unit-lifting condition "rR' + ann(z') = R' ⇒ r ≡ unit mod ann(z')" holds, which
fails in domains with trivial units. No group with the required transitivity is
known. Status: an unsupported premise, precisely stated.

## 5. Several degrees, and the field-free Neumann criterion

**Coprime degrees.** Cor. 1.2 gives points in all large degrees. The inference
"G-stable good set with points over F_{q^n} and F_{q^m}, gcd(n,m) = 1 ⇒ rational
point" is false set-theoretically:

* CF-12: (z^q − z)v = 1 has solutions in every F_{q^n}, n ≥ 2, and none in F_q.
* Linear avoidance model (checker Part 2): Y = F_q², with bad set the union of the
  q+1 rational lines through 0. There is no rational good point, while there are
  (q^n − 1)(q^n − q) good points over F_{q^n}, checked for q = 2, 3 and n = 2, 3.

Any multi-degree argument must therefore use ring structure. The available ring
structure is escape, which gives the following.

**Proposition 5.1 (Neumann criterion; field-free, any centre).** Let R be simple,
right Noetherian and infinite, with I, x, t as above. If only finitely many maximal
submodules of M meet Y, then Gen_Y(M) ≠ ∅.

*Proof.* Let N be a maximal submodule, so S_N = M/N is simple, and S_N is infinite
(a finite simple module would have an annihilator of finite index, nonzero, so R
would be finite). Put B_N = {h ∈ M : x̄ + ht ∈ N}. It is empty or a coset of the
additive subgroup (N:t) = {h : ht ∈ N}, whose index is |S_N·t|. Since Nt ⊆ N, the
map h ↦ ht + N has image S_N t and kernel (N:t). S_N t is infinite: by core Lemma 3.4
(escape, with E = End S_N and g ∈ S_N nonzero), gRt ⊆ S_N t is not contained in any
finite-dimensional E-subspace, and a finite set spans one. By B. H. Neumann's lemma
(a group covered by finitely many cosets has one of the subgroups of finite index;
Publ. Math. Debrecen 3 (1954)), the finitely many nonempty B_N do not cover M. So
some h has x̄ + ht in no maximal submodule, and since M is finitely generated,
x̄ + ht generates M. ∎

A finite-centre counterexample therefore needs infinitely many rational maximal
submodules meeting Y whose union covers Y, and every finite subfamily must fail to
cover. Over k' with n > deg D, the corresponding family of maximal submodules of M'
no longer covers Y' (L2). This is consistent with the P-C1 first gap (infinite
heads, CF-26) and adds no new reduction. It is likely subsumed by the semilocal-head
form of field-free source selection.

## 6. Norm/fold: what extra structure would repair CF-6

**Proposition 6.1.** Let d be regular and q = 1+dR. Let b, c ∈ R with qbR = M. Then
qbcR = M iff cR + ann_R(qb) = R. Hence a product b_1⋯b_m of good sources is good iff
b_{i+1}R + ann(q b_1⋯b_i) = R for every i.

*Proof.* r ↦ qbr induces R/ann(qb) ≅ M, and qbcR is the image of cR. ∎

CF-6 is the case ann(qb) ∋ b (s·b = 0). The uniform sufficient structure is
ann(q b_1⋯b_i) = dR for all i. This holds when each b_i ∈ Id(dR) induces an
automorphism φ_{b_i} of M, since then q b_1⋯b_i = φ_{b_1}⋯φ_{b_i}(q). Three further
facts limit it:

* **Vacuous when End_R(M) = k.** Then φ_b = λ ∈ k^× and qb = qλ, so b ∈ λ + dR. The
  fold produces only scalars, as in R_P at w−1.
* **The fold keeps the affine slice only when B = 0.** The product of
  (B + H^σ a)d is not of the form (B + H'a)d.
* **Products of conjugates in a fixed order are G-fixed only if the conjugates
  commute.**

So the "factor-preserving fold" demanded by CF-6's reopen condition reduces to an
automorphic-idealizer supply. That supply is exactly what CF-16, CF-18 and lane L4
show can be trivial.

## 7. Morita form of scalar extension by an internal subfield

**Lemma 7.1.** Let L ⊆ R be a subfield containing k with [L:k] = n (L/k is Galois,
since k is finite). In R' = R ⊗_k L, the idempotents e_0, …, e_{n−1} of
L ⊗_k L ≅ L^n (via ℓ⊗ℓ' ↦ (ℓ φ^i(ℓ'))_i) are orthogonal, sum to 1, and are full. In
addition e_0R'e_0 ≅ C_R(L). Hence R' is Morita equivalent to C_R(L), and C_R(L) is
simple and right Noetherian with centre L. If some unit u ∈ R satisfies uLu^{-1} = L
and induces a generator φ of Gal(L/k), then u e_i u^{-1} = e_{i+1} and
R' ≅ M_n(C_R(L)).

*Proof.* As an L–L bimodule, R is a module over the split commutative algebra
L ⊗_k L ≅ L^n. So R = ⊕_i R_i with R_i = {r : ℓr = rφ^i(ℓ)} and R_0 = C_R(L). For
r ∈ R_i one has (r⊗1)(ℓ⊗ℓ') = (φ^{−i}(ℓ)⊗ℓ')(r⊗1), so (r⊗1)e_j = e_{j−i}(r⊗1) up to
the indexing convention. Hence e_0(R_i ⊗ L)e_0 = 0 for i ≠ 0, and
e_0R'e_0 = (C_R(L)⊗L)e_0 = {(c⊗1)e_0 : c ∈ C_R(L)}, using (1⊗ℓ)e_0 = (ℓ⊗1)e_0.
The map c ↦ (c⊗1)e_0 is injective, because e_0 = Σ a_j ⊗ b_j has some a_j ∈ L^×,
and it is multiplicative. R' is simple (§1(a)), so each e_i is full. The centre of a
full corner equals Z(R') = L. Conjugation by u⊗1 maps the coordinate-i idempotent to
coordinate i+1. ∎

**Examples.**

* R = K[t^±;σ] with K = F̄_q and σ = Frobenius (the CF-3/CF-4/O1 ring). For every n,
  R ⊗ F_{q^n} ≅ M_n(K[t^{±n};σ^n]). The checker (Part 1) verifies e_0 + e_1 = 1,
  e_0e_1 = 0, te_0 = e_1t, e_0te_0 = 0 and [t², e_0] = 0 exactly for n = 2, q = 2.
* R_P: every division subring lies in K = F_p(μ) (lane L4 Lemma R), and F_p is
  algebraically closed in K. So no internal F_{p^n} exists for n > 1, and R_P ⊗ F_{p^n}
  stays a domain (Prop. 3.2). The rank room created by scalar extension is absent
  in the designated testbed.

**Remark (why Morita does not descend).** (R⊗k') * G ≅ R ⊗ (k' * G) ≅ M_n(R), and the
inclusion R ⊆ R' ⊆ M_n(R) is the diagonal. A solution over R' therefore yields only
the diagonally amplified datum (M_n(I), xI_n, tI_n). By Morita this is the
statement that n elements x̄e_j + h_jt generate M^n, an n-slot statement. This is
the CF-9 situation.

---

## Cycle record

```text
TASK / MODE / RESULT: W4-B-galois-descent / DISCOVER / L2 verified (scope-repaired and
  strengthened); Galois descent shown EQUIVALENT to S (no reduction); F1/(F1*) shown
  vacuous; Lang, coprime-degree and norm-fold mechanisms blocked at stated points;
  two field-free by-products. S for finite centre NOT proved, no counterexample.
CLAIM AND SCOPE:
  (1) Prop 1.1: R simple right Noetherian, Z = F_q, I with Reg_I and Fin_I, x, t != 0:
      exists D != 0 in F_q[s] such that for every n > deg D some H_n in R (x) F_{q^n}
      has IR_n + (x+H_n t)R_n = R_n. Finite Kdim R not needed. Cor 1.3: module version.
  (2) Prop 2.1: S at (I,x,t) <=> Gen_Y(M')^G nonempty; extension generators are n-slot
      merges with k'-scalars (equivalence; ledger EQUIVALENT); the converse of the slot
  condition fails (exact example in K[t^±;Frob], d = t^2-1).
  (3) Prop 3.1: for any generator z' in Y', Y' = z'(1+R't); (F1*) <=> S at the datum.
      Prop 3.2: units of R_P (x) F_{p^n} are c*u_g.
  (4) Prop 4.1: a transitive Aut-action on Gen_Y(M') forces equal annihilators;
      End_R(M) = k gives Aut(M') = k'^x.
  (5) Prop 5.1 (any centre): finitely many maximal submodules of M meeting Y => S at
      (I,x,t) (Neumann coset lemma + escape).
  (6) Prop 6.1: qbcR = M iff cR + ann(qb) = R; uniform fold repair = automorphic
      idealizer sources, scalar when End_R(R/dR) = k.
  (7) Lemma 7.1: internal Galois subfield L of degree n: R (x)_k L Morita equivalent to
      C_R(L) (centre L); with a normalizing unit, R (x) L = M_n(C_R(L)).
EVIDENCE: written proofs above (this file);
  check_w4b.py (78 exact assertions; run: python3 -I check_w4b.py): Part 1 Lemma 7.1
  identities in K[t^±;Frob] (x) F_4; Part 2 linear avoidance model (q=2,3; n=1,2,3);
  Part 3 toy check of Prop 3.1 on S^n over F_2 (illustration only).
FIRST GAP: the descent step itself: from y' in Gen_Y(M') (exists by L2) produce a
  G-fixed element of Gen_Y(M'). By Prop 2.1 this is S at (I,x,t); no mechanism found.
SURVIVING CONDITIONAL SUFFIX: (a) CF-5 (common cofactor for all conjugates) => descent;
  (b) a group Gamma with H^1(G,Gamma)=0 acting transitively on Gen_Y(M') => descent;
  (c) factor-preserving fold under ann(q b_1...b_i) = dR (B = 0 shape only).
  Each premise is open; (b) and (c) are vacuous when End_R(M) = k.
NON-CLAIMS: no proof of S, FS or P-C1 at any finite centre; no counterexample; Prop 5.1
  probably subsumed by the semilocal-head producer (not checked against it in detail);
  [MR] 6.5.4 numbering unverified; Lemma 7.1 is standard double-centralizer-type algebra,
  no novelty claimed; the CF-12 and linear models are not S-data.
LEDGER: CF-15: reopen condition formally met for simple R, reopened statement EQUIVALENT
  to S at finite delta (via L2), no new leverage. New rows proposed:
  CF-29 L2 finite-degree solvability (all n > deg D), PROVED-POSITIVE (scope: Reg_I, Fin_I);
  CF-30 Galois descent of marked cyclicity, EQUIVALENT (Prop 2.1);
  CF-31 F1 affine-unit descent z' -> z'(1+r't), PROVED-OBSTRUCTION as a mechanism
        (vacuous, Prop 3.1; unit version empty in R_P, Prop 3.2); reopen: a unit supply
        theorem for 1+R't in R' tied to the datum;
  CF-32 Lang/H^1 twisting, OPEN-UNTESTED with premise stated (Prop 4.1), vacuous at End = k;
  CF-33 coprime-degree combination, PROVED-OBSTRUCTION (set-theoretic form; CF-12 and the
        linear model); reopen: an operation using escape/ring structure;
  CF-6 reopen condition sharpened by Prop 6.1 (automorphic-idealizer supply).
  Optional by-products: Neumann criterion (Prop 5.1), PROVED-POSITIVE, field-free;
  Lemma 7.1 Morita form of internal scalar extension, PROVED-POSITIVE.
NEXT DISTINCT ACTION: stop investing in descent-from-extension as a mechanism (it is S
  restated). A higher-information falsification step: in R_P (no internal F_{p^n}, trivial
  units, End = F_p at w-1) test whether some datum's extension solutions require
  irrational scalars in an essential way, i.e. run the consultation's Experiment E
  (orbit generation at d = w-1, tails vanishing at Q_0) over F_2 AND over F_4; a datum
  with certificates over F_4 but none over F_2 up to generous bounds is the concrete
  shape a counterexample must take (Prop 2.1).
```
