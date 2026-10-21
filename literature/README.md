# Literature workflow

Start with a bounded survey of the claims that determine this programme's
scope, then alternate reading with proof and counterexample work. The initial
pass must identify what is already known, the exact difference from our targets,
and the first unsupported bridge. It need not collect every related paper.
Research status remains in `../PLAN.md`.

## Storage and provenance

- `SOURCES.md` is the tracked reading queue and source ledger. Record canonical
  identifiers, precise versions, theorem/page locators, hypotheses, conclusions,
  and the implication we intend to use. Distinguish acquired, read, checked, and
  formally encoded; none implies the next.
- `pdfs/` is ignored. Reuse the existing Stafford collection by rsync from
  mailuefterl; retrieve missing sources from Zotero, arXiv, author repositories
  or publisher access where available. Retain the original library unchanged.
- `text/` is ignored extracted text for searching and navigation.
- `local-manifest.json` is an ignored inventory of relative file paths, sizes,
  checksums and acquisition provenance. It identifies exact local copies;
  duplicate hashes do not mean that different revisions are interchangeable.
- Commit our bibliography and mathematical comparison notes, not collected
  third-party PDFs, private correspondence, credentials or full extracted texts.
  Inspect a document before accepting its filename as provenance.

An initial copy of the prior Stafford corpus is a discovery aid, not a checked
bibliography. Some sources concern adjacent applications rather than the core
theorem. Verify each relevant version before citing or importing a result.

## First reading pass

1. **Structural baseline.** Stafford's original statements, subsequent generation
   results, and Coutinho's basic-element arguments. Separate ordinary ideal
   two-generation, torsion cyclicity, prescribed-source identities and stable
   range; do not infer equivalences that have not been proved.
2. **Constructive baseline.** Hillebrand--Schmale, Leykin, and Quadrat--Robertz.
   Record their algorithms, required primitives, coefficient rings, localization
   steps, reconstruction maps and known practical costs.
3. **Quantitative baseline.** Aschenbrenner--Leykin, especially Corollary 0.3 and
   Proposition 5.11. Derive the conditional fixed-source bound with the correct
   multiplication side and Bernstein degree. Do not advertise existence of a
   generic computable Weyl bound as an independent breakthrough.
4. **First structural extension.** Quantum-torus modules, subgroup localizations
   and cocycle twists. Check whether a result controls all ungraded torsion
   modules or only a finite-length subclass. Test the two-pair quantum torus.
5. **Useful presentations.** Study which reductions preserve low order, sparse
   coefficients and manageable reconstruction. Choose a downstream task before
   benchmarking; measure the cost of the transformations as well as the output.

After this pass, freeze exact candidate statements and attack the first missing
lemma. Follow citations backward for foundational inputs and forward for possible
extensions or counterexamples. Expand the collection when a named question
requires it. An unsuccessful search is not proof of novelty or open status.
