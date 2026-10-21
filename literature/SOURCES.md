# Initial sources and reading queue

Acquisition recorded on 21 October 2026. This is a selective entry point into
the ignored local corpus, not a completed literature survey. Paths below are
relative to `literature/pdfs/`. `Imported` means an existing PDF was copied;
its exact edition and mathematical applicability still require inspection.

| Source | Local copy / canonical identifier | Current evidence and next question |
| --- | --- | --- |
| Stafford, *Module structure of Weyl algebras* (1978) | `mailuefterl/nextcloud/stafford1978.pdf`; DOI [10.1112/jlms/s2-18.3.429](https://doi.org/10.1112/jlms/s2-18.3.429) | Imported. Compare exact original conclusions and Conjecture 3.8 with the three predecessor projects. |
| Stafford, *Generating Modules Efficiently: Algebraic K-Theory for Noncommutative Noetherian Rings* / *On the Stable Range of Right Noetherian Rings* (1981) | `mailuefterl/nextcloud/stafford1981-generating-modules.pdf`, `stafford1981-stable-range.pdf` | Imported; title pages inspected. Verify versions; separate general simple-ring results from Weyl-specific improvements. |
| Coutinho, basic-element methods | `mailuefterl/nextcloud/coutinho1991-basic-element.pdf`, `coutinho1995.pdf`, `coutinho1998.pdf` | Imported. Identify the exact dimension and locality hypotheses in each result. |
| Hillebrand--Schmale, *Towards an effective version of a theorem of Stafford* (2001) | `mailuefterl/nextcloud/hillebrand2001.pdf`; DOI [10.1006/jsco.2001.0491](https://doi.org/10.1006/jsco.2001.0491) | Imported; title page and DOI inspected. Audit the algorithm and its source restrictions before claiming an improvement. |
| Leykin, *Algorithmic proofs of two theorems of Stafford* | `mailuefterl/open-web/leykin-2004-algorithmic-proofs-stafford.pdf`; [arXiv:math/0204303](https://arxiv.org/abs/math/0204303) | Imported. Compare the PDF version with the published algorithm and identify required primitives. |
| Quadrat--Robertz, constructive module structure | `mailuefterl/prior-search/RR-8225.pdf`, `mailuefterl/nextcloud/quadrat2014.pdf`; [author's source page](https://who.rocq.inria.fr/Alban.Quadrat/OreModules/acta14.html) | Imported. Compare report and journal versions; audit very-simple-domain hypotheses and exact reconstruction. |
| Quadrat--Robertz, computation of free-module bases (2007) | `mailuefterl/open-web/quadrat-robertz-2007-bases-free-modules.pdf`; DOI [10.1016/j.jsc.2007.06.005](https://doi.org/10.1016/j.jsc.2007.06.005) | Imported. Identify what structural splitting and basis computation already provide beyond generator counting. |
| Quadrat--Robertz, worked generator reduction | `mailuefterl/prior-search/Example4.pdf`; [author's worksheet](https://who.rocq.inria.fr/Alban.Quadrat/OreModules/Stafford/Example4.pdf) | Imported. The public worksheet reports difficult elimination and input-sensitive computation times; compare total presentation cost. |
| Aschenbrenner--Leykin, *Degree bounds for Groebner bases in algebras of solvable type* | `open-web/aschenbrenner-leykin-0710.4945v5.pdf`; [arXiv:0710.4945v5](https://arxiv.org/abs/0710.4945v5) | Corollary 0.3 and Proposition 5.11 inspected in the primary text. They bound coefficients of a solvable left ideal-membership equation by deg(f) + D(N,d). Right Weyl certificates follow via the opposite algebra. This is a conditional quantitative baseline, not a proof of our membership claim. |
| Caro--Levcovitz, *On a theorem of Stafford* | `mailuefterl/open-web/caro-levcovitz-2010-on-a-theorem-of-stafford.pdf`; [arXiv:1005.4427](https://arxiv.org/abs/1005.4427) | Imported. Check coefficient fields and compare the general two-generator question with our stronger domain identity. |
| Bellamy, *Module structure of Weyl algebras* | `mailuefterl/open-web/bellamy-2026-module-structure-weyl-algebras.pdf`; [arXiv:2510.19344](https://arxiv.org/abs/2510.19344) | Imported. Verify the exact local version; use its references to orient the survey, and check primary sources for load-bearing claims. |
| Gupta, *Representations of the n-dimensional quantum torus* | `open-web/gupta-1505.00363.pdf`; [arXiv:1505.00363v1](https://arxiv.org/abs/1505.00363v1) | Acquired; title and version checked. Check finite-length versus all-torsion scope and subgroup-localization inputs. |

## Version-level theorem comparison

For each result we use, add a short comparison containing: exact source version
and theorem/page, ring and field hypotheses, multiplication side, quantifiers,
conclusion, effective inputs, bounds, and the precise implication to our claim.
Record residual obligations explicitly. A downloaded PDF or a citation in a
survey does not discharge them.
