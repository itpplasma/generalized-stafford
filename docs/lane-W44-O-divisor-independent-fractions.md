# Right fractions with divisor-independent coefficients

Let \(S\) be the [three-power Ore domain](lane-W42-F-three-powers.md)
with distinguished element \(d\) and companion \(h\). Write
\(\mathcal V\) for its ultrafilter. At each stage of matrix size \(n\),
write \(D_n^0\) for its constant division algebra over \(K=\mathbb F_p((x))\) and
\(\mathbf h\) for the independent central coordinates of the companion.
Put
\[
 L_n=K(\mathbf h),\quad \Delta_n=D_n^0\otimes_K L_n,\quad
 L=\prod_{\mathcal V} L_n,\quad \Delta=\prod_{\mathcal V}\Delta_n .
\]
The \(\Delta_n\) are division algebras, by pure transcendence.
View \(S\) and \(\Delta\) in the ultraproduct of the stage fraction
division rings. Here divisor-independent means membership in \(\Delta\):
the coefficients use only the companion coordinates. The field \(L\) is
central in this ambient division ring. Let \(A\) be the subring generated there by \(d\) and
\(\Delta\). Coefficients from \(\Delta\) may have arbitrarily many
terms and arbitrarily large degrees as functions of \(\mathbf h\).

**Theorem.** If \(T\subseteq S\) is a unital simple right Ore subdomain
containing \(d\), with right fraction division ring \(F\) and centre
\(Z(T)\), then
\[
                         F\cap A=(L\cap Z(T))[d].                        \tag{1}
\]
In particular, every divisor-independent element in \(F\) is central
in \(T\), and each nonzero such element is already a unit in \(T\).

*Proof.* We force a right denominator for a mixed word to have bounded
rank at one point in each sufficiently large matrix size in the
ultrafilter. Every nonzero denominator in \(T\) has rank at least
a fixed positive fraction of the size at those points, by simplicity.

The words of degree \(j\) in an indeterminate \(X\) with coefficients
in \(\Delta\) form \(\Delta^{\otimes_L(j+1)}\). Multiplication joins
the adjoining coefficient factors in their given order. Their direct
sum embeds in the stage fraction ultraproduct by \(X\mapsto d\):
for a finite set of words, linear dependencies of the finitely many
coefficients over \(L\) hold stagewise on a set in \(\mathcal V\).
Use a basis of their span and the
[generic row independence theorem, (5)–(7)](lane-W44-C-generic-anchor-witnesses.md)
over \(L_n\). In particular the same proof gives one row \(e\) and
matrix \(G\) over an algebraic closure \(K_n'\) of \(L_n\) separating
any fixed finite-dimensional word space, also after scalar extension
to \(K_n'\). In the remaining stage calculations restrict to a set
in \(\mathcal V\) where these basis choices are valid and \(n\)
exceeds the finite bounds in that theorem.

Suppose \(a\in F\cap A\) lies outside \(L[d]\). Split the
coefficient space as \(\Delta=L\oplus\Delta_0\). Peeling off scalar
initial factors in the tensor description gives the finite expression
\[
                     a=p(d)+d^m b(d),\quad b(X)=Xc(X)+g(X),             \tag{2}
\]
where \(m\ge0\), \(p\in L[X]\), and \(0\ne g\) has all first
coefficients in \(\Delta_0\). This follows by subtracting the scalar
constant at each step and dividing a remaining word sum on the left
by \(X\) for as long as every initial coefficient is scalar. It
terminates since \(a\notin L[d]\). It uses no inverses inside the
word algebra.

Choose tensor expressions for the nonzero homogeneous parts of \(g\).
Let \(P\) span the prefixes ending just before each occurrence of \(X\).
Then \(1\notin P\) by the initial factor, and \(g\notin L+P\)
by its highest degree, or because its degree-zero term then lies in
\(\Delta_0\setminus\{0\}\). At a stage write \(H\) for the split generic companion matrix.
It has distinct eigenvalues because its discriminant is nonzero on
diagonal matrices with distinct entries. Choose \((e,G)\) separating
the span of \(P,1,g,h,gh\). We may also take \(G\) and all the
matrices \(f(G,H)\) in (2a) of the three-power construction invertible.
Each condition is nonempty open with the companion generic, by the
nonzero generic determinants proved there. The row condition is also
nonempty open, so they hold together.

Write \(u=e g(G)\), with the coefficients evaluated in \(\Delta_n\).
Then \(W=\langle e,u\rangle\) is a two-plane disjoint from \(eP(G)\).
It contains no left eigenrow of \(H\). Indeed an eigenrow would give
the zero row for the word \((\alpha+\beta g)(h-\lambda)\), with
\((\alpha,\beta)\ne0\) in \((K_n')^2\). This word is nonzero even
after extension to \(K_n'\): choose tensor bases in all but its last
factor prior to multiplying by \(h-\lambda\). Some last coefficient
is nonzero. It lies in the scalar extension of a fixed finite-dimensional
span of coefficients. By (7) in the generic row theorem its rank
is greater than one for large \(n\). Its product with \(H-\lambda I\)
cannot vanish since the latter has left nullity at most one.
Row separation gives the contradiction.

Take a row projection killing \(W\) and fixing \(eP(G)\), and
left-multiply \(G\) by that projection to obtain \(D\). Its left
kernel is \(W\) and \(e g(D)=u\), since every prefix before an \(X\)
was fixed. The rank-two perturbation and absence of an eigenrow in
\(W\) give both stage open conditions, as in
[the Ore denominator proof, (6)–(7)](lane-W43-O-ore-denominators.md).
For each row \(r\), choose a matrix \(J\) with \(eJ=eP(G)J=0\)
and \(uJ=r\), and put \(D_\eta=D+\eta J\), \(\eta^2=0\).
The coefficients from \(\Delta_n\) stay fixed. Choosing one nonvanishing
chart and its reciprocal, with the other auxiliary coordinates zero,
gives representations of the stage and its lift with
\[
              eD_\eta=0,\qquad e b(D_\eta)D_\eta=\eta r .                \tag{3}
\]
They extend over all coefficient denominators used here, since the
coordinates of the companion remain generic.

Since \(d^{-m-1}a d^{m+1}\in F\), write it as \(UV^{-1}\) with
\(U,V\in T\), \(V\ne0\). Use (2), commute \(p(d)\) with \(d\)
and cancel \(d^m\) on the left. This gives
\[
                       dU=p(d)dV+b(d)d^{m+1}V.                           \tag{4}
\]
The identity holds stagewise after clearing the central denominators
from \(L_n\). Substitution of (3) gives \(rD^m V(D,H)=0\) for every
\(r\) at the same point. Thus \(\operatorname{rank}V(D,H)\le 2m\),
since \(D\) has corank two. On the other hand simplicity gives
\(1=\sum_{i=1}^s x_i V y_i\) in \(T\) for a fixed \(s\).
At that point it gives \(n\le s\operatorname{rank}V(D,H)\).
Since \(n\) is unbounded in \(\mathcal V\), this proves \(F\cap A\subseteq L[d]\).

Finally \(Z(F)=Z(T)\): for a central fraction \(z\), the set of
\(t\in T\) with \(zt\in T\) is a nonzero two-sided ideal. All
powers of \(d\) are independent over this centre. Otherwise the
nonzero \(d\) is algebraic over \(Z(T)\), hence a unit of \(T\),
contrary to its scalar failure in \(S\). Any elements of a division
ring \(F\) independent over its centre remain independent over its
centralizer in an ambient division ring. Indeed take a shortest nonzero
tensor in the kernel of multiplication from \(F\otimes_{Z(F)} C(F)\)
to the ambient ring, with \(C(F)\) the centralizer. Its second
factors are independent over \(Z(F)\). After making its first factor
\(1\), commuting the tensor with each element of \(F\) gives a shorter
kernel tensor, hence zero. All first factors are therefore central,
incompatible with a nonzero kernel tensor. Apply this independence
to \(1,d,\ldots,d^j\) and \(a\in F\cap L[d]\). If \(a\) were
independent of those powers over \(Z(F)\), its polynomial expression
would violate independence over the centralizer. Otherwise its expression
over \(Z(F)\) is unique over the centralizer, so every coefficient
is in \(L\cap Z(T)\). The reverse inclusion in (1) is immediate.

**Units.** In fact every unit of \(S\) belongs to \(\Delta\). Consequently
every unit of \(T\) is central, \(Z(T)\subseteq L\), and (1) reads
\[
                              F\cap A=Z(T)[d].                            \tag{5}
\]

To prove the stage assertion, keep the companion generic and work
over \(L_n\), with \(C=L_n[\mathbf x]\) the polynomial ring of the
divisor coordinates. The open conditions of the stage omit no
hypersurface in this affine space. For the two conditions (2) of the
three-power construction it suffices to check the determinant divisor
after splitting over an algebraic closure. Its generic matrix has
corank one, and its left kernel is a general line, hence is not an
eigenline of the generic companion. Thus even the first two blocks
there span. For (2a), fix an irreducible hypersurface over the
splitting field. Its defining polynomial depends on some split
matrix entry. Keep all other entries independently transcendental
and choose that entry to be a root of the polynomial over their
field. This gives the generic point of the hypersurface. Replacing
the chosen entry by an independent variable gives a generic matrix
\(G\) differing by rank at most one. Each listed \(f(G,H)\) is
invertible. Telescoping at the occurrences of the divisor shows that
the corank at the hypersurface is at most the total number of these
occurrences, which is at most the allowance in (2a). This also covers
words in the companion alone.

On passing to \(\operatorname{Frac}(C)\), the chart equation makes
the stage ring a central polynomial ring in the free auxiliary
coordinates over a division algebra. Its units are constant in
those coordinates, by total degree. A stage unit and its inverse
therefore have coordinates in \(\operatorname{Frac}(C)\) in a fixed
basis of \(\Delta_n\) over \(L_n\). On each nonempty chart those
coordinates are regular in the localization of \(C\) at the chart
polynomial, since the chart ring is a polynomial extension of that
localization. Their denominators can have no irreducible factor:
such a divisor would be omitted by every chart. Both elements thus
lie in \(\Delta_n[\mathbf x]\), whose units are in \(\Delta_n\) by
total degree again. This proves the assertion for stage units and
hence for their ultraproduct. Apply (1) to each unit of \(T\) and
use the degree decomposition to intersect its right side with
\(\Delta\). All nonzero elements of \(Z(T)\) are units by simplicity,
giving (5).
