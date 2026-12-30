# Generalized Stafford: live plan

Updated: 25 December 2026. Noncommutative ring theory. Private research on `main`. This file holds only
the current state and stays under 150 lines (`frontier.py check`). History is
in git. Results are one row each in the [idea ledger](docs/idea-ledger.md),
with details in their notes.

Workflow: [math-frontier](https://github.com/krystophny/prompts/blob/b814ceaf925f67a2a622876a43c83e5721239c98/skills/math-frontier/SKILL.md),
roles and repository split as in [AGENTS.md](AGENTS.md). Query memory with
`frontier.py ideas QUERY` or `frontier.py dup FILE`; do not read the ledger,
task record or archives whole. New ideas arrive in
[docs/idea-inbox.md](docs/idea-inbox.md). The paper and formal repositories
stay frozen until a whole-proof candidate here has passed its audit.

## 1. Goal ladder

All rings are nonzero, associative, unital, simple and right Noetherian unless
stated. Modules are right modules; finite means finitely generated; regular
means two-sided regular; dimension is right Gabriel--Rentschler dimension;
delta = Kdim(R/dR). Every product keeps its displayed order.

| Rung | Statement | Status |
| --- | --- | --- |
| **G0. Theorem A** | Infinite centre and finite integer delta give, at that d, for all a != 0 and B, some H,U,V with `1 = dU + (B+Ha)dV`. If Kdim R <= omega, every regular d qualifies; then every finite Goldie-torsion module is cyclic with prescribed affine source, and right ideals are at most two-generated | WRITTEN, model-reviewed; core and listed applications formalized, zero divisors allowed |
| **G1. Two generators** | Every right ideal of every simple right Noetherian ring is two-generated (the conjecture recorded by Caro--Levcovitz 2010) | OPEN |
| **G2. Universal Conjecture 3.4** | Every finite Goldie-torsion module over every simple right Noetherian ring is cyclic (Bellamy 2026, Conj. 3.4, lifted from A_n) | OPEN |
| **G3. Terminal claim S** | G0's identity with no centre or dimension hypothesis | OPEN |

G3 implies G2 (finite-generator merge, [proof ledger](docs/proof-ledger-generators-2026-11-01.md)).
There is a second route to G1. If each regular \(s\) admits
\(1=f_1sv_1+f_2sv_2\), then every right ideal has two generators,
with no other hypothesis on the centre or dimension.
[Two-term reduction](docs/lane-W32-G-ordinary-fullness.md)
G2 implies G1 in every simple right Noetherian ring (complement device,
[unmarked cyclicity](docs/unmarked-cyclicity-2026-11-01.md), audited, likely folklore).
G2 already holds in 'rank room' cells such as M_n(S) with n >= Kdim S, any
centre, and whenever the Goldie rank of R is at least Kdim R (UM-13); there G3
is as open as for tails of Goldie rank one. **A counterexample to G3 does not refute G1
or G2.** A counterexample to G2 refutes G3. Rungs G1--G3 are each groundbreaking
at universal scope; G0 is the publishable theorem now in hand.

Already answered at their own scopes (see [Bellamy consequences](docs/bellamy-consequences.md)):
[Stafford38](https://github.com/itpplasma/stafford38-formal) proves Stafford's
Conjecture 3.8 and torsion cyclicity for characteristic-zero Weyl algebras.
[Global Stafford](https://github.com/itpplasma/global-stafford-formal) proves
the same-divisor identity on smooth integral affine D(X), giving the ideal
bound of Björk's Problem 2.10. [Symplectic Stafford, Target A](https://github.com/itpplasma/symplectic-stafford-formal)
proves the affine identity for simple filtered algebras under its characteristic-zero,
commutative graded-domain and finite-dimension hypotheses, including the stated
simple quantizations in Bellamy's §7.1. Bellamy's printed Q7.3 top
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
E1 or E2, leaving the rest of the core verbatim. Applications with finite
delta verify that hypothesis in the applications table. For the Nagata ring T,
PR-64 replaces the initial dimension bound in (3). The same two-call step
then terminates for every nonzero d, including d = x with delta = omega.

## 3. Established scope

G0 (Theorem A) is written and formalized. The class results, applications
and obstructions are listed in the [README](README.md) and in
[docs/established-scope.md](docs/established-scope.md).

## 4. Frozen frontier packets

The packets P-S, P-C1, P-Dω and P-G2 are defined in
[docs/frontier-packets.md](docs/frontier-packets.md).

## 5. Next work

**Universal-only priority (user, 19 November 2026).** Complete G1--G3 with
full quantifiers; covered classes and restated gaps are not milestones.

| Universal target | Current mechanism | Exact obligation |
| --- | --- | --- |
| G1 directly | Ordinary two-term fullness (UM-14) | Compress a finite identity 1 = sum f_i d v_i to two terms for every regular d, using an actual exchange. Simplicity gives the finite sum; it does not give the compression. |
| G2 directly | Exclusion of the δ=1 normal form (`RC8-G2`): C = cR cyclic essential 1-critical anchor, simple top | Settled when rad C ≠ 0 (finite-top compression), when an endomorphism PID organises the places (UM-31 commutative, UM-33 noncommutative, UM-32 higher rank), and when a chart does (PR-26/PR-49). Open: a radical-zero anchor in a ring with neither structure (DI-131); the bad choices there form a thick set (DI-128). Obligation: an intrinsic source of structure for the places, or a ring without one. |
| G3 (E2, infinite centre) | Head-filtration descent (PR-157): the fixed-I theorem holds whenever jd(R/I) < omega, any Krull dimension ([RC17-V](docs/lane-RC17-V-head-filtration.md)) | Prove that the proper quotients of every omega-critical R/I have bounded jd, or build an omega-critical R/I with jd = omega and test G there (DI-141 gives the shape of a failure). |
| G3 and dimension-one G2 | Windows over F_{q^d} from non-central z (DI-111/113), annihilator chains (DI-120), type split (DI-116), pairwise subspaces (DI-117) | All counting routes end at the place count (DI-117/UM-22, RC11-L2); the chain route needs the rigidity lemma RL (DI-120). Large-parameter plus content detection (UM-27/28, DI-125) works but only in rings already covered by PR-83/138/139. |
| G2/G3 falsification | Chart-free test ring | R_H is exhausted as a falsifier: every catalogued test module is cyclic, every examined anchor is structured or simple, and UM-30 is unconditional ([RC14-P](docs/lane-RC14-P-extensions-by-P.md), [RC14-S](docs/lane-RC14-S-structured-places.md), DI-130). R_ι = B^ι[w^±;τ] (FA-44) has a twin-rigid radical-zero anchor, but (G) holds there because its transcendentals act as fresh coordinates. Next: a rigid anchor over a finitely generated field. W64-K0 (odd K_0-torsion) stays open. |

G1--G3 remain **OPEN**. State on 25 December: G2 holds in R_H as a whole-proof candidate
(UM-34, [RC14-G](docs/lane-RC14-G-rh-avoidance.md), audited with one repair, which passed an independent check; human review pending); no universal rung moved. The 12 December work closed the
R_H lane and reduced G2 at δ=1 to radical-zero anchors in rings without an
endomorphism PID or a chart (DI-131). R_ι (FA-44) is covered at its anchor by fresh-coordinate extraction. The two-term identity for G1 stops at infinitely many maximal submodules (DI-132, DI-133). Blind rounds RC16-A and RC16-B ([note](docs/lane-RC16-blind-rounds.md), seven packets, DI-134 to DI-137, FA-45, FA-46) moved no rung. Every positive packet stops at compressing a finite unimodular sum (RsR = R, RJ = R, a row of length 3) to one term. A counterexample needs stable range 3 and cannot draw its roots from a uniform annihilator. Blind rounds on these formulations are closed. RC17-E ([note](docs/lane-RC17-E-function-field-dichotomy.md)): a fixed height-2 point with infinite stabiliser forces Kdim >= 3 (FA-47), so every known module with algebraic E(C) lies at Kdim >= 3. Layered rank-one anchors have transcendental E unless a hyperbolic rank-2 layer has a finite-codimensional stable ideal (DI-138, wall W). A transcendental integral endomorphism gives a generator under the finiteness condition (R2) (DI-139), and power or Frobenius pencils fail (DI-140). RC18-H ([note](docs/lane-RC18-H-place-heights.md)): a height criterion gives (G) at the R_ι anchor (DI-142). At finite centre and Kdim ≤ 2, G2 reduces to Conjecture H plus the DI-139 inputs (DI-143), and Conjecture K (DI-144) would make H vacuous there. Kdim R_ι ≥ 3. At R_H, K is a statement on τ-difference-module lattices. In rank one it holds when N(u) is a point or u ∈ S_H has unit extreme coefficients, and it is equivalent to soc R_H/(w−u) ≠ 0 when E = F_p. Next: (R2) and the other DI-139 inputs, which every route needs. Stable range 2 at finite centre in Kdim 2 is not in the literature (Stafford gives 3, [sources](literature/SOURCES.md#stable-range-two-at-finite-centre-checked-25-december-2026)) and follows from the open compression of R/aR, so it is no independent route.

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
