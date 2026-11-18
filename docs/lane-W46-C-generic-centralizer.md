# The centralizer of a generic divisor

Let \(D_0\) be a central division algebra of degree \(n\ge3\) over a
field \(k\), so \(\dim_kD_0=n^2\). For a basis \(u_i\) and independent
central variables \(x_i\), write \(d=\sum_i u_i x_i\). Let \(E\) be a
purely transcendental extension of \(k(\mathbf x)\), with a possibly
empty set of additional independent variables, and set \(D=D_0\otimes_k E\). It is a division
algebra by polynomial degree, clearing central denominators and finite
dimensionality. Write \(K=C_D(d)=\{x\in D:xd=dx\}\).

**Theorem.** The field \(K=E(d)\) has degree \(n\) over \(E\). For
\(b\in D\setminus K\), suppose
\[
          \sum_{j=1}^r a_j b c_j\in K,
          \qquad a_j,c_j\in K,\qquad r<n.                                \tag{1}
\]
Then \(\sum_j a_j\otimes c_j=0\) in \(K\otimes_E K\). The threshold
is exact. For any such \(b\) a nonzero tensor with \(n\) summands has
its evaluated sum in \(K\).

*Proof.* Work with all eigenvalues simultaneously. Galois symmetry
forces any noncommuting \(b\) to have nonzero entries in every
off-diagonal position. A tensor that kills all those entries must
have ordinary matrix rank \(n\) or zero.

After extending the constants to an algebraic closure of \(k\), the
coordinates \(x_i\) give a generic matrix \(G\) by an invertible linear
change. Its characteristic polynomial is the reduced characteristic
polynomial of \(d\) over \(E\) after scalar extension. Its Galois group
is \(S_n\). Indeed,
on the dense open where the first standard column \(v\) is cyclic,
\(P=[v,Gv,\ldots,G^{n-1}v]\) is invertible. Given the other columns
of \(P\) and the monic characteristic polynomial \(f\), one recovers
\(G=P C_f P^{-1}\), where \(C_f\) sends each basis column except the
last to its successor and satisfies \(f(C_f)=0\). This gives rational
coordinates consisting of the coefficients of \(f\) and independent
extra variables. The generic monic polynomial has group \(S_n\) in
every characteristic: permuting \(n\) independent roots gives \(n!\)
distinct automorphisms over their elementary symmetric functions,
and adjoining all roots has degree at most \(n!\). Additional
transcendental variables preserve the group. The group over \(E\)
contains the group after extending constants, so is itself \(S_n\).
In particular \(f\) is separable and irreducible. Its distinct roots
make the split centralizer the diagonal algebra. Dimension after
scalar extension gives \(K=E(d)\).

Over a splitting field of \(f\), label the spectral idempotents
\(P_i\) by the roots \(\lambda_i\). These rank-one idempotents already
split the central simple algebra, as can also be seen after extending
to an algebraic closure. Since \(b\) fails to commute with \(d\),
\(P_i b P_l\ne0\) for some \(i\ne l\). The Galois action on ordered
pairs of distinct roots is transitive. It carries these products to
one another, so they are all nonzero.

For \(a\in K\) write \(a(i)\) for its value under the embedding
sending \(d\) to \(\lambda_i\). A tensor \(T=\sum a_j\otimes c_j\)
has split array
\[
                 M_{il}=\sum_{j=1}^r a_j(i)c_j(l).                        \tag{2}
\]
The array determines \(T\), since the embeddings split the separable
field on each factor. Its ordinary matrix rank is at most \(r\) by
the displayed outer products. The \((i,l)\) component of the left
side of (1) is \(M_{il}P_i b P_l\), so (1) makes \(M\) diagonal.
All its diagonal entries are Galois conjugate. A nonzero array
therefore has rank \(n\), which proves (1). For sharpness evaluate
the polynomial \((f(X)-f(Y))/(X-Y)\) at
\(X=d\otimes1,\ Y=1\otimes d\). Its array is diagonal with
entries \(f'(\lambda_i)\ne0\). Grouping by the \(n\) possible
powers of \(X\) gives the asserted tensor.

**Application to the proposed counterexamples.** In either the
[one-kernel construction](lane-W33-P-polynomial-fullness.md) or the
[two-projector construction](lane-W42-F-three-powers.md), write
\(\Omega\) for the ultraproduct of the stage fraction division rings,
using the given nonprincipal ultrafilter along \(n\to\infty\).
At each stage the coordinates of the divisor are independent over
the constant field. The companion coordinates, when present, are
independent too. Solving one nonempty chart equation in its auxiliary
variable makes the centre of the stage fraction ring a rational
function field of precisely the kind above.

Let \(F\subseteq\Omega\) be any division subring containing \(d\),
\(Z\) its centre and \(C=C_F(d)\). Then \(C\) is a field. For every
\(b\in F\setminus C\), the map
\[
           C\otimes_Z C\longrightarrow F/C,\qquad
           a\otimes c\longmapsto abc+C                                  \tag{3}
\]
is injective, with \(F/C\) the additive quotient. In particular if
\(F\ne C\), every nonzero vector of this left \(C\)-space has
linearly independent right translates by \(1,d,d^2,\ldots\).

*Proof.* Centralizers are given by a single equation, so
\(C_\Omega(d)\) is the ultraproduct of the stage fields \(K\).
For \(b\notin C\), at almost every stage all its off-diagonal components
are nonzero. A diagonal element commuting with it must have all its
entries equal, so the common centralizer of \(b,d\) in \(\Omega\) is
the ultraproduct \(E_*\) of the stage centres. In particular
\(Z=F\cap E_*\). Elements of \(F\) independent over \(Z\) remain
independent over \(E_*\), by the [centralizer independence argument](lane-W44-O-divisor-independent-fractions.md).
Express a nonzero tensor using \(Z\)-independent second factors,
with some first factor nonzero. The second factors remain independent
over the stage centres at almost every index: otherwise coefficient
relations normalized to have one fixed entry 1 would give an
\(E_*\)-relation. The stage tensors are therefore nonzero there, with
a bounded number of summands. Formula (1) rules out (3) vanishing.
The powers of \(d\) are independent over \(E_*\), since its stage
degrees tend to infinity. This proves the translate assertion.

For a simple right Noetherian subdomain of the stage-order ultraproduct
containing the bad divisor, its fraction ring \(F\) cannot be commutative: a commutative simple
domain is a field, whereas the divisor is a nonunit even in the
ambient stage-order ultraproduct. Thus (3) applies to every
noncommuting fraction, with no degree bound on its stage entries
or on the elements of \(C\). For example \(bd=s b+t\) with
\(s,t\in C\) forces \(b\in C\), as the tensor
\(1\otimes d-s\otimes1\) is nonzero. The same argument excludes
every noncommuting \(b\) with \((\operatorname{ad} d)^j b\in C\)
for some \(j\ge1\), where \((\operatorname{ad}d)b=db-bd\):
the expansion has a nonzero term in the highest right power \(d^j\).
Hence a differential or skew chart over \(C\) with \(d\) as a
coefficient and a noncommuting generator satisfying such a relation
cannot supply the required order. The construction of a simple
right Noetherian subdomain from unrestricted witnesses remains open.

**The divisor as a shift.** Either construction may be run along odd
prime sizes. In that case, for any \(b\in\Omega\) one has
\[
           [b,dbd^{-1}]=0\quad\Longrightarrow\quad [b,d]=0,              \tag{4}
\]
where \([x,y]=xy-yx\). Thus every commutative subfield carried into
itself by conjugation by \(d\) is fixed pointwise. This excludes
also the use of the divisor as a shift acting nontrivially on a
commutative coefficient field.

To prove (4), work first in a stage of prime degree \(n\). A noncentral
element \(b\) generates a maximal subfield \(E(b)\) of degree \(n\).
Indeed the degree divides \(n^2\) by the vector-space dimension of
\(D\) over the subfield, and is at most \(n\) by the reduced
characteristic polynomial. Its centralizer equals \(E(b)\): adjoining
any further commuting element outside it would give a subfield of
degree \(n^2\) by the same divisibility, making \(D\) commutative.
If \(dbd^{-1}\) commutes with \(b\), it belongs to \(E(b)\) and has
the same degree, so conjugation by \(d\) induces an automorphism of
\(E(b)\) over \(E\). The automorphism has finite order, say \(h\).
Hence \(b\) commutes with \(d^h\). All eigenvalue ratios
\(\lambda_i/\lambda_j\), \(i\ne j\), have infinite order: in the
generic polynomial description the roots are independent variables.
Thus \(d^h\) has the same distinct eigenlines as \(d\), for every
positive integer \(h\). Its centralizer is \(K\). This gives (4)
stagewise, including central \(b\), and hence in the ultraproduct.
