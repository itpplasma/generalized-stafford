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
Review levels: SA self-audit, MR scoped model review, CC controller check,
LEAN formal repository.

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

## Part B. Mechanisms by target

### B1. Producers of the supported scope (G0 and positive classes)

| Id | Mechanism | Status | Scope / remaining hypotheses | Source |
| --- | --- | --- | --- | --- |
| PR-1 | Direct quotient descent: strata, escape plus pencils, two calls with inclusion lambda gdL=(f+lambda g)dL-fdL | PROVED-POSITIVE | Infinite centre (E1), finite delta (E2); zero divisors allowed; MR | [direct quotient](direct-quotient-descent-2026-10-31.md) |
| PR-2 | Kdim R <= omega forces finite delta for every regular d | PROVED-POSITIVE | Gives G0 for all anchors; MR | [core audit](core-audit-2026-10-31.md) |
| PR-3 | Fixed-I descent: keep I fixed through both calls; module theorem by critical assembly | PROVED-POSITIVE | Infinite centre, finite integer dim(R/I); MR | [fixed ideal](fixed-ideal-finite-dimension-2026-11-01.md) |
| PR-4 | Intrinsic quotient by modules with nonzero annihilators; central lambda in an infinite centre with lambda Q inside I_lambda | PROVED-POSITIVE | Prime, infinite centre, finite intrinsic dimension; gives TA-type absorption | [direct quotient §3](direct-quotient-descent-2026-10-31.md#3-the-infinite-centre-intrinsic-version), [universal audit](universal-frontier-audit-2026-10-31.md) |
| PR-5 | Filtered core with commutative Noetherian domain symbols | PROVED-POSITIVE | Infinite central field; LEAN | [proof](proof.md) |
| PR-6 | Finite-stage, Ore-localization and ultraproduct transfer | PROVED-POSITIVE | Eligible simple stages; covers Nagata example with omega-dimensional anchor | [finite data](finite-data-compression-2026-10-31.md) |
| PR-7 | Field crossed products, multiaffine selection; Noetherianity implies the amenability input | PROVED-POSITIVE | Faithful field action; includes finite centres | [field crossed products](noetherian-field-crossed-products-2026-10-31.md), [multiaffine](multiaffine-crossed-products-2026-10-31.md) |
| PR-8 | Centrally finite division coefficients: separable maximal-subfield eigenline selection and faithful intersection descent | PROVED-POSITIVE | D finite over Z(D), faithful action on Z(D); any centre; SA only, review task L5 | [division mixing](centrally-finite-division-mixing-2026-11-01.md) |
| PR-9 | Semilocal head: additive Amitsur selection when R/dR has finite-length semisimple head | PROVED-POSITIVE | Fixed d; no infinite centre | [generator status §3](generator-boundary-status-2026-11-01.md) |
| PR-10 | Corner transfer of torsion absorption through nonzero corners | PROVED-POSITIVE | Full property only, not amplified certificates | [corner transfer](corner-transfer-torsion-absorption-2026-10-31.md) |
| PR-11 | Tensor source reconstruction: finite fullness plus additive rank plus Jacobson density | PROVED-POSITIVE | R=A tensor B, M=U tensor S; any centre; MR | [source retaining §1](source-retaining-compression-2026-11-01.md#1-actual-source-reconstruction-over-an-arbitrary-centre) |
| PR-12 | Geometric families and Artinian rank exchange | PROVED-POSITIVE | Listed producers; fibre ranks | [geometric families](geometric-family-compression-2026-10-31.md), [Artinian cancellation](artinian-cancellation-2026-10-31.md) |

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

### B3. Removing E2 (transfinite delta, D-inf; first test delta=omega)

| Id | Mechanism | Status | Obstruction or open point; reopen condition | Source |
| --- | --- | --- | --- | --- |
| DI-1 | Full ordinal length implies an actual generator | PROVED-OBSTRUCTION | A proper submodule can be isomorphic to its ambient; reopen with a source-preserving argument annihilating the actual residual | [affine ordinal length](affine-ordinal-length-2026-10-31.md) |
| DI-2 | Inductive call on zR inside K=zR+yR | PROVED-OBSTRUCTION | zR has the same critical dimension as K | [archived PLAN §4B](../PLAN.history-through-2026-11-01-ladder-rewrite.md) |
| DI-3 | Uniform minimum of residual dimension at a limit ordinal | PROVED-OBSTRUCTION | Attained minima with unattained supremum omega, nonsimple ring and nonfull tails; reopen using fullness and annihilator choice | [ordinal source minima](ordinal-source-minima-2026-11-01.md) |
| DI-4 | Finite-stage reduction for omega-dimensional anchors | PROVED-POSITIVE | Only for rings with eligible stages (PR-6) | [finite data](finite-data-compression-2026-10-31.md) |
| DI-5 | Countable reflection plus fixed-I: an infinite-centre failure has a countable critical witness of nonfinite dimension | CONDITIONAL | On failure; narrows, constructs nothing | [fixed ideal §3](fixed-ideal-finite-dimension-2026-11-01.md#3-consequence-for-a-minimal-counterexample) |
| DI-6 | Fullness-forced attainment, then transfinite two-call induction | OPEN-ACTIVE | Lane L2 | [PLAN P-Dω](../PLAN.md#4-frozen-frontier-packets) |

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
| UM-1 | Unmarked descent for G2 without a prescribed mark | OPEN-ACTIVE | Lane L3 | [PLAN P-G2](../PLAN.md#4-frozen-frontier-packets) |
| UM-2 | G2 implies G1 in non-domain rings | OPEN-ACTIVE | Task T-G2-G1; domain argument needs a regular element in I | [generator status §1](generator-boundary-status-2026-11-01.md#1-the-two-distinct-generator-questions) |

### B5. Falsifier routes

| Id | Mechanism | Status | Obstruction or open point; reopen condition | Source |
| --- | --- | --- | --- | --- |
| FA-1 | Combined witness: countable R, cyclic critical monoform hereditary-minimal K=R/J with J+HtR proper for all H | CONDITIONAL | On failure; MR | [proof-search audit §3](proof-search-audit-2026-11-01.md#3-a-single-sharper-counterexample-packet) |
| FA-2 | Additive torsion invariants of the unmarked square | PROVED-OBSTRUCTION | 0->R/dR->R/d^2R->R/dR->0 matches a cyclic module; reopen with source data or non-additive invariants | [integral marked §1](integral-marked-obstructions-2026-11-01.md#1-additive-torsion-invariants-cannot-obstruct-an-unmarked-square) |
| FA-3 | Normalized additive monotone states on W(R) | PROVED-OBSTRUCTION | All equal Goldie rank; the integral order still detects the mark | [source retaining §3.4](source-retaining-compression-2026-11-01.md#34-consequence-for-the-marked-generator-falsifier) |
| FA-4 | Cohn normal form in right principal Bezout domains | CONDITIONAL | Unmarked squares cyclic; unit first coefficient not obtained (a unit would give S) | [integral marked §2](integral-marked-obstructions-2026-11-01.md#2-a-one-sided-principal-class-has-cyclic-unmarked-squares) |
| FA-5 | Fullness-length falsifier: regular c needing three two-sided multiples to reach 1 | OPEN-UNTESTED | Finite division-matrix representations cannot supply rank-deficient anchors | [integral marked §4](integral-marked-obstructions-2026-11-01.md#4-a-fullness-length-falsifier-and-its-finite-matrix-limitation) |
| FA-6 | Source-sensitive or non-additive invariant on filtered candidates | OPEN-ACTIVE | Lane L4; candidate filter in PLAN Section 5 | [PLAN lanes](../PLAN.md#5-active-lanes-next-wave) |

### B6. Prime target TA (separate decision)

| Id | Mechanism | Status | Obstruction or open point; reopen condition | Source |
| --- | --- | --- | --- | --- |
| TA-1 | Stratified generation over relevant prime factors | CONDITIONAL | On local torsion absorption | [stratified generation](stratified-generation.md) |
| TA-2 | Corner invariance of the full TA property | PROVED-POSITIVE | Full property, not isolated certificates | [corner transfer](corner-transfer-torsion-absorption-2026-10-31.md) |

## Part C. Sharp boundaries (false enlargements)

| Id | Enlargement | Status | Witness | Source |
| --- | --- | --- | --- | --- |
| BD-1 | Prime instead of simple, same conclusion | PROVED-OBSTRUCTION | Q[x], d=x, a=1, B=0 | [structural boundary](sharp-affine-structural-boundary-2026-10-31.md) |
| BD-2 | Every singular nonzero d | PROVED-OBSTRUCTION | M_3(Q), d=E_11, rank at most 2 | [singular anchors](singular-anchor-matrix-rank-criterion-2026-10-31.md) |
| BD-3 | a=0 | PROVED-OBSTRUCTION | A_1(k), d=x: 1=xU impossible | [structural boundary](sharp-affine-structural-boundary-2026-10-31.md) |
| BD-4 | Infinitely generated torsion modules cyclic | PROVED-OBSTRUCTION | Infinite direct sum of A_1/xA_1 | [structural boundary](sharp-affine-structural-boundary-2026-10-31.md) |
| BD-5 | Principal right ideals or rank-one cancellation | PROVED-OBSTRUCTION | I=x^2R+(xp-1)R nonprincipal, I+R free | [rank one](sharp-rank-one-boundary-2026-10-31.md) |
| BD-6 | Right Noetherianity necessary for positive cases | PROVED-OBSTRUCTION | Infinite Weyl union has certificates (not a universal removal) | [finite data](finite-data-compression-2026-10-31.md) |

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
- The domain argument I/aR applies to nonregular a (UM-2).
