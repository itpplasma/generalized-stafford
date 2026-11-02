# Agent guidance

`CLAUDE.md` is a symlink to this file; keep them one file. Work on `main`, as
requested by Chris. Use English and preserve unrelated work.

## Research workflow: math-frontier, pinned

This repository runs the `math-frontier` and `proof-audit` skills of
`krystophny/prompts` at revision `b17bf622cb7fc45c4e04e64fcb92bbb2d264af8b`
([math-frontier](https://github.com/krystophny/prompts/blob/b17bf622cb7fc45c4e04e64fcb92bbb2d264af8b/skills/math-frontier/SKILL.md),
[proof-audit](https://github.com/krystophny/prompts/blob/b17bf622cb7fc45c4e04e64fcb92bbb2d264af8b/skills/proof-audit/SKILL.md)).
Use the installed skills when available; this section maps them onto local files.
Local definitions, conventions and verifiers stay authoritative.

| Skill object | Local file |
| --- | --- |
| current map / dashboard | `PLAN.md` |
| frozen frontier packet | `PLAN.md` Section 4 (`P-S`, `P-C1`, `P-Dω`, `P-G2`) |
| machine task record | `docs/frontier-tasks.yaml` |
| small load-bearing claim graph | `docs/frontier-graph.yaml` |
| failed routes, blacklist, reopen conditions | `docs/idea-ledger.md` |
| integration check | `python3 research/check_frontier_state.py` |

### Start of a session

1. Read `PLAN.md` Sections 1--5 and the chosen entry of `docs/frontier-tasks.yaml`.
2. Read that entry's packet, `inputs` and the idea-ledger rows for its cell.
3. Load history, archived plans, literature and reviews only when the task
   names them or at integration. The archives are not a reading prerequisite.

Name the task id and exactly one mode: DISCOVER, FALSIFY, REPAIR, REVIEW or
INTEGRATE. Stop at the first unsupported inference.

### Roles

One controller owns `PLAN.md`, `docs/frontier-tasks.yaml`, `docs/idea-ledger.md`,
`docs/frontier-graph.yaml`, the README status and promotion. Workers return
evidence and edit only the task's `allowed_files` (repo-relative). Parallel
lanes must be different mechanisms; idle capacity beats correlated duplication.

- **creative:** the packet and one mechanism only, not the repository narrative.
- **falsifier:** exact claim, weakest hypotheses, the required counterexample
  data and the PLAN candidate filter.
- **reviewer:** an immutable candidate (commit SHA plus path), named audit
  scopes, the proof-audit output format. Do not reveal the hoped-for verdict.
- **implementer:** an already reviewed statement, allowed files and a
  behavioral oracle. Implementation and Lean never substitute for review.

### Formalization gate

No Lean is written for a result until its written proof is finished AND has
passed an independent proof-audit (PASS or applied REPAIR) at a frozen commit
of the canonical note. The formal repository maps declarations to that frozen
note; a later change to the note reopens the gate for the affected lemmas.
Exploratory Lean probes stay local and uncommitted. Building and verifying the
EXISTING formal head is always allowed.

Necessity is a second, independent condition. Formalize a lemma only if it lies
on the dependency path of the final theorem the paper will state, as recorded in
`docs/frontier-graph.yaml` (node field `formalize: required`), and only after the
controller records that the route is stable: no ready or running lane is expected
to replace that lemma (for example, a removal of E1 or E2 rewrites the descent).
Side results, alternative producers, obstructions, controls and corollaries that
no final theorem consumes are not formalized. When unsure, wait.

### Cycle record

Every worker returns, and every integration commit body contains:

```text
TASK / MODE / RESULT:
CLAIM AND SCOPE:
EVIDENCE:
FIRST GAP: none | exact implication
SURVIVING CONDITIONAL SUFFIX:
NON-CLAIMS:
LEDGER: new or changed idea-ledger row ids
NEXT DISTINCT ACTION:
```

### Repair before abandoning

Name the first invalid implication, keep the sound suffix as a conditional,
ask whether a changed object, category, filtration or source repairs it, and
retire only the exact defeated inference. Record it in the idea ledger with
the input that would reopen it. A reopened route must cite that input.

### Persistence

Persist only a theorem, a counterexample, a reusable lemma, a route-changing
obstruction, a verified external premise or a restart decision. Lane evidence
goes in `docs/lane-<task>-*.md` (or `research/lane_<task>_*.py`); routine probes,
scratch and logs stay untracked. A special class is persisted only when it tests
a named mechanism of a ledger row. Do not create a note restating a known boundary.

### Integration (one reviewed wave, one commit)

1. Minimize the proof's dependencies; remove superseded assumptions.
2. Separate logical dependencies from exploratory history.
3. Retire only the defeated inference; update ledger rows and reopen conditions.
4. Freeze review inputs; run the result's checker, then
   `python3 research/check_frontier_state.py` and `git diff --check`.
5. Update `PLAN.md`, the task record and the graph once; select the next
   highest-information task.

Inspect the remote head first, reconcile concurrent work, use an expected-head
check and a non-forced update, and never rewrite history. Archive a replaced
PLAN byte-for-byte as `PLAN.history-through-<date>-<topic>.md`.

An open handoff is not a stop while a ready task remains. Stop only at a checked
terminal proof, a checked terminal refutation, or a reviewed hard stop naming
the missing external input.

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

## Manuscript and formal-text rules

Learned from the human revision of the Stafford 3.8 manuscript
([provenance](docs/provenance-stafford38-human-edits.md)); apply them before a
text goes to human co-authors.

1. **Reader pass, separate from correctness.** After a proof is written, a
   reviewer checks that every non-standard term is defined (a short notation
   block), every proof longer than a few lines opens with one strategy
   sentence, and no process words, agent narrative or Lean details appear in
   the mathematical text. Short means no detours and no hedging, never missing
   definitions or missing strategy.
2. **Sidedness and conventions are named audit scopes.** Every proof-audit
   checks left versus right modules and ideals for each imported theorem, sign
   conventions and index ranges; identities with signs or indices get an exact
   computer-algebra spot check.
3. **Cut detours before freezing.** Remove every lemma, reduction or
   generalization the final argument does not use before a proof is frozen for
   audit.
4. **Literature claims need a primary source with a location.** "X proved Y"
   requires a cited item number checked against the source; otherwise write
   what the source states ("X remarked that ...") or omit it.
5. **Review interface for human authors.** Propose changes to a human author's
   text only as identified review boxes; never rewrite it silently. The author
   resolves each box by accepting or deleting it.
6. **Lean stays out of proofs.** The paper links to Lean only through hidden
   `\formalref` macros; the formal repository does not refer to the paper.

## Repository boundaries

- Lean belongs in `itpplasma/generalized-stafford-formal`, never here. That
  repository owns executable verification status; `PLAN.md` owns research status.
- `docs/proof.md` is the written filtered proof; `docs/proof-graph.yaml` and the
  dated completion graph keep their component scopes. Historical notes supply
  evidence, not competing plans.
- Preserve the Stafford38 manuscript and the earlier Stafford repositories. Their
  results are inputs or comparison targets, not silently promoted here.
- No publication/Overleaf repository, external contact or public release is
  authorized. Keep process logs, scratch and caches untracked.
