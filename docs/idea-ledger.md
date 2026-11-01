# Idea ledger

Controller-owned record of every mechanism tried or proposed against the goal
ladder of [PLAN.md](../PLAN.md#1-goal-ladder). One row per mechanism; duplicates
across notes are merged. A row's status never exceeds what its source claims.
Workers cite row ids in their cycle record; the controller changes rows only at
integration. `research/check_frontier_state.py` checks ids and status words.

Status vocabulary: PROVED-POSITIVE (scoped theorem), PROVED-OBSTRUCTION (the
method is refuted, not the target), CONDITIONAL (proved assuming the named
input), EQUIVALENT (reformulation of an open target), OPEN-ACTIVE (a current
lane), OPEN-UNTESTED (proposed, never executed), ABANDONED-WITHOUT-PROOF.
Review levels: SA self-audit, MA separate model audit, MR scoped model review,
CC controller check, UNAUD unaudited (historical job output), LEAN formal repository.

Hypothesis entry points of the core (PLAN Section 2): **E1** infinite centre,
**E2** finite delta.

## Part A. Equivalent forms of the open gap

| Id | Form | Status | Use | Source |
| --- | --- | --- | --- | --- |
| EQ-1 | Critical source C: R/I critical, I regular-containing, every t != 0 has H with I+HtR=R | EQUIVALENT | Primary interface for G3 | [cyclic-critical reduction](cyclic-critical-reduction-2026-10-31.md), MR |
| EQ-2 | Zero-offset same-anchor form: offset B and repeated divisor removed by one Ore equation | EQUIVALENT | Normalization | [ideal exchange §1](ideal-exchange-2026-10-31.md#1-remove-the-affine-offset-and-repeated-divisor-by-one-ore-equation) |
| EQ-3 | All-right-ideal source test; by ACC equivalent to strict exchange: K,v with (H+K)tv-Ht in I and Kt not in J_H | EQUIVALENT | Lane L1/L3 construction target | [ideal exchange §5](ideal-exchange-2026-10-31.md#5-the-exact-right-ideal-exchange-obligation) |
| EQ-4 | Marked square: (R/dR)^2=(q,q(B+Ha))R, i.e. right invertibility of [dI_2 \| (1,B+Ha)^T] | EQUIVALENT | Falsifier interface | [principal square](principal-square-extension-route-2026-10-31.md) |
| EQ-5 | Activation plus recovery: g=qKt outside N=xR with bR+ann(g)=R gives strict exchange | CONDITIONAL | Sufficient form of EQ-3; source and recovery must be built together | [archived PLAN §3A](../PLAN.history-through-2026-11-01-ladder-rewrite.md) |
| EQ-6 | Ext form: the class w in K/Kd contains a generator, i.e. K = (w+kd)R | EQUIVALENT | Ext-class reformulation of the cyclicity question, beside the marked-square interface (EQ-4) | [principal square extension route](principal-square-extension-route-2026-10-31.md) |
| EQ-7 | Evaluation form: ev_{x+yHt} = ev_x + T_t T_H ev_y is injective for every simple S | EQUIVALENT | Evaluation-injectivity reformulation (intrinsic finite-top section 6) | [intrinsic finite top](intrinsic-finite-top.md) |
| EQ-8 | Source width one: mu_{x,t}(N) = 1 for the source module | EQUIVALENT | Width-one reformulation; zero asymptotic width is proved (SJ-5), width one is not | [source retaining compression](source-retaining-compression-2026-11-01.md) |
| EQ-9 | Galois pair (C, Σ = {Ht+I}): ΣR = C; does Σ contain a generator? | EQUIVALENT | Galois-pair reformulation of the open gap; the methodological frame (C18) is not a row | [proof search audit](proof-search-audit-2026-11-01.md) |

## Part B. Mechanisms by target

### B1. Producers of the supported scope (G0 and positive classes)

| Id | Mechanism | Status | Scope / remaining hypotheses | Source |
| --- | --- | --- | --- | --- |
| PR-1 | Direct quotient descent: strata, escape plus pencils, two calls with inclusion lambda gdL=(f+lambda g)dL-fdL | PROVED-POSITIVE | Infinite centre (E1), finite delta (E2); zero divisors allowed; MR. Canonical proof shared with PR-3 in the core note (independent audit PASS) | [direct quotient](direct-quotient-descent-2026-10-31.md), [core theorem](core-theorem.md) |
| PR-2 | Kdim R <= omega forces finite delta for every regular d | PROVED-POSITIVE | Gives G0 for all anchors; MR | [core audit](core-audit-2026-10-31.md) |
| PR-3 | Fixed-I descent: keep I fixed through both calls; module theorem by critical assembly | PROVED-POSITIVE | Infinite centre, finite integer dim(R/I); MR | [fixed ideal](fixed-ideal-finite-dimension-2026-11-01.md) |
| PR-4 | Intrinsic quotient by modules with nonzero annihilators; central lambda in an infinite centre with lambda Q inside I_lambda | PROVED-POSITIVE | Prime, infinite centre, finite intrinsic dimension; gives TA-type absorption | [direct quotient §3](direct-quotient-descent-2026-10-31.md#3-the-infinite-centre-intrinsic-version), [universal audit](universal-frontier-audit-2026-10-31.md) |
| PR-5 | Filtered core with commutative Noetherian domain symbols | PROVED-POSITIVE | Infinite central field; LEAN | [proof](proof.md) |
| PR-6 | Finite-stage, Ore-localization and ultraproduct transfer | PROVED-POSITIVE | Eligible simple stages; covers Nagata example with omega-dimensional anchor | [finite data](finite-data-compression-2026-10-31.md) |
| PR-7 | Field crossed products, multiaffine selection; Noetherianity implies the amenability input | PROVED-POSITIVE | Faithful field action; includes finite centres | [field crossed products](noetherian-field-crossed-products-2026-10-31.md), [multiaffine](multiaffine-crossed-products-2026-10-31.md) |
| PR-8 | Centrally finite division coefficients: separable maximal-subfield eigenline selection and faithful intersection descent | PROVED-POSITIVE | D finite over Z(D), faithful action on Z(D); any centre; independent proof-audit PASS (wave 1, L5) | [division mixing](centrally-finite-division-mixing-2026-11-01.md) |
| PR-9 | Semilocal head: additive Amitsur selection when R/dR has finite-length semisimple head | PROVED-POSITIVE | Fixed d; no infinite centre | [generator status §3](generator-boundary-status-2026-11-01.md) |
| PR-10 | Corner transfer of torsion absorption through nonzero corners | PROVED-POSITIVE | Full property only, not amplified certificates | [corner transfer](corner-transfer-torsion-absorption-2026-10-31.md) |
| PR-11 | Tensor source reconstruction: finite fullness plus additive rank plus Jacobson density | PROVED-POSITIVE | R=A tensor B, M=U tensor S; any centre; MR | [source retaining §1](source-retaining-compression-2026-11-01.md#1-actual-source-reconstruction-over-an-arbitrary-centre) |
| PR-12 | Geometric families and Artinian rank exchange | PROVED-POSITIVE | Listed producers; fibre ranks | [geometric families](geometric-family-compression-2026-10-31.md), [Artinian cancellation](artinian-cancellation-2026-10-31.md) |
| PR-13 | Fixed-anchor gluing (mixed-anchor colon): Q = dR+gdLR with L = Tad and a' = adTa, avoiding the synchronized divisor dL | PROVED-POSITIVE | Kdim R <= omega, infinite central field: finite delta per anchor (uses PR-2), hence S | [fixed-anchor gluing](fixed-anchor-gluing.md), [intrinsic finite Krull](intrinsic-finite-krull.md) |
| PR-14 | Filtered core with noncommutative symbols finite over a central subring | PROVED-POSITIVE | Symbols finite over a central subring; scope per source note; no review stated | [central finite symbols](central-finite-symbols.md) |
| PR-15 | Filtered adapter allowing zero divisors, for simple U(g)/J | PROVED-POSITIVE | All simple U(g)/J with zero divisors allowed; scope per source note; no review stated | [core audit](core-audit-2026-10-31.md) |
| PR-16 | Finite length, field-free (Stafford 1977) | PROVED-POSITIVE | Kdim 1, any centre; imported classical input; no review stated | [hereditary monoform](hereditary-monoform-obstruction-2026-10-31.md), [PLAN history 2026-10-21](../PLAN.history-through-2026-10-21.md) |
| PR-17 | Simple D\*Z^N with an infinite central field (crossed products) | PROVED-POSITIVE | Simple, infinite central field; scope per source note; no review stated | [crossed products](crossed-products.md) |
| PR-18 | Shift crossed products (amenable and division-coefficient shift compression) | PROVED-POSITIVE | Shift actions; scope per the two source notes; no review stated | [amenable shift compression](amenable-shift-compression.md), [division shift compression](division-shift-compression.md) |
| PR-19 | Orbit-dense mixing | PROVED-POSITIVE | Scope as stated in the source note; no review stated | [generic mixing compression](generic-mixing-compression.md) |
| PR-20 | Mixed-jet density | PROVED-POSITIVE | Finite centres included; scope per source note; no review stated | [finite coalgebra compression](finite-coalgebra-compression.md) |
| PR-21 | Quantum tori, coefficient inputs (finite return) | PROVED-POSITIVE | Coefficient inputs only; monomial single sources are obstructed (FA-11); no review stated | [quantum finite return](quantum-finite-return.md) |
| PR-22 | Coordinate anchors: integral coefficient and divided-power compression | PROVED-POSITIVE | Coordinate-parent anchors (anchors of nonfinite intrinsic dimension are covered); the Euler quotient has no coordinate parent | [integral coefficient compression](integral-coefficient-compression.md), [coordinate compression boundaries](coordinate-compression-boundaries.md) |
| PR-23 | Relative full Ore localization (central-local Weyl models) | PROVED-POSITIVE | Central-local Weyl models; fullness alone fails (BD-14); scope per source note; no review stated | [relative full Ore](relative-full-ore-2026-10-30.md) |
| PR-24 | Effective Weyl A_n algorithm | PROVED-POSITIVE | Effective computational producer for Weyl A_n; scope per source note; no review stated | [effective Weyl algorithm](effective-weyl-algorithm.md), [affine Weyl baseline](affine-weyl-baseline.md) |
| PR-25 | Singular anchors via an exact semilocal rank criterion n_i - r_i <= s_i + g_i | PROVED-POSITIVE | Exact semilocal criterion; no review stated | [singular anchor rank criterion](singular-anchor-matrix-rank-criterion-2026-10-31.md) |

### B2. Removing E1 (finite centre, C-fin; first test delta=1 over F_2)

| Id | Mechanism | Status | Obstruction or open point; reopen condition | Source |
| --- | --- | --- | --- | --- |
| CF-1 | Field-free width: N+1 correction slots at dimension N | PROVED-POSITIVE | Does not merge slots into one; two right cofactors cannot be factored into one product | [field-free width](finite-centre-dimension-width-2026-10-31.md) |
| CF-2 | Additive-rank source selection (no pencil, no field size) | PROVED-POSITIVE | Replaces source selection only, not the descent inclusion | [additive rank](additive-rank-source-selection-2026-10-31.md) |
| CF-3 | Central matrix pencils of bounded size | PROVED-OBSTRUCTION | Every size bound fails on valid auxiliary data already at delta=0; reopen with input-dependent larger operations and proved containment | [activation obstructions §1](finite-centre-activation-obstructions-2026-11-01.md#1-every-prescribed-bound-on-central-matrix-size-can-fail) |
| CF-4 | Scalar extension and coefficientwise linear projection or separately chosen conjugate cofactors | PROVED-OBSTRUCTION | A good extended source with no good projection; reopen with a joint source/cofactor construction | [activation obstructions §2](finite-centre-activation-obstructions-2026-11-01.md#2-a-good-extended-source-with-no-good-linear-projection) |
| CF-5 | Weighted-trace descent with a simultaneous cofactor | CONDITIONAL | Premise fails on the CF-4 example | [activation obstructions](finite-centre-activation-obstructions-2026-11-01.md) |
| CF-6 | Multiplicative norm folding of a good source | PROVED-OBSTRUCTION | Explicit simple Noetherian ring with centre F_2; reopen only with a factor-preserving fold | [source retaining §6.2](source-retaining-compression-2026-11-01.md#62-multiplicative-folding-can-destroy-a-good-source-even-when-its-shape-survives) |
| CF-7 | One-factor descent: right cofactor of tensor rank at most one descends with the mark | PROVED-POSITIVE | Needs that factor condition on the extension certificate | [source retaining §6.1](source-retaining-compression-2026-11-01.md#61-a-sufficient-descent-lemma-with-an-explicit-factor-condition) |
| CF-8 | Finite-algebra unit selection (Lenstra type) | OPEN-UNTESTED | Needs an actual finite-dimensional algebra, spanning family, generation-by-unit argument and integral lift with the mark | [archived PLAN §4A](../PLAN.history-through-2026-11-01-ladder-rewrite.md) |
| CF-9 | Corner or matrix descent from diagonal amplification | PROVED-OBSTRUCTION | Amplified certificates alone do not descend; reopen with all padded-anchor and supported-tail inputs | [corner transfer](corner-transfer-torsion-absorption-2026-10-31.md) |
| CF-10 | Section-central or normalizing substitute for lambda in the descent inclusion | OPEN-ACTIVE | Lane L1; a noncentral c gives only c gdL in I_c | [PLAN P-C1](../PLAN.md#4-frozen-frontier-packets) |
| CF-11 | Field-free scalar-budget lemma: at most b(V) = sum over Q of dim Hom(V,Q) bad scalars per pencil; a nonzero good scalar exists when the total budget is below q-1 | PROVED-POSITIVE | A posteriori criterion, field-free and sharp in linear algebra; finite Krull dimension does not imply the budget bound. Reopen: prove the budget inequality from ring structure. SA | [finite centre dimension width](finite-centre-dimension-width-2026-10-31.md) |
| CF-12 | Polynomial-specialization inference: generic solvability implies a solution over F_q | PROVED-OBSTRUCTION | (z^q - z)v = 1 has no solution over F_q but has one over every larger field; the inference is retired, so no reopen | [finite centre specialization](finite-centre-specialization-2026-10-31.md) |
| CF-13 | Central H only: choose H in Z(R) = F_q | PROVED-OBSTRUCTION | In K[u^{±1};Frob] over the algebraic closure of F_2 with d = u-1, every central H fails, while noncentral H = ω gives 1 = (u-1)ω^2 + ω(u-1); no reopen (n/a) | [finite centre specialization](finite-centre-specialization-2026-10-31.md) |
| CF-14 | Infinite Schur rank: St is infinite-dimensional over Δ = End(S) for every t != 0 | PROVED-POSITIVE | Tool for field-free escape with finite-length or finite semisimple top; not extended beyond finite top, where finite central pencils fail (H-21) | [intrinsic finite top](intrinsic-finite-top.md), [PLAN history 2026-10-21](../PLAN.history-through-2026-10-21.md) |
| CF-15 | Cyclicity descent from a field extension (a module cyclic over F_9 should be cyclic over F_3) | PROVED-OBSTRUCTION | Nonfaithful case: a prime right Noetherian non-FBN domain with Z = F_3 has a Goldie-torsion M with mu = 2 that becomes cyclic after extension. Reopen: descent restricted to faithful residuals | [centroid source boundary](centroid-source-boundary.md) |
| CF-16 | Infinite endomorphism rings on intrinsic strata | PROVED-OBSTRUCTION | A simple Noetherian domain with Z = F_p has a faithful critical module of intrinsic dimension 1 to 4 whose simple image has End = F_p. Reopen: another activation source | [finite intrinsic endomorphisms](finite-intrinsic-endomorphisms.md), [universal frontier audit](universal-frontier-audit-2026-10-31.md) |
| CF-17 | Projection activation with integral lift: a semisimple head projection p activates v + G(p)(u) and lifts iff generator images are integral and one marked class vanishes | CONDITIONAL | Conditional on the existence of a lift; the image test and the Ext test fail independently (a PROVED-OBSTRUCTION sub-result). Reopen: joint choice of auxiliary source and projection | [projection lifting descent](projection-lifting-descent.md) |
| CF-18 | Idealizer coefficients: h in I_d = {h : hdR inside dR}, keeping J inside dR+(f+hg)dR | PROVED-OBSTRUCTION | For fixed g, an F_2 skew-Laurent PID with all R/sR of finite length: every idealizer coefficient fails. Reopen: choose correction and coefficient jointly | [anchor idealizer boundary](anchor-idealizer-boundary.md), [controlled lifting frontier](controlled-lifting-frontier.md) |
| CF-19 | Polynomial pencil from a fullness certificate: h(t) = a_1 + t a_2 + ... + t^(m-1) a_m from 1 = sum a_i d b_i | OPEN-UNTESTED | Sketch only: bounds the trials but not deg u, v; never executed | [PLAN history 2026-10-21](../PLAN.history-through-2026-10-21.md) |
| CF-20 | Discriminating test C1: delta = 1, centre F_2, no crossed-product presentation assumed | OPEN-UNTESTED | Queued test, never executed | [PLAN](../PLAN.md) |

### B3. Removing E2 (transfinite delta, D-inf; first test delta=omega)

| Id | Mechanism | Status | Obstruction or open point; reopen condition | Source |
| --- | --- | --- | --- | --- |
| DI-1 | Full ordinal length implies an actual generator | PROVED-OBSTRUCTION | A proper submodule can be isomorphic to its ambient; reopen with a source-preserving argument annihilating the actual residual | [affine ordinal length](affine-ordinal-length-2026-10-31.md) |
| DI-2 | Inductive call on zR inside K=zR+yR | PROVED-OBSTRUCTION | zR has the same critical dimension as K | [archived PLAN §4B](../PLAN.history-through-2026-11-01-ladder-rewrite.md) |
| DI-3 | Uniform minimum of residual dimension at a limit ordinal | PROVED-OBSTRUCTION | Attained minima with unattained supremum omega, nonsimple ring and nonfull tails; reopen using fullness and annihilator choice | [ordinal source minima](ordinal-source-minima-2026-11-01.md) |
| DI-4 | Finite-stage reduction for omega-dimensional anchors | PROVED-POSITIVE | Only for rings with eligible stages (PR-6) | [finite data](finite-data-compression-2026-10-31.md) |
| DI-5 | Countable reflection plus fixed-I: an infinite-centre failure has a countable critical witness of nonfinite dimension | CONDITIONAL | On failure; narrows, constructs nothing | [fixed ideal §3](fixed-ideal-finite-dimension-2026-11-01.md#3-consequence-for-a-minimal-counterexample) |
| DI-6 | Fullness-forced attainment, then transfinite two-call induction | OPEN-ACTIVE | Lane L2; first gap now: for gamma-critical R/I, every f with residual e >= 0 needs H_2 with dim R/(I+H_2tA_f) <= e and dim R/(I+fR+H_2tA_f) < e (DI-23) | [PLAN P-Dω](../PLAN.md#4-frozen-frontier-packets) |
| DI-7 | Coutinho basic-element correction: w = z+na with nab != 0 gives Kdim(N/(wR ∩ N)) < Kdim N | PROVED-POSITIVE | Strict drop only, and insufficient: the literature adds generators until a dimension-dependent bound. Reopen: turn the strict drop into zero | [literature audit](../literature/unrestricted-source-methods-audit-2026-10-31.md) |
| DI-8 | Limit cofinality with the Nagata omega-critical anchor: over Nagata's C, R = A_1(C) has an omega-critical R/xR with residuals of every finite dimension | PROVED-OBSTRUCTION | The residuals are not minima, so uniform minimality from Noetherianity, bounded presentation and finite compatibility fails. Reopen: attainment, or a controlled lift without uniform optimization | [controlled lifting frontier](controlled-lifting-frontier.md) |
| DI-9 | Whole-module pencil: replace the finite-length stratum by the whole Noetherian module in the activated pencil | PROVED-OBSTRUCTION | In A_2, X = R/x_1R ⊕ R/(x_1-1)R admits no lambda with v+lambda u generating; no reopen stated | [finite data compression](finite-data-compression-2026-10-31.md) |
| DI-10 | Direct controlled lifting with a finite head: lift a correction that generates the top obstruction and controls the auxiliary dimension, with no field | CONDITIONAL | Conditional on a finite-length head of F_{e+1}(R/dR); the assumption fails for A_3 with d = x_1 (infinite-length head), where finite epic tests do not force the bound. Reopen: a construction without the head hypothesis | [controlled lifting frontier](controlled-lifting-frontier.md) |
| DI-11 | Joint-germ completion: F = f + g dL H a stays in the affine class, keeps the tests, and gives Kdim(R/I_F) <= e | PROVED-POSITIVE | Partial only: the missing step is J inside I_F, and outputs do not imply descent (right-completion example keeps a simple residual). Reopen: the integral comparison J inside I_F | [controlled lifting frontier](controlled-lifting-frontier.md), [anchor idealizer boundary](anchor-idealizer-boundary.md) |
| DI-12 | Reselecting the auxiliary source against finitely many fixed colons J_i | PROVED-POSITIVE | Partial: J_h inside I_F, but the colon moves with h; there is no uniform bound on the intersection of the J_g (in A_2, J_C = dR). Reopen: activate the new source's own moving colon | [controlled lifting frontier](controlled-lifting-frontier.md), [anchor idealizer boundary](anchor-idealizer-boundary.md) |
| DI-13 | Exact length-defect criterion: r_F = t - h and q = r_F + h + m + s; strict decrease iff h+m+s > q-r | CONDITIONAL | Conditional on finding a controlled g; char-2 data saturate both bounds. Reopen: construct an admissible exchange that lowers the minimum | [controlled lifting frontier](controlled-lifting-frontier.md) |
| DI-14 | Successor-weight repair: the top surviving weight is a successor | PROVED-OBSTRUCTION | A domain with Kdim >= omega+2 has a residual of dimension omega and top length one, and every admissible denominator gives > omega; no reopen stated | [PLAN history 2026-10-21](../PLAN.history-through-2026-10-21.md) |
| DI-15 | Ordinal measures at omega: (weight, length) measure, low-dimensional denominator selection, colon top length, finite scalar avoidance | PROVED-OBSTRUCTION | In A_2(Q) the colon top length can rise from 1 to 3, a finite quotient dimension can rebound to omega, and avoidance supplies no compactness; no reopen stated | [PLAN history 2026-10-21](../PLAN.history-through-2026-10-21.md) |
| DI-16 | Conjecture T: source-preserving gluing over well-ordered Gabriel quotients with detection, a highest active level and finite top length | OPEN-UNTESTED | Named mechanism, never proved or tested | [PLAN history 2026-10-21](../PLAN.history-through-2026-10-21.md) |
| DI-17 | Fixed finite simple-quotient detector: generation detected by finitely many simple quotients | PROVED-OBSTRUCTION | In A_2, R/x_1R has a nongenerator matching a generator in any finite family of simple quotients; top-dimensional support tests plus induction are not refuted | [intrinsic finite top](intrinsic-finite-top.md) |
| DI-18 | Decreasing tails do not give a chain: a' = adTra gives left ideals Ra' inside Ra | PROVED-OBSTRUCTION | The old and new residual right ideals are incomparable, so ACC does not finish the two-call recursion. Reopen: an explicit well-founded invariant | [countable counterexample reflection](countable-counterexample-reflection-2026-10-31.md) |
| DI-19 | D-omega test: an actual principal quotient of dimension omega outside the finite-stage examples | OPEN-UNTESTED | Queued test, never executed | [PLAN](../PLAN.md) |
| DI-20 | One two-call step at any ordinal level e (limit-safety of strata, epic germs, escape, pencils); descent to the limit part: one source gives dim R/(I+fR) < lambda(dim R/I) | PROVED-POSITIVE | Infinite centre; MR (wave-1 L2 review PASS) | [transfinite descent §§2--3](transfinite-descent-2026-11-01.md#3-positive-results) |
| DI-21 | Transfinite width: dim R/I < omega·k gives I + sum_{j<=k}(x_j+H_jt_j)R = R; anchors with delta < omega·k (all regular d if Kdim R <= omega·k) need k slots | PROVED-POSITIVE | Infinite centre; slots not merged; MR; novelty unchecked against Stafford 1981 | [transfinite descent §3](transfinite-descent-2026-11-01.md#3-positive-results) |
| DI-22 | Reach a finite residual, then merge a fixed-I second source on I_1 = I+fR by a central pencil | PROVED-OBSTRUCTION | A_2(Q): fb in I, I+fR+gbR = R, all dims <= 1, yet I+(f+lambda g)R proper for every lambda; reopen with a second source bounded relative to I at each stratum; MR | [transfinite descent §5](transfinite-descent-2026-11-01.md#5-the-proposed-finite-tail-merge-and-its-obstruction) |
| DI-23 | Least uniform level rho_I is -1 or a limit; minimum principle: the colon ideal A_f = (I:f) subsumes every annihilator choice | PROVED-POSITIVE | Localizes the transfinite gap; closes nothing; MR | [transfinite descent §4](transfinite-descent-2026-11-01.md#4-the-obstruction-located-exactly) |
| DI-24 | Transfinite induction with Fix(<gamma) as hypothesis via restricted corrections in Hom(zR,M)(z) ∩ Mt | OPEN-UNTESTED | Sufficient, not necessary; heuristic only that Fix(<gamma) alone does not feed the second call | [transfinite descent §6](transfinite-descent-2026-11-01.md#6-transfinite-induction-with-the-fixed-i-hypothesis-below-gamma) |

### B4. Joint cell, exchange and unmarked routes (G3, G2)

| Id | Mechanism | Status | Obstruction or open point; reopen condition | Source |
| --- | --- | --- | --- | --- |
| SJ-1 | Finite avoidance of maximal overideals | PROVED-OBSTRUCTION | Does not give exchange; reopen with original-ring compactness or strict exchange | [ideal exchange §§3--5](ideal-exchange-2026-10-31.md) |
| SJ-2 | ACC makes arbitrary source changes monotone | PROVED-OBSTRUCTION | Incomparable Weyl ideals; reopen with retention equation and an outside correction | [ideal exchange §5](ideal-exchange-2026-10-31.md#5-the-exact-right-ideal-exchange-obligation) |
| SJ-3 | Idealizer endomorphisms supply every source | PROVED-OBSTRUCTION | Fails in A_1; reopen with changed annihilators and an admissible new source | [critical reduction §7](cyclic-critical-reduction-2026-10-31.md#7-a-critical-endomorphism-shortcut-already-fails-in-the-first-weyl-algebra) |
| SJ-4 | Activation from fullness without recovery | CONDITIONAL | Gives a spanning family, not one recoverable source (EQ-5) | [archived PLAN §3A](../PLAN.history-through-2026-11-01-ladder-rewrite.md) |
| SJ-5 | Asymptotic rank = normalized Goldie rank; zero asymptotic affine width | PROVED-POSITIVE | Universal, any centre and ordinal; does not reach width one | [source retaining §§3--4](source-retaining-compression-2026-11-01.md#3-asymptotic-rank-and-all-numerical-states) |
| SJ-6 | Stafford's cyclic dimension-drop lemma, ordinal form | PROVED-POSITIVE | Imported (Jaikin-Zapirain--López-Álvarez Lemma 4.1); universal; unused in a cyclicity proof so far | [source retaining §3](source-retaining-compression-2026-11-01.md#setting-and-imported-input) |
| SJ-7 | Prime/monoform one-sided structure contradicts simplicity | PROVED-OBSTRUCTION | Hereditary obstruction; reopen by excluding or constructing that witness | [hereditary monoform](hereditary-monoform-obstruction-2026-10-31.md) |
| SJ-8 | Separate correction recovery: retain y via b with yb in I and z in I+zbR, chosen separately | PROVED-OBSTRUCTION | Shown as a necessary rule: a successful A_2 mixed exchange violates it for every b; no reopen stated | [ideal exchange](ideal-exchange-2026-10-31.md) |
| SJ-9 | Commutator exchange certificate: [d,t] = 0, [s,d] = [s,t] = 1, F = st give 1 = d(Fs) + F(1-ds) | PROVED-POSITIVE | Sufficient certificate for one A_2 instance; no universal construction of s. Reopen: produce s in general | [ideal exchange](ideal-exchange-2026-10-31.md) |
| SJ-10 | Genericity of H: take a generic H | PROVED-OBSTRUCTION | The good-H set is constructible but not open, and joint gluing needs non-generic selection; no reopen stated | [PLAN history 2026-10-21](../PLAN.history-through-2026-10-21.md) |
| SJ-11 | Descend a faithfully detected obstruction (Serre-positivity analogy): specialization or localization plus exact lifting of an obstruction | OPEN-UNTESTED | Idea only, not developed | [frontier candidates](frontier-candidates-2026-10-21.md) |
| SJ-12 | Twisted and intrinsic summits (L1q, L1n, L2): cocycle-twisted symbols, nonreduced symbols, no filtration | OPEN-UNTESTED | Never tested. L1n without domainhood is false (M_3(k)); L0/L2 filtration removal was superseded by the direct-quotient theorem (PR-1) | [frontier candidates](frontier-candidates-2026-10-21.md) |
| UM-1 | Unmarked descent for G2 without a prescribed mark | OPEN-ACTIVE | Wave 1: relocates E1 (UM-5); first gap: system U at critical R/J outside rank room | [PLAN P-G2](../PLAN.md#4-frozen-frontier-packets) |
| UM-2 | G2 implies G1 in every prime (hence simple) right Noetherian ring: complement K, regular c in the essential I+K, project cR+wR onto I | PROVED-POSITIVE | MR; likely folklore (Stafford--Robson device); G2 already forces a prime ring to be simple | [generator status §1](generator-boundary-status-2026-11-01.md#1-the-two-distinct-generator-questions) |
| UM-3 | Mixed critical square: G2 iff R/dR + R/J is cyclic for regular d and critical R/J (system U: xR+dR=R, xe in dR, 1-ye in J); may assume Kdim R/J >= 1, and >= omega with infinite centre | EQUIVALENT | Differs from EQ-1 only by a free choice of generator of R/dR; MR | [unmarked cyclicity, Part B](unmarked-cyclicity-2026-11-01.md#part-b-the-smallest-unmarked-object-for-g2) |
| UM-4 | Rank room: idempotent e with beta_i alpha_j = delta_ij e and n-generated torsion eRe-modules give G2 and G1; G2(M_n(S)) iff torsion S-modules are n-generated | PROVED-POSITIVE | (a) any centre, n >= Kdim S finite; (b) infinite centre, Kdim S <= omega+m, n >= m+1; G3 there is as open as for S; MR; (a) likely classical | [unmarked cyclicity, Part C](unmarked-cyclicity-2026-11-01.md#part-c-a-positive-g2-cell-where-g3-is-open-rank-room) |
| UM-5 | Unmarked descent with right/left compatible parameters (lambda-free inclusion) | CONDITIONAL | Relocates E1 to a compatible-parameter selection; E2 persists (method level only); MR | [unmarked cyclicity, Part D](unmarked-cyclicity-2026-11-01.md#part-d-can-the-core-descent-run-unmarked-and-avoid-e1-or-e2) |
| UM-6 | Regular-tail chain: C_reg iff S_reg iff universal Conjecture 3.8, which implies G2; in domains G3 iff universal 3.8 | PROVED-POSITIVE | MR | [unmarked cyclicity, Part B](unmarked-cyclicity-2026-11-01.md#part-b-the-smallest-unmarked-object-for-g2) |
| UM-7 | Under G2, mu(M) <= ceil(rho(M))+1 for every finite module | CONDITIONAL | On G2; MR | [unmarked cyclicity, Part A](unmarked-cyclicity-2026-11-01.md#part-a-t-g2-g1-g2-implies-g1-for-every-simple-right-noetherian-ring) |

### B5. Falsifier routes

| Id | Mechanism | Status | Obstruction or open point; reopen condition | Source |
| --- | --- | --- | --- | --- |
| FA-1 | Combined witness: countable R, cyclic critical monoform hereditary-minimal K=R/J with J+HtR proper for all H | CONDITIONAL | On failure; MR | [proof-search audit §3](proof-search-audit-2026-11-01.md#3-a-single-sharper-counterexample-packet) |
| FA-2 | Additive torsion invariants of the unmarked square | PROVED-OBSTRUCTION | 0->R/dR->R/d^2R->R/dR->0 matches a cyclic module; reopen with source data or non-additive invariants | [integral marked §1](integral-marked-obstructions-2026-11-01.md#1-additive-torsion-invariants-cannot-obstruct-an-unmarked-square) |
| FA-3 | Normalized additive monotone states on W(R) | PROVED-OBSTRUCTION | All equal Goldie rank; the integral order still detects the mark | [source retaining §3.4](source-retaining-compression-2026-11-01.md#34-consequence-for-the-marked-generator-falsifier) |
| FA-4 | Cohn normal form in right principal Bezout domains | CONDITIONAL | Unmarked squares cyclic; unit first coefficient not obtained (a unit would give S) | [integral marked §2](integral-marked-obstructions-2026-11-01.md#2-a-one-sided-principal-class-has-cyclic-unmarked-squares) |
| FA-5 | Fullness-length falsifier: regular c needing three two-sided multiples to reach 1 | OPEN-UNTESTED | Finite division-matrix representations cannot supply rank-deficient anchors | [integral marked §4](integral-marked-obstructions-2026-11-01.md#4-a-fullness-length-falsifier-and-its-finite-matrix-limitation) |
| FA-6 | Source-sensitive or non-additive invariant on filtered candidates | OPEN-ACTIVE | Lane L4; candidate filter in PLAN Section 5 | [PLAN lanes](../PLAN.md#5-active-lanes-next-wave) |
| FA-7 | Homological shortcuts (Ext, stable freeness, fixed annihilator) | PROVED-OBSTRUCTION | Ext = 0 is not the criterion (k[t]); a cyclic middle term need not lift a generator (k[x,y]); a generator change in A_1 turns xR into the nonprincipal x^2R + (xp-1)R. Reopen: a generator in the affine source class | [principal square extension route](principal-square-extension-route-2026-10-31.md), [PLAN restriction audit](../PLAN.history-through-2026-11-01-restriction-audit.md) |
| FA-8 | Non-Morita-domain orders (Lorenz): simple Noetherian rings not Morita equivalent to domains | OPEN-UNTESTED | Higher dimension untested; non-Morita alone is no obstruction; the Kdim-1 case is covered by finite length. Reopen: verify the actual structure first | [hereditary monoform](hereditary-monoform-obstruction-2026-10-31.md) |
| FA-9 | Division-coefficient crossed products outside the producers: centrally infinite D, nonfaithful centre action, ungraded rings | OPEN-UNTESTED | Candidates only; no reopen stated | [centrally finite division mixing](centrally-finite-division-mixing-2026-11-01.md) |
| FA-10 | Finite simple rings and brute-force search over finite matrix rings | PROVED-OBSTRUCTION | Regular elements are units in finite rings, so such search cannot produce a regular non-unit; no reopen stated | [proof search audit](proof-search-audit-2026-11-01.md) |
| FA-11 | Quantum two-pair torus search for noncyclic torsion or a prescribed-tail failure | OPEN-UNTESTED | The monomial single source is PROVED-OBSTRUCTION; coefficient inputs are PR-21; noncommuting conjugates are the missing step | [quantum finite return](quantum-finite-return.md), [frontier candidates](frontier-candidates-2026-10-21.md) |

### B6. Prime target TA (separate decision)

| Id | Mechanism | Status | Obstruction or open point; reopen condition | Source |
| --- | --- | --- | --- | --- |
| TA-1 | Stratified generation over relevant prime factors | CONDITIONAL | On local torsion absorption | [stratified generation](stratified-generation.md) |
| TA-2 | Corner invariance of the full TA property | PROVED-POSITIVE | Full property, not isolated certificates | [corner transfer](corner-transfer-torsion-absorption-2026-10-31.md) |
| TA-3 | Scalar-compression equivalence: TA, the affine offset and scalar containment | EQUIVALENT | Reformulation of the prime target; no reopen stated | [scalar compression](scalar-compression.md) |
| TA-4 | Critical reduction for TA: residual cyclic quotient with nonzero annihilator, ordered product IJ | PROVED-POSITIVE | Reduction: a TA counterexample is equivalent to a zero residual annihilator for every H; this row also records the prime-TA form (nonzero residual annihilator for some H) | [cyclic critical reduction](cyclic-critical-reduction-2026-10-31.md) |
| TA-5 | Prime-boundary compression: join dimension kernels with locally unfaithful torsion so that sections are faithful | PROVED-POSITIVE | Infinite central field, finite delta; regular tails handled, singular tails via prime affine generation | [prime boundary compression](prime-boundary-compression.md), [prime affine generation](prime-affine-generation.md) |
| TA-6 | Central-localization invariance: TA(R) iff TA(central localization of R) | PROVED-POSITIVE | Infinite centre suffices; a finite centre is not covered | [central localization absorption](central-localization-absorption.md) |
| TA-7 | Quotient-length absorption: finite length modulo locally unfaithful modules | PROVED-POSITIVE | Field-free; prime rings of Kdim <= 1 | [finite length prime absorption](finite-length-prime-absorption.md) |
| TA-8 | Nested full Ore localization fusion: fuse two local full-tail scalar laws | OPEN-UNTESTED | Open at integral affine descent. Reopen: a full-tail scalar law for (R, W) | [scalar compression](scalar-compression.md), [PLAN history 2026-10-31](../PLAN.history-through-2026-10-31-corollary-planning.md) |
| TA-9 | Noncentral full localization for generic regularity: localize to satisfy Goodearl's J-spectrum condition | PROVED-OBSTRUCTION | Fails for U(sl_2) (all full localizations); no reopen stated | [noncentral localization boundary](noncentral-localization-boundary.md) |
| TA-10 | Goldie localization alone: replace Gabriel strata by Goldie fractions | PROVED-OBSTRUCTION | A_1/xA_1 has V_0 = 0, so the replacement fails; no reopen stated | [two-sided dimension frontier](two-sided-dimension-frontier.md) |
| TA-11 | Dimension collapse and prime-chain gluing across exceptional divisors (one-slot nesting per stratum) | OPEN-UNTESTED | Mixed in the source: localized Weyl models are PP or COND, while a universal one-extra-slot gluing lemma is open; status set conservatively | [two-sided dimension frontier](two-sided-dimension-frontier.md), [PLAN history 2026-10-21](../PLAN.history-through-2026-10-21.md) |
| TA-12 | Countable TA reflection: reflect a TA failure with extra witnesses | PROVED-POSITIVE | A conditional reduction (it presupposes a TA failure); not a TA result | [countable counterexample reflection](countable-counterexample-reflection-2026-10-31.md) |

## Part C. Sharp boundaries (false enlargements)

| Id | Enlargement | Status | Witness | Source |
| --- | --- | --- | --- | --- |
| BD-1 | Prime instead of simple, same conclusion | PROVED-OBSTRUCTION | Q[x], d=x, a=1, B=0 | [structural boundary](sharp-affine-structural-boundary-2026-10-31.md) |
| BD-2 | Every singular nonzero d | PROVED-OBSTRUCTION | M_3(Q), d=E_11, rank at most 2 | [singular anchors](singular-anchor-matrix-rank-criterion-2026-10-31.md) |
| BD-3 | a=0 | PROVED-OBSTRUCTION | A_1(k), d=x: 1=xU impossible | [structural boundary](sharp-affine-structural-boundary-2026-10-31.md) |
| BD-4 | Infinitely generated torsion modules cyclic | PROVED-OBSTRUCTION | Infinite direct sum of A_1/xA_1 | [structural boundary](sharp-affine-structural-boundary-2026-10-31.md) |
| BD-5 | Principal right ideals or rank-one cancellation | PROVED-OBSTRUCTION | I=x^2R+(xp-1)R nonprincipal, I+R free | [rank one](sharp-rank-one-boundary-2026-10-31.md) |
| BD-6 | Right Noetherianity necessary for positive cases | PROVED-OBSTRUCTION | Infinite Weyl union has certificates (not a universal removal) | [finite data](finite-data-compression-2026-10-31.md) |
| BD-7 | Drop right Noetherianity: simple right Goldie rings | OPEN-UNTESTED | Secondary target, not a refuted enlargement; positive non-Noetherian cases A_∞, ultraproducts and ideal-exchange Cor 7 | [finite data compression](finite-data-compression-2026-10-31.md), [ideal exchange](ideal-exchange-2026-10-31.md) |
| BD-8 | Nonsimple, non-Artinian semiprime right Goldie rings satisfy S | PROVED-OBSTRUCTION | Every such ring fails S (Theorem 1); exact iff in the producer class (Theorem 2) | [sharp affine structural boundary](sharp-affine-structural-boundary-2026-10-31.md) |
| BD-9 | Prime rings with a full regular anchor (instead of simple) | PROVED-OBSTRUCTION | M_3(k[t]) with d = diag(t,t,1) fails S (rank drops at t = 0) | [sharp affine structural boundary](sharp-affine-structural-boundary-2026-10-31.md) |
| BD-10 | Semilocal rings satisfy S | PROVED-OBSTRUCTION | Characterization: S holds iff every regular element is a unit (Cor 3.1), so any semilocal ring with a regular non-unit refutes the enlargement | [sharp affine structural boundary](sharp-affine-structural-boundary-2026-10-31.md) |
| BD-11 | All-ideal two-generation from the scalar law without Noetherianity | PROVED-OBSTRUCTION | A_∞ (§5.3 of the source) | [sharp affine structural boundary](sharp-affine-structural-boundary-2026-10-31.md) |
| BD-12 | Central parameters: A_1[t_1,...,t_m] | PROVED-OBSTRUCTION | A central d fails S, and a rank-one ideal needs m generators (§4.2 of the source) | [sharp affine structural boundary](sharp-affine-structural-boundary-2026-10-31.md) |
| BD-13 | Full regular anchor in D_k[s] (characteristic p) | PROVED-OBSTRUCTION | Fails S; the anchor lies in no full Ore set; the ring is non-Noetherian and nonsimple, and the anchor has nonzero annihilator (§4) | [coordinate compression boundaries](coordinate-compression-boundaries.md) |
| BD-14 | Fullness alone in commutative k[t] | PROVED-OBSTRUCTION | Fails S; A_n(k[t]_(t)) with tail t also fails (§8) | [relative full Ore](relative-full-ore-2026-10-30.md) |
| BD-15 | Free anchoring (C2) | PROVED-OBSTRUCTION | e in M_2(A_1) has mu = 2 but mu_anch = 3 | [anchoring obstruction](anchoring-obstruction.md) |
| BD-16 | Bound max(2, ceil(s/r)) for matrix widths | PROVED-OBSTRUCTION | Recorded as false; the inventory gives no explicit witness (see the "Matrix rank" entry) | [frontier candidates](frontier-candidates-2026-10-21.md) |
| BD-17 | Local-to-global gluing of marked width | PROVED-OBSTRUCTION | The surface uv = z(1-z) and the Bott projector have local width 2 and global width 3 | [marked Picard obstruction](marked-picard-obstruction-2026-10-31.md), [marked width k0 classification](marked-width-k0-classification-2026-10-31.md) |
| BD-18 | Uniform differential-order bound | PROVED-OBSTRUCTION | H for x^m needs order >= m; degree-descent falsifier d = x^2, h = x | [sharp affine structural boundary](sharp-affine-structural-boundary-2026-10-31.md), [frontier candidates](frontier-candidates-2026-10-21.md) |
| BD-19 | Unrestricted noncommutative-content cyclicity over Azumaya coefficients | PROVED-OBSTRUCTION | Stated as false; no explicit witness in the inventory (see source) | [geometric audit](geometric-audit-2026-10-31.md) |

## Part D. Forbidden inferences

Each line names the exact invalid step, its ledger row and what reopens it.

- Full ordinal length means equality (DI-1).
- Finite tests mean global generation; a finite oracle proves nothing beyond its range.
- Replacing a source enlarges its ideal; ACC makes source changes monotone (SJ-2).
- Extension, localization, trace or norm automatically descends a source (CF-4, CF-5, CF-6).
- Unmarked cyclicity or additive data fixes the mark (FA-2, FA-3, FA-4).
- Several correction slots factor into one product (CF-1).
- A limit ordinal is reached by integer approximation (DI-3).
- A completely prime right ideal is two-sided; a primitive factor is simple.
- A counterexample to G3 refutes G1 or G2; a method failure is a counterexample.
- The domain argument I/aR applies to nonregular a (use the complement device of UM-2).
