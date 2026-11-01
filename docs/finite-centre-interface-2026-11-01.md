# Finite centre: the exact interface of E1, field-free substitutes and an obstruction

Wave-1 worker note, 1 November 2026. Packet P-C1. Mode DISCOVER.
Independent proof-audit (wave 1; note sha256 2e28a8ab...8bda, checker
sha256 b8c0f01c...6354793): S1 PASS after the Corollary 2' wording repair,
S2-S5 PASS, 6a and 6c PASS, 6b REPAIR (rise stated conditionally); repairs
applied below. No human review. Checker:
`python3 -I research/check_l1_shift_and_section.py .` (32 assertions).

Conventions are those of PLAN.md Section 1. R is nonzero, simple and right
Noetherian, d is regular, a != 0, M = R/dR, q = 1+dR, and t = ad. Every
product is written in its actual order. P = qRad = M·t is the additive
subgroup of germs of right-hand corrections: for f = B+Ha one has
qfd = qBd + (qH)t.

**Outcome.** E1 is not removed. This note proves the following.

1. The exact interface. Proposition 1 shows that what E1 has to supply is
   a second-call source satisfying two conditions at once. Over F_2 the
   scalar pencil is vacuous.
2. The top step is field-free (Proposition 2). At delta = 1, E1 is used
   exactly once, in one finite-length final step FS.
3. A correct noncentral substitute, Lemma C. Theorem O1 then shows that
   centrality on the top section is not enough, with exact data: the
   kernel can have full dimension e.
4. A strictly larger field-free family, the annihilator shifts (Lemma S).
   With zero offset it contains the central pencil. Theorem 4 shows it
   repairs EVERY frozen auxiliary pair when R/dR is semisimple, so the
   CF-3 bounded-matrix data do not obstruct it.
5. A stratified CRT descent step (Lemma G). It is field-free and
   conditional on coprimality of annihilators. Its e = 0 case is EQ-5.
6. The scalar-extension route. Controlling the support at a rational point
   IS the identity at that point (Proposition 6a). Delta can rise under
   R ⊗ k(s) WHEN some composition factor of R/dR has an endomorphism
   transcendental over the centre (Proposition 6b); no ring exhibiting a rise
   is given, so the earlier claim that delta never rises is merely unsupported. The hypothesis of CF-7 is equivalent to the
   identity downstairs (Proposition 6c).

The first gap (Section 8) is FS at delta = 1 when R/dR is not semisimple.

## 1. The exact interface of E1

Use the notation of the core proof (direct-quotient-descent, Section 2):
level e, f = B+Ha, I = dR+fdR, T regular with fdT in dR, L = Trad,
a' = adTra, second-call output g = H_2 a with F_2 = H_2 a', so F_2 d = gdL,
and Q = dR+gdLR. Put 𝔄 = {w in R : fdw in dR}, a right ideal containing L.

**Proposition 1.** For every Y in R put I_Y = dR+(f+Ya)dR and
K_Y = dR + Y a d 𝔄 R. Then the following hold.

(i) K_Y ⊆ I_Y. In particular, for every c in R, f+cg = B+(H+cH_2)a and
dR + cgdLR ⊆ I_{cH_2}.

(ii) If (A) dim R/K_Y <= e and (B) the germ q_{K_Y}(f+Ya)d is epic in
F_e(R/K_Y), then dim R/I_Y < e. Here f+Ya keeps the affine mark.

(iii) The core descent is the case Y = lambda H_2 with lambda a central
unit. Then K_Y ⊇ Q, so (A) comes from the second call and (B) from the
ordinary pencil. When the centre is F_2, the only central unit is
lambda = 1. A proof of P-C1 over F_2 must therefore produce ONE
second-call source satisfying (A) and (B) together. No scalar pencil can
separate the two conditions.

*Proof.* For w in 𝔄, (f+Ya)dw = fdw + Yadw, and fdw is in dR, so
Yadw lies in I_Y. Setting Y = cH_2 and w = L gives (i), since
cH_2 adL = cH_2 a'd = cgdL. For (ii), R/I_Y is a quotient of R/K_Y, so its
dimension is at most e. Its F_e-image is the cokernel of the germ in (B),
hence zero, and the finite-stratum fact (2) of the core proof gives
dim < e. For (iii), a central unit gives λgdL·λ^{-1} = gdL in I_Y. ∎

Part (i) is the controller's observation that "the affine form is free".
The difficulty sits entirely in (A) and (B) holding for the same Y.

## 2. The top step is field-free

**Proposition 2.** Let N = Kdim(R/dR) be a finite integer, with any
centre. Some f = B+Ha satisfies any prescribed finite test list together
with dim R/(dR+fdR) < N.

*Proof.* Add the test (N, F_N(R/dR), q, 0, d). Its object has finite
length by (2). Additive source selection (CF-2: additive-rank note,
Theorem 2, with finitely many Gabriel quotients and no centre hypothesis)
gives an f for which q f d is epic in F_N(R/dR) and all the other tests
hold. Then F_N(R/(dR+fdR)) = 0, so the dimension is below N. ∎

**Corollary 2'.** In the MODIFIED core induction, where every source
selection uses the field-free CF-2 and the step h = 0 -> 1 is Proposition 2,
the central pencil is used only at the levels e = N-1, ..., 0; at delta = 1 it
is used once, at e = 0. (In docs/core-theorem.md as written, the infinite
centre also enters source selection, Lemmas 3.5 and 3.6.)

Here is why. The step h = 0 -> 1 is Proposition 2. The step at e = 0 calls
the h = 1 assertion with the extra test (0, R/I, q_I, 0, d). That call is
again Proposition 2, now with one more finite-length test. So P-C1 at
delta = 1, centre F_2, is exactly the following problem.

**FS.** Given f = B+Ha with R/(dR+fdR) of finite length, find f' = f+Ya
with dR+f'dR = R.

FS is equivalent to S at delta = 1: S with offset f implies FS, and conversely Proposition 2 followed by FS gives S. The
reduction locates the obstruction. It does not lower the difficulty.

## 3. The correct noncentral substitute, and why section-centrality fails

Write x̄ = q gdL in M, so that Q/dR = x̄R. For c in Id(dR) = {c : cdR ⊆ dR},
left multiplication by c induces φ_c in End_R(M), with φ_c(qr) = qcr.

**Lemma C.** Let c be in R with Q ⊆ dR + cgdLR. Suppose the germ
q_Q(f+cg)d is epic in F_e(R/Q). Then dim R/I_c < e, where
I_c = dR+(f+cg)dR and f+cg = B+(H+cH_2)a.

The hypothesis holds in each of the following cases:

- c is a nonzero central element of a field (the core proof);
- c is a unit commuting with gdL;
- c is in Id(dR), φ_c is an automorphism of M, and φ_c(Q/dR) = Q/dR.

*Proof.* By Proposition 1(i), I_c ⊇ dR+cgdLR ⊇ Q. So R/I_c is a quotient
of R/Q. Its F_e-image is the cokernel of the epic germ, hence zero. For
the third case, φ_c(x̄)R = φ_c(x̄R) = Q/dR, and φ_c(x̄) = q cgdL. ∎

**Remark (normalizing elements).** In a simple right Noetherian ring, a
nonzero c with cR = Rc is a unit. Indeed RcR = cR is a nonzero two-sided
ideal, so cR = R, and right Noetherian rings are directly finite.
"Normalizing" therefore adds nothing beyond units. A unit is covered by
Lemma C only through the stabilisation condition.

**Theorem O1 (centrality on the section is insufficient).** Let
R = K[t^{±1};σ] with K the algebraic closure of F_2 and σ the Frobenius,
so that Z(R) = F_2 and R has right dimension one (the data below have
R/dR semisimple, so delta = 0 and e = 0; the theorem refutes only the
replacement lemmas about the action of c on R/Q and the cQ ⊆ I_c version, not
Lemma C, Lemma S, Theorem 4 or P-C1). There are regular d, T
with L = Td, and elements f, g, c of R, such that all of the following
hold (with a = 1, B = 0 and e = 0):

1. fdT is in dR. R/I is simple, where I = dR+fdR.
2. R/Q has finite length and I+Q = R, where Q = dR+gdLR. So g is a valid
   second-call output.
3. λ = 1 works: dR+(f+g)dR = R.
4. c lies in Id(dR) ∩ Id(Q). The endomorphism φ_c induces the identity on
   R/Q, which is central in End(R/Q). Also cQ ⊆ dR ⊆ I_c, and the germ of
   (f+cg)d is epic in R/Q.
5. Nevertheless I_c = dR+(f+cg)dR ≠ R. The kernel Q/(Q ∩ I_c) of
   R/I_c -> R/(Q+I_c) is a simple module, so it has dimension e.

So any replacement lemma that assumes only that c is central or invertible
on the top section F_e(R/Q), or only that cQ ⊆ I_c, is false. The missing
hypothesis is exactly the action of c on Q/dR, which Lemma C states.

*Proof.* The ring, module and Moore facts are proved in
finite-centre-activation-obstructions, Section 1:

- R/dR ≅ S^3 for d = t^3-1, where S = K, End_R(S) = F_2, and the cyclic
  vector is an F_2-basis η of F_8;
- a vector of S^n generates if and only if its coordinates are
  F_2-independent;
- every nonzero element acts surjectively.

Take T = t^2-1. Let b_1, b_2 be an F_2-basis of F_4, which T kills. Choose
w with wL = 1, so w ∉ F_4. Choose f, g with
η f d = v = (b_1, b_2, 0) and η g d = u = (0, 0, w).

- Item 1: vT = 0, and vR = S^2 ⊕ 0.
- Item 2: uL = (0,0,1), so Q/dR = 0⊕0⊕S and I/dR + Q/dR = M.
- Item 3: v+u = (b_1, b_2, w) has F_2-independent coordinates.
- Item 4: let c satisfy η c = (η_1, η_2, 0). Then φ_c is the coordinate
  projection killing the third copy of S. It is R-linear (η c d = 0), it
  maps Q/dR to 0, and it is the identity modulo Q/dR. The germ of (f+cg)d
  is v+φ_c(u) = (b_1, b_2, 0), whose image (b_1, b_2) generates
  R/Q ≅ S^2.
- Item 5: the R-linear functional pr_3 : S^3 -> S kills (I_c/dR) but not
  η. Also I_c ∩ Q = dR, so the kernel is Q/dR ≅ S.

`check_l1_shift_and_section.py`, part B, verifies all of these identities
exactly over GF(2^24). ∎

## 4. The annihilator-shift family

**Lemma S (field-free).** Let Z be in R with Z a d L in dR. Then

    dR + (f+g+Za)dR ⊇ Q,       f+g+Za = B+(H+H_2+Z)a.

Hence if q_Q(f+g+Za)d is epic in F_e(R/Q), the residual dimension drops
below e. The same holds with L replaced by any element of 𝔄.

*Proof.* (f+g+Za)dL = fdL + gdL + ZadL ≡ gdL modulo dR. Then argue as in
Lemma C. ∎

**The central pencil is a sub-family.** Use the zero-offset normalisation
(EQ-2, field-free), so f = Ha. For a central unit λ, the choice
Z = (λ^{-1}-1)H gives ZadL = (λ^{-1}-1)fdL in dR. It also gives
f+g+Za = λ^{-1}(f+λg), which generates the same right ideal as f+λg
together with d. The shifts that keep Q are the elements
w̃ = qZad of P ∩ ann_M(L). The pencil uses only the shifts of the form
(central scalar)·m, with m = qfd.

**Theorem 4 (every frozen pair is repaired when R/dR is semisimple).** Let R
be simple right Noetherian with any centre, and let d be regular with
M = R/dR semisimple. Let f = B+Ha and g = H_2 a, and let L be regular
with fdL in dR. Put Q = dR+gdLR, and assume only that I+Q = R. Then some
Z in R has ZadL in dR and

    dR + (f+g+Za)dR = R.

*Proof.* The isotypic decomposition of M is canonical, and the right
actions, P = Mt, ann_M(L) and generation all split along it. So assume
M = S^n with D = End(S) acting on the left. Then P = (St)^n, and St is a
left D-subspace.

Let v = qfd and u = qgd, so x̄ = uL and vL = 0. Let W be the D-span of the
coordinates of u, a subspace of St. Choose a D-basis e_1, ..., e_k of W
such that e_1, ..., e_r is a basis of W ∩ E_L, where E_L = ann_S(L) is a
D-subspace. Write u_i = Σ_j α_ij e_j and put
w̃_i = -Σ_{j<=r} α_ij e_j. Then w̃ lies in P ∩ ann_M(L). Choose Z with
qZad = w̃, which is possible because w̃ ∈ P. Then ZadL is in dR.

Put y = u+w̃, so y_i = Σ_{j>r} α_ij e_j, and yL = uL = x̄. The vectors
e_j for j > r are D-independent, and so are the e_j L. Indeed, a relation
Σ β_j e_j L = 0 puts Σ β_j e_j in E_L ∩ W, which forces β = 0, because
right multiplication by L is D-linear. The density theorem gives
yR = {(Σ_{j>r} α_ij s_j)_i : s ∈ S^{k-r}} = yLR. Hence

    (v+y)R ⊇ (v+y)LR = yLR = yR ∋ y,

so (v+y)R ⊇ vR + x̄R = (I+Q)/dR = M. Since v+y = q(f+g+Za)d, this is the
claim. ∎

**Scope.** Semisimple R/dR implies delta = 0, where S already holds (PR-9).
The content of Theorem 4 is that the shift repairs EVERY frozen valid
pair (f,g). In contrast, CF-3 shows that for each bound b, some frozen
pairs defeat every central matrix pencil of size at most b. So the CF-3,
CF-4 data are not obstructions to Lemma S. Part A of the checker
repairs the q = 2 frozen pair of finite-centre-dimension-width Theorem 3,
whose three F_2-directions f, g, f+g all fail. It uses
w̃ = (b_1, 0, 0), gets the germ (b_1, b_inf, w), and certifies
1 = dU+(f+g+Z)dV with explicit U and V.

**Why the additive-rank lemma does not give a general good shift.** The
shift germs lie in ann_{G_e(S)}(L). In K[t^{±1};σ], the map x -> x·L is a
nonzero twisted q-polynomial, so its kernel is finite. The escape
hypothesis therefore fails. Theorem 4 succeeds by exact cancellation,
not by escape.

## 5. A stratified CRT descent step (field-free, conditional)

**Lemma G.** Let m be in M with dim M/mR <= e, and let y be in P. Suppose

    (i)  F_e(M/(mR+yR)) = 0,
    (ii) dim R/(ann(m) + ann(y)) < e.

Then dim M/(m+y)R < e. If m = qfd with f = B+Ha and y = qYad, the new
source is f+Ya.

*Proof.* Put N = y·ann(m) + m·ann(y). Then N ⊆ (m+y)R, because
(m+y)b = yb for b in ann(m), and similarly for ann(y). Write
C = R/(ann m + ann y). The quotients mR/m·ann(y) and yR/y·ann(m) are both
isomorphic to C. Hence (mR+yR)/N is a quotient of C⊕C and has dimension
below e. So dim M/N <= max(dim M/(mR+yR), dim C) <= e. Also
F_e(M/N) ≅ F_e(M/(mR+yR)) = 0, since F_e kills (mR+yR)/N. Since M/(m+y)R
is a quotient of M/N, it has dimension at most e and zero F_e-image,
hence dimension below e. ∎

The e = 0 case, with ann m + ann y = R, is EQ-5. In the
annihilator-shift language, exact cancellation is Lemma G: Theorem 4
writes the final element as m - n with n = -y ∈ P, n ∈ nLR, and
ann(n) + LR = R. In the semisimple case density supplies this
coprimality. A general producer of (ii) is not known; see Section 8.

## 6. The scalar-extension route

**Proposition 6a (support control is the target).** Let k = F_q and
H(s) ∈ R[s]. Put M_s = R[s]/(dR[s] + (B+H(s)a)dR[s]), and suppose
M_s ⊗ k(s) = 0, which is the generic identity. Then
Ann_{k[s]}(M_s) = (p) with p ≠ 0. For s_0 in k, H(s_0) solves S if and
only if p(s_0) ≠ 0.

*Proof.* The generator is killed by some nonzero p, and p is central, so
p kills M_s. Reduction modulo s - s_0 is right exact, so
M_s/(s-s_0)M_s ≅ R/(dR + (B+H(s_0)a)dR). If p(s_0) ≠ 0, then s - s_0 is a
unit modulo p and acts invertibly on M_s. If p(s_0) = 0, the
(s-s_0)-primary summand of M_s is a nonzero R[s]-submodule on which
s - s_0 is nilpotent, so M_s ≠ (s-s_0)M_s. ∎

So "choose the polynomial parameters so that the support avoids s_0" is
literally solving S at s_0. With several variables the bad set is
V(Ann) ∩ k^r. That set can be all of k^r (A6: Π(s_i^q - s_i)), and the
infinite-field proof bounds only degrees. No support control follows.

**Proposition 6b (when delta would rise).** Let k = Z(R), and let S be a simple
R-module whose endomorphism division ring D contains an element z
transcendental over k. Then S ⊗_k k(s) has infinite length over
R ⊗_k k(s).

*Proof.* S is finitely presented and k(s) is a free k-module, so
End(S ⊗ k(s)) ≅ D ⊗_k k(s). This ring is the central localisation of the
domain D[s], hence a domain. If S ⊗ k(s) had finite length, this ring
would be semiprimary, hence a division ring. Suppose then that
(z-s)p(s) = h(s) with h in k[s] nonzero. Division in k(z)[s] gives
h(s) = (s-z)q(s) + h(z). So h(z) = (z-s)(p+q), which forces p+q = 0 by
degree, and then h(z) = 0, a contradiction. ∎

The controller's "delta not increased" is therefore not valid in general.
The bound Kdim(M[s]) = Kdim M + 1 for Noetherian modules, which I cite but
have not re-proved here, keeps it at most delta+1. That is enough for
Theorem A over R(s), so the error is harmless for (a).

**Proposition 6c (CF-7 is an equivalence).** For a finite extension k'/k,
the following are equivalent:

- some certificate over R ⊗ k' has a right cofactor V of tensor rank at
  most one;
- S holds for (d,a,B) in R.

*Proof.* The forward direction is CF-7. The backward direction holds
because a certificate in R is a certificate over R ⊗ k' with
V = V ⊗ 1. ∎

So one-factor descent supplies no reduction. A "producer of rank-one
cofactors" is a producer of base solutions.

## 7. A linear-algebra boundary for noncentral commutative pencils

The budget lemma needs λ to act centrally. Here is an example in pure
linear algebra; it is not realised as a ring example.

Let F = F_{2^n} act on E = F by multiplication ρ_ψ, take the F_2-linear
map X(h) = h^2, and take the pencil 1 + Xρ_φ for φ in F^*. Then
h = φ^{-1} ≠ 0 satisfies X(h) + ρ_{φ^{-1}}h = 0, so every nonzero φ is
bad. A pencil over a large subfield of End(F_e(R/Q)) that does not
commute with the evaluation retraction therefore has no budget at all.

## 8. First gap, with the exact remaining statement

At delta = 1 with centre F_2, P-C1 is FS (Corollary 2'). FS follows from
either of these:

- (Lemma S) the second-call output g admits a shift w̃ ∈ P ∩ ann_M(L)
  with q_Q(f+g)d + π_Q(w̃) generating R/Q;
- (Lemma G, e = 0) some y ∈ P has yR + mR = M and ann(y) + ann(m) = R.

Theorem 4 proves both when R/dR is semisimple. The first unproved case is
R/dR of dimension one, where R/Q has finite length but M does not.

For exact cancellation in Lemma S, the condition is that some n ∈ P ∩ Q/dR
has nL = x̄. Indeed, lifting π_Q(u) into ann_M(L) is possible exactly when
x̄ ∈ (P ∩ x̄R)L. Density gives this when M is semisimple. Nothing gives it
when dim M = 1.

**Falsifier for Lemma S as a universal step.** Valid data (f, L, g) at
e = 0 (fdL ∈ dR, Q = dR+gdLR, I+Q = R, R/Q of finite length) such that
NO shift w̃ ∈ P ∩ ann_M(L) makes v + π_Q(u + w̃) generate R/Q. No such data
are known. Such data would refute only this method, not FS; another
second-call output g could still succeed.
