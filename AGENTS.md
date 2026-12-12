# Agent guidance

`CLAUDE.md` is a symlink to this file. Work on `main`, in English, and preserve
unrelated work. This is the research repository of Generalized Stafford. The
manuscript lives only in `generalized-stafford-paper` and the Lean only in
`generalized-stafford-formal`.

## Workflow

The repository follows the `math-frontier` skill at
[b814cea](https://github.com/krystophny/prompts/blob/b814ceaf925f67a2a622876a43c83e5721239c98/skills/math-frontier/SKILL.md):
research here until a whole-proof candidate exists and passes its audit, then
Lean in the formal repository (published on Palomar when done), then the paper,
then aligning paper and Lean. Roles and their assignment follow the skill. The
controller assigns them and owns `PLAN.md`, the idea ledger, the task record,
the frontier graph and the README status.

| Object | File |
| --- | --- |
| current state, at most 150 lines | `PLAN.md` |
| incoming idea packets | `docs/idea-inbox.md` |
| one row per idea or result | `docs/idea-ledger.md` |
| task records | `docs/frontier-tasks.yaml` |
| load-bearing claim graph | `docs/frontier-graph.yaml` |
| frontier packet definitions | `docs/frontier-packets.md` |
| result notes | `docs/lane-<task>-*.md` |

Memory is queried, not read. From the repository root:

```sh
F=~/code/prompts/skills/math-frontier/scripts/frontier.py
python3 $F ideas comaximal pair annihilator   # one line per matching record
python3 $F dup docs/idea-inbox.md             # closest records to a packet
python3 $F check                              # plan cap, no dated plan copies
python3 research/check_frontier_state.py      # ids, links, status words
```

Read `PLAN.md`, then only the records and notes the query returns. History is
in git: never copy an old plan into the tree. A ledger row stays short (claim,
status, obstruction, reopen condition, link) and its detail goes into the note.
Persist only a theorem, a counterexample, a reusable lemma, a route-changing
obstruction, a verified external premise or a restart decision. Scratch,
probes and logs stay untracked.

Test rings for quick falsification (simple, right Noetherian): K[u^{±1};Frob]
with K the algebraic closure of F_p (centre F_p), the centre-F_p domain of
DI-86, R_P (FA-12), R_2 (PR-156), the Nagata ring T and A_n(Q). Check
simplicity before using any other ring: Weyl algebras in characteristic p and
skew Laurent rings over F_q[u_1^{±1},u_2^{±1}] with monomial twist are not
simple. All of these are already known to satisfy the conjecture
(FA-12/PR-71, PR-156, PR-64, PR-7 for the double shift ring, PR-139 for the
DI-86 domain, which is strongly Z^2-graded over a commutative Noetherian
degree-zero ring), so they can refute a mechanism but cannot show that it
does more than known producers. A discriminating test ring must lie outside
every producer, in particular outside PR-139.

Computations on these test rings go through the Singular library
`research/singular/stafford.lib` (rings with certificates, skew Euclid,
windows, generation tests, kernels, top counts), not through new scratch
scripts. A procedure that will be reused is added to the library together
with a check in `research/singular/test_stafford.sing`, and the tests pass
before the commit.

Commit with explicit paths, `git pull --rebase` before pushing, never rewrite
history. Other sessions commit to the same checkout.

## Formalization gate

No Lean is written before the whole-proof candidate has passed its audit at a
frozen commit of its note, and only for lemmas on the dependency path of the
theorem the paper will state (`formalize: required` in
`docs/frontier-graph.yaml`) once the route is stable. Building and checking
the existing formal head is always allowed.

## Mathematical conventions

- Keep full terminal quantifiers and right multiplication order. An equivalent
  critical-source, exchange or marked-square condition is an open goal, not a
  premise.
- Keep separate: finite computation and universal proof; formal proof and
  statement faithfulness; conditional consumer and construction of its
  hypothesis; special class and terminal theorem; literature theorem and
  verified applicability; review verdict and promotion.
- Distinguish abstract theorem, applications, literature attribution, formal
  verification, semantic correspondence and human review.
- Literature absence is not proof of originality. Attribute imported arguments.

## Repository boundaries

- No manuscript here and no Lean here. Paper rules are in the paper
  repository.
- `docs/proof.md` is the written filtered proof. Historical notes supply
  evidence, not competing plans.
- The Stafford38 results are inputs or comparison targets, not silently
  promoted here.
- No external contact or public release without Chris.
