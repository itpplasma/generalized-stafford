# Generalized Stafford: live plan

Updated: 1 November 2026. Mode: **INTEGRATE** (independent difference-source wave).
Baseline: `24ebf5240cb06cb1285aa599f0f9e9890492536d`. Private research; work on `main`.
Workflow: [math-frontier](https://github.com/krystophny/prompts/blob/b17bf622cb7fc45c4e04e64fcb92bbb2d264af8b/skills/math-frontier/SKILL.md)
and [proof-audit](https://github.com/krystophny/prompts/blob/b17bf622cb7fc45c4e04e64fcb92bbb2d264af8b/skills/proof-audit/SKILL.md),
wired as described in [AGENTS.md](AGENTS.md).

This file is the only live status and frontier authority. Its state files are:

| File | Role |
| --- | --- |
| `PLAN.md` | Dashboard: goals, established scope, frontier packets, active lanes, gates |
| [docs/idea-ledger.md](docs/idea-ledger.md) | Every mechanism tried or proposed, with status, obstruction and reopen condition |
| [docs/frontier-tasks.yaml](docs/frontier-tasks.yaml) | Machine task record: one entry per lane, its mode, packet, budget and acceptance |
| [docs/frontier-graph.yaml](docs/frontier-graph.yaml) | Small load-bearing claim graph for the ladder |
| `research/check_frontier_state.py` | Integration check of these four files (links, ids, status vocabulary) |

The previous plan is archived byte-for-byte as
[PLAN.history-through-2026-11-01-difference-source.md](PLAN.history-through-2026-11-01-difference-source.md)
(blob `4103ab110ff026f52fbda0db6c3f75ceca613dbc`). Older archives and dated
audits are evidence, not alternative plans. The independent difference-source wave adds a finite-T producer while preserving
the concurrently integrated waves and universal OPEN verdicts.

## 1. Goal ladder

All rings are nonzero, associative, unital, simple and right Noetherian unless
stated. Modules are right modules; finite means finitely generated; regular
means two-sided regular; dimension is right Gabriel--Rentschler dimension;
delta = Kdim(R/dR). Every product keeps its displayed order.

| Rung | Statement | Status |
| --- | --- | --- |
| **G0. Theorem A** | Infinite centre and finite integer delta give, at that d, for all a != 0 and B, some H,U,V with `1 = dU + (B+Ha)dV`. If Kdim R <= omega, every regular d qualifies; then every finite Goldie-torsion module is cyclic with prescribed affine source, and right ideals are at most two-generated | WRITTEN, model-reviewed; Lean for domains with finite deviation |
| **G1. Two generators** | Every right ideal of every simple right Noetherian ring is two-generated (the conjecture recorded by Caro--Levcovitz 2010) | OPEN |
| **G2. Universal Conjecture 3.4** | Every finite Goldie-torsion module over every simple right Noetherian ring is cyclic (Bellamy 2026, Conj. 3.4, lifted from A_n) | OPEN |
| **G3. Terminal claim S** | G0's identity with no centre or dimension hypothesis | OPEN |

G3 implies G2 (finite-generator merge, [proof ledger](docs/proof-ledger-generators-2026-11-01.md)).
G2 implies G1 in every simple right Noetherian ring (complement device,
[unmarked cyclicity](docs/unmarked-cyclicity-2026-11-01.md), audited, likely folklore).
G2 already holds in 'rank room' cells such as M_n(S) with n >= Kdim S, any
centre, where G3 is as open as for S. **A counterexample to G3 does not refute G1
or G2.** A counterexample to G2 refutes G3. Rungs G1--G3 are each groundbreaking
at universal scope; G0 is the publishable theorem now in hand.

Already answered at their own scopes (see [Bellamy consequences](docs/bellamy-consequences.md)):
Stafford's Conjecture 3.4/3.8 for A_n (stafford38-formal, Lean); Björk's
Problem 2.10 for smooth affine D(X) (global-stafford, generalized filtered
theorem); Bellamy's §7.1 request for Stafford's results on simple quantizations
(symplectic-stafford-formal Target A, Lean). Bellamy's printed Q7.3 top
endpoint is impossible ([note](docs/bellamy-endpoint-correction-2026-10-31.md)).
Bellamy Q7.1, 7.2, 7.4, 7.6 and Conjecture 7.5 are outside this programme.

## 2. The core proof and where each hypothesis enters

The canonical write-up is [core theorem](docs/core-theorem.md): independent
proof-audits PASS for Sections 0-5 and 6-8 (wave 1), presentation fixes applied. Theorem A is the special case
I = dR, x = Bd, t = ad of the fixed-ideal Theorem A', so there is ONE induction.
It consolidates [direct quotient descent](docs/direct-quotient-descent-2026-10-31.md)
and the fixed-ideal note, with three ingredients:

1. **Strata.** Goldie torsion category T and its Gabriel quotients F_e by
   dimension < e; for dim X <= e, F_e X has finite length and vanishes iff dim X < e.
2. **Source selection.** Escape (`gRt` leaves every finite-dimensional E-space,
   by faithfulness) plus scalar pencils make finitely many epic-germ tests hold
   for some f = B+Ha.
3. **Two-call descent.** With I = dR+fdR and the second call producing g, the
   inclusion `lambda gdL = (f+lambda g)dL - fdL` gives Q inside I_lambda; an epic
   pencil kills the top stratum, so dim drops.

The hypotheses enter at exactly two points:

- **E1, infinite centre:** a NONZERO good lambda must exist in a pencil with
  finitely many bad values, and lambda must be CENTRAL for the inclusion in (3).
  A noncentral c only gives `c gdL in I_c`; the kernel of R/I_c -> R/(Q+I_c)
  is then not killed. Source selection (2) alone is already field-free in
  several forms (additive rank, semilocal head, field-free width with N+1 slots).
- **E2, finite delta:** the count h = 0,...,N+1 must terminate. At a limit
  ordinal the second call's residual dimension is finite but not uniformly
  bounded over the recursive inputs ([source-minimum control](docs/ordinal-source-minima-2026-11-01.md)).

**Elegance rule.** Every extension must enter as "Lemma X' replaces Lemma X" at
E1 or E2, leaving the rest of the core verbatim. Applications (Weyl, D(X),
quantizations, enveloping quotients, crossed products, Nagata) are hypothesis
checks that delta is finite, collected in one table, never new proofs.

## 3. Established scope

| Layer | Scope | Evidence |
| --- | --- | --- |
| Lean (1 Nov, formal `1eeadbe`) | Canonical core for DOMAINS: Theorem A' (fixed ideal), Theorem A as its specialization, Corollary B (Kdim R <= omega), C.1 (prescribed affine cyclicity) and C.2 (two-generated right ideals), colon-free descent; verify.sh PASS, 113 axiom reports. Non-domain case (Goldie) in progress | [FixedIdeal.lean](https://github.com/itpplasma/generalized-stafford-formal/blob/main/GeneralizedStafford/FixedAnchor/FixedIdeal.lean) |
| Lean | Simple filtered algebras over infinite central fields with commutative Noetherian domain gr of finite Krull dimension; intrinsic fixed-anchor package for simple right Noetherian domains with finite-deviation R/dR; module consequences | [generalized-stafford-formal](https://github.com/itpplasma/generalized-stafford-formal), 87 axiom audits (dated record) |
| Written, independent audit PASS (wave 1) | Canonical [core theorem](docs/core-theorem.md): Theorem A', Theorem A, Corollaries B and C (all regular anchors when Kdim R <= omega; two-generated right ideals without domain hypothesis) |
| Written, model-reviewed | Theorem A including zero divisors; Kdim R <= omega corollary ([core audit](docs/core-audit-2026-10-31.md)); fixed-I theorem and finite-dimensional module theorem ([note](docs/fixed-ideal-finite-dimension-2026-11-01.md)); intrinsic infinite-centre version; finite-stage, ultraproduct, geometric-family, Artinian-cancellation and marked-width packages listed in the [README](README.md) | Notes and checkers cited there |
| Written, model-reviewed (1 Nov) | Tensor source reconstruction over any centre; asymptotic generator rank = normalized Goldie rank for EVERY simple right Noetherian ring; zero asymptotic affine width; one-factor descent; norm-fold obstruction ([note](docs/source-retaining-compression-2026-11-01.md)) | `research/check_source_retaining_compression.py` |
| Written, independent audit PASS (wave 1) | Centrally finite division crossed products D*G, any centre, faithful action on Z(D) ([note](docs/centrally-finite-division-mixing-2026-11-01.md)) | `research/check_division_coefficient_mixing.py` (562 assertions) |
| Written, independent audit PASS (wave 3) | Generator bounds below omega·k with infinite centre: k-generated torsion modules, (k+1)-generated right ideals; G2' and 3-generated ideals at Kdim R <= omega·2; improved rank room ([W3-D](docs/lane-W3-D-two-slot-absorption.md)) | written proofs |
| Written, independent audit PASS (wave 1) | Transfinite descent: single steps at every ordinal, descent to the limit part, k slots below omega·k, exact merge obstruction in A_2(Q) ([note](docs/transfinite-descent-2026-11-01.md)) | `research/check_transfinite_merge_obstruction.py` (461 assertions) |
| Written, independent component and integration audits PASS (difference-source wave) | [Generic difference-source theorem](docs/lane-L4c-difference-generic-source.md): every R_P-module finite over T has prescribed affine cyclicity; integral S at every regular d with finite-T quotient, all nonzero a and all B. Includes w-1 (also proved by W4-A) and unit-extreme-coefficient anchors with 2-dimensional support. Separate [structural theorem](docs/lane-L4b-rp-critical-anchor.md): exact delta(w-1)=1 | `research/lane_L4c_difference_source.py` (149 bounded checks); quantified statements proved in writing |
| Proved method obstructions | Bounded central matrix pencils, linear and norm descent, additive torsion invariants, numerical states on W(R), limit-ordinal attainment without fullness | [idea ledger](docs/idea-ledger.md), Part B |
| Sharp boundaries | Prime instead of simple; singular d; a = 0; infinite generation; rank-one cancellation | [structural boundaries](docs/sharp-affine-structural-boundary-2026-10-31.md), [rank one](docs/sharp-rank-one-boundary-2026-10-31.md) |

No human review, novelty or priority is claimed for any layer.

**Formalization decision (approved by Chris, 1 November 2026).** Both gate
conditions hold for the Theorem A core: the canonical note passed independent
audit, and the route is stable (wave-1 extensions add lemmas without replacing
the descent). Graph nodes theorem-A, supported-direct-quotient and
supported-fixed-ideal are `formalize: required`; task L0-formal-extension is running.

## 4. Frozen frontier packets

**P-S (terminal).**
TERMINAL CLAIM: G3 as in Section 1.
ESTABLISHED: Goldie right Ore; offset removal; finite cyclic-critical
filtrations; ordered extension recovery ([reduction](docs/cyclic-critical-reduction-2026-10-31.md)).
FIRST GAP C: for proper right I containing a regular element with R/I critical,
and every t != 0, some H has `I + HtR = R`. Equivalent to G3, not a premise.
FALSIFIER: R, I, t with all hypotheses proved and I+HtR proper for EVERY H;
any regular d in I then fails at a = t, B = 0.
FORBIDDEN INFERENCES: [idea ledger, Part D](docs/idea-ledger.md#part-d-forbidden-inferences).
CHECK: actual H,U,V in R or a structural all-H nonmembership proof.

**P-C1 (E1 replacement).** Same claim at delta = 1, finite centre, beginning
with F_2, no crossed-product presentation assumed. ESTABLISHED (wave 1,
audited, [interface note](docs/finite-centre-interface-2026-11-01.md)): with
field-free source selection, S at delta = 1 is equivalent to the single step FS:
given f with R/(dR+fdR) of finite length, find f' = f+Ya with dR+f'dR = R. FS
holds when R/dR is semisimple (annihilator shift). Section-central substitutes
for lambda are refuted (Theorem O1). The designated R_P anchor w-1 is exactly
1-critical (FA-16) and satisfies S by both W4-A and the independent finite-T
producer PR-32; arbitrary rings at delta=1 remain open. FIRST GAP: G on 1-critical cyclic subquotients D of R/dR all of whose nonzero
submodules fail G (zero socle, infinite heads), i.e. FS reduced by field-free
extension closure (CF-26); the comaximal-pair form (Q*) is a reformulation (EQ-10). FALSIFIER: such
R,d,a,B with every H failing. Not every finite centre follows from F_2.

**P-Dω (E2 replacement).** Infinite centre, an actual principal quotient of
dimension exactly omega outside finite-stage producers. ESTABLISHED (wave 1,
reviewed): one descent step is valid at every ordinal level; one source reaches
the limit part; dim < omega·k needs only k slots ([transfinite descent](docs/transfinite-descent-2026-11-01.md)).
FIRST GAP ([bilateral merge](docs/bilateral-merge-2026-11-01.md), audited):
for gamma-critical R/I (gamma >= omega) and EVERY source f with residual
e >= 0, some g in Rt with dim R/Q_inf(f,g) <= e and dim R/(Q_inf+fR) < e;
sufficient: dim R/(J+gR) < e and dim R/((I:f)+(I:g)) < e jointly (colon
transversality). Sharpened ([colon transversality](docs/colon-transversality-2026-11-01.md),
audited): only the top stratum X^{>e} matters, and an ALGEBRAIC induced
endomorphism suffices; a counterexample needs it transcendental for every good g. Equivalent to the least uniform level being -1. Dynamic cancellation can rotate incomparable bilateral closures in a
2-critical module ([two-cycle](docs/lane-L2d-dynamic-merge.md), DI-40), although
a third correction in the same fibre succeeds. Merging a
fixed-I source on I+fR is refuted (DI-22); the one-merge residual is
coker(1+lambda phi) (DI-26). First testbed outside finite-stage transfer
([W5-T](docs/lane-W5-T-transfinite-testbed.md), audited): T = C[theta;delta][x;delta'],
centre Q, delta(x) = omega; (Alg) fails there; S at (T,x) open beyond tail theta (W6-T). FALSIFIER: an infinite-centre
simple ring whose optimal residual dimensions have unattained supremum omega
for full tails, together with failure of every source.

**P-G2 (unmarked).** CLAIM: G2. ESTABLISHED (wave 1, audited): G2 iff
`R/dR ⊕ R/J` is cyclic for regular d and critical R/J, with Kdim R/J >= 1
(>= omega under infinite centre); unmarked descent relocates E1 rather than
removing it. FIRST GAP: system U at a critical R/J outside rank room.
For dimension-free two-generation (G2') the exact gaps are (O1) finite centre,
2-critical K, and (O2) infinite centre, dim K >= omega·2 (UM-12): the same E1/E2 crux. ESTABLISHED: Stafford's cyclic
dimension-drop lemma in ordinal form (Jaikin-Zapirain--López-Álvarez, Lemma 4.1),
asymptotic rank, zero asymptotic width, and prescribed cyclicity for every
R_P-module finite over T (PR-32). FALSIFIER: a finite torsion module that
is not cyclic; this refutes G2 and G3.

## 5. Active lanes (next wave)

Lanes are distinct mechanisms, never paraphrases of one question. Their machine
records, budgets and acceptance tests are in [frontier-tasks.yaml](docs/frontier-tasks.yaml).

| Lane | Mode | Packet | Mechanism | Value |
| --- | --- | --- | --- | --- |
| L0 Theorem A | INTEGRATE | G0 | Prior-art audit (Stafford 1976--85, Coutinho--Holland, Caro--Levcovitz, JZ--LA); one consolidated core statement; formal extension from domains to regular anchors in prime rings and Kdim R <= omega | Highest; low risk |
| L1 Central substitute | DISCOVER | P-C1 | Replace lambda by a normalizing or section-central element, or by additive-rank selection, with a proved integral inclusion | Removes E1 |
| L2 Uniform attainment | DISCOVER | P-Dω | Fullness plus annihilator choice forcing attainment at omega, then a transfinite induction | Removes E2 |
| L3 Unmarked descent | DISCOVER | P-G2 | Run the core descent for cyclicity without a prescribed mark; test against the marked obstructions | May give G2 without G3 |
| L4 Integral falsifier | FALSIFY | P-S, P-G2 | Source-sensitive or non-additive invariants on candidates passing the filter below | Decides direction |
| L5 Review | REVIEW | frozen notes | Independent proof-audit of the division crossed-product note; `T-G2-G1` non-domain implication | Unblocks promotion |

**Candidate filter for L4.** Prove simplicity, right Noetherianity, regularity
and the target cell first. Rings covered by the filtered, finite-stage,
semilocal-head, field or centrally finite division crossed-product, corner or
tensor producers are controls, not candidates. Remaining territory: centrally
infinite division coefficients, nonfaithful centre actions, genuine non-domain
orders without such gradings. A finite simple ring has only unit regular
anchors. Finite division-matrix representations cannot supply rank-deficient
anchors.
Wave 1 narrowed this ([lane L4](docs/lane-L4-rp-candidate.md), audited): quantum
tori and twisted group algebras over finite fields are never simple, skew
polynomial rings over division rings are covered, and the field-crossed-product
remainder is 'class N' (infinite action image with nontrivial kernel). The audited
class-N ring R_P (centre F_p, Kdim <= 4, no faithful presentation) is the
designated testbed for P-C1 and for falsification. Wave 3 ([two charts](docs/lane-W3-A-two-charts.md),
audited) proves S in R_P for all a, B at every chart-filtered anchor, including
d = u+1 where R/dR has infinite head; what remains in R_P is G on doubly
torsion-free residues. Wave 4 ([w-anchors](docs/lane-W4-A-w-anchors.md),
audited) proves S at d = w-kappa for all a, B, including that model case; the
remaining step was Lemma Z in general; the audited [window theorem](docs/lane-W5-A-window-theorem.md)
proves S at every anchor supported on a non-horizontal line and whenever the chart
module is simple. Open in R_P: horizontal supports (H) and 2-dimensional Newton
polygons (P). The audited [horizontal-anchor note](docs/lane-W6-H-horizontal-anchors.md)
settles horizontal anchors except periodic simple factors of rank >= 2 (W7-H);
(P) is lane W6-P. Independently, the generic difference-source theorem proves
S at every finite-T anchor, including d = w^2+(u1+u2+z)w+1 with
2-dimensional support. Remaining H/P candidates must also be outside this
finite-T scope. L4d records the distinct missing field-of-definition input
for extending that producer; no general finite-T reduction is asserted.

## 6. Gates

**PROVED:** full quantified statement at its rung, complete written proof, actual
reconstruction of H,U,V (or the generator), separate proof-audits of distinct
load-bearing steps plus one integration audit, exact formal status. Formalize
the actual producer in the formal repository, never the equivalent condition as
a premise.

**REFUTED:** explicit ring and inputs, proofs of every retained hypothesis, an
all-H (or all-generator) obstruction, independent verification. Record the exact
cell; claim no larger boundary than proved.

**Promotion and release:** human review and prior-art audit precede any claim of
novelty, any manuscript, or any public release. None is authorized here.

## 7. Navigation

[README](README.md) (results index) · [idea ledger](docs/idea-ledger.md) ·
[task record](docs/frontier-tasks.yaml) · [frontier graph](docs/frontier-graph.yaml) ·
[core graph](docs/proof-graph.yaml) · [completion graph](docs/completion-proof-graph-2026-10-31.yaml) ·
[generator status](docs/generator-boundary-status-2026-11-01.md) ·
[completion audit](docs/completion-audit-2026-10-31.md) ·
[proof-search audit](docs/proof-search-audit-2026-11-01.md) ·
[source ledger](literature/SOURCES.md) · [formal repository](https://github.com/itpplasma/generalized-stafford-formal).
