# Inputs for the full paper rewrite

Collected 2 November 2026. The rewrite happens once the formal repository is
frozen (AGENTS.md, "Paper-Lean synchronization" and "Manuscript and
formal-text rules"); until then the draft `main.tex` is not edited. Each item
below is a pending correction or addition that the rewrite must apply.

## 1. Structure and content

- **Scope (Chris, 2 November 2026):** only the formalized content of
  `main.tex` (Theorem A', A, Corollaries B and C, applications),
  plus a half-page open-problems section stating G1--G3 and where E1 (infinite
  centre) and E2 (finite delta) enter. `extensions.tex` (beyond omega, the
  finite-centre testbed, the matrix-ring proof of C.3) is not part of this
  paper; its citations (Stafford 1977, 1978b, Goodearl-Warfield 1982, Lenagan
  1983, Nagata, Swan 1978) drop out.
- **Related work** cites Forster 1964, Swan 1967, Eisenbud-Evans 1973,
  Warfield 1979 and 1980, Stafford, Coutinho, Caro-Tuesta-Levcovitz 2020 and
  Bellamy 2026; Bavula is cited in its journal version (Algebr. Represent.
  Theory 13, 2010).
- **Applications as one theorem with parts**, each part mapped in
  `statement-map.yaml` to its Lean declarations
  (generalized-stafford-formal `main`):
  - (a) filtered rings (simple, `gr R` commutative Noetherian of Krull
    dimension `<= m`): Theorem A, A', Corollary B, C.1-C.3 on both sides,
    `Kdim <= m` on both sides; Lean `filteredHypotheses` ... `filteredGeneratorBounds`;
  - (b) Weyl algebra `A_n(k)`, char 0: Conjecture 3.8 (registered form), affine
    and fixed-ideal forms, torsion cyclicity on both sides (Bellamy Conj. 3.4),
    prescribed-cyclic forms, two-generation of right and left ideals (plain and
    prescribed); Lean `weyl*` (11 statements);
  - (c) `D(X)`, `X` smooth affine, char 0: Björk Problem 2.10 (two-generation of
    right and left ideals), torsion cyclicity on both sides, and the identity
    `1 = dU + (B+Ha)dV` with the Global Stafford special case
    `1 = dR + FdS`; Lean `diffOp*` (6 statements; definitions verbatim from the
    registered Global Stafford challenge). The paper example must add: "Since
    gr D(X) is a domain, so is D(X); nonzero elements are regular and torsion is
    Goldie-torsion", state Theorem A and `R = dR + HdR` for nonzero d explicitly,
    and say "finitely generated torsion module" (D(X) audit, 2 November 2026);
  - (d) simple quotients `U(g)/J`, `g` finite-dimensional over an infinite
    field: Theorem A, B, C on both sides with `Kdim <= dim g`; Lean `enveloping*`
    (7 statements);
  - (e) simple quantizations: consequence of (a) with `gr` a domain
    (`R = dR + HdR` for every nonzero `d`); Lean `filteredDomain`.
- One sentence linking (c) to the registered Global Stafford theorem
  (Palomar PALOMAR-2026-09-09-000001) and (b) to the registered Stafford 3.8
  entry (PALOMAR-2026-09-05-000007): same statements, different proofs.
- The enveloping example states `Kdim <= dim g` on both sides (matches the Lean).
- Any statement or route change re-enters research first: the written note is
  revised and re-audited, then the Lean, then the paper (AGENTS.md,
  synchronization rule 2). The rewrite starts at the formal freeze, the
  `math-paper` entry gate, in the paper repository `generalized-stafford-paper`.

## 1a. Follow the Lean route (statement map, 2 November 2026)

- **Strata:** the Lean proof uses germs and critical filtrations, not the
  Gabriel quotient functor F_e. The paper states and uses the strata facts in
  that form, mapped to the declarations the formal proof actually uses; the
  Gabriel-quotient formulation is dropped or kept only as an explanatory remark
  without claims.
- **Pencil lemma:** the Lean proves that only finitely many central lambda are
  bad (`centralPencil_injective_finite` and its reversed form in
  AlgebraicAnalysis); the draft's bounds dim X and dim X + 1 are dropped.
- **No sharpness section (Chris, 2 November 2026):** the paper states the
  theorem and its applications only. Proposition `prop:simple` and the
  examples (regularity of d, a = 0, finite generation, A_infinity, the
  non-principal ideal x^2R + (xp-1)R) are cut; the paper is not lengthened by
  boundary results. Every statement that remains is formalized, cited
  classical results included.

## 1b. Known results stated in full (Chris, 2 November 2026)

Every known result the argument uses (Goldie's theorem and its consequences,
the Krull-dimension facts, McConnell-Robson 6.3.9 for Kdim R <= omega,
Gabriel's quotient functors if still used, Stafford 1978b Thm 5.1, the
filtered-ring and D(X) facts of the applications) is stated as a numbered
environment with the reference in its header and the proof replaced by the
reference, and mapped to its Lean declaration. Definitions are stated with
their source. The 540bc57 cleanup removed some of these statements; the
writer restores them in this form.

## 2. Reader pass

- Notation block with one-line definitions: Goldie-torsion module, critical
  module, Gabriel-Rentschler dimension (deviation; finite bounds and
  `Kdim <= omega`), Gabriel quotient, germ test, regular element (two-sided).
- A strategy sentence opening every proof longer than a few lines, in
  particular Lemma `select`, the two-call descent, C.1, C.3 (base case and
  induction).
- No process narrative or Lean details in proofs; Lean only via hidden
  `\formalref`.
- Reference: docs/provenance-stafford38-human-edits.md (what the human revision
  of the Stafford 3.8 paper added and removed).

## 3. Sidedness and conventions pass

Check left versus right for every imported result and its use:
Goldie's theorem and the classical right quotient ring `Q`; the right Ore
condition for regular elements; McConnell-Robson 1.6.9, 6.4.8, 6.5.6 (filtered
Noetherianity and dimension, both sides via the opposite filtration);
Wedderburn decomposition `Q = M_s(D)` and the idempotents in C.3; the
opposite-ring argument for left-handed statements in the applications.
Check product order in every displayed identity (`x + Ht`, `(B + Ha)d`).

## 4. Citations (to finish on the local machine with the PDFs)

- `docs/manuscript/literature-check-2026-11-02.md`: works to fetch (table B)
  and DOIs to confirm (table C); Gabriel 1962 volume 90 vs Crossref 79;
  Bavula 2005 arXiv vs Algebr. Represent. Theory 13 (2009).
- `% VERIFY` items in `main.tex`/`refs.bib`: McConnell-Robson item numbers
  (1.6.9, 6.4.8, 6.5.6, §1.3, Ch. 15), Bellamy2026 bibliographic data,
  Robson1976, Bavula2005.
- `% AUTHOR CHECK against sources`: the attribution sentence (Lemma `select`
  extends Stafford's prescribed-tail argument [Stafford1982, Prop. 1.3] to
  Gabriel quotients; cyclic objects in quotient categories go back to
  [Robson1976]; the new ingredient is the two-call descent).
- Every cited claim gets a citation-ledger entry (source, item number, page,
  short quote) before submission.
- AlgebraicAnalysis citation: cite a versioned, archived release that contains
  the Goldie, filtration, Weyl, enveloping and differential-operator layers
  (none exists yet; the last archived release is v0.3.3).

## 5. Optional referee suggestions not yet applied

- Fold §2.4 into Lemma `pencil`.
- Drop the sentence "The functor F_e is never applied to R itself".

## 6. Formalization paragraph and links

- Final coverage list (which parts of the Applications theorem are formalized)
  and the pinned formal commit; regenerate `lean-links.tex` by declaration name
  through the map check (no hand-edited line numbers).
- AI-use disclosure: keep the current short text; the model names (GPT Sol 6.1,
  Claude Opus 5.5) are the authors' declaration.
- Authors: Christopher Albert, Johanna Moser, Maximilian Philipp (Graz
  University of Technology).
