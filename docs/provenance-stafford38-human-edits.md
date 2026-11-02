# Provenance: Johanna Moser's human revision of the Stafford 3.8 manuscript

Recorded 2 November 2026 from the full git history of `itpplasma/stafford38-paper`
(37 commits by `johanna.moser`, 4 September to 29 October 2026; her last content
commit `498a741`). Purpose: a precise, reusable record of what a human expert
changed in an AI-drafted proof, to guide the reader pass of the generalized
Stafford paper (AGENTS.md, "Manuscript and formal-text rules"). Classification
labels: (a) mathematical correction, (b) proof restructuring, (c) added
explanation, (d) removed text, (e) notation, (f) style, (g) references,
(h) formatting, (i) review flag. Facts only; the summary of lessons is at the end.

## Summary of lessons (controller, 2 November 2026)

- The first machine draft (`c0c436c`, 30 August 2026, about 2,100 words) was
  written to convince a checker, not a reader: no preliminaries or definitions,
  no strategy sentences, wrong conventions in places (Poisson-bracket sign,
  product index range, F = l^0 scalar case, missing n >= 1, wrong special choice
  ending the stable-cyclicity proof), unused detours (a finitely generated
  subfield k_0 reduction, a tangent-limit lemma, step scaffolding,
  componentwise involutivity), unchecked sidedness (Gabber's theorem for right
  ideals; her flag "Left vs right module arguments need to be checked
  carefully"), and unsourced literature claims.
- Her revision corrected statements and formulas, added a Notation block and
  definitions (torsion, cyclic, spectrum, vanishing locus, symplectic basis,
  valuation, minimal polynomial), added strategy sentences, removed Lean-only
  proof variants from the text, cut detours (including a corollary she had
  added herself), restated Gabber's theorem in its correct generality, and
  replaced unsourced history with precisely cited sources. She resolved review
  boxes by deleting them after accepting or rewriting the proposal.
- The result is about six times longer (12,400 words) because it explains, not
  because it hedges ("clearly/obviously/easy": 1 -> 0).

---

# HIST-2: Johanna Moser's edits in stafford38-paper (read-only catalogue)

Sources: `/home/user/stafford38-paper` (full history; `git rev-parse --is-shallow-repository` = false, fetch done, no repo edits). Per-commit diffs and word-diffs are in `/tmp/claude-0/-home-user/6f33370d-ef07-5e20-b176-9dcdc71f6fe8/scratchpad/paper4/diffs/`. Metric script: `.../paper4/metrics2.py`.

## 0. Scope facts and discrepancies

- The brief says 24 `johanna.moser` commits. The repository has **37** (author `johanna.moser`, dates 2026-09-04 to 2026-10-29). One of them, `d7395ee` (2026-10-29), is empty. Groups: 11 (Sep 4, `proof_map.tex` only), 1 (Sep 30, `b74c610`), 7 (Oct 7-16), 16 (Oct 21), 1 (Oct 28, `498a741`), 1 empty.
- Johanna's total churn: +3417 / -1713 lines across all her commits.
- The 30 `chr.albert` commits ("Update on Overleaf.") are a different git identity and are not attributed to her here.
- `human_readable_main.tex` is the only manuscript file she edited from Sep 30 on. Before that she edited `proof_map.tex` (a process/map file, now archived).
- The supplementary copy `/home/user/stafford38-supplementary/sources/paper/raw/human_readable_main.tex` is byte-identical to her last content commit `498a741`.

## 1. Per-commit catalogue

Classes: (a) mathematical correction; (b) proof restructuring; (c) added explanation/motivation; (d) removed text (kind given); (e) notation/terminology; (f) style/prose; (g) references; (h) formatting/markup housekeeping; (i) review flag/note (added category, not in the brief's list).

| commit | date | file(s) | +/- lines | classes and content |
|---|---|---|---|---|
| b5ac10d, 60101df, 854ae4d, 31eafec, 30ed9d8, 169ffb1, e79dba4, 749744d, c3db498 | 09-04 | proof_map.tex | +1/-1 each (one line) | (i)/(c): she grows a single LaTeX comment `%define left module M here...` at the proof of the noncharacteristic statement (proof_map.tex:757). Final text: "...show that it is coherent; also needed to show that M is noncharacteristic - proposition 3.4 should be written wrt M; alternatively proof imported theorem for right D modules". 10 to 145 words, all in a comment. |
| f0db806 | 09-04 | proof_map.tex | +9/-7 | (a)/(f): "Phase I" definition reworded (adds "trust-zero translation"). (a): "Part (iii) is an equality of sets, not merely a containment. Therefore $\varpi(...)=\varnothing$" becomes "Part (iii) implies $\Char(i^*M) = \varpi(...)=\varnothing$ ... and since Char(M) = Char(Q), this proves (noptover)". (i): inserts "\textit{Left vs right module arguments need to be checked carefully}". |
| e25573d | 09-04 | proof_map.tex | +1/-1 | (c): adds "i.e. \eqref{eq:dxinDir} holds" to a degenerate-case sentence. |
| b74c610 | 09-30 | human_readable_main.tex (new file, +1146), cyclicity.tex (+3/-3), references.bib (+30) | +1179/-3 | Whole-file addition of the Overleaf copy of the manuscript, with **no** AI macros (0 `\AI*`). cyclicity.tex: (h) a footnote replaced by an inline parenthesis; "Suitable choices" capitalised; (h) display punctuation. references.bib: (g) adds matsumura, coutinho, cohn, nakayama, hartshorne. The file is the first Overleaf-side manuscript; later Albert commits add markup to it. |
| 42b71b2 | 10-07 | human_readable_main.tex | +2/-2 | (a)/(e): Poisson bracket sign convention reversed: `\partial f/\partial\xi_i \cdot \partial g/\partial x_i - \partial f/\partial x_i \cdot \partial g/\partial\xi_i` becomes the opposite sign. Lean's bracket is noted to be the negative. |
| 618662a | 10-09 | human_readable_main.tex | +392/-104 (+436/-109 numstat) | Accepts 3 Albert boxes by deletion (DUP-01, ALG-07, ALG-08). (a): `R=d^{-1},F=0` becomes `F=1=\ell^0, R=d^{-1}, S=0`. (a): monic proof switched from `s\circ g^{-1}` to `s\circ g^T` (ALG-08); the sentence is left unfinished: "$s\circ g^T$ because..., whose value". (b)/(c): **new** Definition "order symbol and initial ideal" and **new** Corollary "Gabber's theorem for right ideals" (proof via the anti-automorphism tau, x_i -> x_i, d_i -> -d_i). (b): filtration definition moved up. (d): Albert's Lean-only AIaddition blocks are kept, not removed. Her commit also inserts a new box `\AIcomment{COMP-13}{Information --- no further paper edit requested...}`. |
| 2ff7107 | 10-12 | human_readable_main.tex | +77/-89 | (a): product identities corrected (ALG-02): `x_1^m p^m = \prod_{i=0}^{m-1}(E-i)`, `p^m x_1^m=\prod_{i=1}^m(E+i)`. (a): root sets for R_+ and R_- corrected to `{-1..-N}` and `{0..N-1}`. (a)/(b): FIELD-01 accepted: the reduction to a finitely generated subfield k_0 is deleted, k_0 is replaced by k everywhere (22 `k_0` occurrences before, 0 after). (b): monic proof rewritten (Gram matrix J, h^T, `s(Me_p)`, `sigma^B(tilde d)` formula). (d): deletes the `\AIremove` text of the subfield argument. |
| df7f682 | 10-12 | human_readable_main.tex | +2/-29 | (d): removes the Lean-based AIaddition "Proof as formalized in Lean: Lean argues element by element..." (the prop:x-surjective Lean proof). (a)/(c): ALG-03 accepted; the Euler-degree argument for C is replaced by "C subset A_{>=0} because no element of C contains p". (i)/(h): inserts a flag line on the "Left vs right" note (carried from proof_map). |
| ea0cd38 | 10-12 | human_readable_main.tex | +1/-1 | (c): AIadd text rewritten: "that does not change anything because Euler degree does not depend on the order of x and p". |
| 22f84df | 10-15 | human_readable_main.tex | +748/-791 | Largest single rewrite. (b)/(d): **deletes her own** 10-09 Corollary (Gabber for right ideals), the order-symbol/initial-ideal definition and the in(I) lemmas. (b)/(d): deletes the componentwise-involutivity lemma and its localisation proof (`lem:componentwise-involutive`). (a): Gabber theorem restated for a filtered ring R with commutative Noetherian gr(R) over Q, with the radical J = sqrt(Ann gr M) (ALG-01, LIT-01 content). (d): three `\begin{comment}...\end{comment}` blocks hide long passages (no AI text removed as such). (d): several AIadd Lean blocks and comparison boxes (COMP-*, GEO-*, EDIT-*) removed. (b): "Noncharacteristic H" subsection removed. (a): localisation lengths over the closed fibres (ALG-09, COMP-06) rewritten with (B_1)_q, K_inf stabilisation. (e): notation changes (`k_0[...]` to `k[...]`). |
| 8834966 | 10-16 | human_readable_main.tex | +361/-155 | (d)/(b): **deletes Lemma `lem:tangent-limit` with its proof** (formal arc in the projective closure; generic point argument), and the "Step 1/2/3" headings of the asymptotic-conormal proof. (b): theorem renamed `thm:asymptotic-conormal-formal`; a new `\begin{comment}` hides the section. (d): the C-symbol-ring paragraph deleted. (g): `\cite[II.8]{Hartshorne}` becomes `hartshorne` (bib key). (b): enumerate list of coisotropic-exclusion steps removed. (f)/(a): "Since we have established, that Y_0 is closed..." sentence. |
| 089cb1f | 10-21 | human_readable_main.tex | +38/-47 (numstat +47/-51) | (a): N0-01 accepted: "Moreover, if $n\ge1$, one may choose $F=\ell^{\deg_B d}$". Removes the N0-01 box and the ALG-04 box. (b): Proposition `prop:Uzero` changed to a Corollary; new `\begin{proposition}\label{prop:charP}` with the filtration; (c): new definition of I = dA + x^N dA and Q (`\mathcal I`), inserted before the old place. (e): `\sigma_N^B`, `\sigma^{ord}_N` indices. (h): removes a `%` commented-out remark. |
| 968dcc4 | 10-21 | human_readable_main.tex | +30/-15 (numstat) | (h)/(d): deletes LIT-01 (the 5ad625f box) and AI-02 (the appendix box); unwraps the AIadd text of the AI appendix (text kept, markup removed). (c): new Definition "Spectrum" and "vanishing locus". (c): Char(Q)=V(Ann M)=Supp M justification with a Stacks citation. |
| 94c5f35 | 10-21 | human_readable_main.tex | +46/-60 | (e)/(h): `\newtheorem{convention}` renamed "Notation"; definitions reorganised as `\begin{definition}[...]` (Cotangent space, Symplectic form, Poisson bracket, Spectrum). (c): "the vanishing locus... these sets are the (Zariski) closed sets". (f): sentences split. |
| f8d6e84 | 10-21 | human_readable_main.tex | +71/-32 | (c): new definitions: torsion/cyclic module (`def:cyclic`), nondegenerate form, U^perp, symplectic basis, valuation and minimal polynomial (algebraic-geometry block). (c): proof of Prop charP ("Q_bullet is a good filtration because Q is cyclic"). (e): P(xi_1,...,xi_n). |
| 0d90fdc | 10-21 | human_readable_main.tex | +5/-0 | (c): adds "Idea of the proof. Localize at q, so that M'=M_q is a finite module..." before the minimal-prime argument. |
| 09fe94e | 10-21 | human_readable_main.tex | +3/-5 | (b)/(c): replaces that idea with "We start by showing, by Gabber's involutivity theorem, x_1 cannot lie in any minimal prime. We then define K as the kernel...". |
| d5462e4 | 10-21 | human_readable_main.tex | +1/-0 | (f)/(a): "nonempty" emphasised in the coisotropic-exclusion hypothesis (`\textit{nonempty}`). |
| 07dcf48 | 10-21 | human_readable_main.tex | +2/-1 | (h): re-line-breaks the definition of J=I(W), B=J cap K[x]. |
| 3ddb675 | 10-21 | human_readable_main.tex | +1/-1 | (f): "We will give a proof by contradiction." |
| 8895f99 | 10-21 | human_readable_main.tex | +3/-1 | (c): adds "Fibre-conicality makes the vanishing ideal of W homogeneous in xi, which shows that the zero section over Y=pi(W) lies in W and that Y is closed and avoids H." |
| 0dad66b | 10-21 | human_readable_main.tex | +1/-1 | (c): "Involutivity assures that we can translate along W..." |
| 45bc568 | 10-21 | human_readable_main.tex | +1/-1 | same sentence, further edit. |
| 8e16bde | 10-21 | human_readable_main.tex | +0/-1 | (d): deletes the 8895f99 sentence again (churn between 8895f99 and 8e16bde). |
| 80c52f1 | 10-21 | human_readable_main.tex | +1/-1 | (f): "Suppose W != empty and ..." |
| 33fe17b | 10-21 | human_readable_main.tex | +1/-1 | (b): "We start by showing that Y x {0} = pi(W) x {0} subseteq W and Y cap H = empty." |
| cf758cc | 10-21 | human_readable_main.tex | +1/-1 | (e): `\sigma^{\mathrm{ord}}_N(\tilde d)`. |
| 498a741 | 10-28 | human_readable_main.tex (+323/-342), main.tex (deleted, -2), references.bib (+54/-1) | +377/-345 | Largest content commit after 22f84df. (g): adds bib keys lang, atiyah, vasconcelos, McConnell-Robson; cites Stacks/HTT/matsumura/coutinho/Stafford1978 at definitions; `\cite[Ch. 8.3]{coutinho}`, `\cite[§25]{matsumura}`, `\cite[Thm. VIII.1.1]{lang}`. (g)/(c): intro paragraph rewritten ("Stafford proved Conjecture 3.8..." becomes "Dixmier showed that over the first Weyl algebra A_1(k) ... at most two elements; Hillebrand and Schmale ..., Leykin ... "). (a)/(e): CYC-01 accepted; obsolete (1,0),(0,-1) choice removed; the stable-cyclicity ending now reads "Since $t_1, t_2$ were arbitrary generators, for $l = 1$ ... For $l\geq 2$ ... by the right module version of Theorem 3.7 ...", with r renamed l (e). (a): Gabber-statement and componentwise sections: "Let $R$ be a filtered ring such that gr(R) is a Noetherian commutative algebra over Q". (d): Lean `\formalref` blocks inside `\AIadd` shortened or removed (AIaddition count 0 after this commit); AIreviewlegend removed. (b): Section 9 renamed "Preliminaries and definitions from algebraic geometry", Generalizations section rewritten. (h): main.tex deleted (it was a 2-line forwarder). |
| d7395ee | 10-29 | none | 0/0 | Empty commit ("Update on Overleaf."). |

Hunks inside 618662a and 498a741 carry most of the Lean-text removals; the 35 `\AIadd` wrappers still present in HEAD are all `\formalref`/`\leandecl` reference blocks (checked: 35 of 35).

### Representative hunks (before -> after, <=3 lines each)

1. (a) f0db806, proof_map.tex: "Part~(iii) is an equality of sets, not merely a containment. Therefore $\varpi(\Char(M)\cap T^*X|_H)=\varnothing$." -> "Part~(iii) implies $\Char(i^*M) = \varpi(\Char(M)\cap T^*X|_H)=\varnothing$ ... and since Char(M) = Char(Q), this proves \eqref{eq:noptover}."
2. (a) 42b71b2: "$\frac{\partial f}{\partial \xi_i}\frac{\partial g}{\partial x_i}$ -\frac{\partial f}{\partial x_i}\frac{\partial g}{\partial \xi_i}" -> "$\frac{\partial f}{\partial x_i}\frac{\partial g}{\partial \xi_i}$ -\frac{\partial f}{\partial \xi_i}\frac{\partial g}{\partial x_i}" (bracket sign).
3. (e) 618662a: "$A_n(k)=C[p;\AIreplace{\partial_1}{\delta}]$, \AIadd{Here $\delta(x_1)=1$ ...}" -> "$A_n(k)=C[p;\delta]$, Here $\delta(x_1)=1$ and $\delta$ vanishes on $A_{n-1}(k)$." (accepts the replacement, unwraps the addition).
4. (a) 618662a, monic proof: "The Bernstein symbol of $\Phi_g(d)$ is $s\circ g^{T}$ because..., whose value at $e_1$ is $s(v)\neq0$." (sentence left unfinished; reworked in 2ff7107 to "$s_g(e_p)=s(Me_p)=s(h(e_p))=s(v)\neq0$").
5. (a) 2ff7107, Euler products: "$x_1^{m}p^{\,m}=\AIreplace{\prod_{i=1}^{m}(E-i)}{\prod_{i=0}^{m-1}(E-i)}$" -> "$x_1^{m}p^{\,m}=\prod_{i=0}^{m-1}(E-i)$" (ALG-02 accepted).
6. (b)/(a) 2ff7107, FIELD-01: "All coefficients involved belong to a finitely generated subfield $k_0\subset k$ ... replace $k$ by $k_0$" -> deleted; "$k[x,\xi]=T[x_1,\xi_1]$" (k_0 removed everywhere).
7. (b)/(a) 618662a, Gabber for right ideals (added, later deleted in 22f84df): "Corollary (Gabber's theorem for right ideals). ... $\tau(\partial_ix_i-x_i\partial_i)=\ldots=1$ ... $\sqrt{\operatorname{in}(I)}=\sigma(\sqrt{\operatorname{in}(\tau(I))})$" (new proof; deleted 22f84df).
8. (d) df7f682: `\begin{AIaddition}{Proof as formalized in Lean} Lean argues element by element instead of through the submodule $qA_{\ge0}$ ...` -> deleted (~20 lines). Albert accepted the deletion in c1ae26b.
9. (d)/(b) 8834966: `\begin{lemma}\label{lem:tangent-limit} Suppose a formal arc in the projective closure of $Y$ has generic point ...` -> deleted with its proof.
10. (d) 22f84df: `\begin{AIaddition}{Proof of Theorem~\ref{thm:asymptotic-conormal-formal} as formalized in Lean}` -> deleted; three `\begin{comment}` blocks added around long passages.
11. (a) 089cb1f (N0-01 accepted): "Moreover, if $n\ge1$, one may choose $F=\ell^{\deg_Bd}$ for a linear Weyl coordinate" (the AIcomment box deleted).
12. (a)/(e) 498a741 (CYC-01): "\AIremove{By choosing $a_1 = (1, 0), a_2 = (0, -1), f_0 = F$, we therefore see that our $T$ is stably cyclic.}" -> "Since $t_1, t_2$ were arbitrary generators, for $l = 1$ we can set $a_1 = t_1, a_2 = t_2$ and choose $f_1 = -F$".
13. (g)/(c) 498a741, intro: "\AIadd{Stafford proved Conjecture~3.8 ...}" -> "Dixmier showed that over the first Weyl algebra $A_1(k)$ with $k$ having characteristic zero, any right ideal can be generated by at most two elements \cite{dixmier}."
14. (c) 0d90fdc -> 09fe94e: "Idea of the proof. Localize at $\mathfrak q$, so that $M'=M_{\mathfrak q}$ is a finite module" -> "We start by showing, by Gabber's involutivity theorem, $x_1$ cannot lie in any minimal prime."
15. (c) f8d6e84: new text: "Let $M$ be a right $A_n(k)$-module. $M$ is \emph{torsion} if for every $m\in M$ there is ..." (new definition).
16. (e) 94c5f35: `\newtheorem{convention}[theorem]{Convention}` -> `{Notation}`.
17. (h) 498a741: `main.tex` deleted (2-line `\input{human_readable_main}` forwarder).
18. (d) 968dcc4: `\AIcomment{AI-02}{\textbf{Proposed rewrite ...}}` deleted; `\AIadd{AI-agents ...}` unwrapped.
19. (c) 8895f99 -> 8e16bde: "Fibre-conicality makes the vanishing ideal ... Involutivity then lets us translate along W" added, then deleted.

## 2. AIcomment boxes and red/blue markup

Macros (in `ai_review.tex`): `\AIadd` (red, proposed addition), `\AIremove` (blue strikethrough), `\AIreplace{old}{new}`, `\AIaddition` environment, `\AIcomment{ID}{text}` (box), `\AIreviewlegend`. Accept = unwrap/delete; resolve a comment = delete the box (the file's header says so).

Markup counts in the human file (exact `\AI...` macros):

| version | \AIadd | \AIremove | \AIreplace | \AIaddition env | \AIcomment | legend |
|---|---|---|---|---|---|---|
| 2efcd63 (Albert, Sep 30) | 15 | 8 | 10 | 1 | 17 | 1 |
| 9baed6d (Albert, Oct 2) | 104 | 30 | 67 | 3 | 39 | 1 |
| 42b71b2 (Johanna, Oct 7) | 104 | 30 | 67 | 3 | 28 | 1 |
| 22f84df (Johanna, Oct 15) | 64 | 6 | 13 | 1 | 10 | 1 |
| 498a741 (Johanna, Oct 28) | 35 | 0 | 0 | 0 | 1 | 0 |
| HEAD 0dd6189 (Albert, Nov 2) | 35 | 0 | 0 | 0 | 1 | 0 |

Box ledger (ID: who added; Johanna's resolution commit; HEAD status):

| ID | added by (commit) | Johanna resolution | HEAD |
|---|---|---|---|
| DUP-01 | Claude (808605b) | deleted 618662a (duplicate convention H removed) | gone |
| ALG-07 | Claude (808605b) | deleted 618662a; "F=1=\ell^0" adopted | gone |
| ALG-08 | Claude (808605b) | deleted 618662a; `s\circ g^T` adopted, proof rewritten 2ff7107 | gone |
| FIELD-01 | Claude (808605b) | deleted 2ff7107; k_0 argument removed | gone |
| ALG-02 | Claude (808605b) | deleted 2ff7107; product formulas corrected | gone |
| ALG-03 | Albert (808605b/422de89) | deleted df7f682; C-in-A_{>=0} rewritten | gone |
| ALG-01 | Albert (808605b) | deleted 22f84df; statement changed to radical J | gone |
| ALG-04, N0-01 | Albert (808605b, bde410e) | deleted 089cb1f; "if n>=1" text kept | gone |
| ALG-05 | Albert (bde410e) | deleted 498a741; "terminating search" text kept | gone |
| CYC-01 | Albert (bde410e; reworded 302bb3f, caa91be, 4a14bfc) | deleted 498a741; ending rewritten | gone |
| LIT-01 (two versions) | Albert (808605b, 5ad625f) | deleted 22f84df and 968dcc4; intro rewritten 498a741 | gone |
| AI-02 | Albert (6bf91c1) | deleted 968dcc4 (text unwrapped) | gone |
| AI-03 | Albert (8d88be0) | deleted by Albert 5a464d1 | gone |
| FV-01, FV-02 | Albert (f7d537c) | deleted by chr.albert 41e791a (Overleaf) | gone |
| FV-03 | Albert (02141f2, 1ee2236) | kept; she deleted and re-added the box in 498a741 | **still present (only box in HEAD)** |
| COMP-* / GEO-* / EDIT-* / ROUTE-01 / REF-01 / SCOPE-01 | Albert (422de89 etc.) | deleted in batch in 22f84df, 8834966 (Overleaf sync also deleted some) | gone |
| COMP-13 | **Johanna (618662a)** | deleted 22f84df | gone |

Pattern: the diffs show resolutions by deletion (box removed, markup unwrapped), not by reply text. Most accepted proposals were taken as written or with small rewording. Her own rewrites often replaced the proposed text (e.g. CYC-01, FIELD-01). Her commits also deleted Albert's Lean-only blocks without a box (df7f682, 22f84df, 8834966); Albert accepted one such deletion in c1ae26b. The diffs contain no explicit rejection statement. The closest to a rejection is her 8895f99 -> 8e16bde churn and the reverted Gabber corollary (618662a -> 22f84df).

## 3. Earliest machine-generated manuscript vs current version

Earliest candidate: commit `c0c436c` (2026-08-30, Christopher Albert, "Initial private discussion draft"), file `main.tex` (469 lines, title "Stafford's conjecture for Weyl algebras", date line "Private discussion draft, August 30, 2026 (not yet machine checked end to end)"). The commit has no AI markup and no attribution of generation. Its abstract claims a full proof of Conjecture 3.8 via noncharacteristic restriction and the monic quotient. `main.tex` had 19 commits; it was reduced to a 2-line forwarder at f55e98b (Oct 2) and deleted by Johanna in 498a741.

Other places searched: `archive/historical-proof-drafts` in this repo (removed ed022c1; preserved bytes from 9baed6d per its README: `main.tex` 840 lines, 0 AI macros; `proof_map.tex` 1853 lines); `/home/user/stafford38` (no paper draft; `archive/research-history/cutover-2026-09-05/original-tree` holds Lean/policy files only); `/home/user/stafford38-supplementary` (only the 498a741 snapshot). No manuscript earlier than c0c436c was found. The HEAD appendix states: "The first complete argument was written by AI agents in the style of a paper proof." That is the only in-repo statement about how the first argument was produced.

Metrics (script `metrics2.py`; Lean reference arguments removed; sentences split on punctuation; "meta" = sentence containing AI/agent/Lean/formal/review/Overleaf/author-name keywords):

| metric | earliest `c0c436c` main.tex | `498a741` (Johanna's last content; = supplementary copy) | HEAD `0dd6189` |
|---|---|---|---|
| body words (approx.) | 2076 | 12364 | 12364 |
| sentences | 146 | 628 | 628 |
| avg sentence length (words) | 14.2 | 19.7 | 19.7 |
| sections / subsections | 8 / 2 | 13 / 5 | 13 / 5 |
| displayed equations | 37 | 81 | 81 |
| \ref / \eqref count | 15 | 108 | 108 |
| forward references (label later than ref) | 0 | 26 | 26 |
| meta/process sentences | 1.4% | 5.1% | 5.1% |
| "precisely" / "exactly" | 1 / 0 | 0 / 5 | 0 / 5 |
| "note that" / "we will" | 0 / 0 | 1 / 6 | 1 / 6 |
| "clearly"/"obviously"/"easy" | 1 | 0 | 0 |
| "may" / "possibly" | 2 / 0 | 2 / 1 | same |
| first-person "we/our/us" | 16 (raw) | 175 (raw) | 175 (raw) |
| AI/agent/GPT/Claude mentions (raw) | 0 | 20 | 20 |
| Lean/formal/Mathlib mentions (raw, incl. references) | 2 | 151 | 151 |

Caveats: the raw "we" and Lean counts include text inside `\AIadd` wrappers and reference arguments. The 498a741 -> HEAD change is two sentences plus the appendix paragraph (Albert, 0dd6189).

Section list, earliest (8): Introduction; The monic quotient; Monic Weyl coordinates; The Euler residue; Noncharacteristic restriction; Asymptotic conormal directions; Coisotropic exclusion; Proof of the theorem.

Section list, HEAD (13): Introduction; Related literature; Formal verification with Lean; Preliminaries; Mapping to a normal form; $x_1$ as a surjective map; Avoiding the hyperplane $\{x_1=0\}$; Preliminaries and definitions from algebraic geometry; Proof of Theorem (asymptotic-conormal-formal); Proof of Theorem (coisotropic-exclusion); Proof of Theorem (main); Generalizations and open questions; AI-assisted research and formalization.
Section-level provenance: "AI Statement [Chris]" (present in b74c610) was replaced by "AI-assisted..." and "Related literature" in 3c0b8ac (chr.albert, Oct 21). "Formal verification with Lean" arrived in Albert's Oct 21 commits (f7d537c onward). Johanna's commits renamed section 9 and the Generalizations section (498a741). She did not add the Related literature, Formal verification or AI sections.

Proof parts rewritten by hand in her text (not in the box text):
- Monic normal form (Prop. `prop:monic`): 618662a, 2ff7107 (Gram matrix argument, M-convention, symbol formula, a_N = c argument).
- Euler/x_1 surjectivity: 2ff7107 (product identities, root sets), df7f682 (Lean-style proof removed; C subset A_{>=0}), ea0cd38.
- Noncharacteristic restriction / length comparison: 0d90fdc, 09fe94e (idea and Gabber step), 22f84df (A_r, B_r pages, localisation, K_inf), 498a741 (K_inf stabilisation).
- Coisotropic exclusion: 8895f99, 0dad66b, 45bc568, 8e16bde, 80c52f1, 33fe17b (opening of proof), 22f84df and 8834966 (fibre-conical, Y_0, closedness).
- Asymptotic conormal: 8834966 (tangent-limit lemma and its proof deleted, Step headings deleted), 22f84df (theorem restated).
- Gabber's theorem: 618662a (added right-ideal corollary), 22f84df (removed; statement generalised), 498a741.
- Stable cyclicity (torsion module): b74c610 (cyclicity.tex), 498a741 (ending rewritten).

## 4. Albert's commits in the same period that respond to her edits

- 808605b (Claude, Sep 30) and 422de89, 6f98f5d, d70659d, bcdbb55, 854f4eb (Albert, Oct 1): generated the first AIcomment boxes (AUDIT, COMP, DUP, ALG, FIELD, ROUTE, GEO, LIT ...) that Johanna later resolved.
- 71e7456 (Albert, Oct 12): "Fix Overleaf sync fallout: add required AIaddition titles, dedupe labels, drop stray text, resolve paper refs". Repairs markup damaged by her 42b71b2/618662a sync.
- c1ae26b (Albert, Oct 12): "Merge Overleaf edits (accept deletion of prop:x-surjective Lean addition); keep label and AIaddition-title fixes". Accepts her df7f682 deletion of the Lean x-surjective proof.
- 302bb3f (Albert, Oct 21): "Restore the stable-cyclicity proof and drop an unsupported Lean qualifier". Restores the "stably cyclic" conclusion, adds the clause for every generating pair and r >= 2 via Stafford's Theorem 3.7, and removes the sentence saying the formal length comparison and asymptotic conormal argument "differ technically" (added in bde410e).
- caa91be and 4a14bfc (Albert, Oct 21): "Correct the stable-cyclicity proof ending" and "Show the obsolete cyclicity sentence as an AI removal". Marks the (1,0),(0,-1) choice as AIremove and rewrites the ending as "The arbitrary-pair case together with Stafford's stable two-generator theorem therefore establishes stable cyclicity".
- bde410e (Albert, Oct 21): "Propose four statement-level corrections with review comments": N0-01 (restrict to n>=1), CYC-01 (cite Stafford's equivalence), qualification of the paper-Lean correspondence at the length comparison and asymptotic conormal, ALG-05 (terminating search over fixed F). Johanna accepted N0-01 (089cb1f), CYC-01 (498a741) and kept the ALG-05 text. The correspondence qualification was reworded in Albert's own later commits (0dd6189 changes the sentence to "where the two routes differ, the text says so").
- 1ee2236, 02141f2, 4ca29da, d0aef13, fe83690, f7d537c (Albert, Oct 21): move formal extensions and generalizations to a closing section; state the two generalizations exactly; pin Lean links; rewrite the formal-verification subsection to match formal v1.3.1; name the three Lean axioms; mark formal review proposals (FV-01..03). 41e791a (chr.albert, Overleaf) then deletes FV-01 and FV-02.
- 5ad625f (Albert, Oct 21): LIT-01 rewrite of the related-literature paragraph from a source-checked survey; Johanna deleted that box in 968dcc4 and later (498a741) rewrote the intro paragraph itself.
- 6bf91c1, 97cc95b, df7586d, 8d88be0, 5a464d1, c1215bf, c76265e, 060ccf1, d8ff17b, 495d6f6, 204f5ea (Albert, Oct 21): AI appendix and supplementary paragraph rewritten (quotes replaced by an actual author instruction, models listed, GPT/Claude credited). Johanna's 968dcc4 resolves AI-02 by deleting its box and unwrapping the text.
- 3c0b8ac (chr.albert, Oct 21): abstract rewritten; author line changed to "Christopher Albert, Johanna Moser, and Maximilian Philipp".
- 0dd6189 (Albert, Nov 2): "Describe the paper-to-Lean-to-paper workflow in the AI appendix"; the AI appendix now begins "The first complete argument was written by AI agents in the style of a paper proof".
- ed022c1 (Albert, Nov 2): removes `archive/` and stale status; `main.tex` stays deleted.

Not checked (outside this brief): the `chr.albert` Overleaf commits as human-authored changes; the proof_map.tex versions in archived `historical-proof-drafts`; all 36 non-empty Johanna diffs line by line (the classification above covers each commit and the hunks listed).
