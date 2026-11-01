# Generator bounds, hypotheses, and Stafford priority — status 2026-11-01

This is a comparison/status note, not a new theorem, a new Lean build, a proof of unrestricted TA/C1, or a historical priority certificate. The live theorem and open-problem authority remains ../PLAN.md. The comparison draws on the precise written results and the separate formal repository, with a status snapshot no later than 2026-11-01.

## 1. The two distinct generator questions

Write mu_R(M) for the minimum number of right-module generators, for a finite module M.

- A **right ideal** I is a submodule of R_R. If mu_R(I) <= 2 then I=aR+bR.
- A **Goldie-torsion module** C is a module whose elements become zero after localization at regular elements (equivalently every element has a regular right annihilator in our prime right Goldie setting). Its **cyclicity** means C=cR, so mu_R(C)=1 for nonzero C. It does NOT say that a nonzero right ideal is principal.
- Over a right Ore **domain**, for a nonzero a in a right ideal I, the quotient I/aR is a torsion module. Torsion cyclicity gives I/aR=(b+aR)R, hence I=aR+bR. Over a simple right Noetherian ring with zero divisors, a nonzero right ideal need not contain any regular element (for example E_11 M_2(k)). The separate prime-affine-generation argument uses normalized Goldie rank; under its all-anchor hypotheses its generator bound yields at most two for right ideals. Do not apply the domain quotient I/aR argument to arbitrary nonregular a.
- The stronger **same-divisor** (S38) source identity is 1=dU+HdV for every nonzero d in a domain; for prime/right Goldie rings the anchor must be regular. Its prescribed-affine refinement is 1=dU+(B+Ha)dV for every regular d, every a!=0 (a may be singular), and any B. The affine statement implies the one-source formulation but is stronger than ordinary cyclicity by retaining specified offsets and tails.

## 2. Historical separation (do not merge these claims)

- Stafford 1978, *Module structure of Weyl algebras*, Theorem 3.1: every right/left ideal of A_n(k) is at most **two-generated**; Theorem 3.7: every finite torsion A_n-module at most **two-generated**. Theorem 3.9 has rank + 1 phenomena. These remain historical results, not new deductions.
- Stafford's **full Theorem 3.1** is stronger than the bare ideal count: for a right ideal (I=aA_n+bA_n+cA_n) and nonzero (d_1,d_2), it provides (f,g) with (I=(a+cfd_1)A_n+(b+cgd_2)A_n). The two corrections and their independently prescribed right tails are important: this is a **three-to-two** reduction, not a one-source, same-divisor identity. Bellamy (2026), Section 3, prints the exact theorem. The current simple-ring source theorem should not be called a new proof of historical Weyl two-generation; its novel scope, if any, lies in the stronger torsion/source statement and broader ring classes.
- Stafford's Conjecture 3.8 (p. 438) asks, for each nonzero d in A_n(k), for a source F with A_n=dA_n+FdA_n. This is **stronger than** the bare conjecture that every finite torsion A_n-module is cyclic, as Bellamy's 2026 survey explains.
- The separate Stafford38 formal project reports a Lean proof of Conjecture 3.8 over characteristic-zero fields, every Weyl rank, and an additional fixed-source strengthening with its precise coordinate quantifiers. The human paper-to-Lean semantic review remains a separate gate. Do not attribute this proof to Stafford 1978.
- The general conjecture that every left or right ideal in an arbitrary simple Noetherian ring is two-generated is distinct again. Proving the unrestricted cyclic-torsion / prescribed-source statement would be stronger; it has NOT been established by this project as of this snapshot.

Primary links: Stafford (1978) https://doi.org/10.1112/jlms/s2-18.3.429 ; Bellamy (2026), Section 3, https://doi.org/10.1112/jlms.70373 ; Caro--Levcovitz (2010) https://arxiv.org/abs/1005.4427 ; Stafford38 formal repository https://github.com/itpplasma/stafford38-formal.

## 3. Exact proved/currently written positive producers and EXTRA assumptions

A *single fixed regular anchor* conclusion is different from a theorem for all anchors; module/ideal generator consequences require the latter.

| Producer / ring class | Extra hypotheses over a simple right Noetherian ring | Claimed conclusion and scope | Verification layer |
| --- | --- | --- | --- |
| Abstract direct-quotient theorem | An **infinite central field**, a **regular chosen anchor d**, and **finite integer right Gabriel--Rentschler dimension of R/dR** | Full prescribed-affine identity at that d, singular nonzero a allowed, arbitrary B. If the finite-quotient hypothesis holds for ALL regular anchors, every finite Goldie-torsion module is cyclic and all right ideals are <=2-generated. No filtration required for the abstract theorem. | Written proof and scoped model reviews; general categorical version not identical to a fresh formal Lean endpoint. |
| Filtered core | Simple algebra over infinite central field; exhaustive unital nonnegative multiplicative filtration with **actual associated graded a commutative Noetherian domain of finite Krull dimension** | Full identity for all nonzero d,a (a domain) and all B. Adapters include Weyl, suitable D(X), simple PBW/TDO and simple filtered symplectic quantization rings. Simplicity must be verified; symbol geometry alone does not imply it. | The central filtered domain-symbol core is in generalized-stafford-formal; broader applications/adapters are distinct written deductions. |
| Central-finite symbol extension | Infinite central field plus filtered/symbol finiteness and finite-dimensional commutative Noetherian central-symbol control; associated graded may have zero divisors/nilpotents | Written full regular-anchor identity and relevant module corollaries. Simple quotients of U(g) are included under the stated producer; primitive quotients need not be simple. | Written argument and separate audit; NOT an automatic Lean implication for this broader ring class. |
| Intrinsic dimension extension | Prime/right Noetherian with **infinite centre** and finite intrinsic anchor dimension, plus exact torsion-category hypotheses | Torsion absorption (nonzero two-sided annihilator), becoming full identity in the simple case. No embedded central field needed; not arbitrary ordinal dimension. | Written proof and scoped review; no universal formal conclusion. |
| Field crossed products | Faithful field action, crossed-product/twist conditions and the note's amenability input (or right Noetherianity in the dedicated producer removing it), including finite-centre examples | Full affine identity for this class, all regular anchors including singular tails; torsion module corollaries require appropriate Goldie/finite generation conditions. | Written proof, exact finite certificates; no new Lean endpoint. |
| Semilocal principal quotient | For a chosen regular d, the **module R/dR has finite-length semisimple head** | Full identity at this d, with finite simultaneous affine-source selection, without assuming infinite centre. Does not extend to every anchor merely by right Noetherianity. | Written additive-Amitsur argument; finite regression checks. |
| Finite-stage transfer | Every finite datum occurs in eligible simple stages, with regularity reflected | Scalar identity transfers beyond global Noetherianity, including certain infinite Weyl unions and the stated Nagata differential examples. Global right-ideal 2-generation does NOT follow without Noetherianity. | Written finite-data transfer and certificates. |

The 2026-10-31 finite-dimensional **field-free width** theorem gives a sum with N+1 source slots for quotient dimension at most N; it does NOT collapse the sum into one (two-term) correction. Other coefficient-family and Azumaya results use *fibre ranks*, not necessarily the ordinary simple-domain Goldie rank, and must not be advertised as arbitrary nonsimple-ring cyclicity.

## 4. Consequences, with hypotheses retained

For a right Ore **domain** satisfying S1 for all nonzero denominators, the written consequences in compact-corollaries-2026-10-31.md include:

1. **mu(C)=1** for every nonzero finitely generated torsion right module C, including prescribed-affine generator replacement.
2. **mu(I)<=2** for every finitely generated right ideal I; if R is right Noetherian, every right ideal. This cannot generally be improved to 1 (nonprincipal Weyl ideals exist).
3. For any finitely generated module M of Ore rank r, **r <= mu(M) <= r+1**, and mu(M)=r exactly in the free rank-r case. Hence every nonfree finite M needs r+1 generators. For the broader simple right Goldie/non-domain setting see prime-affine-generation.md and its **normalized Goldie rank**: ceil(rho(M)) <= mu(M) <= floor(rho(M))+1 under its all-anchor hypotheses; do not conflate the two rank conventions.
4. For finitely presented M of rank r, a presentation **R^2 -> R^(r+1) -> M -> 0** (not necessarily a free resolution or an injective first map): at most r+1 generators and two relation columns.
5. Additional **left Ore** hypotheses give free-summand splitting into a rank-one remainder, rank-one projective ideals represented by 2x2 idempotents. Additional opposite-side S1 hypotheses give rank>=2 cancellation and K0 classification by stable classes; unimodular-row reductions give stable K1 representatives in size 2. These are classical in the Weyl case in significant part; the new ring scopes and marked refinements require separate priority assessment.
6. For specified geometric/coefficients classes, written results include exact **Bass stable range 2**, matrix-residue cancellation, Azumaya and marked Picard/K0 generator-width classification, and explicit operators. None makes nonfree rank-one ideals principal or solves arbitrary K0/K1 computations.
7. The explicit Weyl right ideal I=x^2R+(xp-1)R is nonprincipal although I direct_sum R is free of rank 2. Thus two for ideals and the failure of rank-one cancellation are sharp even where torsion modules are cyclic.

The very short bridge from S1 to torsion cyclicity (right Ore domain, finite torsion C) is: for torsion x,y and nonzero tail t choose a regular b annihilating x and yt; apply S1 to e=tb to write 1=eu+Hev. For z=x+yHt, one gets zbv=yHev=y and x=z-yHt, hence xR+yR=zR. Merge a finite generating list. This does not prove S1 from simplicity/Noetherianity.

## 5. Frontier and evidence boundary

Unrestricted prescribed-affine source identity for every simple right Noetherian ring, arbitrary finite centre and arbitrary ordinal principal-quotient dimension, is **NOT proved and NOT disproved**. The exact remaining critical-source test is: for every proper right ideal I containing a regular element with R/I cyclic critical, and every t!=0, find H with I+HtR=R. The weaker ordinary cyclicity and the strong marked identity must remain distinguished.

The 2026-10-31 monoform/hereditary maximal-counterexample argument narrows any failure to a specified kind of cyclic torsion module; it does not construct such a module. The finite-centre scalar-plane, noncentral pencil, nonsimple coefficient and singular-anchor examples exclude *proof shortcuts* or weaker ambient classes, not the original simple regular-anchor theorem.

Proof layers are separate: (a) written mathematical argument under explicit assumptions, (b) finite computational identity checks, (c) Lean theorem endpoints in stafford38-formal and the restricted generalized-stafford-formal, (d) independent expert review and paper correspondence, (e) novelty/priority. Nothing in this 2026-11-01 status note promotes (a) or (b) to (c)-(e).

Related: direct-quotient-descent-2026-10-31.md ; proof.md ; compact-corollaries-2026-10-31.md ; prime-affine-generation.md ; cyclic-critical-reduction-2026-10-31.md ; hereditary-monoform-obstruction-2026-10-31.md ; sharp-rank-one-boundary-2026-10-31.md ; ../literature/SOURCES.md ; https://github.com/itpplasma/generalized-stafford-formal.
