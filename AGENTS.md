# Agent guidance

`CLAUDE.md` is a symlink to this file; keep them one file. Work on `main`, as
requested by Chris. Use English and preserve unrelated work.

## Research workflow: math-frontier, pinned

This repository runs the `math-frontier`, `proof-audit` and `math-paper` skills
of `krystophny/prompts` at revision `14d1e9bca6ceff1ee7c763a6e5c8ac98be5d4192`
([math-frontier](https://github.com/krystophny/prompts/blob/14d1e9bca6ceff1ee7c763a6e5c8ac98be5d4192/skills/math-frontier/SKILL.md),
[proof-audit](https://github.com/krystophny/prompts/blob/14d1e9bca6ceff1ee7c763a6e5c8ac98be5d4192/skills/proof-audit/SKILL.md),
[math-paper](https://github.com/krystophny/prompts/blob/14d1e9bca6ceff1ee7c763a6e5c8ac98be5d4192/skills/math-paper/SKILL.md)).
The skills define the three phases (research, formalization, paper) and their
gates; the sections below map them onto this project.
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

## Paper-Lean synchronization (preventing drift)

The written paper and the Lean formalization drifted apart repeatedly: repairs
landed on one side only, links used line numbers, the two sides followed
different routes (C.3 via Morita versus induction), and agreement was checked
by one-off reports instead of a failing gate. These rules apply from the
formal freeze onward (the `math-paper` entry gate); until then the paper
repository `generalized-stafford-paper` stays an empty journal template.

1. **Authority.** Once the formal repository is frozen at a commit, the Lean is
   authoritative for every statement, hypothesis and proof step of the paper.
   The audited written note is a source of exposition only (motivation,
   intuition, order), never of mathematical content absent from the Lean.
2. **Change order.** A mathematical change (statement, hypothesis, proof route,
   new or removed lemma) re-enters research for the affected lemmas: the
   written note is revised and re-audited, then the Lean, then the paper.
   Paper-only edits are allowed for exposition, citations and typography.
3. **Statement map.** The paper repository keeps `statement-map.yaml` with one
   entry per mathematical environment: paper label; fully qualified Lean
   declaration (challenge statement and library theorem); pinned formal commit;
   sha256 of the declaration's printed type at that commit.
4. **Map check (CI, failing).** A script builds the formal repository at the
   pin, prints the mapped types, and fails on any hash mismatch or missing
   declaration. Mapped declarations may live in the formal repository or in
   AlgebraicAnalysis at the pin recorded in the formal repository's manifest.
   It generates `lean-links.tex` (file and line resolved by
   declaration name), so links are never edited by hand. It fails if any
   theorem, proposition, lemma, corollary or example environment lacks a
   `\formalref`. Every statement the paper states or uses is formalized, cited
   classical results included; there is no `\noformal`. Results from the
   literature whose exact form matters are stated in full in the paper as
   numbered environments with the reference in the header and the proof
   replaced by the reference, standard textbook facts are cited inline with a
   locator, and definitions are stated with their source; the map lists each such citation (key and item) with the Lean
   declaration that formalizes it, and the supplementary shows them as a
   separate, visible tier.
5. **Proof-step mapping.** Main lemmas and descent steps map to Lean lemmas by
   neutral labels (for example Step 1-8, Lemma select); a reorganized proof on
   either side shows up as a broken mapping, not as silent drift.
6. **Citation ledger.** Every cited claim maps to a source location (item
   number, page, short quote) checked against the PDF; no citation without an
   anchor.
7. **Writer inputs.** The writer of the reader version receives: the frozen
   Lean and the statement map (authoritative); the audited note (exposition
   only); the manuscript rules and the human-revision provenance (style); the
   citation ledger (literature). Content of the note that is not in the Lean is
   cut or formalized first. The writer is not blind to the note: a text reconstructed from
   the Lean alone inherits formalization artifacts and loses motivation.
8. **Blind statement audit.** A separate auditor sees only the Lean (challenge,
   library, map) and the paper, never the note, and checks that each statement
   is exactly the Lean statement, each proof step corresponds to a mapped Lean
   lemma, and nothing is claimed beyond the Lean. A second reviewer performs the reader pass; then the human
   authors review with review boxes.
9. **Re-freeze.** Any later Lean change that alters a mapped type moves the
   pin only together with a re-audit of the affected paragraphs; the map check
   enforces this.

## Repository boundaries

- Exactly one manuscript exists, in `generalized-stafford-paper`. The earlier
  draft in `docs/manuscript/` is exposition input for the writer only; it is
  deleted once the paper repository's version is reviewed, and the citation
  ledger and rewrite inputs move there. This repository keeps notes and
  proofs, never a manuscript.

- Lean belongs in `itpplasma/generalized-stafford-formal`, never here. That
  repository owns executable verification status; `PLAN.md` owns research status.
- `docs/proof.md` is the written filtered proof; `docs/proof-graph.yaml` and the
  dated completion graph keep their component scopes. Historical notes supply
  evidence, not competing plans.
- Preserve the Stafford38 manuscript and the earlier Stafford repositories. Their
  results are inputs or comparison targets, not silently promoted here.
- No publication/Overleaf repository, external contact or public release is
  authorized. Keep process logs, scratch and caches untracked.
