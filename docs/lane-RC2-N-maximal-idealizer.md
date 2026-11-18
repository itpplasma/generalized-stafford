# A maximal idealizer need not be Noetherian

All rings below are unital. For a right ideal \(A\) of a ring \(R\), its
left idealizer is the largest subring
\[
                    P=\{r\in R:rA\subseteq A\}
\]
in which \(A\) is a two-sided ideal. Write \(A_3(\mathbb C)\) for the
third Weyl algebra and \(D(X)\) for the ring of algebraic differential
operators on an affine complex variety \(X\).

**Proposition.** There is a simple bilateral Noetherian domain \(R\)
and a nonzero regular element \(d\in R\) for which the left idealizer

\[
                    P_d=\{r\in R:rdR\subseteq dR\}
\]

is neither right nor left Noetherian. One can take

\[
             R=A_3(\mathbb C),\qquad d=x_1^3+x_2^3+x_3^3.
\]

*Proof.* Realize a known non-Noetherian differential-operator ring
as a quotient of the idealizer, and lift its increasing ideal chain.

The Weyl algebra \(R=D(\mathbb A^3_{\mathbb C})\) is simple. Its PBW
filtration has associated graded ring a polynomial ring in six
variables, so \(R\) is a bilateral Noetherian domain. Thus \(d\) is
regular, and simplicity makes it full: \(RdR=R\).

Set \(C=\mathbb C[x_1,x_2,x_3]\) and

\[
                    X=\operatorname{Spec}(C/(d)).
\]

Smith--Stafford [1, Proposition 1.6, p. 234] identify the differential
operators on a closed subvariety of a smooth affine variety with the
idealizer quotient for its defining ideal. Apply that proposition to

\[
             X\subset\mathbb A^3_{\mathbb C},\qquad I=(d)\subset C.
\]

Since \(IR=dR\), their formula gives

\[
                         P_d/dR\cong D(X).                    \tag{1}
\]

The idealizer convention agrees with ours: [1, Definition 1.5,
p. 233] uses left multiplication preserving the right ideal \(IR\).
The ambient variety in Proposition 1.6 has arbitrary dimension;
no curve hypothesis is required for this application.

For this specific cubic cone, Bernstein--Gelfand--Gelfand [2,
Theorem 1, p. 169] prove that \(D(X)\) is not Noetherian. More
precisely, their proof immediately after Proposition 1 on p. 170
constructs a strictly increasing sequence of **two-sided** ideals

\[
                         J_0\subsetneq J_1\subsetneq\cdots.
\]

Its inverse images under (1) form a strictly increasing sequence of
two-sided ideals of \(P_d\). They are in particular right ideals and
left ideals. Hence neither one-sided Noetherian condition holds. \(\square\)

## Consequence for the projective formulation

The [projective fullness theorem](lane-RC1-N-projective-fullness.md)
continues to apply with \(T=P_d\). In particular, \(A=dR\) is a faithful
finitely generated projective right \(P_d\)-module, its endomorphism
ring is the simple right Noetherian ring \(R\), and

\[
                        \mu_{P_d}(A)=w_d(1).
\]

These properties do not imply that \(P_d\) is right Noetherian.
Consequently a generator theorem requiring right Noetherianity of
\(P_d\) cannot be applied universally by importing that hypothesis
from \(R\). The example does not obstruct the desired width-two
conclusion: the Weyl algebra already lies in the positive scope of
the [core theorem](core-theorem.md).

The unresolved projective route still asks for a two-generator
bound using the Noetherian endomorphism ring, with no unproved
Noetherianity assumption on the idealizer. The proposition refutes
only that automatic transfer, not G1, G2 or G3.

## Primary sources

1. S. P. Smith and J. T. Stafford, *Differential operators on an affine
   curve*, Proceedings of the London Mathematical Society (3) **56**
   (1988), 229--259. Definition 1.5 and Proposition 1.6, pp. 233--234.
   [Author-hosted original](https://sites.math.washington.edu/~smith/Research/Dops-curve.pdf).
2. I. N. Bernstein, I. M. Gel'fand and S. I. Gel'fand, *Differential
   operators on a cubic cone*, pp. 169--174. Theorem 1 and the ideal
   chain following Proposition 1, pp. 169--170.
   [Author-hosted original](https://www.math.tau.ac.il/~bernstei/Publication_list/publication_texts/BGG-Op-Cubic-cone-Usp.pdf).

This proposition is a direct application of those two results; no
originality claim is made.
