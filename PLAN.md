# Generalized Stafford: live research state

Updated: 21 October 2026. Private repository; work on `main`.

## Scope and authority

Develop a common theorem containing the main Stafford identities from the
Weyl, Global and Symplectic settings. Keep the stronger Weyl prescribed-source
and degree-bound conclusions distinct. Stafford38 remains an independent first
paper; this repository develops the subsequent general theory.

Explicit computability is a central objective, as requested by Chris. Aim for
the broadest structural theorem supported by proof, together with a uniform
effective construction on precisely specified computable presentations. The
construction should return the actual witnesses in the original algebra,
with independently checkable certificates and explicit degree, coefficient-size
or complexity bounds where achievable. Qualitative existence and exhaustive
witness enumeration do not by themselves meet this effective objective.

The intended culmination combines a reusable proof mechanism, exact recovery
of the three predecessor developments (including separately proved controlled
Weyl sources), and genuinely new applications beyond them. Test every structural
restriction for removal or an exact obstruction. Generality, computability and
quantitative control are separate obligations; no present claim resolves every
simple Noetherian ring or every generation question.

This file is the sole live research status. `docs/proof.md` is the written
proof dossier and `docs/proof-graph.yaml` its dependency map. The initial note
is an outline, not a complete audited written proof. No publication claim is made.

## Gates

| Gate | State | Required evidence |
| --- | --- | --- |
| Exact target and scope | CANDIDATE | Check the full filtration/associated-graded interface and every quantifier. |
| Complete written abstract proof | OPEN | Lemma-by-lemma proof under weakened hypotheses, including localization, survival, source selection, induction and terminal extraction. |
| Independent mathematical audit | OPEN | Review the completed proof and its first unsupported bridge, if any. Model review and human review remain distinct. |
| Weyl and original Symplectic applications | OPEN | Explicit structural hypotheses and exact conclusion comparison. |
| Global differential-operator application | OPEN | Exact PBW, domain, finite Krull dimension and simplicity inputs, including field and zero-dimensional cases. |
| Laurent–Euler example | OPEN | Complete admissibility and separation proofs. |
| Literature and contribution comparison | OPEN | Audit exact prior statements and what is new beyond Stafford38; background citations are not novelty evidence. |
| Effective construction and bounds | OPEN | Specify effective presentations and required primitive algorithms; construct exact witnesses, prove termination and certificate correctness, and seek explicit bounds. Compare with existing constructive Stafford algorithms. |
| Migrated Lean replay | PENDING | Full build, actual statement and endpoint axiom audit in the formal repository. |
| Written-to-Lean correspondence | OPEN | Match each completed written claim and application to declarations at pinned revisions. |
| Publication manuscript | DEFERRED | Stable audited scope and corresponding formal evidence before a separate paper/Overleaf repository. |

## Existing evidence and limits

A predecessor isolated Lean experiment passed a full build and endpoint axiom
audit with the weaker filtration fields. The imported renamed Lean tree is
preserved in `generalized-stafford-formal`; its own replay remains pending.
This evidence does not close the written proof, concrete applications, semantic
correspondence, or originality gates.

The candidate removes `F_0 U = k` and finite-dimensional filtration pieces.
The predecessor abstract core already used an infinite field and a Noetherian
graded domain of finite Krull dimension; do not count those as new discoveries.
No claim covers all simple Noetherian Ore domains, arbitrary reduced graded
rings, finite fields, or infinite Krull dimension. The matrix example in the
outline shows that dropping the graded-domain condition indiscriminately fails.

## Next mathematical task

The [frontier candidate report](docs/frontier-candidates-2026-10-21.md)
records the broader literature exploration requested on 21 October. It proposes
twisted-symbol and intrinsic Noetherian-domain targets, with separate matrix,
quantitative and canonical-simplicity branches. These are unproved research
candidates; they do not close any gate above or certify their originality.

For the effective branch, identify the first step of the written proof that
does not yet produce computable data. Give its input/output contract and either
construct it from independently available algorithms or state the exact missing
effective hypothesis. Bounds must account for representation and coefficients;
a degree bound alone does not make the joint witness equations linear.

Write the full abstract proof dossier and review the changed degree-zero and
localization bridges before new Lean development. Then establish the concrete
applications and compare exact conclusions. The broader targets and effective
construction remain open.
