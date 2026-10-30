# Generalized Stafford: live research state

Updated: 30 October 2026. Private repository; work on `main`.

This is the sole live status authority. The complete previous plan remains
in [PLAN.history-through-2026-10-21.md](PLAN.history-through-2026-10-21.md)
(original blob `5616c2f74f5b06d25d1aa436107fe6277e759f94`, from commit
`011bb2cc75021d9dabff1bf10bf739f465bc1a3c`). Its results, source boundaries
and paused tracks remain evidence, not a competing live plan.

## 1. Current objective and 30 October result

Seek a simpler proof of a more general relative basic-element theorem:
compress full-denominator torsion in a fixed generator slot, then account
sharply for gluing across prime strata. The two-sided-spectrum generation
conjecture C1 remains open.
The aim is an independently useful mechanism, not another list of simple
algebras satisfying the same Stafford identity.

Chris accepts the written candidates as working premises for discovery.
Research on simplification and gluing proceeds alongside independent
validation and priority checks; those checks still gate promotion, not
exploration. No formal, semantic, human-review or originality evidence is
inferred from this working premise.

The current relative argument is
[Relative Stafford compression through full Ore denominators](docs/relative-full-ore-2026-10-30.md).
**Status: complete written proof candidate, self-audited only; not a new
independent model audit, not human-reviewed, not Lean-verified, and not an
established novelty claim.** It develops an earlier relative-compression
idea; the unavailable earlier proof packets are not audit evidence here.

### Relative theorem A

Let R be right Noetherian with an infinite central field, and S a right Ore
denominator set of regular, full elements (R s R=R for s in S). If d in S
has finite integer right Krull dimension Kdim(R/dR), then for every a in S
and B in R,

    1 = d U + (B + H a) d V

has witnesses in R. Write mu_R(M) for the least number of right generators
of M. The proof carries finite epic-germ tests. If all
principal S-quotients have finite integer dimension, finitely generated
S-torsion modules are cyclic and

    mu_(R S^-1)(M tensor_R R S^-1) <= mu_R(M)
                                  <= mu_(R S^-1)(M tensor_R R S^-1)+1.

Gabriel quotients and their section modules stay inside the S-torsion
category. R is not an object there, so F(R) is not used: source maps are
epic module germs. An explicit subquotient proof of the mixed-anchor colon
bound keeps its quotients S-torsion. These interfaces need independent audit.

### Local-centre theorem LC

For every nonzero commutative Noetherian local Q-algebra (C,m) of finite
Krull dimension, let R=A_n(C) be the Weyl algebra on n pairs and put

    kappa=C/m, A=A_n(kappa), D=Frac(A),
    z(M)=dim_D((M/Mm) tensor_A D).

The note derives, for every finitely generated right M,

    z(M) <= mu_R(M) <= z(M)+1.

The proof covers every finite n and every finite central dimension at once,
including singular/nonreduced C. In particular it covers all
k[t_1,...,t_m]_(t_1,...,t_m), not only m=1,2,3. For n>=1,
R^z direct_sum R/x_1R proves sharpness at every z>=0. At n=0 ordinary
Nakayama improves the result to equality.
The finite-dimensional qualification on local C is redundant by the
[local dimension theorem](https://stacks.math.columbia.edu/tag/00KQ);
removing it would simplify the statement, not extend its scope.

The application checks S=R\mR: fullness by PBW coefficient extraction,
regularity through the m-adic layers, and Ore localizability by the
classical polycentral-prime theorem. Nakayama is used over R S^-1, NOT
over R. No flatness of M over C or generic openness of successful
corrections is assumed. Tails must belong to S; a central nonunit tail
gives an explicit negative control.

**This does not prove global C1.** It does not glue different central
maximal ideals, remove noncentral prime links, settle all ordinal
strata, or solve comparison for arbitrary singular matrix inputs.

## 2. Evidence and completion gates

| Item | Status at this checkpoint | Remaining obligation |
| --- | --- | --- |
| Relative full-Ore theorem A | WRITTEN CANDIDATE; SELF-AUDITED | Independently reconstruct the restricted quotient category, epic-germ criterion, escape, second call and extraction. |
| Local-centre theorem LC | WRITTEN CONSEQUENCE OF A | Independently audit PBW fullness, Ore regularity/localizability, dimension finiteness, local residue ring, lifting and sharpness. |
| Exact finite regressions | PASSED: 1,052 assertions | These check identities and examples, not abstract categories or universal correctness. |
| New Lean implementation | NOT STARTED | Implement only in generalized-stafford-formal after the written audit; existing formal statements do not cover nonsimple relative R. |
| New semantic correspondence | OPEN | Independent concrete definitions of S-torsion, full denominator sets, local-centre Weyl algebras and residue rank. |
| Novelty/priority | OPEN | Compare the relative statement and local-centre count against Stafford/Robson, general generator bounds and differential-operator literature. |
| Human review | OPEN | No human or editorial acceptance is inferred. |
| Publication | DEFERRED | No submission, release or registration authorized/performed. |

Run `python3 research/check_relative_full_ore.py`; the tracked
[receipt](research/relative-full-ore-results-2026-10-30.json) records its
exact rational/PBW checks, command and counts. These include coefficient
extraction, certificates, module recovery, independent PBW multiplication,
colon subquotients and activated pencils. A matrix negative control has
quotient lengths 1,1,2: the colon maximum concerns Krull dimension, not length.

## 3. Active frontier: compression and excision

Both targets below are **unproved**. Simplification requires an improvement
lemma that does not hide the original Stafford theorem in an assumption.

### Direct controlled lifting

Keep R,S as in A and fix d in S with finite Kdim(R/dR). For every a in S,
f=B+Ha in R satisfying a finite admissible test list, and
e=Kdim(R/I)>=0 with I=dR+fdR, seek g in Ra and L in S such that

    fdL in dR,    Q=dR+gdLR,    Kdim(R/Q)<=e,

and q_I gdL is epic in the e-th Gabriel quotient of S-torsion modules;
q_I is the canonical source germ for R/I. A subsequent pencil f+lambda g
must retain the prescribed tests.
**First gap:** construct g,L directly with both the dimension bound and
this epic top germ. Section 5 of A currently does so by a second recursive
Stafford call. Its colon lemma and activated pencil then give strict
dimension improvement while retaining f in B+Ra.

Invoking the full affine theorem A is circular as a simplification:
choose fdT in dR, L=Tad and a'=adTa; A at offset zero and tail a'
already supplies g with Q=R. The new lemma must avoid that invocation.
Well-founded minimality can replace finite induction only conditionally.
An ordinal extension needs an invariant detecting zero, the exact-sequence
maximum bound, and finite top tests detecting strict descent, including
at limit levels. Well-foundedness alone supplies none of these; composition
length does not satisfy the needed maximum bound.

### Fixed-source gluing over a global centre

Let C be any nonzero commutative Noetherian Q-algebra of finite Krull
dimension, n>=0, R=A_n(C), and M any finitely generated right R-module.
For every maximal ideal m of C put

    D_m=Frac(A_n(C/m)),
    z_m(M)=dim_(D_m)((M/Mm) tensor_(A_n(C/m)) D_m).

Let j be the Jacobson dimension, namely the dimension of MaxSpec(C)
with its induced Zariski topology, not ordinary dim(C). The benchmark is

    mu_R(M) <= sup_m z_m(M)+j+epsilon_n,
    epsilon_0=0,    epsilon_n=1 for n>=1.

Start with semilocal C, where j=0, and finitely many central fibres.
**First gap:** local q-generator surjections must yield one global
surjection R^q -> M with the same free source. Descent of the target or
of a projective source does not supply q global generators. Preserve
integral relations and any specified columns; do not assume successful
corrections are Zariski open. Test nonflat specialization, the Weyl--cusp
kernel, disjoint successful parameter sets and projective complements.
Local LC alone proves no simultaneous choice at different maximal ideals.

After the semilocal test, seek an excision/basic-element theorem with an
explicit geometric cost and derive this benchmark. Compare exact bounds
and hypotheses with Stafford--Robson, Warfield, Swan and Coutinho before
claiming a new theorem. Extend to noncentral two-sided prime strata only
with a stated localization and compatibility interface, or repair C1
using an obstruction exposed by a counterexample.

### Validation and integration alongside discovery

Independently reconstruct A's restricted quotient category, epic-germ
criterion, escape, colon bound and second call, and LC's concrete adapter.
Check the original Smith Ore input and generator literature; imported
localization and filtered-dimension arguments retain their attribution.
Record the first failed implication and reopen its descendants while
preserving valid work. Formalize an audited argument only in
generalized-stafford-formal, with a separate semantic correspondence audit.

Continue autonomous proof, falsification and repair attempts toward a
sharp structural theorem. Commit and push completed mathematical
checkpoints regularly: proofs, exact counterexamples, repaired statements
or a newly isolated first gap. Keep scratch and process logs untracked.
Marked rank-sensitive comparison remains a separate theorem and need not
block landing a substantial generation theorem. Publication is not
authorized by this research instruction.

## 4. Existing proved/formal scope: unchanged

The [formal PLAN](https://github.com/itpplasma/generalized-stafford-formal/blob/main/PLAN.md)
was re-read on 30 October and remains dated 21 October. Its existing
evidence is reported here without claiming a new execution or extension.

- The commutative-symbol affine theorem, both orientations and recorded
  module consequences have native build/axiom evidence. The actual
  associated graded is a commutative Noetherian domain of finite Krull
  dimension; connectedness and finite-dimensional pieces are not required.
- Conditional projective width over bilateral Ore domains assumes scalar
  S1 and gives floor(n/r)+1 terms, including rank two in M_3. The condition
  must not be dropped. Independent semantic/human review remains open.
- The fixed-anchor package has finite-deviation and DevLEOmega endpoints
  for simple right Noetherian DOMAINS and actual module-germ tests. This
  does not cover the nonsimple full-denominator theorem in Section 1.
- The formal ledger reports 87 declaration audits and 21 source-map
  cards. These are existing, scoped results, not new verification receipts.
- Central-finite symbols, general weighted/categorical localization,
  crossed products, concrete geometric adapters and constructive Weyl
  algorithms retain their separately recorded written/formal boundaries.

The dossier [docs/proof.md](docs/proof.md) and
[docs/proof-graph.yaml](docs/proof-graph.yaml) retain their baseline scope;
the relative candidate states its own dependencies. Stafford38 and its
prescribed-source result stay independent and unchanged.

## 5. The full programme remains open

C1 asks for a torsion-sensitive generation bound controlled by two-sided
prime data rather than automatically by one-sided Krull dimension. The
strict-count and sharper rounding variants, their classical fully bounded
branches and the Goldie-torsion counterchecks are preserved in
[the frontier note](docs/two-sided-dimension-frontier.md) and the history.
LC is a sharply scoped nonsimple application, not a proof of universal C1.

U asks for sharp affine anchored comparison over arbitrary simple
bilateral Noetherian rings, beyond integral Morita partners of S1 domains.
Singular tails, integral reconstruction and marked projective complements
remain real obstructions. The conditional formal theorem is not universal U.

C2's original free-anchoring claim is refuted by the explicit idempotent
in M_2(A_1(Q)); the repaired comparison question remains separate. C3's
intrinsic local-to-global obstruction/reconstruction programme, the
semiclassical pole-order direction and the reported quantization-simplicity
work retain their precise historical evidence levels. None is promoted here.

All-ordinal descent beyond the existing finite-principal-quotient/Omega
scope, higher-dimensional finite-centre source selection, useful general
algorithms and sharp complexity bounds remain open. The prior literature
ledger, constructive work, physics-facing proposals and inversion-problem
boundaries are preserved in the history and linked tracked documents.

## 6. Publication and interpretation

The candidate principle is:

> Over a finite-dimensional Noetherian obstruction theory, torsion killed
> by full Ore denominators can be absorbed in one extra generator. In
> local-centre Weyl families, that excess is independent of the centre's
> dimension and is sharply necessary.

The intended synthesis has two structural inputs: controlled relative
compression and fixed-source excision with a quantified gluing cost.
Recover existing Stafford and commutative generation results as explicit
corollaries, and require a genuinely new, sharp consequence beyond them.
Independent mathematical validation and a primary-source priority audit
remain necessary for an established new principle. Neither a landmark
claim nor universal nonlocal/noncentral gluing has been achieved.
