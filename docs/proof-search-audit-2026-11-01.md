# Proof-search audit and restart decision

1 November 2026. Immutable research baseline:
ffe7bebf5c874af606373faa14d525c747241926.
Workflow standard:
[math-frontier at prompts b17bf622](https://github.com/krystophny/prompts/blob/b17bf622cb7fc45c4e04e64fcb92bbb2d264af8b/skills/math-frontier/SKILL.md),
with its [proof-audit companion](https://github.com/krystophny/prompts/blob/b17bf622cb7fc45c4e04e64fcb92bbb2d264af8b/skills/proof-audit/SKILL.md).
This is a durable audit and restart decision, not another live plan.
[PLAN.md](../PLAN.md) owns current status.

**Verdict.** The inspected reductions preserve the requested statement and
isolate a real open problem. The repository is substantially compliant on
evidence discipline, but only partly compliant on frontier focus, small
dependency maps and sparse integration. Repeated attempts often obtain a
weaker certificate and then encounter the same missing passage to one actual
prescribed generator. Reorganizing the search removes that avoidable
confusion; it does not prove or refute the theorem.

## 1. Exact target, scope and what has actually been reviewed

Terminal S says that for every nonzero associative unital simple right
Noetherian ring R, every two-sided regular d, every nonzero a, and every
B in R, there exist H,U,V in R with

    1=dU+(B+Ha)dV.

The tail a may be singular. There is no characteristic, centre, filtration,
dimension, domain, left-Noetherianity or replacement hypothesis. Unit anchors
are immediate. Every product is in the displayed order.

The review inspected the actual algebraic arguments in:

- [direct quotient descent](direct-quotient-descent-2026-10-31.md);
- [ring-only ideal exchange](ideal-exchange-2026-10-31.md);
- [finite cyclic-critical reduction](cyclic-critical-reduction-2026-10-31.md);
- [additive finite-source selection](additive-rank-source-selection-2026-10-31.md);
- [finite-centre width and activation boundary](finite-centre-dimension-width-2026-10-31.md);
- [principal squares and extensions](principal-square-extension-route-2026-10-31.md);
- [hereditary monoform witnesses](hereditary-monoform-obstruction-2026-10-31.md);
- [countable counterexample reflection](countable-counterexample-reflection-2026-10-31.md).

No invalid algebraic bridge was identified in the selected reduction arguments.
The categorical and literature inputs retain their cited evidence and are not
all independently reproved by this audit. This is not certification of the
entire 147-file dossier.

The short direct-quotient theorem still requires infinite centre and finite
integer Kdim(R/dR). The latter is Gabriel--Rentschler module dimension, not
finite vector-space dimension. For simple unital R its centre is already a
field: for 0!=c in Z(R), the nonzero two-sided ideal cR equals R, giving an
inverse. Hence characteristic zero already gives central Q, and removing
the central-field restriction means allowing finite centres. The
embedded-field distinction in the prime-ring intrinsic extension has a
different scope and must not be imported into this simple-ring statement.

These hypotheses are not known to describe the exact boundary of S. In
fact, [finite-centre crossed products](noetherian-field-crossed-products-2026-10-31.md)
and [nonfinite quotient examples](finite-data-compression-2026-10-31.md)
already succeed outside them. What is unresolved is simultaneous, uniform
removal for every simple right Noetherian ring, without a replacement class.

The historical comparison also needs exact wording. Caro--Levcovitz explicitly
record the conjecture that ideals of noncommutative simple Noetherian rings
are two-generated. Bellamy distinguishes Weyl torsion cyclicity from the
stronger original Stafford 3.8. Those sources do not identify S, with its
arbitrary affine tail and one-sided hypotheses, as precisely that classical
conjecture. S is this programme's stronger unrestricted target; its
[generator consumer](proof-ledger-generators-2026-11-01.md) implies the
classical ideal bound. No converse is supplied here.

Primary comparison sources:
[Caro--Levcovitz, arXiv:1005.4427](https://arxiv.org/abs/1005.4427);
[Bellamy, Sections 3 and 7](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.70373).
The latter is a historical/current-literature comparison, not an audit of
this private programme or its later formal work.

## 2. The first gap and why the existing reductions do not fill it

### The coherent part of the architecture

At a fixed regular d, the ideal-exchange note proves equivalence to

    for every t!=0, some H,u,v satisfy 1=du+Htv.

Indeed right Ore gives a regular b and c with Bd b=dc. Apply this
zero-offset property to t=adb to obtain

    1=d(u-cv)+(B+Ha)d(bv).

This retains the same d, the arbitrary offset, the nonzero possibly singular
tail, and the order of factors. Consequently S is equivalent to the
all-right-ideal property

    I contains a regular element, t!=0  ==>  exists H: I+HtR=R.

The critical-factor note reduces this to nonzero cyclic critical quotients
K=R/I. The assembly is finite by ACC and has an exact extension calculation:
if C=cR+K, cb=0, and K=(kab)R, then z=c+ka has zb=kab, recovers K,
and generates C. These are actual elements of the actual modules.

Thus the selected architecture has ONE unsupported implication:

    R simple right Noetherian, K cyclic critical Goldie-torsion, t!=0
       ==> there is k in K with K=(kt)R.

A conditional theorem taking this property as input is useful, but it cannot
be presented as a construction of the property.

### The recurring loss of information

Simplicity gives a finite fullness identity

    1=sum_i u_i t v_i.

Modulo I, this says the admissible sources collectively generate R/I.
The target requires one admissible source to generate it. The difference
lies in the independent right cofactors, which cannot simply be factored
out of the sum.

The recent work resolves some real obstacles, but their outputs have
different strengths:

| Established output | Missing information required by S |
| --- | --- |
| One source passing finitely many categorical tests | Actual generation in the original quotient |
| A cyclic submodule of full ordinal length | Vanishing of its actual residual quotient |
| A lower-dimensional quotient after selecting a source | Ability to merge a new source without losing the old one |
| A solution after scalar extension or localization | A solution over R with the required source marks |
| A cyclic principal square | A generator with first coordinate q and second coordinate in q(B+Ra) |
| Several correction slots | One correction with one right cofactor |

These are not six independent terminal conjectures. They describe information
discarded by different approaches to the same missing generator.

### The precise circular induction

For an alpha-critical K, any nonzero z in Kt gives a lower-dimensional
quotient K/zR. Suppose induction generates that quotient, reaching
K=zR+yR. The usual recovery step now asks for prescribed generation inside
zR. Every nonzero submodule of K, including zR, is still alpha-critical
of dimension alpha. The purported inductive call has returned to the
original problem at the original dimension.

The [literature audit](../literature/unrestricted-source-methods-audit-2026-10-31.md)
records this failure explicitly. A different argument may work; this
induction does not close simply by invoking ordinal well-foundedness.

The [A_2 ordinal-length control](affine-ordinal-length-2026-10-31.md)
is a particularly clear warning: in C=R/x_1R, the proper submodule
(1+x_1R)x_2R is isomorphic to C. Equal ordinal length therefore cannot mean
equality of submodules. Brookfield's actual theorem supplies a cyclic
submodule of maximal ordinal length and then dimension-dependent generator
bounds, not the missing equality:
[The length of Noetherian modules, Theorem 5.8 and Corollary 5.9](https://www.calstatela.edu/sites/default/files/length.pdf).

### What is no longer an independent global task

The additive Amitsur argument already solves finite source selection without
an infinite central field. The remaining step of the older direct proof
needs a source change that retains the auxiliary ideal; an arbitrary
noncentral replacement does not preserve that containment.

Likewise finite cyclic-critical filtration already replaces global
transfinite assembly. Critical factors can still have nonfinite dimension,
but proving C on such a factor is the precise task. The old plan's U1/U2
headings described different routes and were not a formal contradiction;
they obscured which gap the active architecture actually needs.

## 3. A single sharper counterexample packet

This section combines existing reductions; it does not postulate new ring
structure or prove that a counterexample exists.

Write G(M) for prescribed affine generation:

    for every x in M and every s!=0 in R,
    there exists h in M with M=(x+hs)R.

Write H(M) when every subquotient of M satisfies G. The hereditary-witness
note proves that H is a Serre class among finite Goldie-torsion modules.

**Combined reduction.** If S fails, there is a countable simple right
Noetherian R and a cyclic critical Goldie-torsion K=R/J such that:

1. Every nonzero submodule of K fails G.
2. Every quotient K/N with N!=0 belongs to H.
3. K has zero socle, no nonzero finite-length submodule, and an infinite-length
   head K/rad(K).
4. For one fixed t!=0, J+u t R is proper for every u in R.
5. For every regular d in J, the scalar inputs d,a=t,B=0 fail S.

K is monoform and uniform. Monoformness is already a consequence of criticality;
it is not an additional independent restriction claimed as a new result.

**Proof.** First apply countable reflection to a scalar failure. Inside that
countable ring, the hereditary-maximal-counterexample theorem supplies D
whose nonzero submodules fail G and whose proper quotients belong to H.
Choose a nonzero cyclic critical submodule K of D. Every nonzero submodule
of K still fails G. For N!=0, the injection K/N -> D/N and hereditary
closure give H(K/N). Finite-length modules and finite-head finite torsion
modules satisfy G by the existing extension/radical argument, proving
assertion 3.

Choose x and s!=0 witnessing failure of G(K), and regular b with xb=0.
Put t=sb!=0. If K=(ht)R, then (x+hs)b=ht would imply K=(x+hs)R,
a contradiction. With a cyclic generator q and K=R/J, every h has the
form qu, so no qut generates K, proving assertion 4. Goldie torsion of q
gives a regular element in J. For any such d, a scalar identity
1=dU+HtdV would give q=(qHt)dV and hence a forbidden generator.
This proves assertion 5. Criticality implies monoformness because every
nonzero submodule has the same dimension as K while every submodule of
K/N has smaller dimension. QED.

The new anchor and tail need not equal the original ones. Countable does
not mean finitely generated as a ring or finite-dimensional. No division-ring
claim for End_R(K) is made. The additional minimality properties concern
a witness derived from failure, not replacement assumptions on S.

Dependencies are exactly countable reflection, existence of a cyclic critical
submodule, and the hereditary-witness theorem. A separate model reviewer
checked the combination and factor order, followed by controller review.
This is a scoped reviewed synthesis, not a new terminal theorem.

## 4. Compliance with the math-frontier skill

### What the repository does well

The sources repeatedly distinguish conditional consumers from producers,
finite calculations from universal proof, model review from human review,
and scoped formal results from the intended theorem. The all-finite-field
pencil failure is correctly labelled a failure of a mechanism; its successful
unrestricted source is retained. The direct-quotient proof replaces the
unnecessary colon comparison rather than discarding the whole approach.
The current ideal/cyclicity historical ledger also corrects earlier
imprecision.

Recent mathematics is genuinely varied: critical filtrations, ordinal
length, countable reflection, additive ranks, actual ideal exchange,
principal squares, crossed products and corners. The history does not
justify accusing every parallel worker of duplicating the same task.

### What the current organization gets wrong

At the frozen baseline:

| Object | Measured size or scope | Consequence |
| --- | --- | --- |
| PLAN.md | 46,994 bytes, 641 lines; frontier begins at line 448 | A restart loads the result catalogue before its actual question |
| Core graph | 231 nodes, 2,867 lines, 187,510 bytes; terminal gst-weighted | A scoped earlier component inventory, not a map of unrestricted S |
| Completion graph | 37 nodes, 246 lines, 14,731 bytes | Also omits the newest critical, exchange and source-selection reductions |
| Whole tree | 147 files, 116 under docs, 2,393,910 bytes | Durable evidence needs a small current entry point above it |
| Latest generator-comparison wave | 11 commits in 3 minutes 54 seconds | One wave repeatedly edits status and literature files |

The core graph has no detected duplicate node IDs, missing listed dependency
IDs, or cycles; its maximum dependency depth is ten. The problem is scope
and relevance, not a mechanically broken DAG.

Neither old graph includes the cyclic-critical, ideal-exchange,
principal-square, additive-rank, finite-centre-dimension-width or
hereditary-monoform notes. The last of these is absent even from the old PLAN.
The old PLAN has no compact six-field frontier packet or chosen next research
mode with an acceptance condition.

From ce731f79 at 05:02:23Z to ffe7bebf at 05:06:17Z, the generator-comparison
wave changed PLAN in three commits, the source ledger in three and the
generator proof ledger in three. The corrections themselves are useful;
the fragmented integration departs from the skill's one-commit-per-wave
practice. Commit history alone does not establish which worker owned which
write, so no claim of unauthorized worker edits is inferred.

**Compliance verdict:** strong on honest evidence and exact failures; partial
on focused discovery and distinct lanes; deficient on the compact live map,
explicit next mode and sparse integration. A large archive is not itself
a violation. Treating its entire contents as the next worker's premise set
is the avoidable problem.

## 5. Historical methods with a concrete mathematical consequence

These examples justify methodological choices. They do not predict how the
named mathematicians would solve S, nor whether S is true.

### Galois: determine the power of the allowed operations

In Proposition V of his memoir, Galois follows radical adjunctions and
characterizes which reductions of the equation's group they permit, with
both necessity and sufficiency in view. The source is the memoir itself,
not the biographical introduction in the hosting volume:
[Memoir, Proposition V, printed pp. 814--815](https://mathcircle.berkeley.edu/sites/default/files/handouts/2022/Galois_0.pdf).

**Decision for this search:** retain the pair (C,Sigma), where C=R/I and
Sigma={Ht+I:H in R}. Simplicity gives Sigma R=C; the question asks whether
Sigma contains one generator. Any proposed invariant must detect an actual
restriction on admissible sources. Renaming the unknown as a source-width
invariant supplies no theorem.

### Poincare: change representation while preserving the bridge

In his first-person essay Poincare describes recognizing the transformations
of his Fuchsian-function work in non-Euclidean geometry and then verifying
the connection. He also warns that a proposition can silently change meaning
when reused later in a long argument, and that apparent certainty needs
verification:
[Mathematical Creation, pp. 1--4](https://www.jamieyorkpress.com/wp-content/uploads/bsk-pdf-manager/2017/03/Phil-of-Math-Henri-Poincares-Essay-on-Mathematical-Creation.pdf).
A [university-hosted excerpt](https://people.math.harvard.edu/~ctm/home/text/class/harvard/275/05/html/poincare.html)
contains the recognition and subsequent check.

**Decision for this search:** use the principal square or an extension class
when its integral operations become more transparent, but retain the first
coordinate and affine second-coordinate constraint. The relevant Ext
condition is a class containing a generating representative. Splitting the
extension or finding an unmarked cyclic vector does not establish that.

### Wiles: compare one route's exact failure with another route's missing input

Wiles's own account describes how identifying the obstruction to his
Kolyvagin--Flach approach led him back to the earlier Iwasawa-theoretic
approach and its repair:
[PBS/NOVA, The Proof, Wiles's account of the September 1994 repair](https://www.pbs.org/wgbh/nova/transcripts/2414proof.html).
The account supports precise comparison of methods, not a guarantee that
continued effort produces a short proof.

**Decision for this search:** compare field-free source production with the
actual retention equation. The fixed-plane failure excludes that plane;
the successful source outside it and the mixed-recovery example suggest
choosing correction and recovery together. A repair must prove both
retention and strict enlargement before ACC can be used.

## 6. Why the new plan chooses only two active mathematical questions

The primary question is the joint exchange construction. Its two equations
are an exact behavioral test for a candidate mechanism, not a sufficient
condition quietly assumed from Noetherianity. The worker begins with the
finite fullness data and regular element, and must explain how those data
force retention as well as a correction outside the old ideal.

The independent adversarial question is an integral obstruction to the
marked principal square. A noncyclic principal square suffices to refute S;
a genuinely source-sensitive obstruction can refute a marked instance
without first disproving ordinary cyclicity. The critical/hereditary
minimal witness is the normal form for this falsifier lane, not another
parallel worker repeating the same conjecture.

Known positive classes are screened before new computations. Finite simple
rings are simple Artinian, so their regular elements are units: brute-force
finite matrices cannot refute the terminal regular-anchor law. Such checks
remain useful for falsifying an intermediate formula. Finite centre does
not mean finite ring.

A result changes the frontier only if it supplies a previously missing
bridge, establishes a reusable lemma with a demonstrated route to that
bridge, or excludes a proposed mechanism at its actual scope. Another
application or increase in a finite check count does not by itself do that.
This is a search-control decision, not a judgment that the existing
applications are unimportant.

The next wave's exact packets, acceptance conditions and reopening rules
are in PLAN Sections 1, 3 and 4. No theorem of impossibility for all
possible future methods is claimed.

## 7. Integration and evidence record

The integration preserves the original PLAN byte-for-byte as
[PLAN.history-through-2026-11-01-frontier-audit.md](https://github.com/itpplasma/generalized-stafford/blob/6a427fe5a6ffdca780be6e0f4ea9336d76eefd72/PLAN.history-through-2026-11-01-frontier-audit.md),
original Git blob 6695f148cf8cb4e4e95b49748c67ceef7d1a1112.
All existing mathematical proof files, older dependency inventories,
literature records and verification scripts keep their contents.
The new PLAN is a compact dashboard; the new graph has twelve nodes for
the terminal target and its exact alternative reductions.

AGENTS now specifies one controller for status/promotion and one integration
commit after latest-head reconciliation. README is a navigation and results
index. Existing coordination issues #1 and #2 were read; both record completed
interactive work and handoff, not evidence of unattended running workers.
They are left unchanged.

Three distinct model review scopes informed the integration: mathematical
reduction audit, workflow/history/dependency audit, and historical primary-source
research. The short combined witness reduction received an additional
independent review with the full candidate argument. The controller checked
its order of construction, quantifiers and transfer back to S.

Verification for this documentation wave consists of exact archive/blob
comparison, changed-file/relative-link checks, graph schema/dependency/cycle
checks, and an independent review of the resulting frontier packet and
synthesis. Existing algebraic regression suites were not rerun because
their mathematics and scripts are unchanged and they cannot decide the
missing implication. Historical test totals are not reported as fresh runs.

No new Lean build, human mathematical review, terminal proof, terminal
counterexample, priority claim or publication gate is asserted. The
reorganization fulfills the requested audit and plan update; it does not
claim completion of the open research programme.
