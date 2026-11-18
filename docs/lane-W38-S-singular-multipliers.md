# A singular tail requiring matrix coefficients

Research snapshot: `itpplasma/generalized-stafford` at
`93352494172e9f6034c28a5a68b070acb2e961a9`.
Mode: REPAIR. This is a counterexample to extending the **scalar-multiplier
restriction** in PR-85, not to the unrestricted affine identity.

## Exact statement

There is a simple right and left Noetherian ring satisfying every structural
hypothesis of PR-85, with a regular anchor `d` and nonzero singular tail `t`,
such that

\[
             dR+HtR\ne R\qquad\text{for every }H\in T,
\]

where `T` is exactly the scalar twisted group algebra specified by PR-85.
An explicit multiplier in `R` does give equality. Thus an extension to
singular tails must enlarge the allowed multiplier space.

## A domain in the locally finite class

Fix a prime `p`. Let

\[
 k=\mathbb F_p(a_i,\lambda_i:i\ge1),\qquad
 K=k(y_i:i\ge1),\qquad y_i^p=a_i,
\]

where all displayed `a_i,lambda_i` are algebraically independent. The
extension `K/k` has basis the monomials
`u_g=prod_i y_i^{g_i}`, with `G=direct_sum_i F_p` and finite support,
using representatives `0,...,p-1`. Define the `k`-derivation
`delta(y_i)=lambda_i y_i`. It is well defined since the derivatives of
the relations `y_i^p-a_i` vanish. Put

\[
                  S=K[x;\delta],\qquad xb=bx+\delta(b).
\]

The skew polynomial ring over a field is a domain and has both left and
right division algorithms by degree, so it is left and right Noetherian.
For completeness, each nonzero right ideal has an element of least degree;
right division by its monic normalization leaves a smaller-degree remainder
in the ideal, hence zero. The analogous left division works because the
leading coefficients belong to the field `K`.

It is simple. Let `J` be a nonzero two-sided ideal, and choose a monic
`f=sum_j b_j x^j` of least degree in `J`. Each `u_g` is a unit of `K`, and

\[
 u_g^{-1}xu_g=x+\lambda_g,\qquad
 \lambda_g=\sum_i g_i\lambda_i\in k.
\]

Thus `u_g^{-1}fu_g-f` is in `J` and has smaller degree, so it is zero.
The ordinary polynomial `F(X)=sum_j b_j X^j` over `K` therefore satisfies
`F(X+lambda_g)=F(X)` for every `g`. Setting `X=0` gives infinitely many
distinct roots of `F(X)-F(0)` unless `f` has degree zero. The `lambda_g`
are distinct because the `lambda_i` are linearly independent over
`F_p`. Hence `J` contains a nonzero element of the field `K`, so `J=S`.

There is a scalar-twisted crossed-product decomposition

\[
                    S=\bigoplus_{g\in G}u_g k[x].
\]

Indeed the basis statement for `K/k` gives the direct sum, each `u_g`
normalizes `k[x]` by the displayed translation, and
`u_g u_h=u_{g+h} alpha(g,h)` with `alpha(g,h)` a product of the `a_i`,
in `k^times`. The group `G` is locally finite. Here the coefficient
algebra and its commutative central domain are both `k[x]`, while the
scalar twisted group algebra is the field `K` itself.

## The singular-tail obstruction

Take

\[
 R=M_2(S),\qquad B=M_2(k[x]),\qquad C=k[x]I_2,
 \qquad T=KI_2.
\]

The same grading has units `u_g I_2` and the same scalar cocycle.
The ring `R` is simple and right Noetherian; `B` is free of rank four
over the preserved central domain `C`. All PR-85 structural hypotheses
therefore hold.

Set

\[
                  d=xI_2,\qquad t=e_{11},\qquad f=0.
\]

The anchor `d` is two-sided regular. The tail `t` is nonzero and singular.
For any `H=hI_2` in `T`, the second row of `Ht` is zero. Consequently the
second row of every element in `dR+HtR` has both entries in the proper
right ideal `xS`. The identity matrix does not belong to that sum, since
`1` is not in `xS` by the skew-polynomial degree. The obstruction holds
for **every** scalar multiplier, with right cofactors unrestricted.

This also defeats scalar multipliers in the original repeated-anchor
identity at `d=xI_2`, `a=e11`, `B0=0`: the tail `ad=xe11` still has
zero second row. No assertion about arbitrary multipliers follows.

## Explicit unrestricted certificate

Write `y=y1`, `lambda=lambda1`, and `q=lambda y`. The relation is
`xy-yx=q`. In the fixed-ideal equation with `t=e11`, put

\[
 H=\begin{pmatrix}1&0\\y&0\end{pmatrix},\qquad
 V=\begin{pmatrix}1+x/\lambda&-xq^{-1}\\0&0\end{pmatrix},
 \qquad
 U=\begin{pmatrix}-\lambda^{-1}&q^{-1}\\
                   -y\lambda^{-1}&\lambda^{-1}\end{pmatrix}.
\]

All entries belong to `S`, and all products retain their displayed order.
Using `yx=xy-q`, one obtains

\[
 HtV=
 \begin{pmatrix}
 1+x/\lambda & -xq^{-1}\\
 xy/\lambda & 1-x/\lambda
 \end{pmatrix}
 =I_2-dU.
\]

Thus `1=dU+HtV`. The successful source leaves the scalar multiplier
algebra `T`. The displayed input is therefore a positive control for the unrestricted
claim. Its success requires no general G3 theorem.

## Repair status

The regular-tail proof reduces `t b` to a nonzero scalar right multiple.
For a singular tail this is algebraically impossible: multiplying on the
right cannot increase quotient-matrix rank to the full rank of a nonzero
scalar. Enlarging the multiplier space is necessary, but is not by itself
a construction. A possible replacement must choose a single matrix with
coefficient entries that separates the small zero-coordinate space of the
anchor from every residue kernel of the singular tail at once.

The first remaining gap in that replacement is simultaneous transversality
over all coefficient fibres. Simplicity supplies finitely many multipliers
whose images jointly span each fibre, and the amplified bound makes the
anchor's zero-coordinate proportion small. Neither statement supplies one
coefficient matrix that is transverse at every fibre. The scalar mixer in
PR-85 cannot do so, as the example proves.

## Verification scope

An independent proof audit passed the frozen candidate with SHA-256
`c18de8a79a5e18227dbe75ea96917628f574616ff92b8fc8dfc33cc92137de35`,
including both Noetherian sides, simplicity in every prime characteristic,
all PR-85 hypotheses, the universal scalar-multiplier obstruction and the
ordered certificate. The exact Laurent-coefficient Ore computation in
`research/lane_W38_check.py` checks the displayed certificate and a wrong-order
control; it does not replace the structural proofs. No general singular-tail
theorem or counterexample to G1, G2 or G3 is claimed.
