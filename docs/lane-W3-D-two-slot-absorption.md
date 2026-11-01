# Two-slot absorption: generator bounds below omega*k and rank room

Wave-3 lane evidence (task W3-D-G2-universal), 1 November 2026. Independent
proof-audit (note sha256 70401e6b...a4bf48): Lemma 1, Theorems 2, 4, 5,
Corollary 3 and Proposition 6 PASS; Section 7 item 2 REPAIR: the correct reason a
falsifier needs dim K >= 2 is that for dim K = 1, Kt != 0, criticality makes
K/htR of finite length, and Proposition 6(a) gives mu_t(K) <= 2 (the conclusion
Kdim R >= 3 stands; Stafford's s(M) <= dim M + 1 bounds M, not the slot width).
G2' means: every finitely generated Goldie-torsion module is 2-generated. The
letter K denotes both the critical module and, in Corollary 3, a complement.
Likely classical ingredients: Stafford's same-divisor bridge, the Stafford--Robson
complement device, Robson 1976 / Stafford 1982 for Proposition 6, the Morita row
argument; Theorem 4 needs a prior-art check against Stafford's stable-structure work.

---

# W3-D-G2-universal: slot absorption, a transfinite two-generator cell, and the exact two-generator obstruction

Worker output, 1 November 2026, math-frontier DISCOVER, packet P-G2.
Repository read-only at the PLAN.md baseline (1efa52c9). No Lean, no priority
claim. Conventions of COMMON.md: R nonzero simple right Noetherian, right
modules, finite = finitely generated, torsion = Goldie torsion, dim = right
Gabriel--Rentschler dimension (dim 0 := -1), every product in displayed order.

For a module N and t in R write

    mu_t(N) = least k such that N = n_1 t R + ... + n_k t R  for some n_i in N

(the slot width of N at tail t; source-retaining-compression Section 4 calls
it mu_t). For regular d put w(d) = mu_d(R/dR), i.e. the least k with

    R = dR + H_1 d R + ... + H_k d R.                                  (W_k at d)

By simplicity w(d) is finite (1 = sum u_i d v_i gives w(d) <= that length).
w(d) = 1 for all regular d is the universal Conjecture 3.8 (UM-6).

Summary of results.

| Item | Scope | Status |
| --- | --- | --- |
| Lemma 1 (slot absorption) | any ring, any module | complete proof, elementary |
| Theorem 2 (k-slot generation) | simple right Noetherian, any centre, any ordinal | complete proof |
| Corollary 3 (ideals and all modules) | same, conditional on Theorem 2's hypothesis | complete proof (complement device) |
| Theorem 4 (transfinite cell) | infinite centre: dim M < omega·k gives mu(M) <= k; Kdim R <= omega·2 gives G2' and 3-generated right ideals | complete proof from the audited transfinite Corollary 3.3 |
| Theorem 5 (rank room for G2, G2') | improves UM-4(b) | complete proof |
| Proposition 6 (finite-top sufficient conditions) | any centre | complete proof |
| Section 7 | exact obstruction to universal G2' by these mechanisms; falsifier shape | method level + proved necessary conditions |

Universal G2 and universal G2' are NOT proved and NOT refuted here.

-------------------------------------------------------------------------------

## 1. Slot absorption

**Lemma 1 (slot absorption).** Let A be any ring, M any right A-module,
K a submodule of M and c_1,...,c_k in M with M = c_1A + ... + c_kA + K.
Suppose t in A satisfies c_i t = 0 for all i and K = k_1 t A + ... + k_k t A
with k_i in K. Then

    M = (c_1+k_1)A + ... + (c_k+k_k)A.

*Proof.* Put z_i = c_i + k_i and Z = sum z_i A. For r in A,
z_i t r = c_i t r + k_i t r = k_i t r, so every k_i t r lies in Z and K is in Z.
Then c_i = z_i - k_i lies in Z, so M = Z. QED.

Only the GENERATORS c_i need to be killed by t, not the whole quotient. For
k = 1 this is the familiar bridge "Conjecture 3.8 implies cyclicity"
(generator-boundary-status Section 4; UM-6). The lemma says: a k-generated
part absorbs any submodule that is covered by k slots at a common
annihilator of the generators.

Interpretation (marked versus unmarked). Hom(tA, K) = K via phi |-> phi(t),
and the maps that extend to A are those with phi(t) in Kt, so mu_t(K) <= k
says: some homomorphism A^k -> K restricts to a surjection (tA)^k -> K;
equivalently the STANDARD generators e_i of (A/tA)^k, paired with suitable
k_i, generate (A/tA)^k (+) K. This is the k-slot analogue of the marked
condition C; the unmarked G2' allows any generators c_i, whose annihilators
E_i = ann(c_i) replace tA (Section 7.3).

## 2. k-slot generation

**Theorem 2.** Let R be simple right Noetherian, k >= 1, and let M be a
finite torsion module. Suppose that for every cyclic critical torsion module
K with 1 <= dim K <= dim M and every regular t,

    mu_t(K) <= k.                                                      (H_k)

Then mu(M) <= k. In particular, if (H_k) holds for all such K (no bound on
dim K), every finite torsion module is k-generated. Hypothesis (H_k) for all
K is implied by W_k at every regular d (w(d) <= k for all regular d).

*Proof.* M has a finite filtration 0 = M_0 < M_1 < ... < M_m = M with cyclic
critical factors (cyclic-critical-reduction-2026-10-31.md Section 2: every
nonzero Noetherian module has a critical submodule, and a nonzero cyclic
submodule of a critical module is critical). Every factor is a subquotient of
M, so its dimension is <= dim M. Induct on m; m = 0 is trivial. Let
K = M_1. The module M/K has the filtration (M_i/M_1), of length m-1, with
the same kind of factors, so by induction M/K = sum_{i<=k} (c_i + K)R,
i.e. M = c_1R + ... + c_kR + K. The c_i are torsion elements; finitely many
torsion elements of a module over a prime right Goldie ring have a common
regular right annihilator t (their annihilators are essential right ideals,
a finite intersection of essential right ideals is essential, and an
essential right ideal contains a regular element). So c_i t = 0.

If dim K >= 1, (H_k) gives K = sum_{i<=k} k_i t R. If dim K = 0, K is simple
and faithful (its annihilator is a proper two-sided ideal, hence 0), so
Kt != 0; choose k_1 with k_1 t != 0, then k_1 t R = K; put k_i = 0 for i >= 2.
Lemma 1 gives M = sum (c_i + k_i)R.

W_k implies (H_k): let K = R/J be cyclic torsion and t regular. The generator
1+J is killed by a regular element, so J is essential; tR is essential
(t regular), so J cap tR is essential and contains a regular element
d'' = ts. By W_k at d'' there are H_i with R = d''R + sum H_i d''R. Since
d''R is in J and H_i d''R = H_i t (sR) is in H_i tR, R = J + sum H_i tR, i.e.
K = sum (H_i + J) t R. (This is the argument of UM-6 with k slots.) QED.

**Corollary 3 (complement device and all modules).** Let R be simple right
Noetherian and suppose every finite torsion module is k-generated (for
instance under W_k at every regular d). Then

(a) every right ideal I of R is (k+1)-generated; more precisely, for every
    complement K of I (I cap K = 0, I+K essential) and every regular c in
    I+K there are w_1,...,w_k in I+K with I = pi(c)R + pi(w_1)R + ... + pi(w_k)R,
    pi: I (+) K -> I the projection;
(b) every finite module M satisfies mu(M) <= ceil(rho(M)) + k, where rho is
    the normalized Goldie rank of unmarked-cyclicity Part A.

*Proof.* (a) is the proof of unmarked-cyclicity Theorem A verbatim, with
(I+K)/cR, a finite torsion module (submodule of the torsion R/cR), now
k-generated: I+K = cR + w_1R + ... + w_kR, and pi is onto and R-linear.
(b) is the proof of unmarked-cyclicity Corollary A1 verbatim: M (+) U = F +
(torsion quotient), F generated by m = ceil(rho(M)) elements, and the finite
torsion quotient is k-generated, so M (+) U and its image M are
(m+k)-generated. QED.

For k = 2 this is the requested ideal consequence: **G2' implies that every
right ideal of every simple right Noetherian ring is 3-generated** (any centre,
any ordinal dimension), and that mu(M) <= ceil(rho(M)) + 2 for all finite M.

## 3. A transfinite two-generator cell with infinite centre

**Theorem 4.** Let R be simple right Noetherian with infinite centre and let
k >= 1.

(a) Every finite torsion module M with dim M < omega·k is k-generated.
(b) If Kdim R <= omega·k, every finite torsion module is k-generated, every
    right ideal is (k+1)-generated, and mu(M) <= ceil(rho(M)) + k for every
    finite module M.
(c) In particular, if Z(R) is infinite and Kdim R <= omega·2, then G2' holds:
    every finite torsion module is 2-generated, every right ideal is
    3-generated.

*Proof.* (a) Let K = R/J be cyclic critical torsion with dim K <= dim M <
omega·k, and t regular. J contains a regular element (K torsion). The audited
transfinite width theorem (transfinite-descent-2026-11-01.md, Corollary 3.3;
independent audit PASS for Sections 2--5; infinite centre, R simple right
Noetherian, I regular-containing with dim R/I < omega·k) applied to I = J,
x_1 = ... = x_k = 0, t_1 = ... = t_k = t gives H_1,...,H_k with
R = J + H_1tR + ... + H_ktR, i.e. mu_t(K) <= k. Theorem 2 gives mu(M) <= k.

(b) If c is regular and not a unit, R > cR > c^2R > ... is strictly descending
with all factors isomorphic to R/cR (left multiplication by c^i is injective),
so dim R/cR < Kdim R <= omega·k by the descending-chain definition. Every
finite torsion module is a quotient of a finite direct sum of copies of R/cR
for a common regular annihilator c of its generators, so its dimension is
< omega·k; apply (a) and Corollary 3.

(c) is (b) with k = 2. QED.

Comparison. G0 (core theorem, Corollary B/C) gives cyclicity for
Kdim R <= omega; Theorem C3(b) of unmarked-cyclicity gives, by iterating
the dimension-drop lemma, mu(N) <= m+1 for dim N <= omega+m-1. Theorem 4(a)
replaces m+1 by 2 on the whole interval omega <= dim < omega·2, and gives a
uniform bound k on dim < omega·k. Corollary 3.3 itself is stated for slots
in a fixed cyclic module; Lemma 1 is the step that turns slots into module
generators without any merge, so no E1/E2 input beyond Corollary 3.3 is used.
At dim >= omega^2 no uniform bound follows (Corollary 3.3 gives none).

## 4. Rank room for G2 and G2'

**Theorem 5.** Let R be simple right Noetherian, e a nonzero idempotent and
alpha_1..alpha_n in Re, beta_1..beta_n in eR with beta_i alpha_j = delta_ij e
(system (CM) of unmarked-cyclicity Part C), E = eRe.

(a) If every finite torsion E-module is (pn)-generated, every finite torsion
    R-module is p-generated (p >= 1).
(b) Hence: if Z(R) is infinite and Kdim R <= omega·k with n >= k, then G2(R)
    and G1(R) hold; if Z(R) is infinite and Kdim R <= omega·2n, then G2'(R).
    For any centre and finite Kdim R <= 2n, G2'(R).

*Proof.* (a) Let N be finite torsion. By unmarked-cyclicity Lemma C2, Ne is a
finite torsion E-module, so Ne = sum_{j<=pn} m_j E with m_j = m_j e. For
l = 1..p put z_l = sum_{i<=n} m_{(l-1)n+i} beta_i. Then
z_l alpha_j = m_{(l-1)n+j} e = m_{(l-1)n+j}. Since ReR = R, N = NeR, and
NeR = sum_j m_j eR is contained in sum_l z_l R. (p = 1 is Lemma C1.)
(b) E is simple right Noetherian with Kdim E <= Kdim R and infinite central
subfield Z(R)e (Lemma C2). Theorem 4(b) for E gives torsion E-modules
k-generated when Kdim E <= omega·k; take p = 1 (needs k <= n) or p = 2 (needs
k <= 2n). For finite Kdim, torsion E-modules N have dim N < Kdim E and
mu(N) <= dim N + 1 <= Kdim R (Stafford 1981, Cor. 4.6, s(M) <= Kdim M + 1 for
torsion modules over simple rings, as recorded in literature/SOURCES.md;
equivalently unmarked-cyclicity C3(a) via the dimension-drop lemma SJ-6);
take p = 2. G1 follows from G2 by UM-2. QED.

So M_2(S) satisfies G2 and G1 for every simple right Noetherian S with
infinite centre and Kdim S <= omega·2 (Morita: G2(M_n(S)) iff mu_tor(S) <= n),
where UM-4(b) needed n >= m+1 for Kdim S <= omega+m.

## 5. Finite-top sufficient conditions (any centre)

Recall (intrinsic-finite-top.md Theorem 3.1, field-free, R simple
non-Artinian): if a finite module X has finite semisimple top X/rad X, then
for every x in X and t != 0, x + Xt contains a generator.

**Proposition 6.** Let R be simple right Noetherian, not Artinian.

(a) If K is cyclic torsion, t != 0, and some h in K makes K/htR have finite
    semisimple top (for instance finite length), then mu_t(K) <= 2. If
    R/(dR + H d R) has finite semisimple top for some H, then w(d) <= 2.
(b) (FT) If every finite torsion module M has an element a with M/aR of
    finite semisimple top, then G2' holds.

*Proof.* (a) X = K/htR has finite top; Theorem 3.1 with x = 0 gives
n = h_2 + htR in X with X = n t R, so K = h t R + h_2 t R. The second sentence
is the case K = R/dR, t = d. (b) X = M/aR is finite with finite top, hence
cyclic (Theorem 3.1 with x = 0, t = 1), so M = aR + bR. QED.

At dim M <= 1, (FT) holds with finite length by the dimension-drop lemma
(SJ-6) alone; this is the classical two-generation of dimension-one torsion
modules (Robson 1976 Thm 4.3; Stafford 1981). (FT) asks one element to drop
the dimension from dim M to "finite top" in one step.

## 6. What remains for universal G2' (exact location)

Theorems 2 and 4 reduce G2' to the two-slot hypothesis (H_2). The field-free
tools give exactly one level per slot:

* the dimension-drop lemma with a tail (SJ-6, and the source selection of
  the core; CF-1 field-free width) gives, for each slot, a strict decrease of
  the residual dimension, and Theorem 3.1 closes a finite-top residual with one
  more slot. This yields mu_t(K) <= dim K + 1 for finite dim K, which is only
  Stafford's bound.

Hence the first cells where (H_2) is not known:

**(O1) finite centre, dim K = 2** (so Kdim R >= 3). Two slots for a 2-critical
K at tail t require either (i) one slot h with K/htR of finite top (a drop
from 2 to finite top in ONE element), or (ii) after a first slot leaving a
residual X of dim 1, width one mu_t(X) = 1 on a cyclic torsion module of
dim 1. Case (ii) is the P-C1 single step FS in module form (CF-21, CF-26):
open at finite centre. Case (i) is a two-level merge inside one element, which
in the core proof is exactly the central-pencil step (E1); unmarked-cyclicity
Part D (UM-5) shows the lambda-free replacement only relocates it. No
mechanism in the repository supplies (i) or (ii) at finite centre.

**(O2) infinite centre, dim K >= omega·2.** One slot reaches below lambda(dim K)
(transfinite Theorem 3.2); for dim K in [omega·2, omega·3) that is < omega·2,
which needs two more slots. Reaching < omega in one slot from >= omega·2 is
the uniform-attainment problem of P-Dω (E2).

### 6.1 Why the unmarked freedom does not obviously help

The exact unmarked criterion behind Lemma 1: if C = c_1R + c_2R with
E_i = ann(c_i), and K is a cyclic module, then (c_1,k_1),(c_2,k_2) generate
C (+) K whenever K = k_1E_1 + k_2E_2, and more precisely iff
(k_1,k_2)(Syz(c_1,c_2)) = K, Syz = {(r_1,r_2): c_1r_1 + c_2r_2 = 0}. (Proof:
the elements of the span with zero first coordinate are exactly
(0, k_1r_1 + k_2r_2) with (r_1,r_2) in Syz; then argue as in Lemma B0.)
For one generator this is the comaximal form: (a,b) generates aR (+) bR
iff ann(a) + ann(b) = R (Chinese remainder: 1 = e+f, e in ann a, f in ann b,
gives (a,b)e = (0,b)); so G2 iff any two cyclic torsion modules A, B admit
presentations R/E = A, R/F = B with E + F = R (compare EQ-10).
Choosing the c_i with large annihilators enlarges E_i beyond tR, but the
choice of the pair (c_1,c_2) and the covering of K are coupled exactly as the
compatibility condition (F1) of UM-5: no field-free source of large
compatible families is known. This is a method-level statement.

## 7. Counterexample shape (proved necessary conditions)

Let R be a simple right Noetherian ring with a finite torsion module needing
3 generators (a G2' falsifier). Then, by Theorems 2, 4, 5 and the classical
bound:

1. some cyclic critical torsion K and regular t have mu_t(K) >= 3; hence some
   regular d has w(d) >= 3 (two-slot Conjecture 3.8 fails), and G2, G3 fail;
2. dim K >= 2, so Kdim R >= 3 (Stafford: s(M) <= dim M + 1);
3. if Z(R) is infinite, dim K >= omega·2, so Kdim R > omega·2;
4. R admits no (CM) system with n such that Kdim R <= 2n (finite Kdim) or
   Kdim R <= omega·2n (infinite centre); e.g. R is not M_n(S) with
   Kdim S <= 2n finite.
5. Proposition 6: no regular d with w(d) >= 3 has an H making R/(dR+HdR) of
   finite top; and the 3-generator module has no element a with M/aR of
   finite top.

No candidate satisfying 1--5 is known; the L4 testbed R_P (centre F_p,
Kdim <= 4) is not excluded by 1--4 and is the natural place to look for a
2-critical K with mu_t(K) >= 3. Nothing here is a counterexample.

## 8. Attribution

Lemma 1 and Theorem 2 are the elementary k-slot form of the classical
"same-divisor identity implies cyclicity" bridge (Stafford 1978 for A_n; the
k = 1 case is UM-6 here). The complement device of Corollary 3 is the
Stafford--Robson device recorded as UM-2. The bound mu <= dim + 1 is Stafford
1981 (Thm 3.1, Cor 4.6) and Robson 1976 (Thm 4.3); the dimension-drop lemma
is Stafford's, in the ordinal form of Jaikin-Zapirain--López-Álvarez Lemma
4.1 (SJ-6). Theorem 3.1 of intrinsic-finite-top is a density argument with
predecessor Stafford 1982 Prop. 1.3. The transfinite width Corollary 3.3 is
the repository's audited result. Literature absence is not a novelty claim;
Theorem 4 might be known in the basic-element literature (not searched).
