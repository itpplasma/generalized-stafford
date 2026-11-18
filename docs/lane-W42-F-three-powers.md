# Three powers and bounded column counts with scalar failure

There is a two-sided Ore domain \(S\) with nonzero elements \(d,h\)
satisfying
\[
     S=dS+hdS+h^2dS,\qquad dS+HdS\ne S\quad(H\in S).                  \tag{1}
\]
For every \(j\ge1\), at most three columns of the form \(v d\),
\(v\in(S/dS)^j\), generate \((S/dS)^j\) as a right module. Thus
uniformly bounded column counts and a full orbit of length two can
hold together at a scalar failure. The domain is an ultraproduct of
two-sided Noetherian domains satisfying (1).

*Construction.* Fix \(K=\mathbb F_p((x))\) and an odd integer
\(n=2k+1\) with \(k\ge2\). Take the degree-\(n\) central division algebra
over \(K\) from the [skew series construction](lane-W33-D-domain-fullness.md).
Use independent central coordinates in two copies of a basis for this
algebra, giving two generic elements \(d_n,h_n\). Over an algebraic
closure \(F\) their matrices \(D,H\) run through all pairs of
\(n\)-by-\(n\) matrices. Impose the open conditions
\[
           \operatorname{corank} D\le2,\qquad
           \operatorname{rank}[D,HD,H^2D]=n.                           \tag{2}
\]
These are defined over \(K\) using left multiplication on the division
algebra. After splitting, each column of an input matrix is acted on
independently, so the ranks on the regular representation are \(n\) times
the displayed ranks. The open set contains \(D=1\).

Let \(b_1,\ldots,b_s\) generate a defining ideal for the closed
complement in the coordinate polynomial ring. Adjoin coordinates
\(y_i\) with \(\sum_i b_i y_i=1\), obtaining the coefficient ring
\(B_n\). On every nonempty chart \(b_i\ne0\), this ring is a polynomial
extension of the localized coordinate ring. The charts cover and intersect
over the generic point, so \(B_n\) is a domain with purely transcendental
fraction field over \(K\). Tensor the division algebra with \(B_n\) to
obtain \(S_n\). It embeds in the division algebra over that fraction
field, since adjoining central indeterminates preserves the domain
property and a finite-dimensional domain over a field is a division
algebra. It is finite over its central Noetherian coefficient ring
and is a two-sided Noetherian Ore domain. These are the
[finite-subring and fraction arguments in equations (2)–(3)](lane-W33-P-polynomial-fullness.md).

The quotient by \(d_nS_n+h_nd_nS_n+h_n^2d_nS_n\) is a finite
coefficient module. After extending scalars to \(F\) its fibre at
every closed point vanishes by (2), so Nakayama and faithful scalar
extension give the first equality of (1).

**Two-term obstruction.** Let \(X\) be the affine variety of rank-one
projectors on \(F^k\), and let \(P_1,P_2\) be the projectors over the
two factors of \(X\times X\). On the constant space \(F^n\) put
\[
       D=\operatorname{diag}(1-P_1,1-P_2,1),\qquad
       H e_i=e_{i+1}\ (i<n),\quad H e_n=e_1.                            \tag{3}
\]
At every point the left kernel of \(D\) has dimension two and consists
of rows with last coordinate zero. A row annihilating all three
blocks in (2) would have \(v,vH,vH^2\) in this kernel. At the first
linear dependence their preceding span would be nonzero and stable
under \(H\) if \(v\ne0\). It would contain a left eigenvector over \(F\).
Every nonzero left eigenvector of the cyclic shift has nonzero last
coordinate, by the coordinate recurrence and invertibility of \(H\).
This proves (2). The specialized \(b_i\) generate the unit ideal in
\(F[X\times X]\) by the Nullstellensatz. Coefficients expressing \(1\)
extend (3) to the auxiliary \(y_i\).

Write \(W=\operatorname{im}D\). Its two complementary hyperplane
summands and one trivial line have total Chern class
\[
  c(W)=(1-u)^{-1}(1-v)^{-1},\qquad
  \operatorname{CH}^*(X\times X)=\mathbb Z[u,v]/(u^k,v^k),              \tag{4}
\]
where \(u,v\) are the first Chern classes of the dual projector lines.
The projection to each line is an affine bundle over projective space.
Affine bundle pullback and the projective bundle formula give (4), as
in the [projector computation, equations (5)–(7)](lane-W33-F-amplified-fullness.md).
If \(1\) were a sum of two two-sided multiples of \(d_n\), the trivial
bundle of rank \(n\) would be a direct summand of \(W\oplus W\).
Its complement would have rank \(n-4\) and total Chern class \(c(W)^2\).
The coefficient of \(u^{k-1}v^{k-1}\) in this class is \(k^2\ne0\)
over the integers. Its degree \(2k-2=n-3\) exceeds the rank. This
proves the second assertion of (1), even with both left factors free.

**Prescribed columns.** Fix \(j\ge1\) and \(n\) with \(n-2\ge2j\).
Three columns suffice. Choose their left factors as a \(j\)-by-three
matrix of constants from the division algebra. After splitting denote
its \(n\)-by-\(n\) entries by \(A_{i l}\), \(1\le i\le j\), \(1\le l\le3\).
If the columns together with \(D I_j\) fail to span at some fibre,
there is a nonzero row tuple \((w_1,\ldots,w_j)\) in the left kernel
of the block matrix. All \(w_i\) lie in the left kernel of \(D\), and
all three rows \(\sum_i w_i A_{i l}\) do too. Enlarge that kernel to
a two-plane \(U\) in the dual of \(F^n\). For fixed \(U\) and fixed
projective tuple \([w_1:\cdots:w_j]\in\mathbb P(U^{\oplus j})\),
the three conditions
\[
                         \sum_i w_i A_{i l}\in U\quad(1\le l\le3)        \tag{5}
\]
have codimension \(3(n-2)\): one nonzero \(w_i\) lets each column
range independently over all rows modulo \(U\). The parameters have
dimension \(2(n-2)+2j-1\), strictly smaller than \(3(n-2)\).
They form a projective bundle over a Grassmannian, so the bad
incidence has closed proper image in the affine space of the \(A_{il}\).
In coordinates of a \(K\)-basis of the division algebra the rational
tuples are dense because \(K\) is infinite. Choose one outside that
image. The resulting columns and the diagonal blocks of \(d_n\)
span at every geometric fibre. The cokernel is a finite coefficient
module, so Nakayama and scalar descent give right cofactors over
\(S_n\). This is the [prescribed column factorization (1)](lane-W41-M-prescribed-copies.md).

In a nonprincipal ultraproduct along \(k\to\infty\), each fixed-size
factorization passes to the ultraproduct, as does failure of any
two-term scalar factorization. For every fixed \(j\), the bound
\(n-2\ge2j\) holds eventually, giving the claimed uniform count.
The two Ore conditions and cancellation also pass. The reduced norms
of \(d_n\) give nonzero central nonunits \(g_n\): the generic \(D\)
is invertible and (3) is singular. Their class generates a proper
nonzero central principal ideal. The right ideals generated by the
classes of \(g_n^{\max(k-i,0)}\) form a strictly increasing chain
as \(i\) increases, since each \(S_n\) is a domain and \(g_n\) is a
nonunit. Thus the ultraproduct lacks both simplicity and right
Noetherianity.
