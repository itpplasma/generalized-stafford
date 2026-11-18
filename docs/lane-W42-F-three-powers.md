# Three powers and bounded column counts with scalar failure

There is a two-sided Ore domain \(S\) with a nonzero \(d\) and a unit \(h\)
satisfying
\[
     S=dS+hdS+h^2dS,\qquad dS+HdS\ne S\quad(H\in S).                  \tag{1}
\]
For every \(j\ge1\), at most three columns of the form \(v d\),
\(v\in(S/dS)^j\), generate \((S/dS)^j\) as a right module. Thus
uniformly bounded column counts and a full orbit of length two can
hold together at a scalar failure. The domain is an ultraproduct of
two-sided Noetherian domains satisfying (1).
The elements \(d,h\) generate a free algebra over \(\mathbb F_p\).
Every nonzero element of that free algebra generates the unit ideal
of \(S\) as a two-sided ideal. More precisely, for each such element
\(a\) the minimum number of copies of \(a\) through which an identity
of size \(j\) factors lies between \(j\) and \(j+C_a\), with \(C_a\)
independent of \(j\).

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
the displayed ranks.

For each nonzero polynomial \(f\in\mathbb F_p\langle X,Y\rangle\), let
\(r(f)\) be twice the sum, over its distinct monomials with nonzero
coefficient, of their numbers of occurrences of \(X\). At stage \(n\)
also impose the finitely many open conditions
\[
      \operatorname{corank} f(D,H)\le r(f)
             \qquad(0\ne f,\ \deg f<n).                                \tag{2a}
\]
These conditions admit a pair \(G,H_0\) for which every listed
\(f(G,H_0)\) is invertible, \(G\) is invertible and the standard
last column \(e_n\) is cyclic for \(H_0\). For each \(f\) choose a
longest word of length \(a<n\). On a chain of \(a+1\) coordinates
put a unit superdiagonal entry into the matrix for the corresponding
letter at each position and zero elsewhere. The upper corner entry of \(f\) evaluated on these two matrices
is the coefficient of that word. Constants are immediate. Thus \(f\) is not identically zero on matrix pairs.
Coordinates in a \(K\)-basis of the division algebra give Zariski
dense pairs over \(F\) since \(K\) is infinite. At a division-algebra
pair where \(f\ne0\) its value is invertible. Hence invertibility is
a nonempty open condition for each listed polynomial. Cyclicity of
\(e_n\) is likewise a nonempty determinant condition, as the cyclic
shift shows. The finite intersection of these open sets in affine matrix
space is nonempty. In particular the open set defining the stage
is nonempty.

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
two factors of \(X\times X\). Using the preceding pair over \(F\), put
\[
       D=\operatorname{diag}(1-P_1,1-P_2,1)G,\qquad H=H_0.                            \tag{3}
\]
At every point the left kernel of \(D\) has dimension two and consists
of rows with last coordinate zero. A row annihilating all three
blocks in (2) would have \(v,vH,vH^2\) in this kernel. At the first
linear dependence their preceding span would be nonzero and stable
under \(H\) if \(v\ne0\). It would contain a left eigenvector over \(F\).
A left eigenvector killing \(e_n\) kills all the columns \(H^je_n\),
which span by cyclicity. This proves (2). Moreover \(D-G\) has rank at
most two. Telescoping each word at its occurrences of \(D\) gives
\(\operatorname{rank}(f(D,H)-f(G,H))\le r(f)\) at every point, so (2a)
also holds. The specialized \(b_i\) generate the unit ideal in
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
For every fixed nonzero \(f\in\mathbb F_p\langle X,Y\rangle\),
(2a) implies that \(f(d_n,h_n)\) is nonzero eventually. Write \(w_a(j)\)
for the least \(q\) with \(I_j=L(aI_q)J\) and set \(r=r(f)\). If
\(r=0\), the fibre matrices are invertible and Nakayama gives a unit.
Otherwise fix \(j\) and take \(n\) large enough that
\(n-r\ge rj\). Set \(q=j+r+1\). A generic \(nj\)-dimensional
space of \(n\)-by-\(q\) arrays avoids all nonzero arrays of rank at
most \(r\), since their determinantal locus has codimension
\((n-r)(q-r)=(n-r)(j+1)\ge nj\). As in the
[constant-column construction](lane-W33-P-polynomial-fullness.md),
regard the embedding of this space as a \(q\)-by-\(j\) block matrix
\(J\) with blocks of size \(n\). The avoidance condition is open by
projective incidence, so density gives such a \(J\) over the constant
division algebra. The stack \((f(d_n,h_n) I_q)J\) is injective on every
geometric fibre: a nonzero kernel vector would give a nonzero array
of rank at most \(r\). Surjectivity of the map on block rows gives a
left inverse over the stage by Nakayama and scalar descent. The
factorization passes to the ultraproduct. Its Ore division ring gives
the lower bound by rank. In particular
\[
        j\le w_{f(d,h)}(j)\le j+r(f)+1\qquad(j\ge1).                   \tag{6}
\]
This proves the free-algebra assertions, including fullness at \(j=1\).
Taking \(f=Y\) gives the asserted unit \(h\).

The two Ore conditions and cancellation also pass. The reduced norms
of \(d_n\) give nonzero central nonunits \(g_n\): the generic \(D\)
is invertible and (3) is singular. Their class generates a proper
nonzero central principal ideal. The right ideals generated by the
classes of \(g_n^{\max(k-i,0)}\) form a strictly increasing chain
as \(i\) increases, since each \(S_n\) is a domain and \(g_n\) is a
nonunit. Thus the ultraproduct lacks both simplicity and right
Noetherianity.

A unital simple subring containing \(d\) cannot be finitely presented
over \(\mathbb F_p\). Indeed, a finite presentation and a word naming
\(d\) would specialize to one stage. Evaluating (3) at a closed point
gives a representation with singular image of \(d\). Specializing the
finitely generated \(\mathbb F_p\)-algebra of matrix entries of the
generators at a maximal ideal preserves singularity and gives a unital
representation over a finite field. Simplicity forces injectivity,
making the source a finite domain, where \(d\ne0\) is invertible.
This is the [finite-presentation test](lane-W33-P-polynomial-fullness.md)
applied to the present family.
