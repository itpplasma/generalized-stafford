# Limit levels: avoidance, compactness and graded counting (wave 13, E2)

Lane W13-E2, 2 November 2026. Independent proof-audit (note sha256 be2da67e...4e53):
Lemma 1.1, Prop 1.2, Lemma 2.2, Ex 2.3, Thm 4.1, Prop 4.3, Cor 4.4 PASS; Props 2.1, 3.1, 5.1
PASS after these binding REPAIRS: (Prop 2.1) the converse "A' implies P_I(<=-1) with tests"
needs one core step with infinite k (choose f_0 satisfying the tests, b with f_0 b in I, A'
with offset 0 and tail tb gives g with I + gbR = R, then f_0 + λg); (Prop 3.1(c)) add the
hypothesis "dim R/I < omega·2 and some member of D_{x,t} fails S"; (Prop 3.1(d)) read "if
s' = sr, any source Htsr has (Htsr)R ⊆ (Hts)R with Hts in Rts"; (Prop 5.1) the corollary holds
for c in Q[θ'] of degree >= 1 (Λ_e(c) empty for e >= 0, Λ_{-1}(c) = Q^×); for constant c,
Λ_e(c) = {-1/c} for e < dim T/dT; the "Reading" claim that T/dT is ω-critical is unsourced
and not used. Thm 4.1 uses the infinite centre. E2 is not removed; no counterexample; not
formalized.

---

# W13-E2: the uniform call as cocritical avoidance; finite-test compactness refuted; graded Neumann criterion

Wave 13, lane W13-E2, mode DISCOVER, 2 November 2026. Packet P-Dω (E2 removal, infinite centre kept).
Mechanism (one): **compactness / counting over the test family of the limit stratum**: rewrite the
uniform second call P_I(≤e) as avoidance of an explicit family of finite-length tests, then ask whether
(i) finitely many of them force the bound, or (ii) a counting (Neumann) argument at one finite level
supplies it. Distinct from DI-32 (counting pencil scalars), SJ-15/16 (level -1, simple types), DI-15
(ordinal measures), DI-17 (finite simple-quotient detector, level -1). Written proofs, self-audit only.
No computation is load-bearing, so no checker.

Conventions: PLAN §1 and docs/core-theorem.md (cited as core 3.x). R simple right Noetherian, k = Z(R) infinite, I regular-containing, M = R/I,
q : R -> M, dim = Gabriel--Rentschler dimension. For a datum (x,t,L) (L a finite core test list) put
m(x,t,L) = min{dim R/(I+fR) : f in x+Rt satisfies L} (attained; L satisfiable by core 3.6). q(Rt) = Mt.
[TD] = transfinite-descent, [CT] = colon-transversality, [W12A], [W12B], [W4C], [W5T] = lane notes.

## 0. Results

(A) Lemma 1.1, Prop 1.2: for every ordinal e, dim M/wR <= e iff w lies in no N of the family
N_{e+1}(M) of "(e+1)-cocritical kernels"; each "w not in N" is a core test at level e+1. Hence
P_I(≤e) at a datum is exactly joint satisfiability of L together with Phi_{e+1} = {tau_N}. EQUIVALENT.
(B) Compactness dichotomy (Prop 2.1, Lemma 2.2). Every finite subfamily of Phi_{e+1} ∪ L is satisfiable
(core 3.6), so "finite satisfiability transfers" is EQUIVALENT to P_I(≤e). The other reading, "some
finite test list forces dim <= e", is FALSE whenever some c in R has dim R/(I+(1+λc)R) > e for
infinitely many λ (Lemma 2.2), e.g. in A_n(Q), I = x_1R, at every level e <= dim R/I - 2 (Ex. 2.3),
although S holds there. This proves the "not a finite test" heuristic of [TD §2]/[CT §5] and shows it
is NOT the E2 obstruction (it already occurs at finite levels, where the core succeeds by induction).
(C) Single tests suffice, and the uniform level localizes to one tail (Prop 3.1): with D_{x,t} =
{(x,t,L)} ∪ {(0,ts,L) : s regular}, |L| <= 1, the least uniform level over D_{x,t} is -1 or a limit.
For dim R/I < omega·2: a failure in D_{x,t} forces its single-test minima (offset x at t, offset 0 at ts) to be unbounded below omega.
(D) Graded W-local Neumann criterion (Thm 4.1): if for ONE finite e every class q(x)+Mt meets fewer than
|k| distinct traces of N_{e+1}(M), the fixed-I theorem holds at I (no dimension hypothesis). It unifies
SJ-15 (e = -1) and the trivial top level. Obstruction (Prop 4.3, Cor 4.4): a pencil (1+λc)f_0 with f_0
a generator and |k| deep cokernels kills the hypothesis; in A_n(Q), I = x_1R, it holds iff
e >= dim R/I - 1. So counting cannot replace the core's uniform hypothesis below the top.
(E) Falsifier T (Prop 5.1): at the open anchor d = x + θ'/(z_1-1), every nonconstant u in
End_T(T/dT) = Q[θ'] has T/(dT+uT) of finite length <= deg u. The endomorphism pencils give no
obstruction to the graded criterion at levels e >= 0, but they refute it at e = -1.
No case of E2 removal is proved. No counterexample is claimed.

## 1. Cocritical kernels and the avoidance form of the uniform call

For an ordinal e >= -1 let N_{e+1}(M) be the set of submodules N of M with dim M/N = e+1 and
dim M/N' <= e for every N' with N ⊊ N' ⊆ M. (For e = -1: the maximal submodules.)

**Lemma 1.1.** Let X be f.g. with dim X > e. Then X has a submodule X' with X/X' (e+1)-cocritical,
i.e. dim X/X' = e+1 and every proper quotient of X/X' has dim <= e.

*Proof.* The set of X' with dim X/X' > e contains 0. By Noetherianity it has a maximal element X'.
Put Y = X/X'. A proper quotient of Y is X/X'' with X'' ⊋ X', so its dim is <= e by maximality. Let
Y = Y_0 ⊇ Y_1 ⊇ ... be a descending chain. If Y_{i+1} != 0, then Y_i/Y_{i+1} is a submodule of the
proper quotient Y/Y_{i+1}, so it has dim <= e. At most one factor has Y_{i+1} = 0 and Y_i != 0, and
all later factors are 0. By the deviation definition (core C3), dim Y <= e+1. Hence dim Y = e+1. QED.

**Prop 1.2.** (a) For w in M: dim M/wR <= e iff w lies in no N in N_{e+1}(M). (b) For N in
N_{e+1}(M) with preimage Ñ, F_{e+1}(R/Ñ) is simple, and tau_N := (e+1, F_{e+1}(R/Ñ), q_Ñ, 0, 1) is a
core test. f satisfies tau_N iff q(f) is not in N.

*Proof.* (a) If dim M/wR > e, apply Lemma 1.1 to M/wR. The preimage N of X' contains wR, and
M/N ≅ (M/wR)/X', so N is in N_{e+1}(M). Conversely, if w is in N, then M/wR maps onto M/N, of
dim e+1. (b) Write Y = R/Ñ. F_{e+1}(Y) has finite length by I3, which [TD §2] shows is valid at every
ordinal. A nonzero proper subobject lifts to 0 != Y' ⊊ Y (I2). But dim Y/Y' <= e, so F_{e+1}(Y/Y') = 0,
a contradiction. By core 3.1, q_Ñ f is epic iff dim R/(Ñ+fR) < e+1. This holds iff Ñ+fR ⊋ Ñ, by
cocriticality, i.e. iff f is not in Ñ. QED.

## 2. Compactness dichotomy and non-definability

**Prop 2.1.** Fix a datum (x,t,L) and e. Let Phi_{e+1} = {tau_N : N in N_{e+1}(M)}.
(a) Every finite subset of Phi_{e+1} ∪ L is satisfied by some f in x+Rt (core 3.6).
(b) f satisfies Phi_{e+1} ∪ L iff f satisfies L and dim R/(I+fR) <= e (Prop 1.2, M/q(f)R ≅ R/(I+fR)).
Hence the following are equivalent: "for every datum, Phi_{e+1} ∪ L is satisfiable whenever it is
finitely satisfiable" and P_I(≤e) ([TD §1]). For finite e both are equivalent to the fixed-I theorem at I
([TD Thm 3.1], applied e+1 times). EQUIVALENT; nothing is gained from (a). QED.

**Lemma 2.2 (non-definability).** Let e >= -1 and c in R with Λ_e(c) := {λ in k : dim R/(I+(1+λc)R) > e}
infinite. Then for every t != 0 and every finite test list L there is f in Rt that satisfies L with
dim R/(I+fR) > e. So no finite test list L implies "dim R/(I+fR) <= e" on the class Rt.

*Proof.* Core 3.6 (offset 0) gives f_0 = H_0t satisfying L. Put g = cf_0 = (cH_0)t, in Rt, and
f_λ = f_0 + λg = (1+λc)f_0, also in Rt. By pencil stability (core 3.6), f_λ satisfies L for all but
finitely many λ. Choose such a λ in the infinite set Λ_e(c). Then f_λR ⊆ (1+λc)R, so R/(I+f_λR) maps
onto R/(I+(1+λc)R), whose dim is > e. QED.

**Example 2.3.** Let R = A_n(Q) with n >= 2 and [∂_i, x_i] = 1, I = x_1R (so dim R/I = n-1), and c = x_2.
For λ != 0, (1+λx_2)R = (x_2+λ^{-1})R and dim R/(I+(1+λx_2)R) = n-2. Hence Lemma 2.2 applies at
every level -1 <= e <= n-3 (= dim R/I - 2), with every tail t, although Theorem A gives m = -1 there.
At e = dim R/I - 1 a single test (the top test, level n-1) does force the bound. So the range is sharp.
For n = 2, e = -1 this is the DI-17 phenomenon.

*Proof of the dimension.* Write R = A ⊗ A' ⊗ B with A = A_1(x_1,∂_1), A' = A_1(x_2,∂_2), B = A_{n-2}.
Then R/(x_1R + (x_2+μ)R) ≅ δ ⊗ δ' ⊗ B with δ = A/x_1A and δ' = A'/(x_2+μ)A'. Here δ ≅ Q[∂_1], with
x_1 acting as d/d∂_1 (∂_1^j x_1 ≡ j∂_1^{j-1} mod x_1A). So δ is simple, and End_A(δ) = ker(d/d∂_1) = Q.
The shift x_2 -> x_2+μ shows the same for δ'. Density lemma: if P is a simple right A-module with
End = Q and X is a right module over a Q-algebra B', then every A⊗B'-submodule U of P⊗X equals P⊗X_U.
*Proof:* for u = Σ p_i⊗x_i in U with the p_i independent, Jacobson density gives a in A with p_1a = p
and p_ia = 0 for i >= 2. So p⊗x_1 = u(a⊗1) is in U for every p. Applying the lemma twice (P = δ, then
P = δ') makes the submodule lattice isomorphic to the right-ideal lattice of B. So dim = Kdim A_{n-2}
= n-2 ([MR] 6.6.15). In the same way R/I ≅ δ⊗A_{n-1}, of dim n-1. QED.

**Remark 2.4.** By Ex. 2.3, a reduction of the uniform second call to finitely many finite-length tests
followed by source selection fails already in A_3(Q) at level 0. That instance has finite delta, and the
core proves S there by downward induction with the uniform hypothesis. So the non-definability stated as
a heuristic in [TD §2] and [CT §5] is a theorem. It is not what blocks E2: the block is the missing
uniform hypothesis at a limit (DI-3, DI-23), not the shape of the tests.

## 3. Single tests and the tail-local least level

For a set D of data with at most one test each, let rho(D) = sup_{ι in D} m(ι) in {-1} ∪ Ord.
Put D_{x,t} = {(x,t,L) : |L| <= 1} ∪ {(0,ts,L) : s regular, |L| <= 1}.

**Prop 3.1.** (a) rho(D_{x,t}) is -1 or a limit ordinal. (b) If dim R/I < omega·2, then rho(D_{x,t})
is -1 or omega. Hence if the single-test minima m(0,ts,L) and m(x,t,L) are bounded by a finite N, then
for every single test L some f in x+Rt satisfies L with I+fR = R. (c) Conversely, if some member of D_{x,t}
fails S, then sup over D_{x,t} of the single-test minima is omega and is not attained.
(d) Without tests, s -> m(0,ts,∅) is monotone along right multiples (s' in sR implies m(0,ts) <= m(0,ts'))
and the regular right multiples are directed (right Ore). So the test-free minima form a monotone net.

*Proof.* (a) Let rho = rho(D) >= 0 and take ι = (x',t',L) in D. Run the core step (core §4 steps 1--8,
[TD Thm 3.1]) at level rho. The first call is any f in x'+Rt' satisfying L with residual <= rho; it exists
since m(ι) <= rho. Pick b regular with fb in I. The second call is the datum (0, t'b, {tau_J}). It lies
in D, because t' = ts or t gives t'b = t(sb) or tb, with sb regular. So it has a source with residual
<= rho satisfying tau_J. The merge uses one central λ avoiding finitely many values for the epic germ and
for L. It yields f' in x'+Rt' satisfying L with residual < rho. Thus every m(ι) < rho. If rho = 0 or
rho = s+1, this contradicts rho = sup m. So the core step needs only data with at most one test, and
only children inside D. (b) [TD Thm 3.2] gives m(ι) < lambda(dim R/I) <= omega. (c) This follows from (b): every m(ι) < omega and rho(D) = omega.
(d) f' = Htss' gives f'R ⊆ (Hts)R, and Hts is in Rts. For s_1, s_2 regular, Ore gives s_2s = s_1r with
s, r regular. QED.

This sharpens DI-23 and Prop 4.1 of [TD]: a P-Dω falsifier at (x,t) must make the single-test minima
on D_{x,t} (the data (x,t,L) and (0,ts,L), s regular) unbounded below omega. The rising sequence of DI-3 is exactly of
this form, in a nonsimple ring.

## 4. A graded Neumann criterion and its limits

**Theorem 4.1.** Let e be an ordinal. Assume (GN_e): for every x in R and t != 0, the class
C = q(x) + Mt meets fewer than |k| distinct sets N ∩ C with N in N_{e+1}(M). Then every datum (x,t,L)
with |L| <= 1 has a source of residual <= e. If e is finite, the fixed-I theorem holds at I.

*Proof.* Core 3.6 gives f_1 in x+Rt satisfying L. By simplicity, 1 = Σ_j u_j t v_j, so the
q(g_j), g_j = u_j t in Rt, generate M. Put Λ(μ) = f_1 + Σ μ_j g_j for μ in k^r (r >= 1). Then q∘Λ is
affine, and its image A contains q(f_1) and the q(f_1) + q(g_j). So A lies in no proper submodule.
For each trace τ = N ∩ C, the preimage (q∘Λ)^{-1}(τ) is a proper affine subspace of k^r, or empty.
These are fewer than |k| subspaces. Those through 0 have proper direction spaces, so by Neumann's lemma
([W12B] Lemma 2.0) there is v in k^r outside all of them. The line kv meets each preimage in at most one
point. By pencil stability, L fails at only finitely many points of kv. Fewer than |k| points of kv
are bad, so some μ in kv is good. Then f = Λ(μ) is in x+Rt, satisfies L, and q(f) lies in no N in
N_{e+1}(M). By Prop 1.2(a) its residual is <= e. For finite e, Prop 3.1(a) (on all data) descends
from e to -1. QED.

At e = -1, (GN_e) counts maximal submodules (SJ-15/CF-34 shape, here with a test). At e >= dim R/I,
N_{e+1}(M) is empty. So Thm 4.1 interpolates; the content for E2 is an omega-dimensional M satisfying
(GN_e) for some finite e. Fewer traces at a higher level are not excluded by anything general.

**Prop 4.3 (pencil obstruction).** Let f_0 in Rt have q(f_0) generating M, c in R, and e >= -1 with
|Λ_e(c)| = |k|. Then (GN_e) fails at the class Mt.

*Proof.* For λ in Λ_e(c), f_λ = (1+λc)f_0 is in Rt with residual > e, so q(f_λ) is in some N_λ in
N_{e+1}(M) (Prop 1.2). Suppose N_λ ∩ Mt = N_μ ∩ Mt with λ != μ. Then q(f_λ) and q(f_μ) are in N_λ, and
μq(f_λ) - λq(f_μ) = (μ-λ)q(f_0). So the generator q(f_0) lies in the proper N_λ, a contradiction. This
gives |k| distinct traces. QED.

**Cor 4.4.** In A_n(Q), n >= 2, with I = x_1R: (GN_e) holds iff e >= n-2 = dim R/I - 1.

*Proof.* For e <= n-3, apply Prop 4.3 with t = 1, f_0 = 1 and c = x_2; then Λ_e = Q^× by Ex. 2.3. For
e >= n-1, N_{e+1}(M) is empty. For e = n-2: M ≅ δ⊗A_{n-1} has the lattice of right ideals of the domain
A_{n-1}. There, A_{n-1}/L with L != 0 is a quotient of A_{n-1}/aA_{n-1}, which has dim < n-1 (the chain
a^jA_{n-1} argument of core Lemma 6.1). So N_{n-1}(M) = {0}, which gives one trace. QED.

So even with finite delta, Neumann counting certifies only the first level below the top. Every finite
level of an omega-critical M is below its top. Hence a counting route to E2 needs modules without
|k| deep pencils (1+λc)f_0. In a counterexample, [CT] Cor 2.3' already forces transcendental
endomorphisms with large cokernels at every good g, which is the pencil shape that Prop 4.3 exploits.
This is a heuristic link, not a proved implication.

## 5. Falsifier: the open anchor of T

Notation of [W12A §4]: S_C = C[θ'; δ~] with δ~ = δ - y_2ε, w = z_1-1 a unit of C, d = x + θ'w^{-1},
θ' commuting with d, T = S_C ⊕ dT, and [d,c] = (ε + w^{-1}δ~)(c) for c in C.

**Prop 5.1.** For every u in Q[θ'] of degree m >= 1, T/(dT + uT) is nonzero of T-length <= m. Hence
for c in Q[θ'] = End_T(T/dT) (acting by left multiplication) and λ != 0, dim T/(dT+(1+λc)T) <= 0. So
Λ_e(c) is empty for every e >= 0, while Λ_{-1}(c) = Q^× when deg c >= 1.

*Proof.* Since θ' commutes with d, u(s + dr') = us + d(ur'), so under T/dT ≅ S_C the image of uT is uS_C.
The leading coefficient of u is in Q^×, so left division gives S_C = uS_C ⊕ (⊕_{j<m} θ'^j C). Hence
P := T/(dT+uT) is a free right C-module of rank m. In any right T-module, the relations cθ' = θ'c - δ~(c)
and cd = dc - [d,c] make ∇_1(v) = -vθ' a δ~-connection and ∇_2(v) = -vd an (ε + w^{-1}δ~)-connection.
Then ∇_ε = ∇_2 - ∇_1(·)w^{-1} is an ε-connection (C is commutative), and ∇_δ = ∇_1 + ∇_ε(·)y_2 is a
δ-connection. T is generated by C, θ' and d, so T-submodules of P are C-submodules stable under ∇_1 and
∇_2, hence under ∇_δ. Every subquotient of such a chain is f.g. over C with a δ-connection. The Fitting
lemma of [W4C] Thm 2 Step 5 makes its Fitting ideals δ-stable. C is δ-simple ([W5T] Thm 1.2), so each
Fitting ideal is 0 or C, and the subquotient is projective of constant rank (>= 1 if nonzero). Ranks
add, so chains have length <= m. Finally, 1+λc for deg c >= 1 has degree >= 1 with nonzero cokernel. QED.

Reading, corrected by [W15-T, Theorem 3](lane-W15-T-invariant-ideals.md).
M = T/dT is 1-critical. Its nonzero endomorphisms are injective, and its
nonconstant endomorphisms are transcendental with coker(1+λc) of finite length.
The former omega-critical description was incorrect; it was not used in Prop 5.1.
So (GN_{-1}) fails at the class t = 1
(Prop 4.3, f_0 = 1): level -1 counting (SJ-15) is dead at this anchor. (GN_0) is NOT refuted by these
pencils; fixed-I at this anchor now follows from its dimension-one classification,
without deciding (GN_0). Also c = x gives nothing:
dT + (1+λx)T = dT + (w-λθ')T, and (w-λθ')d ≡ -1 mod dT since [d,w] = 1. So that pencil has zero cokernel.

## 6. Cycle record

```text
TASK / MODE / RESULT: W13-E2 / DISCOVER / ROUTE-OBSTRUCTION plus tools. The test-family compactness
  mechanism is EQUIVALENT in one reading and false in the other; a graded Neumann criterion is proved
  and shown to fail below the top in A_n. E2 is not removed in any new cell. No counterexample.
CLAIM AND SCOPE: (S),(N), infinite centre throughout. Lemma 1.1/Prop 1.2 (any ordinal e); Prop 2.1;
  Lemma 2.2 (any e, offset 0); Ex 2.3 (A_n(Q), I = x_1R, -1 <= e <= n-3, sharp); Prop 3.1 (tail-local
  least level, single tests); Thm 4.1 (GN_e at one finite e => fixed-I at I); Prop 4.3, Cor 4.4
  (GN_e in A_n iff e >= dim R/I - 1); Prop 5.1 (T open anchor: End-pencils have finite-length cokernels).
EVIDENCE: written proofs above; self-audit only; inputs core 3.1/3.6, [TD] Thms 3.1/3.2, [W12B] L2.0,
  [W4C] Thm 2 Step 5, [W5T] Thm 1.2, [W12A] Prop 4.1 data, [MR] 6.6.15.
FIRST GAP: an omega-critical M (first: T at x + θ'/(z_1-1)) satisfying (GN_e) for some finite e, i.e.
  fewer than |k| traces of (e+1)-cocritical kernels on every class; Prop 5.1 removes End-pencil
  obstructions at e >= 0 but proves nothing positive. Global first gap unchanged (DI-27).
SURVIVING CONDITIONAL SUFFIX: (GN_e), e finite => fixed-I at I (Thm 4.1). Bounded single-test minima on
  D_{x,t} => S on D_{x,t} (Prop 3.1).
NON-CLAIMS: no E2 removal at delta = omega; no counterexample; Thm 4.1 has no new cell; Prop 3.1 is a
  localization, not attainment; no claim about T/(dT+(1+λc)T) for c outside Q[θ']; no novelty claim
  (Lemma 1.1 and density are classical).
LEDGER: proposed DI-47..DI-50 and FA-17 (Section 7).
NEXT DISTINCT ACTION: FALSIFY (GN_0) at the T open anchor. Compute T/(dT+(1+λc)T) for c in C (y_1, z_2)
  and c = θ'·z_2. If |k| = infinitely many λ give dim >= 1, the counting route is dead at T. Otherwise
  try to verify (GN_0) on the classes of D_{x,t}.
```

## 7. Proposed ledger rows (controller assigns ids)

| Id | Mechanism | Status | Scope / reopen | Source |
| --- | --- | --- | --- | --- |
| DI-47 | Avoidance form of the uniform call: dim M/wR <= e iff w avoids the (e+1)-cocritical kernels; P_I(≤e) iff the test family Phi_{e+1} ∪ L transfers finite satisfiability | EQUIVALENT | Any ordinal e; self-audit | W13-E2 §1-2 |
| DI-48 | Finite-test compactness: some finite test list forces the uniform bound | PROVED-OBSTRUCTION | False whenever |Λ_e(c)| is infinite; A_n(Q), I = x_1R, all e <= dim R/I - 2 (sharp), where S holds; proves the [TD §2] heuristic and shows it is not the E2 block; no reopen | W13-E2 §2 |
| DI-49 | Graded W-local Neumann criterion (GN_e) at one finite level | PROVED-POSITIVE (tool) | Gives fixed-I at I; unifies SJ-15 and the top level; in A_n holds iff e >= dim R/I - 1 (pencil obstruction); no new cell; reopen for E2 with an omega-critical M satisfying (GN_e) | W13-E2 §4 |
| DI-50 | Tail-local least uniform level over D_{x,t} (single tests) | PROVED-POSITIVE | -1 or a limit; for dim R/I < omega·2 a failure in D_{x,t} forces unbounded single-test minima on D_{x,t} (one tail t and its regular right multiples ts at offset 0); sharpens DI-23 | W13-E2 §3 |
| FA-17 | T open anchor: every nonconstant u in End = Q[θ'] has T/(dT+uT) of finite length <= deg u | PROVED-POSITIVE | End-pencils kill (GN_{-1}) and leave (GN_0) open at T; c outside Q[θ'] untested | W13-E2 §5 |
