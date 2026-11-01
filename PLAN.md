# Generalized Stafford: current frontier

Updated: 1 November 2026. Mode of this wave: **REVIEW -> INTEGRATE**.
Baseline: ffe7bebf5c874af606373faa14d525c747241926. Private research; work on main.

**The unrestricted target is OPEN. No proof or counterexample is promoted by this reorganization.**
This file is the sole live status authority. Start here and follow only the
sources needed for the assigned question. The [active graph](docs/frontier-graph.yaml)
maps this target; the older [core](docs/proof-graph.yaml) and
[completion](docs/completion-proof-graph-2026-10-31.yaml) graphs retain their
component scopes.

## 1. Frozen frontier packet

**TERMINAL CLAIM S.** For every nonzero associative unital simple right
Noetherian ring R, every two-sided regular d, every nonzero a (possibly
singular), and every B in R, there exist H,U,V in R such that

    1 = dU + (B+Ha)dV.

There is no specified characteristic, central-field hypothesis, filtration,
dimension bound, domain assumption, left Noetherianity, or substitute
structural assumption. For a unit d the identity is immediate.

**ESTABLISHED FOR THE NEXT STEP.** Goldie's regular right Ore property;
the [fixed-anchor zero-offset equivalence](docs/ideal-exchange-2026-10-31.md#1-remove-the-affine-offset-and-repeated-divisor-by-one-ore-equation);
a finite filtration of every Noetherian torsion module by cyclic critical
factors; and the [ordered extension recovery](docs/cyclic-critical-reduction-2026-10-31.md#3-the-extension-calculation-retaining-the-affine-tail).
These reduce S exactly to the following one gap.

**FIRST GAP C.** If I is a proper right ideal containing a regular element,
R/I is nonzero critical, and t is nonzero, must there be H with

    I + HtR = R?

Here critical means every quotient by a nonzero submodule has smaller
ordinal Gabriel--Rentschler dimension. Critical does not mean simple.
Equivalently, for K=R/I, some k in K must satisfy K=(kt)R.
C is an equivalent target under the stated ring hypotheses, not a new
assumption that may be imported into an unconditional theorem.

**FALSIFIER.** A specified simple right Noetherian R, such an I and t,
and a proof that I+HtR is proper for EVERY H. Choosing any regular d in I
then gives a genuine failure of S at a=t, B=0. A failed scalar pencil,
bounded search, singular anchor, or nonsimple coefficient example is not
this witness.

**FORBIDDEN INFERENCES.** Full ordinal length implies generation; finite
tests imply one source for all tests; changing a source enlarges its ideal;
a quotient-category or scalar-extension certificate lifts automatically;
ordinary cyclicity implies the prescribed marked generator; a completely
prime right ideal is two-sided. Each precise obstruction and reopening
condition is in Section 4.

**CHECK.** A direct proof must produce an actual generator/certificate in R
with the displayed order. A falsifier must establish all ring hypotheses
and universal nonmembership. Review an immutable candidate using
[proof-audit](https://github.com/krystophny/prompts/blob/b17bf622cb7fc45c4e04e64fcb92bbb2d264af8b/skills/proof-audit/SKILL.md),
then independently check the composed return to S.

## 2. What is already sufficient, and what remains missing

The [short direct-quotient theorem](docs/direct-quotient-descent-2026-10-31.md)
proves S at a fixed regular anchor when Z(R) is infinite and
Kdim(R/dR) is a finite integer. This is module Krull dimension, not vector-space
dimension. In a simple unital ring the centre is automatically a field:
a nonzero central c has cR=R and therefore an inverse. Characteristic zero
already supplies central Q. The unsolved centre case is finite centre,
necessarily in positive characteristic.

These are sufficient hypotheses of this proof, not a classification of
where S is true. [Finite-centre crossed products](docs/noetherian-field-crossed-products-2026-10-31.md)
and [nonfinite-quotient finite-stage examples](docs/finite-data-compression-2026-10-31.md)
already satisfy S outside those respective restrictions. Their producer
hypotheses are not replacements permitted in terminal S.

Two former tasks are substantially reduced:

- [Additive source selection](docs/additive-rank-source-selection-2026-10-31.md)
  already handles finite source tests without a central-field assumption.
  The missing operation in the older descent is retaining the actual
  generated ideal while activating a new source.
- [Finite critical-factor assembly](docs/cyclic-critical-reduction-2026-10-31.md)
  already avoids a separate transfinite global-termination requirement.
  It does not prove C on one critical factor. Transfinite descent and
  finite-scalar activation are route-specific obstacles, not two additional
  gates that every proof of S must pass.

A direct attempt to induct on the dimension of K chooses nonzero z in Kt,
handles the smaller quotient K/zR, and reaches K=zR+yR. But zR has the SAME
critical dimension as K. Reusing C on zR to merge the generators is circular.
This is the precise failed bridge, not a failure of ordinal well-foundedness.

## 3. Next research wave: two distinct questions

These are queued research tasks, not a claim that workers continue after this
interactive audit. One controller selects and integrates a wave.

### A. Primary DISCOVER: choose source and retention together

Use the ring-only formulation. For I containing a regular element and t!=0,
put J_H=I+HtR. A proper J_H can be strictly enlarged within this family exactly
when one can choose K,v with BOTH

    (H+K)tv - Ht in I,       Kt notin J_H.

The [exchange lemma](docs/ideal-exchange-2026-10-31.md#5-the-exact-right-ideal-exchange-obligation)
is proved. A universal construction of these data would let ACC finish.
It is itself equivalent to the unresolved target, so merely assuming it is
not progress.

**First experiment:** start from an actual finite fullness certificate for t
and a regular element of I; solve for K and v jointly. Compare the existing
successful mixed commutator recovery with the fixed scalar-plane failure.
Do not choose a generic K first and silently assume the old source survives.
Permit a changed annihilator; do not demand separate recovery of the correction.

**Accept:** a proved, genuinely weaker construction lemma that supplies both
conditions, or an exact obstruction to the proposed mechanism.
**Reject:** avoidance alone, an unproved lifting/absorption premise, or another
positive class that does not test this joint operation.

### B. Independent FALSIFY: an integral obstruction to a marked generator

Use the equivalent [principal-square formulation](docs/principal-square-extension-route-2026-10-31.md).
For q=1+dR the target is

    (R/dR)^2 = (q, q(B+Ha))R,

or the integral matrix certificate

    I_2 = (d I_2)W + c r,       c=(1,B+Ha)^T.

**First experiment:** test whether an obstruction invariant survives the
integral row/column operations that retain the first coordinate and the
affine second coordinate. Ordinary noncyclicity of one principal square
already refutes S; an obstruction for all permitted marked columns also
suffices. Goldie localization makes d invertible and erases the question.

**Candidate gates:** verify simplicity/right Noetherianity and a regular
anchor before source calculations; check known producers; eliminate finite
length and finite-length heads; require an argument for ALL sources.
The [combined witness reduction](docs/proof-search-audit-2026-11-01.md#3-a-single-sharper-counterexample-packet)
allows countable R and a cyclic critical, monoform torsion witness with
zero socle and infinite-length head. This restricts witnesses derived from
failure; it adds no hypothesis to S.

**Accept:** a genuine counterexample or a computable structural obstruction
with a proved connection to the marked certificate.
**Reject:** failure in a fixed scalar plane, a nonsimple example, a nonregular
anchor, or a localization/K0 calculation that forgets the source marks.

The minimal-witness and marked-square descriptions belong to this ONE
falsifier lane. Do not staff them as duplicate searches for the same gap.

## 4. Route ledger: keep the exact failure and its reopening condition

| Attempted inference | Evidence | Reopen only with |
| --- | --- | --- |
| Full ordinal length gives an actual generator | [Affine ordinal-length control](docs/affine-ordinal-length-2026-10-31.md); a proper submodule can be isomorphic to its ambient module | A source-preserving argument annihilating the actual residual |
| Finite scalar pencils always have a good direction | [All-finite-field counterexample](docs/finite-centre-dimension-width-2026-10-31.md#3-an-actual-simple-noetherian-ring-where-every-projective-pencil-direction-fails) | Joint source/activation outside that fixed plane, with containment proved |
| Finite avoidance solves all maximal-overideal tests | [Ideal exchange, Sections 3--5](docs/ideal-exchange-2026-10-31.md) | A valid compactness/attainment theorem in the original ring, or strict exchange |
| ACC makes arbitrary source changes monotone | [Incomparable Weyl right ideals](docs/ideal-exchange-2026-10-31.md#5-the-exact-right-ideal-exchange-obligation) | The displayed retention equation as well as an outside correction |
| An idealizer endomorphism produces every required source | [Critical Weyl control](docs/cyclic-critical-reduction-2026-10-31.md#7-a-critical-endomorphism-shortcut-already-fails-in-the-first-weyl-algebra) | Allow changed annihilators and prove the new source is admissible |
| Scalar extension or one diagonal amplification descends | [Specialization](docs/finite-centre-specialization-2026-10-31.md) and [full corner-transfer scope](docs/corner-transfer-torsion-absorption-2026-10-31.md) | Actual integral descent, or all padded-anchor/supported-tail inputs of the transfer theorem |
| Unmarked cyclicity, split Ext, or stable freeness fixes the mark | [Principal-square controls](docs/principal-square-extension-route-2026-10-31.md#4-three-exact-controls-against-false-shortcuts) | A generator in the required affine source class, not just an abstract cyclic module |
| A one-sided prime/monoform obstruction contradicts simplicity | [Hereditary monoform reduction](docs/hereditary-monoform-obstruction-2026-10-31.md) | A theorem excluding that precise witness, or an actual construction |

Failed implications are retired at these scopes. No entire subject, category,
or proof method is banned. Finite-matrix checks test intermediate identities;
a finite simple ring has only unit regular anchors and cannot itself refute S.

## 5. Historical strategy and workflow rules

The [audit and primary-source discussion](docs/proof-search-audit-2026-11-01.md)
records three useful precedents: Galois characterizing permitted operations,
Poincare changing representation and verifying the bridge, and Wiles using
the exact failure of one approach to repair an earlier one. The resulting
decision is to preserve source data, seek a new operation/invariant, and
compare the outputs of failed methods against another method's missing input.
These are methodological analogies, not evidence that S is true or false.

Follow the pinned [math-frontier skill](https://github.com/krystophny/prompts/blob/b17bf622cb7fc45c4e04e64fcb92bbb2d264af8b/skills/math-frontier/SKILL.md):

1. Give creative workers Section 1 plus one mechanism; reviewers receive the
   complete frozen candidate and its actual premises.
2. The controller alone owns this PLAN, the active graph and promotion.
   Workers return evidence and edit only explicitly assigned proof files.
3. Review at the first unsupported inference; retain a valid conditional suffix.
   A result is integrated only if it changes the next proof obligation or search.
4. Use one integration commit per research wave after checking the latest head.
   Preserve concurrent work; never force-push or rewrite research history.
5. Persist a theorem, refutation, reusable lemma, route-changing obstruction,
   verified external premise or restart decision. Keep routine probes ephemeral.

## 6. Surviving results, evidence and navigation

If C is proved, the existing finite assembly yields the full affine identity
and prescribed affine cyclicity of finite Goldie-torsion modules. The
[generator ledger](docs/proof-ledger-generators-2026-11-01.md) then gives the
one-generator torsion / two-generator ideal conclusions with exact hypotheses.
Left, projective, cancellation and K-theory consequences keep their separate
opposite-side and bilateral premises.

Prime TA, arbitrary marked comparison, applications and constructive
optimization remain related programmes, not extra terminal conditions for S.
The [README](README.md) indexes the positive theorem packages. The complete
pre-reorganization [result/evidence catalogue](PLAN.history-through-2026-11-01-frontier-audit.md)
is preserved byte-for-byte (Git blob 6695f148cf8cb4e4e95b49748c67ceef7d1a1112).
Earlier archives and all proof sources remain in place.

This wave audits selected reduction arguments and workflow structure, with
separate model reviews; it does not reprove every theorem in the dossier.
The combined witness reduction has a separate scoped model audit in the
[audit record](docs/proof-search-audit-2026-11-01.md#7-integration-and-evidence-record).
No new Lean build, human review, universal computer proof or priority claim
is made. Prior checker totals and formal head 5c92c4d014bbe4148e024e345ef73b5fc60767c5
are historical records with their original scopes, not fresh verification.

The exact all-simple-ring affine target is this programme's stronger target.
It implies the classical two-generator ideal conjecture, documented for
simple Noetherian rings; those statements must not be identified without
a proved converse. The Weyl torsion conjecture and original Stafford 3.8
also retain their own historical formulations.
