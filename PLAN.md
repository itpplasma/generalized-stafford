# Generalized Stafford: live plan

Updated: 12 December 2026. Mode: **INTEGRATE** (research only; paper and formal repository frozen).
Baseline: `61d3d2d8da953ee604ccdc71d81807ba70b6e700` (actual GitHub main synchronized before RC6). Private research; work on `main`.
Workflow: [math-frontier](https://github.com/krystophny/prompts/blob/ca737262a0da1e6ce610e56565061ca5171d4291/skills/math-frontier/SKILL.md)
and [proof-audit](https://github.com/krystophny/prompts/blob/ca737262a0da1e6ce610e56565061ca5171d4291/skills/proof-audit/SKILL.md),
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

The plan before the all-operator Nagata theorem is preserved in
[the 12 November snapshot](PLAN.history-through-2026-11-17-nagata-operators.md).

The plan before the coefficient-shift results is preserved in the
[17 November snapshot](PLAN.history-through-2026-11-17-coefficient-shifts.md).

The plan before simultaneous field-chart selection is preserved in the
[coefficient-denominator snapshot](PLAN.history-through-2026-11-17-field-chart.md).

The plan before the all-operator theorem for the finite-centre ring is preserved in the
[17 November snapshot](PLAN.history-through-2026-11-17-rp-operators.md).

The [plan before the multiplier bounds](PLAN.history-through-2026-11-18-coefficient-windows.md) contains the two all-operator theorems.
The [plan before separation of common simple quotients](PLAN.history-through-2026-11-18-common-quotients.md) contains the sharp finite multiplier bound.
The [plan before the trace-domain theorems](PLAN.history-through-2026-11-18-trace-domains.md) records the earlier Frobenius coefficient obstruction.
The [plan before division-ring coefficient selection](PLAN.history-through-2026-11-18-division-coefficients.md) records the critical-quotient kernel obstruction.
The [plan before the rank-one reduction](PLAN.history-through-2026-11-18-rank-one-domain.md) records the sharp order bound for right factors.
The [plan before the three-term examples](PLAN.history-through-2026-11-18-amplified-fullness.md) records the one-element reduction and its generator consequence.
The [plan before the Laurent theorem](PLAN.history-through-2026-11-18-laurent-generation.md) records the obstruction from simple Noetherian quotients.

The [plan before the strong grading theorem](PLAN.history-through-2026-11-18-strong-grading.md) records the skew Laurent result and the reduction of finite lists.

The [plan before the division-ring tests](PLAN.history-through-2026-11-18-division-specializations.md) records the strong grading theorem and the domain with four units.

The [plan before the simple Ore example](PLAN.history-through-2026-11-18-simple-ore-domain.md) records the division-ring tests for the earlier ultraproduct.

The [plan before the source obstructions](PLAN.history-through-2026-11-18-source-obstructions.md) records the locally finite regular-tail theorem and the simple Ore example.

The [plan before the fixed-tail theorem](PLAN.history-through-2026-11-18-singular-ranks.md) records the scalar-multiplier obstruction.

The [plan before finite central selection](PLAN.history-through-2026-11-18-finite-central-selection.md) preserves the concurrent fixed-tail, singular-constant and finite-extension results.

The [plan before the finite coefficient construction](PLAN.history-through-2026-11-18-invariant-subrings.md) records the finite-central selection theorem and Stafford recovery.

The [plan before the one-multiplier test](PLAN.history-through-2026-11-18-multiplier-powers.md) records the first uniform prescribed-column obstruction.

The [plan before the Ore denominator test](PLAN.history-through-2026-11-18-ore-denominators.md) records the three-power example and its scalar rank estimates.

The [plan before the generic-divisor coefficient bound](PLAN.history-through-2026-11-18-generic-divisor.md) records the first-order kernel and Ore denominator tests.

The [plan before the generalized Weyl algebra and order transfer theorems](PLAN.history-through-2026-11-18-generalized-weyl.md) records the generic-divisor coefficient tests.

The [plan before common Weyl directions and generic-input tests](PLAN.history-through-2026-11-18-weyl-directions.md) records the generalized Weyl and order transfer theorems.

The [plan before the coefficient contact theorem](PLAN.history-through-2026-11-18-coefficient-contact.md) records the generic-input criterion.

The [plan before the finite-length tensor theorem](PLAN.history-through-2026-11-18-tensor-tails.md) records the coefficient and vector-field criteria.

The [plan before the mixed differential divisors](PLAN.history-through-2026-11-18-mixed-divisors.md) records the finite-length tensor theorem.

The [plan before the differential Euler theorem](PLAN.history-through-2026-11-18-euler-slice.md) records the one-parameter Weyl residue argument.

The [plan before the transverse-degree estimate](PLAN.history-through-2026-11-18-triangular-weyl.md) records the differential Euler theorem.

The [plan before the ordinary-point estimate](PLAN.history-through-2026-11-18-ordinary-point.md) records the triangular divisor theorem and its Hermite degree obstruction.

The [plan before the double-derivation theorem](PLAN.history-through-2026-11-18-double-derivation.md) records the ordinary-point multiplicity criterion.

The [plan before the singular-tail theorem](PLAN.history-through-2026-11-18-goldie-double-derivation.md) records the right Ore domain result.

The [plan before the translated centralizer test](PLAN.history-through-2026-11-18-centralizer-translates.md) records the right Goldie double-derivation theorem.

The [plan before rational double derivations](PLAN.history-through-2026-11-18-rational-derivations.md) records the translated centralizer obstruction.

The [plan before relative coefficient division rings](PLAN.history-through-2026-11-18-relative-coefficients.md) records the rational double-derivation criteria.

The [plan before the two-direction theorem](PLAN.history-through-2026-11-18-two-laurent-directions.md) records the relative division-coefficient results.

The [plan before the coefficient surface theorem](PLAN.history-through-2026-11-18-stabilizer-slopes.md) records the two-direction curve theorem.

The [plan before the three-dimensional example](PLAN.history-through-2026-11-18-coefficient-surfaces.md) records the general coefficient surface theorem.

The [plan before the arbitrary-rank coefficient theorem](PLAN.history-through-2026-11-18-threefold-returns.md) records the three-dimensional return examples.

The [plan before the critical recovery tests](PLAN.history-through-2026-11-18-recovery-tests.md) preserves the concurrent homogeneous-divisor and transverse-rank results.

The [plan before the abelian grading theorem](PLAN.history-through-2026-11-18-coefficient-rank.md) records the critical recovery and projective fullness results.

The [plan before the maximal-idealizer test](PLAN.history-through-2026-11-18-maximal-idealizer.md) preserves the concurrent all-divisor abelian-grading theorem.

The [plan before the full-fibre and full-idealizer obstructions](PLAN.history-through-2026-11-18-fixed-retention.md) preserves the concurrent abelian-grading theorem and the maximal-idealizer and one-sided positive tests.

The [plan before the projective-multiple theorem and independent Ore-domain audits](PLAN.history-through-2026-11-18-projective-multiples-audit.md) preserves the concurrent W64 chart-patching result and active tasks.

The [latest concurrent plan](PLAN.history-through-2026-11-18-chart-concurrency.md) preserves the minimal-colength criterion, finite-centre chart examples and their next tasks before this audit integration.

The [subsequent colength-refinement plan](PLAN.history-through-2026-11-18-colength-concurrency.md) preserves the exact formula and the next W64-F3 task before final integration.

The [concurrent vanishing-route plan](PLAN.history-through-2026-11-18-vanishing-concurrency.md) preserves its monic-input scope, obstructions and W64-X2 task before final integration.

The [plan before the reviewed source and four-chart results](PLAN.history-through-2026-11-18-rc4-sources-and-charts.md) preserves the incoming main plan byte-for-byte. RC4 proves the full affine identity for the exact two-copy ring and adds an abstract source theorem, while universal G1--G3 remain open.

The [plan before the universal counterexample reduction](PLAN.history-through-2026-11-19-universal-reduction.md) preserves the incoming main plan byte-for-byte. The user directed all new work to universal G1--G3 on 19 November; further special-case endpoints are not active tasks.

## 22 November: arithmetic transfer requested by the user

The user requested a fresh on-paper investigation of Stafford applications to
DC2 and HC4, with the results committed to their appropriate repositories.
This scoped application wave leaves universal G1--G3 OPEN and does not restart
the retired special-class search. The incoming dashboard is preserved
[byte-for-byte](PLAN.history-through-2026-11-22-arithmetic-transfer.md).

[The arithmetic transfer theorem](docs/lane-20261122-arithmetic-transfer.md)
extends the fixed finite direction menu of PR-96. For fixed Weyl rank `n`,
input bound `D`, list length `s` and exponent `N >= 8nD`, a halting exact
algorithm produces a cofactor bound `E` and a nonzero integer `M`. The same
integral menu works over every characteristic-zero field and every field of
characteristic `p` not dividing `M`, uniformly in all input coefficients.
The affine same-divisor form uses `N >= 16nD`. No numerical `E,M` or practical
runtime is claimed. This is PR-154, with an
[independent paper proof-audit](docs/review-20261122-arithmetic-transfer.md).

The same packet proves DI-99: every odd prime `p <= N` must be exceptional
for this pure-power menu, already at `d=t=x_1,f=0`; unrestricted multipliers
also fail at the central degree-`p` anchor `x_1^p`. Thus fixed-degree transfer
cannot be applied without further argument to parameters growing with `p`.
The certificates are internal Weyl identities. They do not bound an ambient
inverse, generate an ambient chart, or bound an arithmetic-support invariant.
No DC2/JC2 or universal G1--G3 endpoint is promoted.

## 22 November follow-through: fixed certificates do not bound modules

The follow-through requested by the user proves a decisive obstruction to the
direct arithmetic-support shortcut. The incoming dashboard is preserved
[byte-for-byte](PLAN.history-through-2026-11-22-bw-obstruction.md).

[The fixed-anchor theorem](docs/lane-20261122-fixed-anchor-bw.md), with
[scoped model proof-audits](docs/review-20261122-fixed-anchor-bw.md), constructs
two-generated, stably free rank-one projective generators
\(I_p=A_1(\mathbb F_p)y^p+A_1(\mathbb F_p)(yx)\) with
\(\nu(I_p)=p-1\). The anchor \(d=yx\), the identity
\(1=d(1-xy)+xdy\), and the generator splitting are fixed across primes.
For every fixed exponent \(N\), explicit fixed cofactors of degrees at most
\(2N,N\) work for all \(p>N\). The same degree-bound obstruction also holds
in characteristic zero.

For every \(D<p\), the entire degree-\(D\) window of \(I_p\) equals the
window of the principal ideal \(Ad\). The first extra generator has degree
exactly \(p\) in this embedding. Thus the restricted ultraproduct in bounded
ambient Bernstein degree is the free ideal \(A_1(K)d\), with invariant zero,
although the full fiber invariants tend to infinity. This is DI-100.

The inference from bounded scalar Stafford certificates, even together with
stable freeness and a bounded generator split, to a uniform module-complexity
bound is retired. This does not refute the bound for the actual graph modules:
a reopening input must use their specified right action and center relations
to construct bounded full presentations or otherwise exclude this family.
The simultaneous ambient chart-lattice producer in DC2 and the actual spectral
lattice producer in HC4 also remain unproved; the follow-through found no new
source-specific theorem for either. Those old boundaries are not repackaged
as separate repository results. Universal G1--G3, DC2, and JC2 remain OPEN.

## 22 November (Wave RC7): sharpened universal G2 normal form, $R[y]$-deviation structure, and $K_0$/polycyclic falsification boundaries

Three orthogonal universal lanes passed independent proof-audits and separate
reader passes (after applied repairs); the incoming dashboard is preserved
[byte-for-byte](PLAN.history-through-2026-11-22-rc7-universal-wave.md).
Universal G1--G3 remain OPEN, and the formal and paper repositories remain frozen.

1. **Sharpened universal G2 normal form (UM-19).**
   [The sharpened normal form](docs/lane-RC7-G2-sharpened-normal-form.md)
   (RC7-RG2 PASS at `9c222c8e...4e30`) proves JZL-free Exact Split-Drop,
   Schreier additivity of top-stratum critical length \(\ell_\delta\), and a
   minimal-\((\delta,m,\alpha)\) sharpening of UM-17: small-kernel absorption
   holds up to \(\operatorname{Kdim}\le\alpha\), every nonzero submodule of
   \(M\) has \(\operatorname{Kdim}>\alpha\), and \(M\) fits into a non-split
   short exact sequence \(0\to C\to M\to K\to0\) with \(C\) cyclic essential
   and \(K\) \(\alpha\)-critical (plus the iterated-annihilator filtration of
   \(M^{\oplus r}/C_r\) by \(M/c_k A_{k-1}\)). At \(\delta=1\) (which decides
   G2 and G1 for all simple right Noetherian rings of \(\operatorname{Kdim}R\le2\),
   arbitrary finite centre), \(\alpha=0\), \(C\) is cyclic essential
   \(1\)-pure, and \(K=S\) is simple.
2. **$R[y]$-deviation structure and $e=0$ collapse of DI-92 (DI-101, DI-102).**
   [The $R[y]$-deviation note](docs/lane-RC7-V-ry-deviation.md) and
   [symbolic checker](research/lane_RC7_V_dev_checks.py) (RC7-RV PASS at
   `d46e5e6b...0ec6f` and `a67dd35b...a6f1`) prove the localization sandwich
   \(\max(\alpha,\beta^*)\le\operatorname{dev}_\varphi(X)\le\beta^*+\alpha\),
   a fibre-to-generic Krull-dimension bound when
   \(\dim_k R\le\aleph_0<|k|\), exact characterization of \(\operatorname{dev}_\varphi=0\),
   and complete Nagata \(T/xT\) classification (\(\operatorname{dev}_{b+c}=1\),
   \(\operatorname{dev}_{z_2}=\omega\) even over \(\mathbb C\)). Crucially,
   whenever \(\dim_k R<|k|\), DI-92 at \(e=0\) **collapses identically** to
   \(\operatorname{Kdim}_R(R/Q_\infty(f,g))\le0\) (sharpness:
   \(\mathbb Q(t)[\partial;d/dt]\)), whereas proving DI-92 only above any
   single uniform integer threshold \(e>N(I)\ge0\) already implies the
   fixed-\(I\) theorem down to \(e=-1\).
3. **W64-K0 obstructions, Hirsch-length-3 coverage, and uncovered finite-centre testbeds (PR-155, FA-41, FA-42, FA-43).**
   [The obstructions and testbeds note](docs/lane-RC7-F-obstructions-and-testbeds.md)
   and [symbolic verifier](research/lane_RC7_F_verify.py) (RC7-RF PASS at
   `44f3fe84...8dfa` and `37a2f10b...782a`) prove: (i) Villadsen perforation
   is compatible with RC3-K, yet no unital embedding into a slow-growth
   ultraproduct \(\prod_{\mathcal U} M_{n_i}(C_i)\) with
   \(\lim_{\mathcal U} d_i/n_i < 2-\rho(P)\) can detect
   \(2[R]-[P]\notin K_0(R)^+\) (FA-41); (ii) via Kleinecke--Shirokov, no
   simple differential ring embeds unitally into any nonzero Banach algebra,
   while characteristic-zero Nagata localizations trivialize factor line
   bundles with non-Noetherian \(\mathcal D_{\mathrm{fin}}(A)\) and
   \(2\)-torsion cannot obstruct \(2[R]-[P]\) (FA-42); (iii) every simple
   polycyclic-by-finite field crossed-product domain of Hirsch length
   \(\le 3\) (including \(K*H_3(\mathbb Z)\)) satisfies G3 (PR-155, using
   W64-F3 Lemma 3 / PR-146); and (iv) two explicit simple Noetherian domains
   with centre \(\mathbb F_p\), \(R_H\) (\(h=4\)) and \(R_2\) (\(h=5\),
   \(\operatorname{Kdim}\ge2\)), lie outside existing producers in their
   defining presentations and group-induced abelian gradings, with
   two-term fullness at \(y-1\) and \(c(t)=0\) on \(N_0,N_v\) (FA-43).

## 2 December (Wave RC8): the dimension-one normal form, the bottom rung and the ring R_2

The incoming dashboard is preserved
[byte-for-byte](PLAN.history-through-2026-12-02-rc8-wave.md). Universal G1--G3
remain OPEN; the formal and paper repositories remain frozen.

1. **Earlier audited notes entered in the ledger (UM-20 to UM-23).**
   [Compatible presentations](docs/lane-RC8-G2-compatible-presentations.md),
   [affine recovery](docs/lane-20261123-affine-recovery-heads.md),
   [joint eigenvalues](docs/lane-20261123-joint-eigenvalue-recovery.md) and the
   [fixed-grid obstruction](docs/lane-20261123-spectral-quotient-obstruction.md).
   A failure of prescribed generation forces residual head h(F) >= q^r for
   every synchronized datum of rank r.
2. **Comaximal pair after activation (UM-24, controller-checked).** In the
   normal form 0 -> N=cR -> M -> S -> 0, simplicity gives J+I=R after
   replacing y by yu, and an element g outside N with ann(g)+ann(c)=R makes
   c+g a generator. The generator identity J^*J=R, central combinations of
   tuples and annihilator maximality with ACC cannot supply g.
   [Method boundaries](docs/lane-RC8-G2-comaximal-first-gap.md)
3. **The ring R_2 (PR-156).** No finitely generated, faithful,
   Goldie-torsion S_2-module carries the twist, so the last step of W34-L
   closes and the affine identity holds for every input in R_2. Kdim S_L = 1
   is McConnell--Pettit 1988, Cor. 3.10, checked at source (RC9-S).
   Audit RC8-RF2: REPAIR, applied.
   [Twist invariance](docs/lane-RC8-F-twist-invariance.md) ·
   [audit](docs/review-RC8-F-twist-invariance.md)

## 11 December · Residual growth and four quotients

[Previous plan](PLAN.history-through-2026-12-11-residual-growth.md) ·
[Growth bounds and local test](docs/lane-RC10-N-residual-growth.md)

At a least-dimensional failure of the critical test, start with the
right ideal \(A=tR\). Minimize the dimension \(e\) of \(M/zA\), then its
critical length \(c\) in dimension \(e\). After intersecting \(A\) with
\(r\) successive annihilators satisfying (1) and the diagonal condition,
the new minimum over **all** final vectors obeys (2).

| Centre | Necessary growth |
| --- | --- |
| Finite of size \(q\) | Dimension increases or length reaches at least \(q^{r-1}c\) |
| Infinite | Dimension reaches at least \(e+(r-1)\) |

Such lists exist for every \(r\). The [two-correction test](docs/lane-RC10-N-residual-growth.md#four-quotients-from-two-corrections)
uses only four vectors. Two successive quotients of \(zA\) must cover
three failures. At dimension one this also applies to ordinary cyclicity
at every critical length. The missing upper bound is in Section 5.

## 12 December · Individual exponential losses and RC11-L wall

[Previous plan](PLAN.history-through-2026-12-12-individual-losses.md) ·
[Individual loss bounds](docs/lane-RC11-L-individual-losses.md)

Strengthening the diagonal selection at step \(i\) to the pairwise
comaximality \(W_i+zA_{i-1}=M\) and \(W_i+W_j=M\) (\(1\le j<i\)) charges the
entire finite grid at step \(i\) to the single successive loss
\(D_i=zA_{i-1}/zA_i\) (UM-26, exploratory note). Over a central finite field
\(\mathbb F_q\), either \(\dim D_i>e\) or
\(\ell_e(D_i)\ge(q-1)q^{i-1}c(A)\) (and \(h(D_i)\ge(q-1)q^{i-1}h_{\min}(A)\)
at \(e=0\)), telescoping to \(\ell_e(M/zA_r)\ge q^r c(A)\). Over an infinite
central field, \(\dim_R(D_i)\ge e+i\), closing successor ordinals
\(\delta=e+1\) at \(i=1\). At \(e=0\), scalar extension to \(\mathbb F_{q^d}\)
yields at least \((q^d-1)q^{d(i-1)}-d\ell_R(D_i)\) generating tuples. In the
RC11-L extension mechanism on \(H=\{a\in A_{i-1}:xa\in T\}\), \(1\)-criticality
of \(T\) excludes finite-colength restrictions \(B\subseteq H\). The remaining
wall (RC11-L2) is any subexponential upper bound \(\ell_e(D_i)<(q-1)q^{i-1}c(A)\)
at some \(i\ge1\) (finite centre) or sublinear \(\dim_R(D_i)<e+i\) (infinite
centre at a limit ordinal). A separate three-letter matrix-size separation
route (RC13-M, DI-104, [matrix word separation](docs/lane-RC13-M-matrix-word-separation.md))
is refuted in both its two-vertex and one-vertex forms, and coupled \(3\times3\)
column witness routes (RC13-B, DI-105, [coupled column witnesses](docs/lane-RC13-B-coupled-column-witnesses.md))
are refuted for the nilpotent \(1+N\) matrix and hit a comaximal-triple wall for
the binary-norm matrix.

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

All rows below are written proofs with independent model proof-audits (PASS or
applied REPAIR) unless marked; ledger ids in parentheses; no human review,
novelty or priority is claimed.

| Area | Result | Evidence |
| --- | --- | --- |
| Finite central stages | For each regular nonunit anchor, suppose every finite subset of R lies in a unital subring finite over a commutative central ring, and the maximal support of its anchor quotient is Noetherian of uniformly bounded finite dimension. Then every nonzero tail, including singular tails, admits the full affine identity. No field, grading, centre-size, or dimension bound on R is needed. G3, G2 and G1 hold under these structural hypotheses (PR-88). | [Selection theorem, Section 1](docs/lane-W40-L-singular-selection.md) |
| Locally finite crossed products | Let the degree-zero ring be module-finite over a preserved commutative domain C. A nonzero coefficient in dR whose principal maximal vanishing locus has finite dimension gives the full affine identity at that anchor, for arbitrary unit cocycles. The bound may depend on the divisor. A finite table of coefficients constructs the required central stages (PR-90). | [Subring construction](docs/lane-W41-C-invariant-subrings.md) |
| Stafford's exact source recovery | The original Sublemma 2.4 uses an explicit recovery equation. It transfers to the rank-one row module L=vR when L/sL has finite length, giving L=sL+hsL with h in A=vRu. A positive-dimensional critical quotient has no simple submodule to support that step (PR-89). | [Original-source audit and transfer](docs/lane-W40-S-stafford-source.md) |
| Boundary of finite central selection | No unital subring of A_1(Q) containing both Weyl generators is finite over a commutative central subring. Thus the stage hypothesis is not universal, even in a known positive G3 example. Extending this method universally requires a different selector or a new coverage argument (DI-61). | [Weyl centralizer proof, Section 3](docs/lane-W40-L-singular-selection.md) |
| Prescribed columns after direct sums | For each fixed regular d and nonzero t the minimum number of prescribed columns generating j copies of R/dR is o(j). In a two-sided Ore domain outside the hypotheses the minimum is exactly two for every j, including j=1 (PR-91, DI-62). | [Bounds and exact example](docs/lane-W41-M-prescribed-copies.md) |
| One multiplier over a right ideal | In a non-Artinian simple ring the orbit of I under h spans the ring precisely when the ring is finite on the left over the algebra generated by the centre, I and h. If at most one independent vector in each simple right module is killed by I, then I+hI is already the ring. | [Generation theorem and sharp index](docs/lane-W42-H-one-multiplier.md) |
| Kernels in matrix representations | Over every simple right Noetherian ring, a finite complex exact in the middle over the classical right quotient ring has middle homology of dimension less than εn in every n-dimensional representation of every subring containing a suitable finite witness set. For the actual right kernel, the images of its generators lift along every representation lift (PR-93). | [Theorem and proof](docs/lane-W43-E-kernel-lifting.md) |
| Recovery of a generic divisor | Let d have n² independent central coordinates in a degree-n division algebra. At q<2r a size-r identity factorization through q copies of d recovers d by one ordered right quotient after Gaussian elimination over the coefficient division ring. This recovers all its central coordinates. An ordinary certificate of m terms requires transcendence degree at least ⌈n²/m⌉ over the original centre. A quaternion example attains the bound at m=2. | [Coordinate theorem](docs/lane-W44-C-generic-anchor-witnesses.md) |
| Simple rank-one generalized Weyl algebras | Every finite list of regular anchors, arbitrary offsets and nonzero tails has an integral solution with a common multiplier if every essential right ideal of the coefficient ring contains a nonzero two-sided ideal. This includes every commutative coefficient ring. Torsion cyclicity and two-generated right ideals follow (PR-94). | [Two Laurent rings and the height formula](docs/lane-W45-G-generalized-weyl.md) |
| Transfer between orders | If A satisfies G3, its elements supply all witnesses even for fractional inputs. For simple right Noetherian S, a single nonzero set of rectangular products pAq in S with reverse products qSp in the classical quotient of A transfers G3 to S (PR-95). | [Order transfer and precise dimensions](docs/lane-W45-F-fractional-inputs.md) |
| One Weyl coordinate for a finite list | For triples (d,f,t) of Bernstein degree at most D in a characteristic-zero Weyl algebra of rank n≥1 with D≥1, any exponent N≥8nD admits one linear coordinate ℓ with H=ℓ^N for the entire list. The least size of a predetermined set of coordinates grows linearly with list length at fixed n,D,N (PR-96). | [Degree and direction bounds](docs/lane-W46-W-common-weyl-direction.md) |
| Function-field counterexample criterion | If all certificates escape every finite-dimensional witness space on one fixed finite-dimensional input slice of a simple right Noetherian ring, a finitely generated extension of its centre gives a counterexample in a simple right Noetherian ring. Stafford38, Global and Symplectic Stafford each rule out that escape in their geometric class (PR-97). | [Specialization theorem](docs/lane-W46-P-parametrized-inputs.md) |
| Least derivative power at a coefficient | In every commutative rational differential algebra C, the right ideal generated by c and X^N c in C[X;δ] is the unit ideal precisely when c through δ^N c generate C. In the characteristic-p Weyl algebra the least number of translates of z^m is ⌈p/(p−m)⌉ for 1≤m<p (PR-98, FA-35). | [Jet criterion and modular minimum](docs/lane-W47-J-coefficient-jets.md) |
| Common vector field on a smooth affine variety | On a smooth geometrically integral characteristic-zero affine variety of dimension n, any finite list of nonzero functions of vanishing multiplicity at most M admits one vector-field power of exponent nM. The field may be Hamiltonian for a symplectic form. A single degeneracy line defeats every Hamiltonian for a generically symplectic Poisson bracket (PR-99). | [Global contact theorem](docs/lane-W47-G-global-vector-fields.md) |
| Full tails on tensor products | For a nonzero finite-length cyclic module of a simple non-Artinian ring W, scalar extension to W⊗B by any algebra over the centre permits one prescribed correction for every offset exactly when the tensor tail is full. The Nagata ring over every field extension has the affine identity at each divisor in the first Weyl algebra, with arbitrary operator tails (PR-100). | [Tensor theorem](docs/lane-W48-T-tensor-tails.md) |
| Integral selection on several localizations | One multiplier in the original simple right Noetherian ring with infinite centre works for any finite list of finite-dimensional principal or regular-ideal quotients in right Noetherian intermediate rings. The highest term of the multiplier can be prescribed up to a nonzero scalar at arbitrarily high indices (PR-101). Dimension here is finite integer Krull dimension. | [Integral selection, (1) and (5)](docs/lane-W49-O-integral-selection.md) |
| Mixed differential divisors | For a transverse coefficient, generation with each power is equivalent to invertible integer residues (PR-102). In the scalar-extended Nagata ring, simultaneous generation with a prescribed Weyl direction allows nonunit residues. The mixed divisor (zᵢ−s)bx+z₁ admits every offset and nonzero tail over every algebraic extension of ℚ(s), although every single shift fails over ℚ(s). Divisors (2) and (11) have the same generation property (PR-103). | [Integer test](docs/lane-W49-E-mixed-euler-divisors.md) · [Weyl residues](docs/lane-W49-W-mixed-weyl-boundary.md) |
| Polynomial Euler divisors | In the Weyl extension of a simple differential operator ring D[b;∂] over a commutative Noetherian domain in characteristic zero, every offset and nonzero tail works at P−Φ(w,cb) if c and ∂c generate D. This includes (zᵢ−s)bx+z₁ in the Nagata ring over every field extension of ℚ(s). Replacing the transverse variable by a square can give unbounded residue degrees in one simple module (PR-104, DI-66). | [Divisor theorem and double-zero example](docs/lane-W50-D-differential-euler-divisors.md) |
| First-order Weyl divisors with arbitrary leading power | In the same Weyl extension, let P−F be first-order in P. Suppose F has b-order m≥1, leading coefficient v cⁿp(w) for n≥0, v a unit and p a nonzero scalar polynomial, and lower coefficients of bˡ divisible by cˡ. Every offset and nonzero tail works. The proof bounds polynomial degree by distance from the highest transverse coefficient (PR-105). Dropping one lower-coefficient divisibility permits unbounded degree at the very top of one fixed divisor (DI-67). | [Theorem (1)–(2) and example (9)–(11)](docs/lane-W51-J-triangular-weyl-divisors.md) |
| Vanishing at an ordinary point | In every differential quotient of a polynomial system of rank h and matrix degree L, a nonzero polynomial lift of degree G has order at most h−1+hG+Lh(h−1)/2. This gives the affine identity for first-order divisors (2) at bounded transverse degree, including the second-order family (6) beyond triangular lower coefficients. A fixed neighbouring divisor admits every positive transverse degree (PR-106, DI-68). | [Multiplicity estimate and divisors](docs/lane-W52-V-ordinary-point-bound.md) |
| Right Goldie algebras with a double derivation | Over any central field, a double derivation taking one value 1⊗1 implies that the algebra is a localization of a univariate polynomial ring or is noncommutative simple with simultaneous affine generation for all nonzero tails, including zero divisors (PR-107, PR-108). A fresh indeterminate supplies the multiplier in Cohn’s rational-hull domains. The first Weyl algebra lacks a double slice over its base field (DI-69). Ordinary derivations with slices coexist with three-term divisors (DI-70). | [Goldie theorem](docs/lane-W54-G-goldie-double-derivation.md) · [Cohn and Weyl](docs/lane-W53-D-double-derivation.md) · [Ordinary slices](docs/lane-W54-F-ordinary-slices.md) |
| Rational double derivations | For a simple right Goldie algebra, a nonzero regular diagonal polynomial value of an integral double derivation suffices (PR-109). For a simple right Noetherian algebra finitely generated over a central field, a double derivation of the classical fraction ring sending an integral coordinate x to 1⊗1 suffices when all nonzero polynomials in x are regular (PR-110). A reducible irreducible-polynomial value forces a factor in the diagonal ideal, and the Weyl division ring has no rational slice over any central field (DI-71). | [Goldie proof](docs/lane-W56-D-polynomial-denominators.md) · [Noetherian proof](docs/lane-W56-N-noetherian-denominators.md) · [Sharp examples](docs/lane-W56-F-reducible-fibres.md) |
| Relative derivations and noncentral coefficients | A right Goldie ring with an integral twisted relative double slice at an Ore coordinate is prime. The affine identity holds exactly when it is simple, with one multiplier for any finite list (PR-111). Every nonsimple example lies between its coefficient Ore polynomial ring and the fraction division ring (PR-112). All matrix corners of a specified four-unit order admit only finite coefficient division rings, and the entire Morita class satisfies the identity without admitting a relative slice (DI-72). | [Generation](docs/lane-W57-R-relative-coefficients.md) · [Classification](docs/lane-W57-I-ore-overrings.md) · [Matrix obstruction](docs/lane-W57-M-division-subrings-in-corners.md) |
| Two independent Laurent directions | The simultaneous affine identity holds in every simple strongly ℤ²-graded ring with coefficient ring Morita equivalent to a commutative Noetherian ring of dimension at most one (PR-118). A finite-centre example realizes every stabilizer line with only four units. Every list of directions fixed in advance can miss a proper ideal in the crossed-product example, while a finite list read from the divisor suffices (DI-73). | [Divisor-dependent directions](docs/lane-W58-D-two-shifts.md) · [Strong grading](docs/lane-W58-Z-two-strong-gradings.md) |
| Two Laurent directions over surfaces | Every simple strongly ℤ²-graded ring whose coefficient ring is Morita equivalent to a commutative Noetherian ring of dimension at most two satisfies the simultaneous affine identity (PR-124, PR-125). One fixed coefficient can realize every stabilizer line and unbounded transverse returns (DI-74, DI-75). | [Two shifts](docs/lane-W59-S-two-shifts-over-surfaces.md) · [Strong grading](docs/lane-W59-Z-strongly-graded-surfaces.md) · [Unbounded returns](docs/lane-W59-D-unbounded-returns.md) |
| Two Laurent directions in coefficient dimension three | One fixed prime coefficient meets each nonzero translate at primes of all but finitely many stabilizer lines (DI-76). Opposite extrema give the full identity in this ring. A linear bound on orbit widths in the two-set criterion suffices, and for every prescribed function there is a positive order whose widths exceed it infinitely often (PR-126, PR-127, DI-77). | [Pair intersections](docs/lane-W60-F-all-pair-contacts.md) · [Simultaneous generation](docs/lane-W60-P-three-coefficient-dimensions.md) · [Growth bounds](docs/lane-W60-C-linear-and-arbitrary-widths.md) |
| Strong lattice gradings in every finite rank | Over a neutral ring Morita equivalent to a commutative Noetherian domain of finite dimension, every finite list of regular homogeneous divisors admits a common affine multiplier of rank at most one, including singular tails. Finite torsion modules over the coefficient domain admit prescribed generators, as do all modules of finite generic coefficient rank if the domain is normal (PR-128, PR-129, PR-132). | [Theorem and full corners](docs/lane-W61-S-strong-coefficient-divisors.md) · [Height-one argument](docs/lane-W61-L-finite-generic-rank.md) |
| Critical quotients and their coefficient ranks | In a lattice-graded domain, finite generic rank is equivalent to integral relations in all basis directions. In lattice rank at least two a mixed principal quotient has countably infinite coefficient rank, but is generically free over the transverse algebra with rank its directional width (PR-133). Critical examples realize every positive finite critical dimension at infinite rank (DI-78, DI-79). | [Rank calculation](docs/lane-W61-T-coordinate-relations.md) · [Critical examples](docs/lane-W61-E-critical-infinite-rank.md) |
| All divisors in strong abelian gradings | Every simple ring strongly graded by a finitely generated abelian group, with degree zero finite over its Noetherian centre, satisfies the full affine identity. One multiplier of rank at most one works across each finite list, for arbitrary regular divisors and nonzero tails. Every finitely generated Goldie-torsion right module is cyclic and every right ideal has at most two generators. Faithful lattice actions also allow a degree-zero order with arbitrary simple Artinian scalar localization (PR-135–140). | [Finite central coefficients](docs/lane-W62-A-finite-central-neutral.md) · [Faithful lattice case](docs/lane-W62-F-lattice-flag.md) · [Commutative reduction](docs/lane-W62-K-commutative-neutral.md) |
| Direct coverage by gradings and filtrations | A simple right Noetherian nondivision domain generated by two rational function fields admits neither a nontrivial lattice grading nor a filtration with commutative associated graded domain. The full identity transfers from its quantum torus (DI-82). | [Localization and nonunit](docs/lane-W62-O-division-subring-obstruction.md) |
| Scalar order transfer to the first Weyl algebra | Even up to scalar denominators in a shared division ring, a simple graded domain with finite-central neutral ring inside the rational first Weyl algebra can supply only rational scalars. The Weyl algebra itself satisfies the full affine identity (DI-83). | [Degree and coefficient argument](docs/lane-W62-W-weyl-suborders.md) |
| Separation over a coefficient subring | Infinite orbits of simple coefficient types of finite-length cyclic restrictions or a grading that splits all submodules give prescribed generators. Over a commutative coefficient domain with the stated finite bimodule fibres, a failure on a locally finite-length restriction forces a quotient with finitely many weights and unbounded exponent at one of them (PR-130, PR-131). | [Separation by shifts](docs/lane-W61-G-separated-coefficient-modules.md) · [Weight support](docs/lane-W61-W-finite-weight-support.md) |
| Prescribed module generators | Finite coefficient heads give a common multiplier when the simple quotients have sufficient endomorphism dimension (PR-113). Infinite spectrum of a locally algebraic commutator or conjugation gives a common multiplier at polynomial divisors (PR-114). | [Coefficient heads](docs/lane-W58-C-coefficient-generators.md) · [Spectral proof](docs/lane-W58-S-spectral-generators.md) |
| Prescribed rank-one element | In every nonzero simple right Goldie ring, fix any rank-one \(z\in R\). Testing \(1=vU+XzvV\) on any set of regular anchors meeting every regular principal right ideal is equivalent to G3. Every finite list then admits a common multiplier and second cofactors of rank at most one. If the Goldie rank exceeds one, \(z\) can be square-zero (EQ-16). | [Fixed-tail transfer](docs/lane-W38-T-fixed-tail.md) |
| Finite extensions | Let \(R\) be finite as a right module over a unital simple right Noetherian subring \(S\), with its regular elements regular in \(R\). Cyclicity of finite torsion modules ascends. If \(S\) satisfies G3 and has Goldie rank \(m\), an \(S\)-invariant left space of rows of dimension \(j>0\) gives G3 at all tails of rank at least \(j/m\). An invariant row line needs only the regular-tail identity in \(S\) (PR-87). | [Finite-extension theorem](docs/lane-W39-E-finite-extensions.md) |
| Singular tails in crossed products | Allow twists in a normalized finite-dimensional coefficient algebra \(K\). Tails of rank at least the least nonzero rank in \(\bigoplus_g u_gK\) admit simultaneous certificates over any scalar field. In the matrix ring of DI-59 one can take \(K=M_2(k)\), which contains rank-one elements (PR-86). | [Constant separation](docs/lane-W38-S-singular-constant-tails.md) |
| Rank threshold for a fixed grading | A non-Artinian simple right Noetherian circle crossed product has Goldie rank two. Every permitted algebra of homogeneous constants contains only zero and units. Finite length of every regular-anchor quotient gives G3 separately (DI-60). | [Circle grading](docs/lane-W39-C-circle-grading.md) |
| Limits of geometric repairs | In a simple right Noetherian ring, every sufficiently late finite-stage representation sends a fixed regular element to normalized rank arbitrarily close to one. A cofinal rank/Chern obstruction with detecting degree at most C times its rank defect forces amplified width greater than (C+2)/(C+1) times the matrix size. A retained Chern obstruction from independent projector blocks of bounded size cannot yield the required counterexample (FA-27). | [Rank concentration and geometric obstruction](docs/lane-W38-F-rank-concentration.md) |
| Singular tails and scalar multipliers | Inside the exact PR-85 class, a matrix ring over a simple differential PID has a singular tail for which every multiplier in the scalar twisted algebra fails. An explicit matrix multiplier succeeds. Extending the regular-tail proof requires a larger multiplier space (DI-59). | [Construction and certificate](docs/lane-W38-S-singular-multipliers.md) |
| Locally finite group of degrees | In a scalar-twisted crossed product with coefficients finite over a preserved commutative domain, one multiplier works for a finite list of regular anchors and regular tails over any fixed scalar field. Thus G1 and G2 hold in that class, and G3 holds for domains over any scalar field (PR-85). | [Coefficient and matrix argument](docs/lane-W37-L-locally-finite-degrees.md) |
| Three terms in a simple domain | A countable simple two-sided Ore domain has a nonzero element of width exactly three. Its width on identity matrices of size \(r\) is at least \((16r+7)/9\), excluding every unital simple right Noetherian subring containing that element. The coefficient construction has an explicit infinite ascending chain of right ideals at every choice of copy numbers (FA-26). | [Domain, lower bound and right ideals](docs/lane-W37-D-simple-ore-domain.md) |
| Fraction ring of a prospective width-three subdomain | Two faithful specializations restrict every noncentral \(s\) in the centralizer of the distinguished element \(d\). Conjugates of each noncommuting \(y\) by the powers of \(s\) are independent on both sides over this centralizer, and \(y\) cannot commute with \(sys^{-1}\). In a commutative skew Laurent fraction presentation, every expression \(d=AB^{-1}\) has a common exponent with noncentral coefficient ratio (FA-25). | [Two specializations and mixed fractions](docs/lane-W36-Q-division-specializations.md) |
| Coefficients and shifts at a three-term divisor | In both constructions at prime sizes, subtracting any element that commutes with b from a nonconstant prime-field rational function of the divisor cannot give an element conjugating b to a distinct commuting element (FA-36). An actual simple Noetherian domain with four units passes the older tensor, conjugation and coefficient-ratio tests in every commutative Laurent presentation and fails this stronger test (FA-37). | [Exclusion](docs/lane-W55-F-centralizer-translates.md) · [Comparison](docs/lane-W55-C-mixed-shift-centralizer.md) · [Valuation argument](docs/lane-W55-V-skew-field-valuations.md) |
| Strong integer gradings | Let \(R=\bigoplus R_i\) be simple right Noetherian, with \(R_iR_j=R_{i+j}\). G3, G2 and G1 hold if every essential right ideal of \(R_0\) contains a nonzero two-sided ideal, in particular if \(R_0\) is commutative. No homogeneous unit is required in \(R\). The finite-list rank and degree bounds hold (PR-84). | [Strong grading theorem](docs/lane-W35-Z-strong-grading.md) |
| Finite centre and only scalar units | A simple right Noetherian domain has centre \(\mathbb F_5\), has only the four scalar units, and is not finitely generated over \(\mathbb F_5\). It satisfies G3. At one regular anchor every multiplier in the degree zero ring fails, while the note gives integral cofactors in every nonzero degree (FA-24). | [Construction and certificate (7)](docs/lane-W35-U-central-units.md) |
| Simple skew Laurent rings | G3, G2 and G1 hold for \(C[z^{\pm1};\sigma]\) when \(C\) is semiprime right Noetherian and every essential right ideal of \(C\) contains a nonzero two-sided ideal. This includes every commutative Noetherian domain. For any finite list the common multiplier can have rank at most one and all its exponents beyond a prescribed bound on either chosen side (PR-83). | [Laurent theorem and faithful torsion example](docs/lane-W34-L-skew-laurent.md) |
| Simultaneous inputs | For every ring in G3, a finite list reduces to a single zero-offset input with regular anchor and rank-one tail, except that finite rings are solved by inversion. Every solution of that one input gives a shared multiplier and individual second right cofactors of rank at most one (EQ-15). | [Common test and ordered formula (3)](docs/lane-W34-S-simultaneous-inputs.md) |
| Three-term obstruction | In the polynomial ring over the rational Hamilton quaternions, \(1\) needs exactly three two-sided multiples of \(1+ui+vj+wk\). The ring is a two-sided Noetherian domain with a proper central ideal. In a positive-characteristic Ore domain all nonzero scalar polynomials in \(d\) generate the unit ideal, yet \(d\) still needs three terms (DI-57, FA-22). | [Quaternion identity (5)](docs/lane-W33-D-domain-fullness.md#a-polynomial-example-over-the-rational-quaternions) · [Ore domain](docs/lane-W33-P-polynomial-fullness.md) |
| Rank-one reduction | For every ring in G3 choose one rank-one factorization \(uv\in R\) in the classical quotient ring. G3 for \(R\) is equivalent to \(A=sA+hsA\) for every nonzero \(s\) in the fixed domain \(A=vRu\) and some \(h\in A\). The reverse construction gives a multiplier of rank at most one for arbitrary offsets and singular tails (EQ-14). | [Domain construction, Theorem 1 and (9)](docs/lane-W32-R-rank-one-domain.md) |
| Projective formulation of ordinary fullness | For any full element d with injective left multiplication, put A=dR. For every unital intermediate ring between A and its left idealizer, A is a faithful finitely generated projective module with trace A and endomorphism ring R; its j-fold direct sum needs exactly w_d(j) generators (PR-134). The bound at j=1 remains open for the universal simple Noetherian case. | [Exact reconstruction](docs/lane-RC1-N-projective-fullness.md) |
| Positive multiples of projective classes | For every nonzero simple right Noetherian R, every positive-rank x in K_0(R) has nx in the projective cone for all sufficiently large n. Every real-valued additive invariant nonnegative on projectives is a nonnegative multiple of normalized Goldie rank. This restricts UM-15 to an actual cone hole before large multiples; it supplies no cancellation or generator bound. Independent proof audit PASS (RC3-RK). | [Propositions 1 and 2](docs/lane-RC3-K-projective-positive-multiples.md) |
| Prescribed sources with annihilator preimages | For a Noetherian module M and additive A, if a family kills each element of M and A is contained in Ab for every family member b, then every c admits a in A with (c+a)R=cR+AR. The actual strict ascent retains the source. Local s-torsion, Ms=M and cofinal intertwining powers supply the hypothesis without a critical-dimension bound (PR-149). Independent audit PASS. | [Source theorem and applications](docs/lane-RC4-L-divisible-nilpotent-source.md) |
| Explicit colength bound outside PR-145 | In N=R_P/((u_1-1)R_P+(u_2-1)R_P), ordered component interpolation constructs (x+ha)V=1+I for every nonzero a. Thus c(a)=0, including along a genuine cofinal Ore family whose nonzero nonunit members fail both PR-145 conditions at t=z+1. N is 1-critical and not finite over T; the ambient ring was already positive (PR-150). Independent audit PASS after the nonzero-qualifier repair. | [Construction and Ore family](docs/lane-RC4-C-colength-bound.md) |
| All monic degrees in the two-copy ring | For every d=Y_1^N+sum_(j<N) Y_1^j a_j with a_j in S[X_1;sigma_1], R=dR+X_1^N dR without a transverse degree bound. A finite B-module with M=MX_1 vanishes, using finite-data periodic specialization and a finite-length window (PR-151). Independent audit PASS; this fixed-multiplier result is separate from the all-input theorem below. | [Monic theorem](docs/lane-RC4-X-monic-reduction.md) |
| Orthant selection and all inputs in R^(2) | The faithful lattice selector retains simultaneous bounds in every flag coordinate (PR-152). Two opposite-chart height patches then prove one common integral multiplier for every finite list of arbitrary offsets and nonzero anchors and tails in R^(2), over every prime field. G3, G2 and G1 hold for this exact ring (PR-153, FA-39). Independent audit PASS; neither a monic normal form nor RC4-X is used. | [Orthant theorem and full affine proof](docs/lane-RC4-P-orthant-patching.md) |
| Whole-source preimages are not universal | At the cyclic 1-critical Euler quotient of A_2(Q), every nonzero f in Mt and annihilator b of f satisfy Mt not contained in (Mt)b. A finite-band index and source-codimension formula over a left division-ring vector space prove this for every nonzero tail. G0 still gives affine generation at the same anchor (DI-98). Independent audit PASS. | [Index theorem and method boundary](docs/lane-RC4-E-source-preimage-boundary.md) |
| Critical recovery and finite correction menus | The equation K=gR+ybR with gb=0 does not force g+y to generate, even when all three source residuals are simple (DI-80). With radical zero, any finite menu in Kt can fail while this fixed spanning equation holds; an explicit centre-F_2 example defeats the entire central pencil (DI-81). | [Critical example](docs/lane-RC1-R-critical-recovery.md) · [Finite-menu theorem](docs/lane-RC1-M-finite-recovery-menus.md) |
| Entire fibres of recovery equations | In an eligible simple two-sided Noetherian domain with centre F_p, every nonzero tail admits a critical spanning pair for which the whole fibre zb=yb consists of nongenerators. Every nonzero operator has finite kernel, and any finite list of annihilators fixed before y can fail simultaneously (DI-86). Any two distinct members of the bad fibre jointly generate K. | [Kernel theorem, obstruction and changing-annihilator criterion](docs/lane-RC2-A-adaptive-recovery.md) |
| Full idealizers and their submodules | For R=A_3(C), d=x_1^3+x_2^3+x_3^3 and the full idealizer T, dR is faithful projective with simple Noetherian endomorphism ring, needs exactly two generators and has asymptotic ratio one. Yet T is neither right nor left Noetherian, and submodules X_q have the same core X_q(dR)=d^2R while q<=mu(X_q)<=q+2 (DI-87). | [Saturation criterion and cubic-cone construction](docs/lane-RC2-P-projective-extraction.md) |
| One-sided idealizer extensions | A proper right ideal containing a regular element in a simple ring is a simple nonunital idempotent ring and the unique minimal nonzero ideal of its idealizer. The stated Ore extensions and arbitrary finite differential towers retain a proper ideal. A simple integral intermediate ring containing that ideal equals the ambient ring; an eligible fractional enlargement of a positive order inherits G3 (DI-88). | [Preservation and conductor arguments](docs/lane-RC2-F-one-sided-orders.md) |
| Ordinary two-term condition | If every regular \(s\) admits \(1=f_1sv_1+f_2sv_2\), every right ideal has at most two generators. Every finitely generated torsion module is a quotient of a projective module \(P\) with \(P\oplus R\cong R^2\). A module whose localization needs \(m>0\) generators needs at most \(m+1\) over \(R\) (UM-14). | [Two-generator theorem and three-to-two reduction](docs/lane-W32-G-ordinary-fullness.md) |
| Two-sided multiples | Write \(n\) for the Goldie rank of \(R\) and \(r\) for the rank of \(a\ne0\). Under G3 the identity is a sum of at most \(\lfloor n/r\rfloor+1\) two-sided multiples of \(a\). The lower bound is \(\lceil n/r\rceil\), with an exact equality criterion when \(r\) divides \(n\). Stafford’s Corollary 3.2(b) gives the ordinary bound two in every characteristic-zero Weyl algebra. A finite-length proof fixes the first left factor in the first Weyl algebra (PR-82). | [Bounds and Weyl proof](docs/lane-W32-F-fullness-rank.md) |
| **G0 core (Lean)** | Theorem A', Theorem A, Corollary B (Kdim R <= omega), C.1, C.2 for simple right Noetherian rings with regular anchors, zero divisors allowed, plus Goldie's theorem; Palomar-ready formal repository at `f0eb5a8` (verified Lean sources `2feca23`): Mathlib-only challenge for A', A, B, C.1-C.3 (14 theorems) proved, statement audit PASS ([audit](docs/lane-palomar-statement-audit.md)), local Palomar comparator replay PASS; Goldie theory and Goldie rank in AlgebraicAnalysis (dd37590); old development on branch `archive/pre-palomar-2026-11-02` | [core theorem](docs/core-theorem.md); formal repo |
| G0 written | Canonical core note (all scopes PASS); two-generated right ideals without domain hypothesis; applications table (Weyl, D(X), quantizations, U(g) quotients, S_lambda) | [core theorem](docs/core-theorem.md) |
| Generator bounds | Infinite centre: torsion modules of dim < omega·k are k-generated; Kdim R <= omega·k gives (k+1)-generated right ideals (UM-9); G2 => G1 in prime rings (UM-2); rank room (UM-4, UM-10) | [W3-D](docs/lane-W3-D-two-slot-absorption.md), [unmarked](docs/unmarked-cyclicity-2026-11-01.md) |
| Transfinite (infinite centre) | One descent step at every ordinal; k slots below omega·k; bilateral merge, colon transversality, stratified reduction (DI-20..31); Kdim R = sup_c(Kdim R/cR + 1) (DI-35); testbed T outside finite-stage transfer (FA-15) with S at its omega-anchor via one-anchor localization transfer (PR-33) and noncentral Euler windows (PR-38) | [transfinite descent](docs/transfinite-descent-2026-11-01.md), [bilateral merge](docs/bilateral-merge-2026-11-01.md), [colon transversality](docs/colon-transversality-2026-11-01.md), [W4-C](docs/lane-W4-C-transfinite-testbed.md), [W5-T](docs/lane-W5-T-transfinite-testbed.md), [W6-T](docs/lane-W6-T-localization-transfer.md), [W8-T](docs/lane-W8-T-euler-window.md) |
| Finite centre: interface | S at delta = 1 equals one step FS; reduction to 1-critical subquotients; base change and Galois descent equal S (CF-21..35) | [interface](docs/finite-centre-interface-2026-11-01.md), [L1b](docs/lane-L1b-fs-delta1.md), [W4-B](docs/lane-W4-B-galois-descent.md) |
| All operators in the finite-centre ring R_P | Every nonzero d,t and arbitrary f admit dR_P + (f + (h_u + h_z)t)R_P = R_P with h_u in K[u_1] and h_z in K[z]. The degree bound for h_u depends only on d and t. G3, G2 and G1 hold for R_P, including every mixed-end operator (PR-71). | [Two-rectangle proof](docs/lane-W27-R-mixed-ends.md) |
| Multipliers chosen before the offset | Fix a regular nonunit d and a nonzero a in a simple ring. Let s be the supremum of the lengths of the finite semisimple quotients of R/dR. The least number of H covering every B is s+1 if s is finite. If s is infinite, every finite list fails at some B even when U,V are unrestricted (PR-74). Fixing finite-dimensional spaces over the centre for both H and V always fails at some B (DI-54). | [Exact number of multipliers](docs/lane-W28-F-fixed-multipliers.md), [two fixed spaces](docs/lane-W28-S-coefficient-windows.md) |
| Transverse differential coefficients | In a characteristic-zero differential Ore extension, suppose d is central in the coefficient ring C, its derivative is invertible modulo dC, C/dC is left Noetherian and R/dR is right Noetherian as a module. Then every tail generating R as a two-sided ideal gives prescribed generation at d, in every quotient dimension. Regular polynomials in a central x with derivative one qualify when C is left Noetherian and R is simple right Noetherian (PR-73). | [Transverse coefficients](docs/lane-W28-D-transverse-coefficients.md) |
| Shared simple quotients | For nonzero right ideals I,J in a simple non-Artinian ring with a nontrivial idempotent, or in a simple non-Artinian two-sided matrix order of size at least two, a unit 1+X with X²=0 gives I+(1+X)J=R if the sum of the smaller multiplicities over common simple quotient types is finite (PR-75). Both quotients can have unbounded semisimple quotient lengths. | [Separation theorem and affine consequence](docs/lane-W29-U-common-simple-quotients.md) |
| Frobenius covering model | For every algebraically closed coefficient field of characteristic p and every h ≥ 1, a unital right Ore subdomain containing t=u^h−z and embedding under evaluation at z=1 lies in F_(p^h)[t]. No simple right Noetherian subring contains t (BD-23). This rules out the proposed counterexample FA-19. | [Right Ore subring theorem](docs/lane-W30-C-frobenius-division-subrings.md) |
| Transfinite trace domains | The shifted-block domains of centres Q and F_p have a trace nonzero at 1 and an omega-critical quotient at z−1. Every nonzero d,t and arbitrary f admit dR+(f+Ht)R=R in each domain (DI-46, PR-76, PR-77). In finite centre a uniform bound on orbit kernels and independent coefficient shifts supply a common source on all simple quotients. | [Trace and dimension](docs/lane-W30-T-shifted-blocks.md), [all operators in finite centre](docs/lane-W30-F-trace-operators.md) |
| Finite centre: independent finite-T producer | Every R_P-module finitely generated over T has prescribed affine cyclicity; integral S at every regular anchor with finite-T quotient, all nonzero a and all B. Includes w-1 and unit extreme coefficients in T, e.g. w^2+(u1+u2+z)w+1 (PR-49). Exact delta(w-1)=1 is separate structural evidence (FA-16) | [difference source](docs/lane-L4c-difference-generic-source.md), [critical anchor](docs/lane-L4b-rp-critical-anchor.md); independent component and integration audits PASS |
| Finite centre: group-algebra anchors | For every nonzero non-unit d in F_p[z^±,w^±], every p, S holds (reducible d by factorization and extension closure, [W20-G2](docs/lane-W20-G2-reducible.md)). For irreducible d of positive w-length: after inverting C every submodule of R/dR is b (x) Frac(C) for an ideal b of O = F_p[z^±,w^±]/(d); R/dR is 1-critical; S holds, by Theorem E with Lambda = O and independently by the window theorem (PR-57). Named anchor (1+z)(w^2+1)+w, with no other verified producer. The descent fails at horizontal anchors (CF-52) | [group-algebra anchors](docs/lane-W20-G-group-algebra-anchors.md); two independent proof-audits, repairs applied |
| Division-ring coefficients | In an amenable crossed product D*G with faithful action on Z(D), a single H in Z(D) works for every finite list of left regular d, nonzero t and arbitrary f. If G acts faithfully modulo inner automorphisms, one H in D works when Z(D) is infinite or D has a nontrivial real valuation in positive characteristic. No central degree bound is needed (PR-78–80). | [Central multipliers](docs/lane-W31-D-division-coefficients.md), [outer automorphisms](docs/lane-W31-O-outer-automorphisms.md), [valued coefficients](docs/lane-W31-V-valued-division-rings.md) |
| Wave 12 (new paradigms) | Window presentations need 1 in [R,R], so trace rings admit none (DI-44, DI-45); End_T(T/dT) = Q[theta'] at x + theta'/(z_1-1) with a one-way reduction to one Euler/Fuchs anchor (FA-15); genericity/closedness of generators in Mt fails (SJ-13, SJ-14, SJ-16); W-local Neumann criterion, sharp over F_q (SJ-15, CF-43); CF-42 instance unconditional, Hom(K_0, N0) = 0 (CF-44). No new S cell, no counterexample | [W12-A](docs/lane-W12-A-weyl-presentation.md), [W12-B](docs/lane-W12-B-generic-Mt.md), [W12-C](docs/lane-W12-C-designed-counterexample.md) |
| Wave 13 (finite centre and limit levels) | Natural pencil: infinite centre replaceable by infinite category-centre Schur characters (CF-45, conditional; collapses to F_p at R_P w-1); limit levels: avoidance form (DI-47), finite tests cannot force the bound (DI-48), graded counting criterion sharp at the top level (DI-49), tail-local least level (DI-50), endomorphism pencils at the T anchor (FA-17). E1, E2 not removed; no counterexample | [W13-E1](docs/lane-W13-E1-natural-pencil.md), [W13-E2](docs/lane-W13-E2-limit-compactness.md) |
| Invariant ideals in T | For d=x+r(z_1)theta'+s(z_1), r nonzero and r,s rational regular at zero, the entire submodule lattice of T/dT is Q[theta']'s ideal lattice; the quotient is 1-critical and S holds at every such anchor (PR-50). This corrects the former omega-critical reading at x+theta'/(z_1-1). The polynomial monic-element criterion is now produced in every positive degree by PR-52 (DI-51) | [W15-T](docs/lane-W15-T-invariant-ideals.md), independent proof-audit PASS |
| Positive-degree residues in T | Every d=x+beta, beta in C[theta';eta] of positive theta'-degree with arbitrary coefficient variables, has finite integer quotient dimension and satisfies S for every nonzero tail and offset. Degree >=2 uses one fixed coefficient localization (PR-53); degree one uses a uniform bound on the exceptional coefficient blocks (PR-54). For beta with coefficients rational in z_1 and regular at zero, the full submodule lattice is Q[theta']'s ideal lattice and the dimension is exactly one, in every positive degree (PR-52) | [fixed localization](docs/lane-W17-T-fixed-localization.md), [linear coefficients](docs/lane-W17-T-linear-coefficients.md), [polynomial classification](docs/lane-W17-T-polynomial-residues.md); component proof-audits PASS |
| Theta'-monic anchors in T | Every T0-module finitely generated over C0[x;epsilon] (C0 = Q[z_1]_(z_1) C'', C'' the tail Nagata ring) is torsion-free over the eta-simple ring C'' and has Kdim <= 1; so every d monic in theta' with such coefficients, in every x-degree, has Kdim(T/dT) <= 1 and satisfies S; Kdim(T/(x^2+theta')T) = 1 (PR-55). With leading theta'-coefficient c in C0 \\ 0 instead of 1, Kdim(T/dT) <= Kdim(C/cC)+4 and S, e.g. x^2 + z_2 theta' ([W18-T5](docs/lane-W18-T5-b-leading.md)) | [b-monic anchors](docs/lane-W18-T-b-monic.md); proof-audit REPAIR applied |
| Theta'-free anchors in T | For d in C[x;epsilon] of positive x-degree with unit leading coefficient, Kdim(T/dT) >= omega: epsilon-stable coefficient ideals embed in the submodule lattice (FA-18). Every x+gamma is outside Theorem A | [theta'-free anchors](docs/lane-W18-T2-b-free.md); proof-audit REPAIR (wording) applied |
| All operators in the Nagata ring T | For every nonzero d, t and every f, some H gives dT + (f+Ht)T = T. Thus G3, G2 and G1 hold for T. If h is the greatest height of a block where the leading coefficient of d vanishes (zero if there is none), one can meet every finite list of integer-level tests with residual dimension at most h+5 (PR-64) | [Differential jets and degree reduction](docs/lane-W25-T-differential-jets.md) |
| Wave 21 (rank of the tail; a covering model) | Tails of Goldie rank >= k: fixed-ideal theorem for Kdim R/I < omega·k (infinite centre) and for rank >= n+1, Kdim <= n (any centre); G2, G1 and S for regular a when the Goldie rank is at least Kdim R (UM-13); nothing in a domain. A non-simple, non-Noetherian Ore domain with a 1-critical module, scalar F_p places and a full tail where the analogue of C fails while the dimension-one lemmas hold for full tails (BD-20); the proposed simple right Noetherian subring for that tail is excluded by BD-23. Offset freedom reduced to an exact criterion (DI-52); scalar-place criterion for C' (CF-53); one-sided avoidance abandoned (CF-54). A ladder of statements implied by the open claim at a 1-critical module, down to Winf (the zero-divisors on N lie in no maximal right ideal), every rung open and each automatic in the catalogue rings (EQ-12, SJ-17). A first-moment window criterion, whose existence form is C itself; exact at R_P, w - 1, with positive generator density for windows of width >= 2 (SJ-18). No universal proof, no counterexample | [W21-B](docs/lane-W21-B-offset-freedom.md), [W21-D](docs/lane-W21-D-independence.md), [W21-E](docs/lane-W21-E-window-sieve.md), [W21-F](docs/lane-W21-F-weakest-toy.md); independent proof-audits, repairs applied |
| Wave 23 (structure versus randomness in Cell F) | C(N, t) holds iff N is cyclic over the idealizer P_t of tR; over P_t every failure would be a 2-generated, locally cyclic, finite-type, non-cyclic module, a global obstruction (EQ-13). Window covers by pencils of places exist iff N has a quotient S^2 and carry no information about C (SJ-23). At R_P, w - 1, windows built from the module action of z meet finitely many places with density of generators tending to 1; the Euler product and exact covers occur only along the quotient-category endomorphisms, so the endomorphism-free regime must be stated with End_Q (SJ-24). Bounded colength never occurs, finite D_N = End_Q(N) occurs with C true, and the quotient pencil adds nothing to CF-22 (CF-55); rigid testbed R' = T[w^±; alpha'] with D_X' = F_p where C holds (FA-20). No universal proof, no counterexample | [W23-A](docs/lane-W23-A-inverse-theorem.md), [W23-B](docs/lane-W23-B-endomorphism-free-windows.md), [W23-C](docs/lane-W23-C-function-field-dichotomy.md); independent proof-audits, repairs applied |
| Locally finite kernels in crossed products | A simple right Noetherian D*G satisfies G3 if every finitely generated subgroup of the kernel on Z(D) is finite, or if Z(D) is infinite and the outer kernel has that property. The kernel algebra is semisimple Artinian. In the polycyclic-by-finite field case a nontrivial Frobenius action forces a finite kernel. For infinite cyclic image, modules finite over the kernel algebra have prescribed generators (PR-63, PR-81, FA-21). | [Locally finite kernels](docs/lane-W31-K-locally-finite-kernels.md), [Frobenius kernel](docs/lane-W23-F-falsifier.md), [orbit identities](docs/lane-W24-A-difference-generic.md) |
| Finite-centre coefficient shifts | In R_P every anchor with a unit w-end in the original coefficient algebra satisfies G3 at that anchor, in particular all w+s. Two complementary localizations cover additional anchors with two nonunit ends, including (1+u1 z)+w(1+u2) (PR-66, PR-67). The field-chart argument also covers every anchor with a unit end in the larger chart coefficient algebra (PR-70) | [One-sided shifts](docs/lane-W26-L-one-sided-shifts.md), [complementary denominators](docs/lane-W26-B-complementary-denominators.md), [field-chart selection](docs/lane-W27-G-field-chart-source.md) |
| Coefficient annihilators and simultaneous ranks | A common annihilator commuting with an infinite coefficient field gives prescribed generation on 1-critical modules with finitely many maximal submodules in each nonzero proper quotient, and a finite-dimensional descent under the stratum hypotheses of PR-65. In prime characteristic a uniform finite window gives arbitrarily high evaluation ranks simultaneously at all places (SJ-26) | [Coefficient annihilators](docs/lane-W26-I-coefficient-annihilators.md), [uniform rank](docs/lane-W26-U-uniform-evaluation-rank.md) |
| Closed-point counts and ordinal bounds | A three-range density theorem requires finite-block independence and both tail estimates (SJ-25). Finite forcing controls every realization of an avoidance type. A uniform finite bound over all required datum classes suffices in arbitrary dimension (DI-53). The two-pole coordinate calculation is a separate Nagata application (PR-69) | [Sieve](docs/lane-W23-D-closed-point-sieve.md), [finite forcing](docs/lane-W23-G-limit-compactness.md), [two-pole coordinates](docs/lane-W24-E-two-poles.md) |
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
Equivalently, choose one rank-one element \(uv\in R\) and put \(A=vRu\) in
the quotient division ring of the coefficients. The open step is
\[
             \forall\,0\ne s\in A\quad \exists\,h\in A
                        \qquad A=sA+hsA .
\]
Simplicity gives \(AsA=A\) as a finite sum. The required two summands
prescribe the first left factor and the same right ideal \(sA\).
Alternatively fix any rank-one \(z\in R\), square-zero if the Goldie rank
exceeds one. On any right-cofinal set of regular \(v\), the exact test is
\[
                             1=vU+XzvV .
\]
A bad anchor stays bad at every regular right multiple. In a domain one
may take \(z=1\), and a bad anchor then fails for every original offset
and every nonzero tail. [Fixed-tail theorem](docs/lane-W38-T-fixed-tail.md)
For a simple right Goldie algebra with a double derivation sending one element to 1⊗1, differentiation twice gives a simultaneous certificate even at a square-zero tail. The simple three-term Ore counterexample has arbitrarily many ordinary commuting slices over its centre. A noncommutative right Goldie algebra with a double slice can never give such a counterexample. [Goldie theorem](docs/lane-W54-G-goldie-double-derivation.md) · [Ordinary slices](docs/lane-W54-F-ordinary-slices.md)

For simple right Noetherian orders the field-of-fractions criterion also works with noncentral denominators. If the algebra is finitely generated over its central field, a counterexample must lack a quotient-ring double derivation taking an integral polynomially regular coordinate to 1⊗1. Without finite generation, it must lack every such derivation whose tensor factors lie in fixed finite one-sided modules. The Weyl division ring shows that looking for this derivation alone cannot settle the universal claim. [Right Noetherian proof](docs/lane-W56-N-noetherian-denominators.md) · [Weyl obstruction](docs/lane-W56-F-reducible-fibres.md)

A relative derivative permits coefficients in a noncentral division ring. Its residual ideal at a divisor has finite-length quotient, and one can put the later corrections in that ideal without losing the first generator. Simplicity and the right Goldie conditions then suffice. A four-unit positive order admits no such coefficient choice even after passing to an arbitrary Morita equivalent ring. [Retention](docs/lane-W57-R-relative-coefficients.md) · [Obstruction](docs/lane-W57-M-division-subrings-in-corners.md)

In two Laurent directions, one coefficient can vanish at primes with every stabilizer line. In coefficient dimension at most two, two translates without a common height-one prime meet in finitely many primes. A tie between two extreme terms forces periodicity on a finite set of input primes. These facts suffice for an integral multiplier even with unbounded transverse returns. Above dimension two the same intersections can contain infinitely many primes. [Surface proof](docs/lane-W59-S-two-shifts-over-surfaces.md) · [Uniform witness lists](docs/lane-W59-K-compact-witnesses.md)

An element of quotient-matrix rank \(r\) requiring more than
\(\lfloor n/r\rfloor+1\) two-sided multiples to obtain \(1\) refutes G3,
where \(n\) is the Goldie rank of \(R\).
[Equivalence](docs/lane-W32-R-rank-one-domain.md) · [Rank bound](docs/lane-W32-F-fullness-rank.md)

One way to supply the missing generator is to construct an order A already satisfying G3 and rectangular matrices p,q with nonzero pAq contained in the target and qRp contained in the quotient of A. Opposite Laurent localizations give the identity directly for simple rank-one generalized Weyl algebras under PR-94. Taking A to be the full coefficient division ring in the transfer forces the target to be Artinian. No construction of such a positive order for every remaining target is known. [Rectangular products](docs/lane-W45-F-fractional-inputs.md)

Write \(w_d(j)\) for the fewest copies of \(d\) through which the identity
matrix of size \(j\) factors. Every ring in G3 satisfies
\(\lim_j w_d(j)/j=1\) for regular \(d\). A positive-characteristic Ore
domain has \(w_d(j)=j+2\) even though every nonzero scalar polynomial
in \(d\) is full. The domain has proper central ideals. A unital simple
right Noetherian subdomain containing \(d\) would refute G3,
and it would have to lack a finite presentation over the prime field.
Along prime matrix sizes, every unit in such a subdomain is a scalar.
[Limit and exact widths](docs/lane-W33-F-amplified-fullness.md) · [Subdomain criterion](docs/lane-W33-P-polynomial-fullness.md)

In the corank-one width-three ultraproduct, even all the powers of a single left multiplier fail at the distinguished element. A different Ore domain has a full three-term orbit and at most three prescribed columns at every matrix size, yet the scalar equation fails. Its anchor and multiplier generate a free algebra over the prime field, and every nonzero word polynomial there has amplified width at most the size plus a constant. This second domain has a proper central ideal and an infinite ascending chain of right ideals. [Orbit and column construction](docs/lane-W42-F-three-powers.md)

In the three-power example let A be the subring generated by d and the field of rational functions in h over the prime field k. The fraction division ring of any simple right Ore subdomain containing d intersects A exactly in k[d] (FA-29). In particular even hd is excluded. Every fixed complex over k[d] exact over k(d) has bounded middle homology at all sufficiently large stages. A subdomain containing d alone is still possible on these tests. [Intersection theorem](docs/lane-W43-O-ore-denominators.md) · [Comparison of the two systems](docs/lane-W43-E-kernel-lifting.md)

For the same example, allow arbitrary central rational functions and every element of the division algebra over the divisor-independent stage coordinates. In the algebra they generate with d, even ordinary fullness of d fails. The fraction ring of any simple right Ore subdomain T containing d meets the word algebra over the companion coordinates exactly in Z(T)[d], where Z(T) is its centre. Every unit of T is central. An eligible T must have fixed matrix witnesses whose coordinates recover all n² independent divisor coordinates (FA-31, FA-32). [Generic divisor](docs/lane-W44-C-generic-anchor-witnesses.md) · [Fraction intersection and units](docs/lane-W44-O-divisor-independent-fractions.md)

In both generic-divisor candidates, write C for the centralizer of d in a prospective fraction ring F, with centre Z. For every b outside C, the map from C⊗_Z C to F/C sending a⊗c to abc+C is injective. Along prime sizes d acts trivially on every commutative field that its conjugation preserves (FA-33). Moreover, in every integral fullness identity for d some coefficient has reduced norm transcendental over the joint field of the divisor and companion coordinates, even without degree bounds (FA-34). [Spectral obstruction](docs/lane-W46-C-generic-centralizer.md) · [Auxiliary norm](docs/lane-W46-H-auxiliary-coordinates.md)

The obstruction also applies to adjoining common multiples while keeping the fixed cyclic matrix and both projector families. On one fibre every common multiple has rank at most k+1 in size 2k+1, where k is the block size. A simple right Noetherian domain supplies a common multiple of rank greater than three quarters of the size in every representation containing its finite witnesses (FA-30). [Projector theorem](docs/lane-W43-G-projector-intersections.md)

A separate construction makes a width-three domain simple by forcing the translates of every nonzero coefficient to generate the unit ideal. Infinitely many independent coefficient variables give a strict ascending chain of right ideals. In the right Noetherian case, a scalar-twisted locally finite group of degrees with coefficients finite over a preserved commutative domain instead gives G3 for domains.
[Simple Ore construction](docs/lane-W37-D-simple-ore-domain.md) · [Locally finite degrees](docs/lane-W37-L-locally-finite-degrees.md)

A repair retaining a cofinal width-two obstruction detected by independent
projector blocks of uniformly bounded size still has a positive asymptotic
width gap, even if the displayed ascending
chain is removed. A detector of the displayed rank/Chern form in an admissible ring must have
rank defect divided by matrix size tending to zero and detecting degree
divided by rank defect tending to infinity (FA-27). For the locally finite
positive theorem, retaining its scalar multiplier algebra at singular tails
is false, even in a matrix ring where an explicit unrestricted multiplier
succeeds (DI-59). [Geometric restriction](docs/lane-W38-F-rank-concentration.md) · [Scalar-source obstruction](docs/lane-W38-S-singular-multipliers.md)

The scalar restriction is repaired under a different structural input by PR-88.
A finite central stage turns amplified fullness into local surjections in a
prescribed multiplier family; Baidya's theorem selects one global member.
This handles all nonzero tail ranks when the stage and support hypotheses
hold. The concurrent PR-86 constant-separation theorem retains its own
scope without those support assumptions. Neither is claimed to subsume
the other. In the circle grading, PR-88 applies below the minimum constant
rank, with support dimension zero. No such finite central stage can contain
both generators of the first rational Weyl algebra (DI-61).
[Finite central selection](docs/lane-W40-L-singular-selection.md)

The two restrictions on a candidate subdomain, central units and no
finite presentation, occur together in a simple right Noetherian
domain where G3 holds. In this example every unit is a prime-field
scalar, and the successful multipliers at \(d=s_0^2,\ a=1,\ B=0\)
must leave even the commutative degree zero ring.
[Example and certificates](docs/lane-W35-U-central-units.md)

If a simple right Noetherian subdomain contains the width-three
element \(d\), every noncentral member of its fraction-ring
centralizer passes both conjugation tests. In a commutative skew
Laurent fraction field this excludes even a noncentral conjugate of
a homogeneous element anywhere in that centralizer. A mixed Laurent
polynomial candidate must have a nonzero noncentral constant coefficient. Even with such a coefficient, a single additional nonzero shift term is excluded for every nonconstant prime-field rational function of the divisor, and for all conjugates. [Translated centralizer obstruction](docs/lane-W55-F-centralizer-translates.md)
[Division-ring tests (1)–(4)](docs/lane-W36-Q-division-specializations.md)

Taking a simple right Noetherian quotient of this ultraproduct cannot
give the counterexample. Every right Noetherian quotient of a
nonprincipal ultraproduct over the positive integers is semiperfect.
Consequently every simple right Noetherian quotient is simple
Artinian, where a regular element is invertible.
[Quotient theorem](docs/lane-W33-Q-simple-quotients.md)

For rings with a nontrivial idempotent and for two-sided matrix orders
of size at least two, each failure requires the common simple types of
R/I and R/tR to have infinite total smaller multiplicity (PR-75).
This may come from infinitely many distinct types or a type of infinite
multiplicity on both sides. The Frobenius covering domain cannot supply the
required simple right Noetherian subring at either proposed tail (BD-23).
For division-coefficient crossed products, PR-78–80 give one source
without counting simple quotients. A general critical quotient need not
come from any such presentation. In the Nagata quotient at \(x\), with
\(d=t=x,\ f=0,\ H=z_1^m\), the minimum \(x\)-order of a right factor
is \(m-1\) for every \(m\ge1\) (DI-56).
[Right factor theorem](docs/lane-W31-I-right-factor-windows.md)

**P-C1 (finite centre).** General first gap: G on 1-critical cyclic subquotients of
R/dR with zero socle and infinite heads (CF-26). The finite-centre test ring R_P satisfies the affine identity
for every operator, tail and offset (PR-71). The proof chooses one polynomial
in each of two commutative coefficient subrings, with a degree bound in the
first independent of the second. All R_P anchors are controls.
[All-operator theorem](docs/lane-W27-R-mixed-ends.md)
The shifted-block trace domain of centre F_p also satisfies the identity at
every operator, including the omega-critical quotient at z−1 (PR-77).
[All-operator proof](docs/lane-W30-F-trace-operators.md)
Tails of Goldie rank at least two are settled in the one-dimensional
finite-centre cell (UM-13). Equivalently, C(N, t) says that N is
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
exists in the same fibre. In the Nagata ring T the prescribed identity now holds
at every nonzero operator, including all shifts x+gamma and all mixed
operators (PR-64). The quotient T/xT is omega-critical (FA-15), and a
positive-order operator in x alone with unit leading coefficient has
quotient dimension at least omega (FA-18). Derivatives of rational
polynomial multipliers reduce the degree in the second operator away from
finitely many blocks fixed by d. Their heights bound the residual uniformly
for both calls of the finite descent. The open step beyond T is to obtain
such a starting bound at an arbitrary critical quotient of limit dimension.
[Differential jets, §§3–5](docs/lane-W25-T-differential-jets.md)

There are also simple trace domains of dimension at least omega+1 in
characteristic zero and in characteristic p. A trace nonzero at 1 excludes
the Weyl, Euler and Fuchs window presentations. Prescribed generation
holds in both domains, for every operator (PR-76, PR-77).
[Construction and trace](docs/lane-W30-T-shifted-blocks.md)

Tails of Goldie rank >= k are settled below omega·k (UM-13). At a rank-one tail a failure of C at an
omega-critical module forces every nonzero submodule to have zero radical, and
the exact missing statement is a submodule fixed before the source (DI-52).

**P-G2 (unmarked).** G2 is equivalent to cyclicity of R/dR ⊕ R/J for
regular d and critical R/J with dR contained in J (UM-3). In this reduction one
may restrict to Kdim(R/J) >= 1, or >= omega when the centre is infinite. The
O1/O2 thresholds in UM-12 concern the weaker G2' assertion that torsion modules
are **two-generated**; they do not settle the lower-dimensional cyclicity gaps
of G2. Existing positive producers and the Goldie-rank bounds UM-13 keep their
stated hypotheses.

The universal [counterexample normal form](docs/lane-RC6-B-universal-cyclicity.md)
(UM-17) gives a distinct direct route. If G2 fails over a fixed R, there is a
noncyclic finite Goldie-torsion M of least counterexample dimension delta >= 1
such that M/L is cyclic for every nonzero submodule L, rad M = Soc M = 0, and
mu(M^r) = 2 for every positive integer r. This uses the ordinal cyclic
dimension-drop lemma, without a condition on the centre, finite dimension,
domain hypothesis or left Noetherianity. Independent proof and reader audit
RC6-RB passed at 6b9a270e7d54c0a496823e57b254fcd00e998d53. **First gap:** exclude
this normal form or extract an actual cyclic generator from it. Bounded
generator counts, asymptotic rank zero and unrelated epimorphisms R^2 -> M^r
do not supply that extraction.

The endomorphism-dimension shortcut is now excluded by the universal
[endomorphism theorem](docs/lane-RC6-D-endomorphism-dimension.md) (UM-18).
For every nonzero Goldie-torsion M over a simple right Goldie ring, no finitely
generated left End_R(M)-submodule is essential; in particular that left
uniform dimension is infinite. The injections End_R(M)^r -> M^2 from UM-17
cannot contradict a finite dimension on that side. Independent proof and
reader audit RC6-RD passed at ad9106d679f6a5f90769fcbe0429e612cdc1d8f9.

## 5. Next work

**Universal-only priority (user, 19 November 2026).** Complete G1--G3 with their
full quantifiers. New ring classes, examples already covered by a producer,
and another restatement of a known gap are not completion milestones. The
previous catalogue and its evidence remain in the archived plan and idea
ledger; no established theorem is weakened or removed.

| Universal target | Current mechanism | Exact obligation |
| --- | --- | --- |
| G1 directly | Ordinary two-term fullness (UM-14) | Compress a finite identity 1 = sum f_i d v_i to two terms for every regular d, using an actual exchange. Simplicity gives the finite sum; it does not give the compression. |
| G2 directly | Exclusion of the sharpened UM-19 / UM-17 normal form (`RC8-G2`) | Exclude non-split short exact sequences 0 -> C -> M -> K -> 0 (C cyclic essential, K alpha-critical, purity above alpha, mu(M^r)=2, iterated-annihilator filtration M/c_k A_{k-1}); at delta=1 (Kdim R <= 2, arbitrary finite centre), C is cyclic essential 1-pure and K=S is simple. Do not assume compatible epimorphisms or lifted matrix units. |
| G3 (E2, infinite centre) | Uniform threshold e > N(I) >= 1 for DI-92 (`W64-V`, DI-101/102) | Skip the collapsed e=0 level (DI-102) and produce one uniform finite integer N(I) >= 1 such that every source of residual e > N(I) admits a good second source g with dev_{\overline\varphi_g}(X_g^{>e}) <= e. |
| G3 and dimension-one G2 | [Individual exponential losses](docs/lane-RC11-L-individual-losses.md) (RC11-L2, UM-26) | Under \(W_i+zA_{i-1}=M\) and \(W_i+W_j=M\), produce any step \(i\ge1\) with \(\dim D_i\le e\) and \(\ell_e(D_i)<(q-1)q^{i-1}c(A)\) (finite centre), or \(\dim_R(D_i)<e+i\) (infinite centre at a limit ordinal). |
| G3 falsification | `W64-K0` (FA-41/42); R_2 is closed by PR-156 | Exhibit odd K_0-torsion or fast-growth perforation keeping 2[R]-[P] outside K_0(R)^+, or close R_H: DI-103 rules out the PR-156 route, and [RC12-H](docs/lane-RC12-H-heisenberg-modules.md) proves Kdim R_H >= 2 and the affine identity at d = z-1 by separating eigen-supports with the hyperbolic twist. Open: cyclic critical R_H-modules not semisimple over S_H. |

For G2, the presentation and extension approaches are distinct. In an extension
0 -> C -> M -> R/J -> 0 with M = C + yR, an arbitrary candidate z = ya+c
uses J_a = {r : ar is in J}, not necessarily J. When aR+J=R, z generates M
exactly when r -> y a r + c r maps J_a onto C. Cyclicity modulo every nonzero
N in C only supplies a map whose image plus N is C; a single surjective map
still has to be constructed. The direct-power route must work with actual
presentation maps, not a numerical limit.
UM-18 rules out finite left endomorphism uniform dimension as the missing
input: that dimension is infinite for every nonzero torsion module here.

The RC6 source and fullness probes have not supplied a universal constructor.
Bad tails are closed under left and right multiplication, but additive closure
is unproved. The injective hull of a critical module loses the proper
lower-dimensional quotients and therefore does not by itself provide integral
recovery. These are scope checks on the attempted arguments, not a terminal
refutation or a proof that the target is impossible.

**Checks for any candidate.** Keep right multiplication order, the exact
regularity hypotheses, finite generation, arbitrary ordinal dimension and
possibly singular tails. Verify simplicity and right Noetherianity before
promoting a counterexample. A piece is checked before it enters the
whole-proof candidate, and the finished candidate is audited. Paper and formal repositories remain frozen; the
new normal-form lemma is a research reduction, not a proved terminal theorem
or a new formalization target.

G1--G3 remain **OPEN**. RC11-L targets the two losses while allowing the
annihilator to change. The construction of (9) alone leaves their top lengths uncontrolled.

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

**Reviewed source and chart wave (RC4, 19 November 2026).** Main was synchronized to the actual GitHub commit e0190db before work. Independent frozen audits passed for the source theorem (RC4-RL), the explicit colength construction after a nonzero-qualifier repair (RC4-RC), all-monic rigidity with the primary right-Groebner premise checked (RC4-RX), the full four-chart affine theorem after notation clarification (RC4-RP), and the Euler source-preimage obstruction (RC4-RE). PR-149 removes criticality and colength from the divisibility mechanism; PR-150 constructs an actual source and cofactor outside the PR-145 conditions; PR-151 retains an explicit fixed multiplier at all monic degrees; PR-152--153 close FA-39 at every input. CF-59 and the stronger product obstruction CF-60 remain true but are bypassed for this ring. DI-98 proves that the new abstract preimage hypothesis cannot be supplied universally, even in a known positive ring. RC4-V produced no new stable-deviation selector or route-changing obstruction, so no duplicate gap note was added. Universal G1--G3 remain OPEN: the missing construction is still I+HtR=R for an arbitrary cyclic critical Goldie-torsion quotient and nonzero tail. Paper and formal repositories remain frozen; none of these class results is promoted to a universal premise.
