# Three terms for a regular element whose scalar polynomials are full

An element \(s\) of a unital ring is **full** if the two-sided ideal it
generates contains \(1\). Write \(w_s(j)\) for the least \(q\) such that
\(I_j=C(sI_q)J\) over the ring. If a unital simple subring contains
\(s\) and a scalar field \(k\), every nonzero element of \(k[s]\)
must already be full in the ambient ring.

**Theorem.** For each prime \(p\) there is a left and right Ore domain
\(S\) over \(K=\mathbb F_p((x))\), with an element \(d\), such that
\[
   w_d(j)=j+2\quad(j\ge1),\qquad
   w_{f(d)}(1)\le 2\deg(f)+2\quad(0\ne f\in K[X]).                    \tag{1}
\]
It is an ultraproduct of two-sided Noetherian domains \(S_n\) with
\(w_{d_n}(j)=1+\lceil nj/(n-1)\rceil\). No simple unital subring
containing \(d\) in \(S\) is finitely presented over \(\mathbb F_p\).

We allow the generic element to have a one-dimensional kernel while
bounding the eigenspace at every eigenvalue. Multiplying the universal
complementary projector by a cyclic permutation preserves its image
and gives the required eigenspace bound on the entire projector variety.

*Proof.* For \(n\ge2\) let \(D_n/K\) be the central division algebra of
degree \(n\) constructed from Frobenius skew Laurent series. Let
\(z_1,\ldots,z_{n^2}\) be independent central coordinates in a fixed
\(K\)-basis of \(D_n\). The generic element \(d_n\) becomes an arbitrary
matrix \(D\) on extending scalars to an algebraic closure \(F\) of \(K\).
In this affine space use the open subset with geometric conditions
\[
   \dim\ker D\le1,\qquad
   \dim\ker(D-\lambda I)\le2\quad\text{for every scalar }\lambda .     \tag{2}
\]
The first bad locus is determinantal. For the second, impose
\(\operatorname{rank}(vD-uI)\le n-3\) with \([u:v]\in\mathbb P^1\).
This closed incidence has no point at \(v=0\). Its projection is
closed because the projective line is proper. These equations can
equally be imposed over \(K\) on left multiplication on \(D_n\),
using rank bounds multiplied by \(n\): after splitting, left
multiplication acts independently on the \(n\) matrix columns.
When \(n=2\) the second bad locus is empty. Over \(F\) a diagonal
matrix with distinct nonzero entries belongs to the open subset.
[Division algebra and generic element](lane-W33-D-domain-fullness.md)

Let \(b_1,\ldots,b_m\in K[z_1,\ldots,z_{n^2}]\) generate a defining
ideal of the union of the two bad loci. Set
\[
   B_n=K[z_1,\ldots,z_{n^2},y_1,\ldots,y_m]/
             \bigl(\textstyle\sum_i b_i y_i-1\bigr),\qquad
   S_n=D_n\otimes_K B_n .                                              \tag{3}
\]
On \(b_i\ne0\) the equation eliminates \(y_i\), so (3) is locally
a polynomial extension of the open subset in (2). These nonempty
charts intersect over the generic point. Thus \(B_n\) is integral
and its fraction field is purely transcendental over \(K\). The
domain \(S_n\) embeds in the division algebra \(D_n\otimes_K
\operatorname{Frac}(B_n)\): a central purely transcendental
extension preserves division by clearing polynomial denominators
and using finite dimension. Finiteness over the Noetherian \(B_n\)
gives both Noetherian conditions.

Let \(P\) be the universal rank-one projector over the affine variety
\(X_n\) of lines with complementary hyperplanes in \(F^n\), \(E=I-P\),
and \(G\) the permutation matrix of an \(n\)-cycle. At each geometric
point the kernel of \(EG\) has dimension one. Since \(G\) is cyclic,
\(\ker(G-\lambda I)\) has dimension at most one. The rank-one
difference \(EG-G\) gives \(\dim\ker(EG-\lambda I)\le2\).
Thus \(b_i(EG)\) generate the unit ideal in \(F[X_n]\); a proper
ideal would lie in a maximal ideal and violate (2). Choosing
coefficients of \(1\) in this ideal extends the substitution
\(D=EG\) to all of (3).

At this substitution the image of \(d_n\) is the complementary
hyperplane bundle. Its Chern classes give the lower bound
\(nj\le(n-1)(q-1)\) for a factorization through \(q\) copies.
Conversely, at this bound choose \(J\in M_{q,j}(D_n)\) such that
\(Jv\), read as an \(n\times q\) array over \(F\), has rank at least
two for every \(v\ne0\). Such \(J\) exist by the polynomial multiplication
construction and density over the infinite field \(K\). Condition
(2) makes \((d_nI_q)J\) injective on every geometric fibre.
Right multiplication on block rows is therefore surjective by
Nakayama's lemma, giving a left inverse over \(S_n\). This proves
the stated exact width at every stage.
[Chern class and constant column construction, (6)–(8)](lane-W33-F-amplified-fullness.md) · [Descent of the left inverse](lane-W33-D-domain-fullness.md)

Fix \(f\in K[X]\) with degree \(e>0\), put \(r=2e,\ q=r+2\), and
take \(n\ge2r\). In every geometric fibre, factor \(f\) into
linear factors. The nullity of a product is at most the sum of the
nullities of its factors. By (2), \(\dim\ker f(D)\le r\).
There exists an \(n\)-dimensional subspace of \(F^{n\times q}\)
with no nonzero array of rank at most \(r\). Indeed the locus of
such arrays has codimension \((n-r)(q-r)\ge n\): a rank-\(r\)
array is a product of full-rank matrices of sizes \(n\times r\)
and \(r\times q\), with fibres given by \(\mathrm{GL}_r\), and
smaller ranks are in its closure. In the projective space of arrays
a general projective \((n-1)\)-plane therefore misses this locus.
The resulting condition on column embeddings is open, by the same
projective incidence argument. Density gives \(J\in M_{q,1}(D_n)\)
in this open set. A vector killed by \((f(d_n)I_q)J\) would produce
an array with all columns in \(\ker f(D)\). Thus the block row
argument again gives an integral left inverse. Constants \(f\ne0\)
are units. The fixed-size equalities pass to any nonprincipal
ultraproduct over \(n\), proving (1). The Ore conditions pass from
the domain stages. In particular \(d\) is transcendental over \(K\).

Suppose a unital simple subring \(T\) containing \(d\) is finitely
presented over \(\mathbb F_p\). Its finitely many relations and an
expression for \(d\) specialize at one index. Evaluation there at
\(D=EG,\ P=E_{11}\), with the chosen values in (3), gives a unital
homomorphism \(T\to M_n(F)\) sending \(d\) to a singular matrix.
The entries of the images of the finitely many generators generate
a finitely generated commutative \(\mathbb F_p\)-algebra inside \(F\).
Reduction at a maximal ideal sends these matrices into a finite field
by Zariski's lemma and preserves the zero determinant of \(d\).
The resulting unital homomorphism is injective by simplicity.
Thus \(T\) is a finite domain, in which \(d\ne0\) must be a unit.
This contradicts its singular image. \(\square\)

The reduced norm \(g_n\) of \(d_n\) is a nonzero central nonunit:
it is nonzero at the generic point and vanishes at \(EG\).
The nonzero proper ideal generated by \(g=(g_n)\) excludes
simplicity of \(S\). The principal right ideals generated by
\((g_n^{\max(n-i,0)})_n\), \(i\ge1\), increase strictly, so \(S\)
is not right Noetherian. The existence of a unital simple right
Noetherian subdomain containing \(d\) remains open.

## Units in a prospective simple subdomain

Take the same construction along the prime integers \(n\ge3\) different
from \(p\). All the width formulas persist. In this ultraproduct, if
\(T\) is a unital simple subring containing \(d\), **every unit of
\(T\) is central in the ambient domain**.

*Proof.* First the units of \(S_n\) are exactly \(D_n^\times\).
Write \(C=K[z_1,\ldots,z_{n^2}]\), \(L=\operatorname{Frac}(C)\).
On the generic fibre of (3) the ambient algebra is a polynomial ring
in \(m-1\) central variables over the division algebra \(D_n\otimes_K L\).
A unit is constant in these variables, by additivity of total degree.
Hence its coefficients in the fixed basis of \(D_n\) lie in \(L\).
On each nonempty chart \(b_i\ne0\), (3) is a polynomial extension
of \(C[b_i^{-1}]\). Thus the coefficients lie in every \(C[b_i^{-1}]\).

The first bad locus in (2) has codimension four after splitting.
For the second, matrices with a fixed eigenvalue of nullity at least
three have codimension nine. Varying that eigenvalue adds at most
one to the dimension. Therefore the union contains no divisor.
An irreducible factor in a reduced denominator over \(C\) cannot
divide every \(b_i\), so the intersection of the chart rings inside
\(L\) is \(C\). The unit and its inverse thus lie in \(D_n[z_1,\ldots,z_{n^2}]\),
whose units are \(D_n^\times\).

Let \(b\in T^\times\). It is represented by constants \(b_n\in D_n^\times\).
If \(b_n\notin K\) on a set in the ultrafilter, consider those indices.
The field \(K(b_n)\) has degree dividing \(n^2=\dim_K D_n\), and at
most \(n\) by reduced Cayley–Hamilton. Since \(n\) is prime, its
degree is \(n\). Since \(n\ne p\), the minimal polynomial is separable.
It equals the reduced characteristic polynomial, so the split matrix
has \(n\) distinct eigenvalues. Thus \(b_n\) is a \(K\)-point of (2).
At this point some \(b_i\) from (3) is nonzero. Choosing the corresponding
\(y_i=b_i^{-1}\) and the others zero extends evaluation \(d_n\mapsto
b_n\) to a unital homomorphism \(S_n\to D_n\) fixing \(D_n\).
These homomorphisms give a unital homomorphism of ultraproducts on
the chosen set. Its restriction to \(T\) kills \(d-b\ne0\), since
\(w_d(1)=3\) and \(b\) is a unit. This contradicts simplicity.
Hence \(b\) belongs to the ultraproduct of the scalar fields \(K\).
\(\square\)

Such a \(T\) must therefore have \(T^\times=Z(T)^\times\), where
\(Z(T)\) denotes its centre. In particular, none of its division
subrings can contain a noncentral element of \(T\).
