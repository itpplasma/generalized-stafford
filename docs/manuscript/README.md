# Theorem A manuscript draft

Draft (1 November 2026, wave 3) of a paper presenting the audited canonical
core theorem (`docs/core-theorem.md`), its module corollaries, the k-slot
transfinite bound (`docs/transfinite-descent-2026-11-01.md`), applications and
sharpness examples, with attribution to Stafford (1976, 1977, 1978, 1981, 1982).
Build: `pdflatex main && bibtex main && pdflatex main && pdflatex main`.

Status: writer draft only. Not independently reviewed as a manuscript, not
human-reviewed, not submitted. Author list to be confirmed by Chris. Bibliographic
entries marked `% VERIFY` and McConnell--Robson numbers in comments are unchecked.
No publication or external release is authorized.

Known source issues raised by the writer (to resolve before review):
- Stafford 1982 Prop. 1.3 and Stafford 1981 bounds are stated for two-sided
  Noetherian rings; attributions are exact only in that setting.
- Coutinho 1991 Cor. 8.5 gives Kdim R + 1, not Kdim M + 1.
- The Morita step G3(M_n(S)) iff G3(S) (corner transfer) was omitted pending audit.

## Update 2 November 2026 (draft v2, 22 pages)

Added Section 7.2-7.3 (generator bounds beyond omega; transfinite testbeds and the
one-anchor transfer) and Section 10 (finite-centre testbed R_P), and updated the open
problems, from audited lane notes only (Appendix A maps labels to docs notes).
Consistency items recorded by the writer, to resolve before review: the manuscript
uses |tr P| > 2 for 'hyperbolic' while notes vary (no root-of-unity eigenvalue;
SL_2 with tr >= 3; a single P); corner transfer (PR-10) for the domain R_P is listed
as not excluded although it may be vacuous; semilocal exclusion is per anchor; the
simplicity of C[theta;delta] is added as a hypothesis in Prop. 7.8; several worker
bodies are superseded by their audit headers (the manuscript follows the headers);
new bibliography entries (Lenagan 1983, Goodearl--Warfield 1982, Swan 1978, Nagata
1962) are unverified.

## Update 2 November 2026 (short paper, v3)

`main.tex` is now the short paper (10 pages including references): introduction,
preliminaries, germs and source selection, the two-call descent, where the
hypotheses enter, Corollary B and C.1--C.2 with proofs, C.3 with a sketch of the
Morita-free induction (proof cited to the Lean development), applications,
sharpness and a formalization note. Everything removed from the v2 draft
(beyond-omega descent, Theorem D and k-generator bounds, transfinite testbeds,
the finite-centre testbed R_P, open problems, supplementary-note appendix,
the matrix-ring proof of C.3, the unmarked/rank-room remarks and further
examples) is in `extensions.tex`, a stand-alone draft with the same preamble
whose `M-` references resolve against `main.aux` (build `main.tex` first).

Hidden Lean links: `lean-links.tex` defines `\formalref` and `\leandecl`
(pinned to generalized-stafford-formal commit 76d53dc). Default build hides
them; to print them:
`pdflatex "\def\ShowLeanDetails{}\input{main}"` (plus bibtex and two reruns).
