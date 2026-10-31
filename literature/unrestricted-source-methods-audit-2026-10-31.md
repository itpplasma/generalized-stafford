# Literature-guided attempt at the unrestricted prescribed-source theorem

31 October 2026. Inspected live PLAN through `9f312f16d3914e1ce4ddfd37e333b399a0b52179`, including the concurrent finite-centre width/activation result. This note records an attempted resolution requested by Chris, not a completed resolution. **No proof or counterexample to the unrestricted simple right Noetherian target was obtained.** It adds no new positive producer to PLAN and makes no novelty, independent-review, or formal-verification claim.

## 1. Target kept unchanged

For every nonzero simple unital right Noetherian ring R, every two-sided regular d, every nonzero (possibly singular) a and every B, seek H,U,V in R with

    1 = dU + (B+Ha)dV.

A counterexample must retain ALL these hypotheses and exclude ALL H,U,V, not just a bounded search or a chosen scalar family. The previous nonsimple matrix-polynomial counterexamples and the finite-centre scalar-plane obstruction do not meet that requirement.

The existing finite critical-filtration reduction remains the exact source formulation:

    K=R/I is nonzero cyclic critical Goldie-torsion, t!=0
        ==> some k in K satisfies K=(kt)R.

The source k may change its annihilator. Restricting it to images of idealizer endomorphisms is not legitimate.

## 2. Primary literature actually compared

1. S. C. Coutinho, *Generating Modules Efficiently over Noncommutative Noetherian Rings*, Transactions of the AMS 323 (1991), 843-856. In particular Proposition 4.3, Corollary 4.4, Lemma 5.2 and Theorem 5.4. Author-hosted full text: https://ic.ufrj.br/~collier/artigos/GMEfficiently.pdf .
2. G. Brookfield, *The length of Noetherian modules*, Communications in Algebra 30 (2002), 3177-3204. In particular Theorem 5.8 and Corollary 5.9, with the earlier ordinal-length inputs. Author-hosted full text: https://www.calstatela.edu/sites/default/files/length.pdf .
3. K. R. Goodearl, *Patch-continuity of normalized ranks of modules over one-sided Noetherian rings*, Pacific Journal of Mathematics 122 (1986), 83-107. In particular Lemma 1.2 and the distinction between an essential cyclic submodule and a cyclic whole module. Publisher full text: https://msp.org/pjm/1986/122-1/pjm-v122-n1-p07-p.pdf .
4. M. L. Reyes, *A one-sided Prime Ideal Principle for noncommutative rings*, Journal of Algebra and Its Applications 9 (2010), 877-919. In particular the completely-prime-right-ideal principle, Theorem 3.4, and cyclic-extension/Oka correspondence, Theorem 4.7. Author-hosted text: https://www.math.uci.edu/~mreyes/cpip.pdf .
5. G. Bellamy, *Module structure of Weyl algebras*, JLMS 113 (2026), e70373. Sections 2-3 distinguish classical stable-generator bounds, two-generated Weyl ideals, and the stronger torsion-cyclicity/same-divisor questions. https://doi.org/10.1112/jlms.70373 . The January 2026 survey is historical context, not an assessment of the programme's later formal proofs.

The older Stafford and Robson papers were traced bibliographically through these sources and the repository, but their inaccessible full texts were not silently treated as newly read. The judgments below rely on the displayed primary arguments above.

## 3. Applying the basic-element correction, with factor order retained

Coutinho's proof uses corrections through a projective source, exploiting a nonzero kernel vector and a critical subfactor to lower a residual dimension. Here is the corresponding exact elementary calculation in our setting.

Let C be a Goldie-torsion right module over a simple right Noetherian ring. Let 0!=N be a critical submodule, z in C, and a!=0. Choose regular b with zb=0. Since ab!=0 and N is faithful, choose n in N such that nab!=0. Put

    w=z+na.

Then

    w+N=z+N,                 wb=nab!=0,
    0!=(nab)R subset wR intersect N.

Criticality therefore gives

    Kdim(N/(wR intersect N)) < Kdim(N).

This is a valid field-free correction retaining the affine tail. It DOES NOT give N subset wR. Replacing the displayed strict dimension inequality by a zero quotient would assert the missing source theorem rather than prove it.

The literature's induction retains additional generators or additional subfactors until its dimension-dependent stable-generator bound is reached. Our target forbids that increase in generator count. Coutinho's finite-prime patching also preserves earlier tests by choosing maps through a two-sided ideal avoiding the next prime. In a simple ring, there is only the two-sided prime 0; the fully faithful torsion term is handled by basic dimension, not eliminated by the prime-avoidance step. The theorem does not turn that term into zero merely because the spectrum has one point.

### Exact attempted transfinite induction and its circular point

Suppose, as a trial induction hypothesis, that the prescribed-source theorem is known for all finite torsion modules of dimension less than alpha. Let K be alpha-critical and t!=0.

Faithfulness gives a nonzero z in Kt. Then Q=K/zR has dimension less than alpha, so induction gives y in Kt whose image generates Q. Thus

    K=zR+yR.

Choose regular b with yb=0. The familiar extension recovery would succeed if one could choose n in zR with

    zR=(ntb)R:

then w=y+nt is still in Kt, wb=ntb recovers zR, and hence w generates K.

But zR is itself alpha-critical and has dimension alpha, not less than alpha. The needed assertion for zR at the new tail tb is another instance of the SAME unproved critical-source problem. This is the first unsupported implication in this attempted completion. A well-founded ordinal induction cannot be invoked on an unchanged dimension. The existing finite critical-filtration assembly does not fix this base case either.

## 4. Why ordinal length does not repair that step

Brookfield's Theorem 5.8 supplies a cyclic submodule of maximal ordinal length. The repository's affine refinement preserves a prescribed source and has already been proved separately. These statements concern ordinal length, not equality of the actual submodule with its ambient module.

An exact control inside the simple Noetherian target class is already available. In R=A_2(k), characteristic zero, write p_i x_i-x_i p_i=1 and let C=R/x_1R. With q=1+x_1R,

    z=q x_2,             zR != C,             zR isomorphic to C.

Indeed C=(A_1/x_1 A_1) tensor_k A_1, and zR replaces the second factor by x_2 A_1, which is a proper right ideal isomorphic to A_1. Thus zR and C have equal ordinal length despite the nonzero residual.

It occurs in the SAME anchor family:

    d=x_1, a=1, B=0, H=p_1 x_2
    dR+HdR=x_1R+x_2R != R.

The identity nevertheless holds at these inputs for H=p_1, U=-p_1, V=1. Therefore this is a control against the length-to-equality inference, not a Stafford counterexample. No new computational or novelty claim is attached to this existing example.

## 5. Applying the one-sided Prime Ideal Principle

The maximal-counterexample method was also applied, rather than merely cited. Define G to be the class of finite Goldie-torsion modules C satisfying

    for every x in C and a!=0, some h in C has C=(x+ha)R.

G is closed under quotients. It is closed under extensions as follows. In 0->N->C->Q->0 with N,Q in G, lift a prescribed affine generator of Q to c=x+ha. Choose regular b with cb=0, and apply G for N at the nonzero tail ab to choose n with N=(nab)R. Then w=c+na satisfies wb=nab, so N subset wR and c=w-na belongs to wR. Hence C=wR.

Consequently the family

    F={right ideals I : R/I belongs to G}

is an upward-closed right Oka family by Reyes's cyclic-extension correspondence. If a counterexample exists above dR, ACC permits a maximal member P outside F, and the one-sided Prime Ideal Principle makes P a completely prime RIGHT ideal.

This is NOT a contradiction to simplicity. A completely prime right ideal need not be two-sided or maximal. The theorem says that nonzero endomorphisms of R/P are injective; it does not make every element of the prescribed source Pt or (R/P)t a generator. The reduction is compatible with the already existing cyclic-critical formulation, not a proof that its test always succeeds.

In particular one must not replace 'completely prime right ideal' by 'prime two-sided ideal' in an attempt to finish the argument using Spec(R)={0}.

## 6. Finite-centre and scalar-extension checks

The current independent note `docs/finite-centre-dimension-width-2026-10-31.md` is stronger than a bare finite-matrix warning. It realizes failure of every direction in a fixed scalar plane inside an actual simple bilateral Noetherian domain of centre F_q, with valid auxiliary descent data, while giving a successful unrestricted source at the same anchor. This rules out the proposed repair 'choose a different nonzero central scalar' for those data; it does not exclude choosing a different source together with a different activation operation.

Adjoining a central field or replacing scalars by companion matrices was considered as a way around finite pencils. A solution after scalar extension has not thereby been descended to R. The regular-representation construction naturally supplies amplified diagonal-anchor certificates. The existing corner-transfer theorem requires the full property, including padded anchors and corner-supported singular tails. An isolated diagonal-amplified certificate is not that hypothesis. No such descent theorem was established in this attempt.

This check is separate from the arbitrary-ordinal issue. Neither can be removed by declaring a finite collection of source tests to be a global generator certificate.

## 7. Result of this pass

The literature gives valid mechanisms for finite-length generation, generic/basic-element corrections, ordinal-length extraction and finite extension assembly. Applying those mechanisms with the actual quantifiers above did not supply the required exact critical-source generator.

No R,d,a,B satisfying the simple right Noetherian regular-anchor hypotheses was found for which all H,U,V are excluded. Conversely, the critical-source implication was not proved. These are the two unmet deliverables; this note is not a substitute theorem with weaker hypotheses or more correction slots.

Only this literature/attempt record is added. Existing proof sources, PLAN, formal repositories and the other sessions' results are unchanged. There was no new Lean run, independent proof audit, or execution of the other session's finite checker in this pass.
