# Three two-sided multiples at asymptotic rank one

Let \(R\) be a unital ring and \(d\in R\). For \(j\ge1\) write \(w_d(j)\)
for the least \(q\) for which matrices over \(R\) satisfy
\[
        I_j=X(d I_q)Y,\qquad X\in M_{j,q}(R),\quad Y\in M_{q,j}(R).    \tag{1}
\]
Use \(+\infty\) if there is no such \(q\). At \(j=1\) this counts the
two-sided multiples of \(d\) needed to obtain \(1\).

**Proposition 1.** If \(R\ne0\) is simple right Noetherian and \(d\)
is regular on both sides, then
\[
                         \lim_{j\to\infty} w_d(j)/j=1 .                \tag{2}
\]
*Proof.* Localization in the simple Artinian quotient gives \(q\ge j\).
Let \(g_j\) be the least number of generators of \((R/dR)^j\).
The asymptotic generator theorem for finitely generated Goldie-torsion
modules gives \(g_j/j\to0\). Lift these generators to \(g_j\) columns
in \(R^j\). Together with the columns of \(dI_j\) they generate
\(R^j\), so the resulting matrix has a right inverse. Fix
\(1=\sum_{i=1}^\ell a_i d b_i\) by simplicity. In the product with
the right inverse, each lifted column times its corresponding row
\(uv\) is \(\sum_i(ua_i)d(b_iv)\). Thus
\[
                           j\le w_d(j)\le j+\ell g_j .                 \tag{3}
\]
[Asymptotic generation, §§3.1–3.2](source-retaining-compression-2026-11-01.md)

**Theorem 2.** Over every field \(k\), for each \(n\ge2\) there is a
prime Noetherian ring \(R_n\) of Goldie rank \(n\) with a regular
element \(d_n\) satisfying
\[
            w_{d_n}(j)=1+\left\lceil\frac{n j}{n-1}\right\rceil
                       \qquad(j\ge1).                                 \tag{4}
\]
In a nonprincipal ultraproduct of these rings, \(d=(d_n)\) is regular
and \(w_d(j)=j+2\) for every \(j\). In particular, even (2) at a fixed
element allows \(w_d(1)=3\) outside the simple right Noetherian class.

The lower bound uses the Chern classes of the complement of a line.
For the upper bound we construct constant columns whose images under
the complementary projection are independent over every residue field.

*Proof.* Let \(V=k^n\). The variety \(X_n\) of rank-one projectors
on \(V\) parametrizes pairs \((L,H)\) of a line and a complementary
hyperplane. It is affine: its matrix coordinates satisfy all
\(2\times2\) minors equal to zero and trace equal to one. A matrix
with these relations satisfies \(P^2=P\), since
\(p_{ih}p_{hj}=p_{ij}p_{hh}\). Conversely projection onto \(L\)
along \(H\) recovers the matrix. Over each standard chart of
\(\mathbb P(V)\) the complement is the graph of a linear functional
on a fixed complementary space. The projection onto the line is
thus an affine bundle of relative dimension \(n-1\). In particular
\(X_n\) is smooth and integral. Write \(B_n=k[X_n]\), \(P\) for the
universal matrix, \(E=I_n-P\), and \(t\) for an indeterminate. Set
\[
                    R_n=M_n(B_n[t]),\qquad s_n=E+tP .                  \tag{5}
\]
The coefficient algebra is a finitely generated domain. The ring \(R_n\)
is prime and Noetherian, with quotient a matrix ring of size \(n\).
The matrix \(s_n\) acts by \(t\) on \(L\) and by \(1\) on \(H\).
It has determinant \(t\) and is regular.

The integral Chow ring, the ring of algebraic cycles modulo rational
equivalence, is
\[
        \mathrm{CH}^*(X_n)=\mathbb Z[h]/(h^n),\qquad h=c_1(L^\vee).
                                                                         \tag{6}
\]
Indeed affine-bundle pullback identifies it with the Chow ring of
projective space. Write \(c\) for the total Chern class. The splitting
\(L\oplus H=V\) gives \(c(H)=(1-h)^{-1}\).
[Totaro, Lemma 2.2, p. 10](https://assets.cambridge.org/97811070/15777/excerpt/9781107015777_excerpt.pdf) · [Projective bundle formula, Lemma 42.36.2](https://stacks.math.columbia.edu/tag/02TX) · [Whitney formula, Lemma 42.40.3](https://stacks.math.columbia.edu/tag/02UI)

Specialize a factorization (1) at \(t=0\). It splits the trivial bundle
of rank \(nj\) as a summand of \(H^{\oplus q}\), since \(E\) projects
onto \(H\). Its complement has rank \(b=(n-1)q-nj\ge0\). Its Chern
class equals
\[
                  c(H^{\oplus q})=(1-h)^{-q}
                     =\sum_{i=0}^{n-1}\binom{q+i-1}{i}h^i .           \tag{7}
\]
Each coefficient in (7) is a positive integer in integral Chow
groups, in every characteristic. A rank-\(b\) bundle has zero
Chern classes above \(b\), so \(b\ge n-1\).

Conversely suppose \(nj\le(n-1)(q-1)\). Identify \(n\times q\)
arrays with the coefficient space of the bilinear multiplication map
on univariate polynomials of degrees at most \(n-1\) and \(q-1\).
Its linearization sums the entries on each antidiagonal. Its kernel
has dimension \((n-1)(q-1)\) and contains no nonzero rank-one array
over any extension field, since a product of two nonzero polynomials
is nonzero. Choose \(nj\) independent constant columns in this kernel,
reading each array by columns, and assemble them into \(J\).
The matrix \(E^{\oplus q}J\) has full column rank over each residue
field of \(B_n\): a relation would give a kernel array with every
column in the same line \(\operatorname{im}P\). Its maximal minors
generate \(B_n\), so their adjugates and a linear combination giving
\(1\) supply a left inverse \(C\). Since \(s_n E=E\),
\[
                    I_{nj}=C(s_n)^{\oplus q} E^{\oplus q}J .           \tag{8}
\]
Reading the matrices in \(n\times n\) blocks gives (1). This proves
(4) for \(s_n\).

Let \(G_n\) be the permutation matrix of an \(n\)-cycle, and take
\(d_n=s_nG_n\). Multiplication by this unit preserves (1), regularity
and all the bounds. For fixed \(j,q\), (1) is an existential formula
with finitely many ring operations. It holds in the ultraproduct
exactly when it holds on a set in the ultrafilter, by taking witnesses
coordinatewise. For \(n>j+1\) the value in (4) is \(j+2\).
The ultraproduct is prime, since for any nonzero pair some middle
factor gives a nonzero product in each relevant coordinate. The
diagonal matrix units at each fixed index give infinitely many
orthogonal nonzero idempotents there, excluding right Noetherianity.
The ideal generated by the central nonunit \((tI_n)\) is nonzero and
proper, excluding simplicity. \(\square\)

## Simple subrings of the ultraproduct

The choice of \(G_n\) prevents a fixed scalar polynomial in \(d_n\)
from having bounded rank at the singular fibre. For a nonzero
\(f\in k[X]\) of degree \(e\), at every residue field of \(B_n[t]\),
\[
                         \operatorname{rank} f(d_n)\ge n-2e .          \tag{9}
\]
Indeed \(d_n-G_n=(t-1)P G_n\) has rank at most one. Telescoping powers
shows that the image of \(f(d_n)-f(G_n)\) is contained in the sum
of its first \(e\) translates \(d_n^i\operatorname{im}(d_n-G_n)\),
\(0\le i<e\). The cyclic matrix \(G_n\) acts on \(k[X]/(X^n-1)\) by
\(X\), so \(f(G_n)\) has nullity at most \(e\), also after field
extension. This proves (9).

**Proposition 3.** No unital simple \(k\)-subalgebra containing \(d\)
in this ultraproduct is finitely presented over \(k\).

*Proof.* For a finite presentation, choose coordinate representatives
of the finitely many generators. Its relations and the equality of
a word representing \(d\) with \(d_n\) then all hold on a set in the
ultrafilter. At one such index evaluate at \(t=0,\ P=E_{11}\), where
\(E_{11}\) is the first diagonal matrix unit. This gives a unital
homomorphism of the simple algebra into \(M_n(k)\), hence an
injection. Its source is therefore finite-dimensional over \(k\).
The regular element \(d\) must be a unit there, but its image
\((I_n-E_{11})G_n\) is singular. \(\square\)

A simple right Noetherian subring containing \(d\) would refute the
unrestricted affine identity, since its two-term certificate would
remain valid in the ultraproduct. For \(k=\mathbb F_p\), every unital
subring is a \(k\)-subalgebra. Proposition 3 excludes finitely
presented candidates over \(\mathbb F_p\). Constructing any admissible
subring, or recovering the two-term bound directly from simplicity
and right Noetherianity, remains open.
[Ordinary two-term condition and right ideals](lane-W32-G-ordinary-fullness.md)
