# Generalized Stafford: live plan

Updated: 12 November 2026. Mode: **DISCOVER** (research only; paper and formal repository frozen).
Baseline: `6c63522b9903e5d331a71fbd12d053915d2fd1f7`. Private research; work on `main`.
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

The wave-by-wave plan is archived byte-for-byte as
[PLAN.history-through-2026-11-02-wave-appendices.md](PLAN.history-through-2026-11-02-wave-appendices.md);
the ladder rewrite as [PLAN.history-through-2026-11-01-ladder-rewrite.md](PLAN.history-through-2026-11-01-ladder-rewrite.md). Older archives and dated
audits are evidence, not alternative plans. The pre-sync consolidated snapshot
is also archived byte-for-byte as
[PLAN.history-through-2026-11-02-git-sync.md](PLAN.history-through-2026-11-02-git-sync.md)
(blob `c77a72f90bd82b962f392d4b7e03e5473c1e4392`). This synchronization retains concurrent results and
the independent finite-T producer from `79c2340`; universal G1--G3 remain open.

The plan before the invariant-ideal integration is preserved verbatim in
[PLAN.history-through-2026-11-02-invariant-ideals.md](PLAN.history-through-2026-11-02-invariant-ideals.md).
The plan before the polynomial-residue integration is preserved in
[PLAN.history-through-2026-11-02-polynomial-residues.md](PLAN.history-through-2026-11-02-polynomial-residues.md).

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
centre, and whenever the Goldie rank of R is at least Kdim R (UM-13); there G3
is as open as for tails of Goldie rank one. **A counterexample to G3 does not refute G1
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

All rows below are written proofs with independent model proof-audits (PASS or
applied REPAIR) unless marked; ledger ids in parentheses; no human review,
novelty or priority is claimed.

| Area | Result | Evidence |
| --- | --- | --- |
| **G0 core (Lean)** | Theorem A', Theorem A, Corollary B (Kdim R <= omega), C.1, C.2 for simple right Noetherian rings with regular anchors, zero divisors allowed, plus Goldie's theorem; Palomar-ready formal repository at `f0eb5a8` (verified Lean sources `2feca23`): Mathlib-only challenge for A', A, B, C.1-C.3 (14 theorems) proved, statement audit PASS ([audit](docs/lane-palomar-statement-audit.md)), local Palomar comparator replay PASS; Goldie theory and Goldie rank in AlgebraicAnalysis (dd37590); old development on branch `archive/pre-palomar-2026-11-02` | [core theorem](docs/core-theorem.md); formal repo |
| G0 written | Canonical core note (all scopes PASS); two-generated right ideals without domain hypothesis; applications table (Weyl, D(X), quantizations, U(g) quotients, S_lambda) | [core theorem](docs/core-theorem.md) |
| Generator bounds | Infinite centre: torsion modules of dim < omega·k are k-generated; Kdim R <= omega·k gives (k+1)-generated right ideals (UM-9); G2 => G1 in prime rings (UM-2); rank room (UM-4, UM-10) | [W3-D](docs/lane-W3-D-two-slot-absorption.md), [unmarked](docs/unmarked-cyclicity-2026-11-01.md) |
| Transfinite (infinite centre) | One descent step at every ordinal; k slots below omega·k; bilateral merge, colon transversality, stratified reduction (DI-20..31); Kdim R = sup_c(Kdim R/cR + 1) (DI-35); testbed T outside finite-stage transfer (FA-15) with S at its omega-anchor via one-anchor localization transfer (PR-33) and noncentral Euler windows (PR-38) | [transfinite descent](docs/transfinite-descent-2026-11-01.md), [bilateral merge](docs/bilateral-merge-2026-11-01.md), [colon transversality](docs/colon-transversality-2026-11-01.md), [W4-C](docs/lane-W4-C-transfinite-testbed.md), [W5-T](docs/lane-W5-T-transfinite-testbed.md), [W6-T](docs/lane-W6-T-localization-transfer.md), [W8-T](docs/lane-W8-T-euler-window.md) |
| Finite centre: interface | S at delta = 1 equals one step FS; reduction to 1-critical subquotients; base change and Galois descent equal S (CF-21..35) | [interface](docs/finite-centre-interface-2026-11-01.md), [L1b](docs/lane-L1b-fs-delta1.md), [W4-B](docs/lane-W4-B-galois-descent.md) |
| Finite centre: testbed R_P | Class-N ring, centre F_p, Kdim <= 4, outside Theorem A and the field/division crossed-product producers, and outside the semilocal producer at the anchors checked (w+1; u+1 for p = 2) (FA-12). S proved at: chart-filtered anchors (PR-26), w-anchors (PR-27), non-horizontal segments (PR-28), all horizontal anchors (PR-30..32), class 𝒮 incl. 1+w+z (PR-34, PR-41), end-dominant unit-end anchors of any w-length (PR-36), unit-square anchors via isogeny (PR-37), one-unit-end dominance (PR-39, PR-40), every unit-end anchor of w-length one (PR-42), the former discriminating instance w^2 + w(u1-3-z) + 1 + z of w-length two, every p, whose chart module is uniserial of length two (PR-59), and the anchor w - 1 + (1 - u1) z of the class of CF-46, every p and every hyperbolic P, whose chart-C1 module is simple (PR-60) | lane notes `docs/lane-W3-A-*` .. `docs/lane-W9-R1-*`, [W21-C](docs/lane-W21-C-cf42-quotients.md) |
| Finite centre: independent finite-T producer | Every R_P-module finitely generated over T has prescribed affine cyclicity; integral S at every regular anchor with finite-T quotient, all nonzero a and all B. Includes w-1 and unit extreme coefficients in T, e.g. w^2+(u1+u2+z)w+1 (PR-49). Exact delta(w-1)=1 is separate structural evidence (FA-16) | [difference source](docs/lane-L4c-difference-generic-source.md), [critical anchor](docs/lane-L4b-rp-critical-anchor.md); independent component and integration audits PASS |
| Finite centre: group-algebra anchors | For every nonzero non-unit d in F_p[z^±,w^±], every p, S holds (reducible d by factorization and extension closure, [W20-G2](docs/lane-W20-G2-reducible.md)). For irreducible d of positive w-length: after inverting C every submodule of R/dR is b (x) Frac(C) for an ideal b of O = F_p[z^±,w^±]/(d); R/dR is 1-critical; S holds, by Theorem E with Lambda = O and independently by the window theorem (PR-57). Named anchor (1+z)(w^2+1)+w, with no other verified producer. The descent fails at horizontal anchors (CF-52) | [group-algebra anchors](docs/lane-W20-G-group-algebra-anchors.md); two independent proof-audits, repairs applied |
| Crossed products | Centrally finite division crossed products D*G, any centre | [division mixing](docs/centrally-finite-division-mixing-2026-11-01.md) |
| Wave 12 (new paradigms) | Window presentations need 1 in [R,R], so trace rings admit none (DI-44, DI-45); End_T(T/dT) = Q[theta'] at x + theta'/(z_1-1) with a one-way reduction to one Euler/Fuchs anchor (FA-15); genericity/closedness of generators in Mt fails (SJ-13, SJ-14, SJ-16); W-local Neumann criterion, sharp over F_q (SJ-15, CF-43); CF-42 instance unconditional, Hom(K_0, N0) = 0 (CF-44). No new S cell, no counterexample | [W12-A](docs/lane-W12-A-weyl-presentation.md), [W12-B](docs/lane-W12-B-generic-Mt.md), [W12-C](docs/lane-W12-C-designed-counterexample.md) |
| Wave 13 (finite centre and limit levels) | Natural pencil: infinite centre replaceable by infinite category-centre Schur characters (CF-45, conditional; collapses to F_p at R_P w-1); limit levels: avoidance form (DI-47), finite tests cannot force the bound (DI-48), graded counting criterion sharp at the top level (DI-49), tail-local least level (DI-50), endomorphism pencils at the T anchor (FA-17). E1, E2 not removed; no counterexample | [W13-E1](docs/lane-W13-E1-natural-pencil.md), [W13-E2](docs/lane-W13-E2-limit-compactness.md) |
| Invariant ideals in T | For d=x+r(z_1)theta'+s(z_1), r nonzero and r,s rational regular at zero, the entire submodule lattice of T/dT is Q[theta']'s ideal lattice; the quotient is 1-critical and S holds at every such anchor (PR-50). This corrects the former omega-critical reading at x+theta'/(z_1-1). The polynomial monic-element criterion is now produced in every positive degree by PR-52 (DI-51) | [W15-T](docs/lane-W15-T-invariant-ideals.md), independent proof-audit PASS |
| Positive-degree residues in T | Every d=x+beta, beta in C[theta';eta] of positive theta'-degree with arbitrary coefficient variables, has finite integer quotient dimension and satisfies S for every nonzero tail and offset. Degree >=2 uses one fixed coefficient localization (PR-53); degree one uses a uniform bound on the exceptional coefficient blocks (PR-54). For beta with coefficients rational in z_1 and regular at zero, the full submodule lattice is Q[theta']'s ideal lattice and the dimension is exactly one, in every positive degree (PR-52) | [fixed localization](docs/lane-W17-T-fixed-localization.md), [linear coefficients](docs/lane-W17-T-linear-coefficients.md), [polynomial classification](docs/lane-W17-T-polynomial-residues.md); component proof-audits PASS |
| Theta'-monic anchors in T | Every T0-module finitely generated over C0[x;epsilon] (C0 = Q[z_1]_(z_1) C'', C'' the tail Nagata ring) is torsion-free over the eta-simple ring C'' and has Kdim <= 1; so every d monic in theta' with such coefficients, in every x-degree, has Kdim(T/dT) <= 1 and satisfies S; Kdim(T/(x^2+theta')T) = 1 (PR-55). With leading theta'-coefficient c in C0 \\ 0 instead of 1, Kdim(T/dT) <= Kdim(C/cC)+4 and S, e.g. x^2 + z_2 theta' ([W18-T5](docs/lane-W18-T5-b-leading.md)) | [b-monic anchors](docs/lane-W18-T-b-monic.md); proof-audit REPAIR applied |
| Theta'-free anchors in T | For d in C[x;epsilon] of positive x-degree with unit leading coefficient, Kdim(T/dT) >= omega: epsilon-stable coefficient ideals embed in the submodule lattice (FA-18). Every x+gamma is outside Theorem A | [theta'-free anchors](docs/lane-W18-T2-b-free.md); proof-audit REPAIR (wording) applied |
| Shifted x in T | S and fixed-I at x + sum beta_i g_i(z_1) for all beta_i in C_b and g_i in Q[z_1]_(z_1), and at closed shifts x+gamma_0+gamma (eta(gamma) in epsilon(C)) of known cases, at Kdim >= omega, via automorphisms of T and the W9-T window without (H_res) (PR-58, supersedes PR-56) | [closed shifts](docs/lane-W18-T4-closed-shifts.md); proof-audit REPAIR applied |
| Wave 21 (rank of the tail; a covering model) | Tails of Goldie rank >= k: fixed-ideal theorem for Kdim R/I < omega·k (infinite centre) and for rank >= n+1, Kdim <= n (any centre); G2, G1 and S for regular a when the Goldie rank is at least Kdim R (UM-13); nothing in a domain. A non-simple, non-Noetherian Ore domain with a 1-critical module, scalar F_p places and a full tail where the analogue of C fails while the dimension-one lemmas hold for full tails (BD-20); a simple right Noetherian subring containing that tail would refute G3 (FA-19, none known). Offset freedom reduced to an exact criterion (DI-52); scalar-place criterion for C' (CF-53); one-sided avoidance abandoned (CF-54). A ladder of statements implied by the open claim at a 1-critical module, down to Winf (the zero-divisors on N lie in no maximal right ideal), every rung open and each automatic in the catalogue rings (EQ-12, SJ-17). A first-moment window criterion, whose existence form is C itself; exact at R_P, w - 1, with positive generator density for windows of width >= 2 (SJ-18). No universal proof, no counterexample | [W21-B](docs/lane-W21-B-offset-freedom.md), [W21-D](docs/lane-W21-D-independence.md), [W21-E](docs/lane-W21-E-window-sieve.md), [W21-F](docs/lane-W21-F-weakest-toy.md); independent proof-audits, repairs applied |
| Wave 23 (structure versus randomness in Cell F) | C(N, t) holds iff N is cyclic over the idealizer P_t of tR; over P_t every failure would be a 2-generated, locally cyclic, finite-type, non-cyclic module, a global obstruction (EQ-13). Window covers by pencils of places exist iff N has a quotient S^2 and carry no information about C (SJ-23). At R_P, w - 1, windows built from the module action of z meet finitely many places with density of generators tending to 1; the Euler product and exact covers occur only along the quotient-category endomorphisms, so the endomorphism-free regime must be stated with End_Q (SJ-24). Bounded colength never occurs, finite D_N = End_Q(N) occurs with C true, and the quotient pencil adds nothing to CF-22 (CF-55); rigid testbed R' = T[w^±; alpha'] with D_X' = F_p where C holds (FA-20). No universal proof, no counterexample | [W23-A](docs/lane-W23-A-inverse-theorem.md), [W23-B](docs/lane-W23-B-endomorphism-free-windows.md), [W23-C](docs/lane-W23-C-function-field-dichotomy.md); independent proof-audits, repairs applied |
| Recorded, not yet audited (waves 23-24) | W23-D: conditional closed-point sieve for generator densities. W23-F: no counterexample; a polycyclic-by-finite field crossed product with a Frobenius element and infinite kernel is not simple (Theorem 2.1). W23-G: diagonal choice and compactness do not bound residual minima at limit levels. W24-A: every orbit identity is of Frobenius type; G on modules finite over K*H in simple field crossed products with infinite cyclic image. W24-D: G3 in simple right Noetherian D*G, D finite over its centre, with finite kernel on the centre. W24-E: S at every x+gamma in T with two poles of unit difference, including x + z_3/(z_1-z_2) + z_5/(z_1-z_4). Parts of W24-A and W24-D are conditional on W23-F Theorem 2.1. None of these enters the ledger before its audit | [W23-D](docs/lane-W23-D-closed-point-sieve.md), [W23-F](docs/lane-W23-F-falsifier.md), [W23-G](docs/lane-W23-G-limit-compactness.md), [W24-A](docs/lane-W24-A-difference-generic.md), [W24-D](docs/lane-W24-D-finite-kernel.md), [W24-E](docs/lane-W24-E-two-poles.md); skeptic checks only (W23), self-audit only (W24) |
| Method obstructions | Bounded central pencils, linear/norm/Galois descent, additive invariants, numerical states, (Alg), uncountable counting, base change, merges, finite-length routes in R_P | [idea ledger](docs/idea-ledger.md), Part B |
| Sharp boundaries | Prime instead of simple; singular d; a = 0; infinite generation; rank-one cancellation | [structural boundaries](docs/sharp-affine-structural-boundary-2026-10-31.md) |
| Manuscript | The paper lives in `generalized-stafford-paper` (formal freeze e633219; reviewed draft); the earlier writer draft is deleted, see git history at 540bc57 | [paper repository](https://github.com/itpplasma/generalized-stafford-paper) |

**Formalization decision (approved by Chris, 1 November 2026).** The Theorem A
core is `formalize: required` (route stable); its Lean port, including Goldie's
theorem and zero divisors, is merged in the formal repository.

## 4. Frozen frontier packets

**P-S (terminal).** TERMINAL CLAIM: G3. FIRST GAP C: for proper right I containing
a regular element with R/I critical and every t != 0, some H has I + HtR = R
(equivalent to G3, not a premise). FALSIFIER: R, I, t with I + HtR proper for
every H. FORBIDDEN INFERENCES: [ledger Part D](docs/idea-ledger.md#part-d-forbidden-inferences).

**P-C1 (finite centre).** General first gap: G on 1-critical cyclic subquotients of
R/dR with zero socle and infinite heads (CF-26). The independent producer PR-49
covers every finite-T anchor of R_P; in particular, ends that are units in T
qualify without a generic-fibre or seed condition. Tails of Goldie rank >= 2 are
settled in this cell (UM-13), so the cell concerns rank-one tails, in particular
every tail of a domain. A proof cannot use the dimension-one lemmas for full
tails alone (BD-20). The remaining R_P candidates
below must lie outside that finite-T scope. In the testbed R_P the open anchors
are only: unit ends of w-length >= 2 whose generic fibre is irreducible with infinite
length and no seeds ([W10-R1](docs/lane-W10-R1-rank-s.md), audited; reducible fibres
reduce to shorter anchors including (R2b), PR-47), (R2a) one unit end without dominance or
with non-monomial initial form, and (R2b) both w-ends non-units outside the
orbit-ideal class ([W10-R2](docs/lane-W10-R2-residues.md), audited: goodness reduction PR-44,
orbit ideals PR-45, w-length-one partners excluded for (R2a), CF-41). The
former discriminating instance w^2 + w(u1-3-z) + 1 + z is settled: its chart
module has length two for every p (PR-59). The three classes above keep their
other members. In the class of w + t anchors of CF-46 the named anchor
w - 1 + (1 - u1) z is settled (PR-60); its other named member w + t',
whose chart-C1 module has a one-dimensional quotient, is settled by peeling
(length two, PR-61). On the whole class a resonance test settles S
outside a resonant sub-class U_res and on an infinite family inside it
(PR-62); the rest of U_res is open. Equivalently, C(N, t) says that N is
cyclic over the idealizer P_t of tR, over which N is always 2-generated and
locally cyclic (EQ-13). The endomorphism-free regime is the one with
quotient-category endomorphism ring D_N = End_Q(N) finite (SJ-24, CF-55); there
the first gap is C at cyclic 1-critical twin-rigid modules (every Hom(xR, N) is
Z(R)), with calibration testbed FA-20, where C holds.

**P-Dω (transfinite, infinite centre).** First gap: colon transversality with the
corrected quantifier (DI-27): for gamma-critical R/I and every source with residual
e >= 0, a good second source whose induced top-stratum endomorphism has small
cokernel for infinitely many lambda. Dynamic cancellation alone does not
retain the old bilateral closure, even in a 2-critical module (DI-43,
[exact cycle](docs/lane-L2d-dynamic-merge.md)); a successful third correction
exists in the same fibre. Testbed status: S proved at (T, x) and at the
Euler anchors x + beta/(z_1 - gamma) and at every rational Fuchsian anchor including
d_2 ([regular window](docs/lane-W9-T-regular-window.md), audited, PR-48).
The noncentral linear family x+r(z_1)theta'+s(z_1), for nonzero r and r,s
rational regular at zero, is now covered by PR-50: its quotient has dimension
one, including x+theta'/(z_1-1). PR-52 extends that exact classification
to all positive polynomial degrees with rational z_1 coefficients regular
at zero. PR-53/54 prove finite quotient dimension for every x+beta with
beta in C[theta';eta] of positive degree, including arbitrary coefficient
variables. PR-55 proves Kdim <= 1 for every anchor monic in theta' with
coefficients in C0[x;epsilon], including x^2+theta'. Conversely every
theta'-free anchor with unit leading x-coefficient, including every x+gamma,
has Kdim >= omega (FA-18), so Theorem A cannot reach it. Nevertheless S
holds at every x + sum beta_i g_i(z_1) with beta_i in C_b and g_i in
Q[z_1]_(z_1), and at closed shifts of known cases (PR-58): automorphisms of
T shift x by gamma whenever eta(gamma) is a z_1-derivative. The remaining
testbed targets are x+gamma with several tail-dependent poles and anchors
whose theta'-leading coefficient lies outside C0 or involves x. Pending
audit, W24-E settles two poles with unit difference, including
x + z_3/(z_1-z_2) + z_5/(z_1-z_4), by Möbius changes of slice; the next
target is four or more poles with nonconstant cross-ratio, for example
x + z_3/(z_1-z_2) + z_5/(z_1-z_4) + z_8/(z_1-z_7), and colliding poles. Neither E2 nor
the universal colon-transversality gap has been removed. Tails of Goldie rank
>= k are settled below omega·k (UM-13); at a rank-one tail a failure of C at an
omega-critical module forces every nonzero submodule to have zero radical, and
the exact missing statement is a submodule fixed before the source (DI-52).

**P-G2 (unmarked).** G2 iff R/dR ⊕ R/J cyclic for regular d, critical R/J; exact
gaps (O1) finite centre with 2-critical K and (O2) infinite centre with
dim K >= omega·2, the same crux as P-C1 and P-Dω. R_P-modules finite over T
are covered independently by PR-49, without resolving universal G2. G2 and G1
hold when the Goldie rank is at least Kdim R (finite, any centre) or at least k
with Kdim R <= omega·k (infinite centre) (UM-13).

## 5. Next work

| Lane | Mode | Target |
| --- | --- | --- |
| Paper, formal | FROZEN | Chris, 10 November 2026: the paper and the formal repository stay pinned at their current freezes until new research results exist; no paper or formal development until then |
| Unit-end anchors of w-length >= 2 | DISCOVER | The CF-42 instance is settled (PR-59). Apply the same test (K-form at infinity, and at 0 where needed, plus the coefficient recursion) to the remaining unit-end anchors of w-length >= 2 with irreducible generic fibre, and find one whose chart module has infinite length |
| Covering-model falsifier | FALSIFY | FA-19 is impossible over the algebraic closure of F_p (BD-21); it remains only for transcendental coefficients, where a candidate must not be finitely generated. Low priority unless a construction of a simple subring of K[u^±; Frobenius] containing u - 1 with no subfield beyond F_p appears |
| Bottom rung | DISCOVER | Winf at a cyclic 1-critical module (EQ-12). A failure at m means no product of elements outside m kills a nonzero element of N, forces unbounded multiplicities of R/m in the tops of cyclic submodules, and makes every annihilator maximal among right ideals avoiding those products (SJ-19); bounded tops cannot give the contradiction (SJ-20). The one-sided prime ideal principle adds nothing (SJ-21); a simple non-division subring with a simple submodule in N gives the rung (SJ-22). Next: in prime characteristic with finite centre, decide whether every 1-critical Goldie-torsion R/I has a simple non-Artinian subring A with A/(I ∩ A) of finite length, or find a ring where it fails |
| Resonant sub-class U_res | DISCOVER | Finite length of the chart-C1 module on U_res (PR-62): bound the tau-periodic part of the initial forms along a peeling chain, possibly by an asymptotic contraction lemma plus exact certificates for short chains; or find an anchor of U with infinite length |
| Lang descent at finite endomorphism rings | DISCOVER | Compute the window groups (CF-32) at a 1-critical module whose endomorphism ring is F_p (CF-16 testbed, or a 1-critical subquotient at the CF-42 instance, End = F_p by CF-51): an open orbit meeting the geometric generators gives the generator over F_q by Lang's theorem |
| Window count without endomorphisms | FALSIFY | First moment (SJ-18) and Lang window descent (CF-32) on windows of a 1-critical module with End_Q = F_p (SJ-24): first on the rigid testbed FA-20, where C is known, then on the maximal submodules of R/dR at the CF-42 instance that meet right windows |
| Idealizer class | DISCOVER | An invariant of P_t-modules, analogous to an ideal class, whose vanishing is the cyclicity of R/I over P_t (EQ-13); test it on the model of BD-20 (where it must be nonzero) and on FA-20 (where it must vanish) |
| Twin-rigid modules | DISCOVER | C at cyclic 1-critical twin-rigid modules (CF-55 first gap), using an input that twin-rigidity supplies and the model of BD-20 lacks; calibrate at FA-20 |
| Audit queue | REVIEW | Waves 23-24 are recorded but not integrated. Audit first W23-F Theorem 2.1 (W23-F-R), on which W24-A Theorem 3.1(ii) and W24-D Corollary 5.2 depend; then W24-D-R, W24-E-R, W24-A-R, W23-D-R, W23-G-R; integrate the surviving rows in one commit |
| Crossed-product falsifier | FALSIFY | Pending W23-F-R and W24-D-R, the only polycyclic-by-finite field crossed products that can still hold a counterexample have infinite kernel and no Frobenius element (class N, e.g. R_P); search there, through the candidate filter |
| Multiplicative input | DISCOVER | An argument at a scalar-place 1-critical module that uses an input BD-20 does not cover (a non-full difference of tails, or ACC on right ideals of the ring), for instance a multiplicative covering lemma for the products Ra (CF-54) |
| W18-T next | DISCOVER | Two poles with unit difference are settled pending audit (W24-E). Next: a window for one moving pole added to a rational Fuchsian anchor (four or more poles with nonconstant cross-ratio), colliding poles; anchors with theta'-leading coefficient outside C0 or involving x |
| W20-G next | DISCOVER | Group-algebra anchors are settled (PR-57) by a descent theorem. Next: anchors in the centralizer K[z^±][w^±;sigma] of z with coefficients outside F_p (O replaced by a K-form), and reducible d in F_p[z^±,w^±]; separately, whether the descent method reaches the CF-42 instance, which is not centralized by z |
| Trace construction | DISCOVER | A simple Noetherian trace ring with Kdim >= omega+1 (DI-46), tested against all existing producers |
| Optional | DISCOVER | Residues of R_P (Riccati irreducibility, rate-mismatch finite length, rank-r orbit ideals); a transfinite testbed escaping all declared producers |

Candidate filter for falsification: prove simplicity, right Noetherianity,
regularity and the target cell first; rings covered by any audited producer are
controls. Quantum tori and twisted group algebras over finite fields are never
simple; skew polynomial rings over division rings are covered (FA-13).
Pending audit (W24-D-R, W23-F-R), simple right Noetherian crossed products
of a centrally finite division ring with finite kernel on the centre are
controls as well.

**Assessment (12 November 2026).** Waves 20-24 settled special classes and
testbed anchors and closed routes, but neither hypothesis E1 or E2 of Theorem A
nor the general first gaps of P-C1 (C at 1-critical modules over a finite
centre) and P-Dω (colon transversality at limit levels) has moved. Further
testbed anchors are calibration, not progress on G1-G3; after the audit queue,
lanes should target those general gaps directly or the crossed-product
falsifier.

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
novelty or any public release; neither is authorized. **Manuscript authorized
(Chris, 2 November 2026):** the paper for Theorem A in `generalized-stafford-paper`,
scoped to the formalized results (core, Corollaries B and C, applications)
plus a short open-problems section on G1--G3, E1 and E2; the
extensions draft (beyond omega, the finite-centre testbed R_P) stays out. Steps:
formal freeze, prior-art and citation audit, statement map, writing, blind
audits, human review (rewrite inputs now in the paper repository, `docs/rewrite-inputs.md`).

## 7. Navigation

[README](README.md) (results index) · [idea ledger](docs/idea-ledger.md) ·
[task record](docs/frontier-tasks.yaml) · [frontier graph](docs/frontier-graph.yaml) ·
[core graph](docs/proof-graph.yaml) · [completion graph](docs/completion-proof-graph-2026-10-31.yaml) ·
[generator status](docs/generator-boundary-status-2026-11-01.md) ·
[completion audit](docs/completion-audit-2026-10-31.md) ·
[proof-search audit](docs/proof-search-audit-2026-11-01.md) ·
[source ledger](literature/SOURCES.md) · [formal repository](https://github.com/itpplasma/generalized-stafford-formal).
