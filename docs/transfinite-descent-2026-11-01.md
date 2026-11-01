# Packet P-Dω: limit-safety of the two-call descent, a transfinite width theorem, and an exact obstruction to the finite-tail merge

1 November 2026. Wave-1 lane L2 (uniform attainment), mode DISCOVER.
Independent proof-audit (wave 1): Sections 2-5 PASS with the citation and
typo fixes applied here; Sections 6-7 REPAIR, applied here (scope to
gamma-critical modules, obligation stated as sufficient, first gap in the
'for every f' form). Frozen review inputs: note sha256
ec5656d9fa9e2b189b5af08801c57ec017c4f944bc183addf0d8f25d62aa5d1c, checker sha256
89951ce2d3d0f3721957414eed61b450c62354d6ffe4f13c78474ba4bdeadf49.
Checker: `python3 -I research/check_transfinite_merge_obstruction.py`.

Conventions follow PLAN.md Section 1. Every ring is nonzero, associative, unital, simple and right Noetherian, and contains an infinite central field k (that is, the centre is infinite). Modules are right modules. Regular means regular on both sides. dim is the right Gabriel--Rentschler dimension, an ordinal or -1 for the zero module. Products are written in their exact order. For an ordinal gamma write gamma = lambda(gamma) + n(gamma), where lambda(gamma) is 0 or a limit ordinal and n(gamma) < omega. This decomposition is unique.

## 0. Results in one paragraph

(A) Every load-bearing input of the two-call descent works unchanged at an arbitrary ordinal level e, including limit levels. The finite count h=0,...,N+1 enters only to make the downward induction stop (Section 2). (B) This gives Theorem 3.2: for a fixed regular-containing right ideal I of arbitrary ordinal dimension gamma, every affine datum has a source whose residual has dimension < lambda(gamma). It also gives Corollary 3.3, a transfinite width theorem: if dim(R/I) < omega·k, then k prescribed affine sources generate modulo I. For anchors this reads `1 = dU + sum_{j<=k} (B_j+H_j a_j) d V_j` whenever delta < omega·k. In particular two slots suffice for omega <= delta < omega·2. (C) The obstruction is located exactly. The least uniform level rho_I is either -1 (meaning S holds) or a limit ordinal. The freedom to choose the annihilator is fully captured by the colon ideal A_f=(I:f) (Section 4). (D) The proposed step "reach a finite residual, then finish with the fixed-I theorem applied to I_1 = I+fR and merge by a central pencil" fails as stated. Proposition 5.1 shows that one merge lowers the residual only below dim R/(I+gA_f), a dimension measured against I and not against I_1. Theorem 5.2 gives an explicit instance in A_2(Q), checked exactly: fb in I, I+fR+gbR=R, all dimensions finite, yet I+(f+lambda g)R != R for EVERY lambda. (E) For a transfinite induction whose hypothesis is the fixed-I theorem below gamma, the second call cannot be moved to a smaller ideal without a source theorem with restricted corrections. The exact restricted family is stated in Section 6. S for infinite centre and delta >= omega remains OPEN.

## 1. The uniform assertions

Fix a right ideal I containing a regular element, with gamma = dim(R/I). A test (e,V,q,z,c) is as in [direct quotient descent §1](direct-quotient-descent-2026-10-31.md) and [fixed ideal §1](fixed-ideal-finite-dimension-2026-11-01.md). Here e is now any ordinal, V is a finite-length object of C_e, q in G_e(V) is epic, z in G_e(V) is arbitrary, and c is regular. It asks that z+qfc be epic.

For an ordinal e, or e = -1, let **P_I(<=e)** be the assertion:

> for every x in R, every nonzero t in R and every finite test list T there is H in R such that f = x+Ht satisfies T and dim R/(I+fR) <= e.

Let P_I(<e) be the same assertion with "< e". Thus P_I(<0) = P_I(<=-1) means I+fR = R. For a successor e = s+1, P_I(<e) = P_I(<=s). P_I(<=gamma) holds: the source lemma (Section 2, item 4) supplies the tests, and every R/(I+fR) is a quotient of R/I.

## 2. Limit-safety audit of the inputs

Each item names the level-dependence and gives a proof, or a primary reference, at an ordinal level e.

1. **Serre and localizing class at an ordinal e.** For f.g. modules, dim B = sup(dim A, dim C) on short exact sequences. This holds for ordinal dimensions (McConnell--Robson, *Noncommutative Noetherian Rings*, 6.2.4). Hence f.g. modules of dim < e form a Serre class. The local extension T_{<e} (every f.g. submodule has dim < e) is localizing by the argument of [intrinsic-finite-krull §2](intrinsic-finite-krull.md). That argument uses only the max formula and right Noetherianity, never finiteness of e. Restrict to the Goldie-torsion category T to get F_e and G_e.
2. **Finite length and vanishing.** Every f.g. module over a right Noetherian ring has a Krull dimension, and every nonzero one contains a critical submodule (McConnell--Robson 6.2.3, 6.2.10). Iterating gives a finite filtration with critical factors: the ascending chain of lifts terminates by Noetherianity. If dim X <= e, the factors of dimension < e vanish under F_e. An e-critical factor C has F_e(C) simple, because every nonzero L in C has dim(C/L) < e. Hence F_e(X) has finite length. F_e(X) = 0 iff X lies in T_{<e} iff dim X < e, since X is f.g. Nothing here uses that e is finite or a successor.
3. **Epic-germ criterion.** A germ w in G_e(V) with V of finite length is epic iff Hom(V,Q) -> G_e(Q), h |-> G_e(h)(w), is injective for every simple composition type Q. The proof uses only finite length of V and the section property that G_e(Q) has no nonzero subobject killed by F_e. It is level-free.
4. **Source lemma and ordinary pencils.** Escape (gRt leaves every finite-dimensional E-space, E = End(Q)) uses only that G_e(Q) lies in T and that nonzero modules over a simple ring are faithful. The pencil facts are finite-dimensional linear algebra over E with k central and infinite. All of this is level-free. Tests at different ordinal levels can be mixed in one finite list.

**Where finiteness of e was actually used.** It was used nowhere in a single descent step. It was used only in the global bookkeeping: the downward count from N to -1 has N+2 steps, and at a limit level lambda the statement P(<lambda) gives no P(<=s) for any s < lambda. The audit also shows the exact place where a limit hurts the second call. For e < lambda <= dim(R/I), the object F_e(R/I) does NOT have finite length. So a bound "dim R/(I+gbR) <= e" is not a finite test condition at level e. It is an infinite family of epic conditions at all levels e' in (e, dim(R/I)], and those strata have infinite length below the top.

## 3. Positive results

**Theorem 3.1 (one step at any ordinal).** For every ordinal e >= 0, P_I(<=e) implies P_I(<e).

*Proof.* This is the proof of [fixed ideal §1](fixed-ideal-finite-dimension-2026-11-01.md) with N-h replaced by an arbitrary ordinal e. We check each use against Section 2. Given x, t != 0 and T, use P_I(<=e) to get f = x+Ht satisfying T, and set J = I+fR. If dim R/J < e we are done. Otherwise dim R/J = e. Choose regular b with fb in I; it exists because R/I is torsion. Then tb != 0. Apply P_I(<=e) with offset 0, tail tb and the single test (e, F_e(R/J), q_J, 0, 1). This test is legitimate by Section 2, item 2. The output is g = H_2 t with Q = I+gbR, dim R/Q <= e, and q_J gb epic, so F_e(R/(J+Q)) = 0. Thus v = q_Q f is epic in F_e(R/Q), which has finite length (item 2). The ordinary pencil (item 4) gives a nonzero lambda in k such that v+lambda q_Q g is epic and T holds at f+lambda g. From lambda gb = (f+lambda g)b - fb and fb in I we get Q contained in J_lambda = I+(f+lambda g)R, using that lambda is a central unit. Hence R/J_lambda is a quotient of R/Q, its F_e-image vanishes, and dim R/J_lambda < e by item 2. Finally f+lambda g = x+(H+lambda H_2)t. QED.

**Theorem 3.2 (descent to the limit part).** Let dim(R/I) = gamma = lambda+n with lambda = lambda(gamma). For every x, every t != 0 and every finite test list there is f = x+Ht satisfying the tests with

    dim R/(I+fR) < lambda        (I+fR = R when lambda = 0).

*Proof.* P_I(<=lambda+n) holds by Section 1. Apply Theorem 3.1 at e = lambda+n, lambda+n-1, ..., lambda+1. These are finitely many steps, giving P_I(<=lambda). Apply it once more at e = lambda. QED.

For lambda = 0 this is the fixed-I theorem. For n = 0 the residual bound (without tests) already follows centre-free from the affine ordinal-length theorem ([Corollary 3.1 and display (3.3) there](affine-ordinal-length-2026-10-31.md)). The new content is the case n >= 1, together with retention of the tests. At e = lambda the finite-length inputs used are F_lambda(R/J) and F_lambda(R/Q), both of finite length because their dimensions are <= lambda. No stratum below lambda is touched.

**Corollary 3.3 (transfinite width).** Let k >= 1, and suppose dim(R/I) < omega·k. For all x_1,...,x_k in R and nonzero t_1,...,t_k there are H_1,...,H_k with

    I + (x_1+H_1t_1)R + ... + (x_k+H_kt_k)R = R.

*Proof.* Induct on k. For k = 1, dim(R/I) is finite and Theorem 3.2 with lambda = 0 applies. For k > 1, lambda(dim R/I) <= omega·(k-1). Theorem 3.2 gives H_1 with dim R/J_1 < omega·(k-1), where J_1 = I+(x_1+H_1t_1)R. J_1 contains a regular element, so induction applies to J_1 with the remaining k-1 data. QED.

**Corollary 3.4 (anchor form).** Let d be regular and delta = dim(R/dR) < omega·k. Then for all B_1,...,B_k and nonzero a_1,...,a_k there are H_j, U, V_j with

    1 = dU + sum_{j=1}^{k} (B_j+H_j a_j) d V_j.

If Kdim R <= omega·k, this holds for every regular d.

*Proof.* Take I = dR, x_j = B_j d and t_j = a_j d, which is nonzero because d is regular. For the last sentence: d^iR/d^{i+1}R is isomorphic to R/dR, so the deviation definition gives dim(R/dR) < Kdim R whenever R/dR != 0. QED.

So for omega <= delta < omega·2 two slots suffice, with an infinite centre. At delta >= omega^2 this argument gives no uniform number of slots: the bound of Theorem 3.2 then allows a residual omega·m for every m (a permitted bound, not a realized example). Corollary 3.4 does NOT merge the slots. The field-free width theorem (CF-1) uses N+1 slots at finite N; Corollary 3.4 is a different statement, transfinite and with infinite centre. No novelty relative to the literature on basic elements is claimed.

## 4. The obstruction located exactly

**Proposition 4.1 (least uniform level).** Let rho_I be the least element of {-1} ∪ Ord with P_I(<=rho_I). Then rho_I = -1 or rho_I is a limit ordinal with omega <= rho_I <= lambda(dim R/I). If rho_I = lambda is a limit, then every datum (x,t,T) has an attained minimum residual mu(x,t,T) < lambda, and sup mu = lambda is not attained. Also I contained in I' implies rho_{I'} <= rho_I.

*Proof.* Suppose rho = rho_I >= 0. Theorem 3.1 gives P_I(<rho). If rho = 0 or rho = s+1, this says P_I(<=-1) or P_I(<=s), contradicting leastness. Theorem 3.2 gives rho <= lambda(gamma), or rho = -1 when gamma is finite. The minima are attained because ordinals are well ordered and tests are satisfiable. Monotonicity holds because R/(I'+fR) is a quotient of R/(I+fR) and tests do not depend on I. QED.

Hence a failure of the fixed-I theorem at I (infinite centre) is equivalent to rho_I being a limit ordinal >= omega. This makes B7/DI-3 precise with tests included. It is a reformulation and closes nothing.

**Proposition 4.2 (full-annihilator second call; minimum principle).** Fix (x,t,T). Suppose mu = mu(x,t,T) = e >= 0, attained by f = x+Ht. Put J = I+fR and A_f = (I:f) = {r : fr in I}. A_f is a right ideal containing a regular element. Then:

(a) For every H_2 in R and every lambda in k^×, I+(f+lambda H_2t)R contains I+H_2tA_f. In particular dim R/(I+(f+H_2t)R) <= dim R/(I+H_2tA_f).

(b) No H_2 satisfies both dim R/(I+H_2tA_f) <= e and dim R/(J+H_2tA_f) < e.

(c) For every regular b in A_f, H_2tbR is contained in H_2tA_f. Hence any choice of annihilator b that would work also works with the whole A_f.

*Proof.* (a) For r in A_f, lambda H_2tr = (f+lambda H_2t)r - fr, with fr in I. (b) Suppose such an H_2 exists, and put g = H_2t and Q = I+gA_f. Then dim R/Q <= e, so F_e(R/Q) has finite length. q_Q f is epic because R/(Q+fR) = R/(J+gA_f) has dim < e. Apply the pencil, preserving T. Some lambda != 0 gives dim R/(I+(f+lambda g)R) < e by (a), with T satisfied. This contradicts minimality. (c) is immediate. QED.

So the "annihilator choice" named in the reopen condition of DI-3 is not an extra degree of freedom. The best second call is the colon-ideal call with tail ideal tA_f. Simplicity gives R·t·A_f·R = R, since R·t·A_f·R is a nonzero two-sided ideal. Hence finitely many submodules H_2tA_f already generate R (a fortiori R/I). But finitely many is not one, and their merge is again the original type of problem at the same critical object. This is the DI-2 circularity in colon form.

## 5. The proposed finite-tail merge, and its obstruction

The proposal: (step 1) reach dim R/I_1 < omega with I_1 = I+fR, using only the F_omega test of Theorem 3.1 at e = omega; (step 2) finish with the fixed-I theorem on I_1, which has finite dimension, and merge the resulting second source into f by the inclusion trick.

Step 2 does produce a second source. Apply the fixed-I theorem to I_1 with offset 0 and tail tb, where fb lies in I. The output is g = H_2t with

    I + fR + gbR = R.                                        (5.1)

Merging is f* = f+lambda g. By Prop. 4.2(a), I+f*R contains Q = I+gbR, and R/(I+f*R) is a quotient of R/Q in which the image of f generates.

**Proposition 5.1 (what one merge gives).** In this situation, if D = dim R/Q is an ordinal >= 0, then all but finitely many lambda in k give dim R/(I+f*R) < D. Nothing better follows from (5.1) and the central pencil alone.

*Proof.* q_Q f generates R/Q, so it is epic in F_D(R/Q), which has finite length. Apply the pencil and item 2 of Section 2. Theorem 5.2 shows that nothing better follows. QED.

**Theorem 5.2 (explicit obstruction in A_2(Q)).** Let R = A_2(Q) with [d_i,x_i] = 1. R is simple Noetherian with infinite centre Q. Put

    d = x_1(x_1-1),  I = dR,  f = 1-x_1,  b = x_1,  g = x_2+x_1-x_1x_2.

(These elements lie in the commutative subring Q[x_1,x_2].) Then:

1. fb = -d is in I, and b is regular.
2. J = I+fR = (x_1-1)R and Q = I+gbR = x_1R. Both quotients have dimension <= 1, since Kdim A_2 = 2 and the anchors are regular.
3. J+gbR = R, explicitly 1 = f+gb+d(x_2-1). So (5.1) holds.
4. For every lambda in Q, including 0: I+(f+lambda g)R != R.

*Proof.* (1)-(3) are the displayed identities: gb = x_1(x_1+x_2-x_1x_2), x_1 = gb+d(x_2-1), d = (x_1-1)x_1 and f = -(x_1-1). For (4) with lambda != 0, Prop. 4.2(a) gives Q contained in I+(f+lambda g)R. Also f+lambda g = (1+lambda x_2)+x_1(lambda-1-lambda x_2), so

    I+(f+lambda g)R = x_1R + (1+lambda x_2)R.

By PBW, R is the direct sum over beta of Q[x_1,x_2]·d^beta, with the x's on the left. For c in Q[x_1,x_2], c·(p d^beta) = (cp)d^beta is already in normal form. Hence the functional phi(sum_beta p_beta d^beta) = p_0(0,-1/lambda) vanishes on x_1R+(1+lambda x_2)R, while phi(1) = 1. For lambda = 0, I+fR = (x_1-1)R is killed by p |-> p_0(1,1) with value 1 at 1. QED.

`check_merge_obstruction.py` verifies (1)-(4) with exact operator-order Weyl arithmetic. It includes a convention control and checks the functionals on random right multiples: 461 assertions, PASS.

The example is the B10 configuration of [finite-data §6](finite-data-compression-2026-10-31.md) rewritten as fixed-I data. It does not contradict S, which holds in A_2 for other sources. It refutes one inference:

> (fb in I, I+fR+gbR = R, dim R/(I+fR) and dim R/(I+gbR) finite)  ⟹  some lambda in k^× gives I+(f+lambda g)R = R.

**Consequence 5.3 (exact requirement of step 2).** After step 1 reaches a finite level n = dim R/I_1, the core then needs up to n+1 further merges. By Prop. 5.1 and Theorem 5.2, the j-th merge needs a second source g_j = H_jt in a tail-ideal call on I, not on I_1, with

    dim R/(I + g_j A_{f_j}) <= e_j   and   dim R/(I+f_jR + g_jA_{f_j}) < e_j,

where e_j is the current residual. The fixed-I theorem on I_1 (or on any J_j) controls only R/(J_j+g_jA), which is a quotient of R/(I+g_jA) by the image of f_jR. That image is a cyclic module whose dimension can be anything below dim R/I. Section 2 shows that the first bound is not a finite test once e_j < dim R/I. So the second call needed by step 2 is exactly the uniform level-e_j call on the omega-dimensional I. This is the uniform call of Prop. 4.1 at the relevant limit level (rho_I = omega is not established), not a consequence of the fixed-I theorem. The variant "x = 0, t = gd from a pencil, merge (f+lambda g)d" has the same structure: its fixed-I output is (5.1) with tail gdL, and Theorem 5.2 applies verbatim.

## 6. Transfinite induction with the fixed-I hypothesis below gamma

Let Fix(<gamma) mean: the fixed-I theorem holds for every regular-containing I' with dim R/I' < gamma.

**Lemma 6.1 (reduction to critical).** Fix(<gamma) together with the fixed-I theorem for every gamma-critical cyclic R/I implies Fix(<gamma+1).

*Proof.* Use a finite filtration of R/I by cyclic critical factors ([critical reduction §2](cyclic-critical-reduction-2026-10-31.md)). Then apply the assembly of [fixed ideal §2](fixed-ideal-finite-dimension-2026-11-01.md). Given C = cR+K with cb = 0, choose k in K with K = (ktb)R, and set z = c+kt. That step uses only the full property for each factor at every tail. It is ordinal-free. QED.

So let M = R/I be gamma-critical with gamma >= omega (Lemma 6.1 reduces to gamma-critical modules for every gamma, successors such as omega+1 included; the analysis below is level-independent). Every nonzero submodule N has dim(M/N) < gamma, so Fix(<gamma) applies to every I' strictly containing I. In particular it applies to I' = I+gA_f whenever gA_f is not contained in I. But Fix(I') supplies a source x'+H't' from the UNRESTRICTED class. Turning it into a single source for I needs I' contained in I+f*R. Prop. 4.2(a) gives this for f* = f+lambda g+c whenever cA_f is in I. Writing z = q f in M, that condition says the image of c lies in

    Hom_R(zR, M)(z)   (equivalently {m in M : mA_f = 0}).

The correction must also lie in Mt to keep the affine form. Hence:

**A sufficient obligation for this route (OPEN).** The restriction cA_f in I is one way, not the only way, to obtain I+gA_f inside I+f*R. A restricted-source theorem for the module R/I' (dimension < gamma) would suffice. The offset is the image of f+lambda g, and the corrections range only over Hom_R(zR,M)(z) ∩ Mt. Since M is critical, every nonzero map zR -> M is injective. When this correction family is finite-dimensional over k, the obligation is a whole-module pencil, and pencils of that kind fail in general (B10, Theorem 5.2). We do not claim that the family is always that small, nor that the obligation fails. We record only the heuristic, not a proved non-implication, that Fix(<gamma) by itself does not feed the second call: the second call's ambient is always R/I, of dimension gamma. This is the precise form of the DI-2 and B5 circularity under the fixed-I hypothesis.

## 7. First gap

For a gamma-critical M = R/I with gamma >= omega (first case gamma = omega), infinite centre and datum (x,t): show that for EVERY f = x+Ht with residual e >= 0 there is H_2 with dim R/(I+H_2tA_f) <= e and dim R/(I+fR+H_2tA_f) < e. (For a minimizer this is impossible by Prop. 4.2(b); the 'for every f' form is equivalent to rho_I = -1, i.e. to the fixed-I theorem at I.) Neither fullness of t (it gives finitely many colon sources generating, Section 4) nor the fixed-I theorem below lambda (Section 6) supplies this.
