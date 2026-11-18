# Strategy revision from the original arguments

Task W40-M. Mode: DISCOVER. Research base: `cc3a67e`.
Integration base: `404301e`, including the concurrent W39 results.
This records the source comparison and the resulting change of proof
strategy. The mathematical statements and their scopes are in
[finite central selection](lane-W40-L-singular-selection.md) and
[Stafford's retention moves](lane-W40-S-stafford-source.md).

## 1. What the sources actually contribute

The following are methodological comparisons, not claims about what
Stafford or another author would have done on this particular conjecture.
Only the two algebraic imports listed in the selection note are premises
of its proof.

| Primary source and checked location | Useful mechanism | Consequence for this problem |
| --- | --- | --- |
| Stafford, *Module Structure of Weyl Algebras* (1978), Sublemma 2.4, pp. 432–433; Theorem 3.1, pp. 434–435 ([original](https://londmathsoc.onlinelibrary.wiley.com/doi/pdf/10.1112/jlms/s2-18.3.429)) | Recover previous generators by explicit right multiplications; preserve an exact syzygy during two-slot changes. | Require a recovery equation when merging sources. ACC alone gives no such equation. The finite-length version transfers to the rank-one row module, but its simple-submodule step is unavailable in a positive-dimensional critical quotient. |
| Tao, *Amplification, arbitrage, and the tensor power trick* (2007), opening formulation and tensor-power discussion ([text](https://terrytao.wordpress.com/2007/09/05/amplification-arbitrage-and-the-tensor-power-trick/)) | Transform an object, apply an estimate there, and recover an improved conclusion about the original object. | Use amplified fullness to control every simple fibre of one finite stage. A rank limit by itself gives no two-term certificate; a separate extraction theorem is required. |
| Tao, *245A: Problem solving strategies* (2010), items 8–10 ([notes](https://terrytao.wordpress.com/2010/10/21/245a-problem-solving-strategies/)) | Test attempted counterexamples; simplify while retaining the hard feature; remove irrelevant structure. | Keep singular tails in the test. After proving the crossed-product argument, remove the grading, scalar field and coefficient-coordinate presentation from the main theorem. |
| Tao, *Simons Lecture I* (MIT, 2007), opening structure/randomness discussion ([lecture notes](https://terrytao.wordpress.com/2007/04/05/simons-lecture-i-structure-and-randomness-in-fourier-analysis-and-number-theory/)) | Identify the structured component that prevents a generic estimate from succeeding. | The scalar-multiplier failure DI-59 is a structural failure of the permitted maps. Enlarge that family to coefficient-valued left multiplications before trying selection again. This is our application of the viewpoint, not a theorem from the lecture. |
| Gowers, *EDP14 — strategic questions* (2010), methods 3–5 and their discussion ([text](https://gowers.wordpress.com/2010/04/25/edp14-strategic-questions/)) | Construct an auxiliary problem whose solution converts into the desired object; use failed constructions to refine the next one. | Solve a prescribed-family surjection problem, then convert its solution back by an exact Ore identity. The conversion is part of the proof, not an analogy. |

A concrete successful comparison is Tao's Erdős discrepancy proof. Its
[abstract](https://arxiv.org/abs/1509.05363v6) identifies a chain of
reductions through random completely multiplicative functions, an averaged
Elliott theorem and the remaining structured case. His
[18 September 2015 explanation](https://terrytao.wordpress.com/2015/09/18/the-logarithmically-averaged-chowla-and-elliott-conjectures-for-two-point-correlations-the-erdos-discrepancy-problem/),
immediately after Theorem 1 and in the entropy-decrement discussion,
explains why the averaged input suffices and how an appropriate scale is
selected. The applicable lesson here is to prove exactly the input a
reconstruction needs. No entropy argument is imported into the ring proof.

Tao's [essay on mathematical genius](https://terrytao.wordpress.com/career-advice/does-one-have-to-be-a-genius-to-do-maths/),
opening discussion, emphasizes cumulative work and learning other tools.
Accordingly, the comparison above is tied to identifiable proof steps;
it does not supply authority for any unproved algebraic implication.

## 2. The selected strategy and its result

The selected route repairs DI-59 with the full permitted map family
\[
 \mathcal H=\{\phi_H:\tau A\longrightarrow A/dA,\quad
                         z\longmapsto Hz+dA\; :\;H\in A\}.
\]
It has four steps:

1. A finite fullness certificate gives a lower bound on the rank of the
   nonzero tail in every simple fibre. Amplification makes the anchor's
   rank defect smaller by any prescribed factor.
2. These two bounds give a local surjection onto \(D+1\) copies of the
   target, where \(D\) bounds the relevant central support dimension.
3. Baidya's Theorem 2.4(2)(a) selects one surjective member of the
   same family. Thus the outcome remains a single allowed multiplier.
4. If \(f\beta=de\) and the selected map gives
   \(1=dP+Ht\beta Q\), reconstruct the requested expression as
   \[
                 1=d(P-eQ)+(f+Ht)\beta Q.
   \]

Applying the matrix factorization directly to simple left modules
removes all grading and field assumptions from this argument. The
remaining theorem is PR-88: cofinal finite central subrings with
uniformly bounded Noetherian maximal support, separately at each
regular nonunit anchor. It covers singular tails. Its crossed-product
corollary needs no scalar cocycle or global bound on the coefficient
ring's dimension; one principal support controls each input.

This is a new producer in the dossier, with no claim of originality.
It is not an unrestricted extension of PR-85: the latter does not need
the new invariant-ring and support hypotheses for its regular-tail
conclusion. Both statements retain their own scopes. The concurrent
PR-86 constant-separation theorem likewise keeps its broader coefficient
scope and its minimum constant-rank threshold. PR-88 removes that
threshold under its added support hypotheses. Its final multiplier
family should not be contrasted with PR-86's final family: both allow
multipliers in the whole ring. The circle grading supplies an explicit
control below the constant threshold, with support dimension zero.

The separate Stafford rereading gives PR-89: an explicit recovery lemma
and its finite-length transfer to \(L=vR\). It does not contribute a
premise to PR-88, and the graph keeps these mechanisms separate.

## 3. Reviewed boundary and next distinct input

The finite-central-stage premise cannot be made universal. The Weyl
centralizer argument in the selection note proves DI-61: no subring of
\(A_1(\mathbb Q)\) containing both generators is finite over a central
commutative subring. That Weyl algebra is already a positive G3 example.
Consequently a universal continuation must replace the selection
framework or prove a new coverage result combining different producers.

For Stafford's route the exact missing construction is equation (7) of
the source note: construct the correction \(y\) so that it both
completes the required spanning and satisfies
\(\operatorname{ann}_R(y)+bR=R\). The finite-length proof supplies
this condition through a simple submodule. Replacing that submodule by
a positive-dimensional critical one loses the recovery equation.

The next useful universal input must therefore provide source recovery
on general critical quotients, or a global selector not requiring the
finite central stages excluded by DI-61. An equivalent reformulation,
a normalized rank limit, or success on finitely many simple quotients
does not supply that input. These are precise boundaries of the routes
examined here; they neither refute G3 nor exhaust other possible methods.

The unrestricted G1–G3 claims remain open. No further step in this wave
is merely a missing calculation or a check of an existing theorem's
hypotheses. The completed results have written proofs and scoped model
audits; they have no new Lean formalization or human review.
