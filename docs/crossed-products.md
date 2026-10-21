# Simple crossed products by free abelian groups

Let \(D\) be a division ring and \(A\cong\mathbb Z^N\). A crossed product
\(R=D*A\) has a direct grading
\[
R=\bigoplus_{g\in A}D u_g,
\]
where every \(u_g\) is a unit, conjugation by \(u_g\) preserves \(D\), and
\(u_gu_h\) is a nonzero \(D\)-multiple of \(u_{g+h}\). Neither the action on
\(D\) nor the cocycle is required to be central.

**Theorem.** Suppose \(R\) is simple and contains an infinite central field.
For every \(d,a\ne0\) and \(B\in R\), there exist \(H,u,v\in R\) such that
\[
\boxed{1=du+(B+Ha)dv.}
\]
There also exist \(H',u',v'\in R\) such that
\[
\boxed{1=u'd+v'd(B+aH').}
\]
Every finitely generated torsion right or left \(R\)-module is cyclic.
In particular, the theorem applies to every simple algebraic quantum torus
over an infinite field, by taking that field as \(D\).

The proof constructs the actual fraction charts required by the
[common localization theorem](localization-theorem.md). Its only
finite-dimensionality input is the
[ordered one-variable torsion lemma](coordinate-producer.md).

## Coordinate rings and their fractions

Fix a basis \(e_1,\ldots,e_N\) of \(A\), with corresponding units \(z_i\).
For each subset \(E\subseteq\{1,\ldots,N\}\), put
\[
A_E=\bigoplus_{i\in E}\mathbb Z e_i,\qquad
C_E=D*A_E,\qquad S_E=C_E\setminus\{0\}.
\]

Each \(C_E\), and also \(R\), is an iterated skew Laurent extension of
\(D\): insert the chosen basis units successively. Conjugation by the next
unit preserves the earlier coordinate algebra because the grading group is
abelian. The skew Hilbert basis theorem gives bilateral Noetherianity.
These rings are domains: order the grading group lexicographically; the
largest homogeneous term of a product is the nonzero product of its largest
terms. Consequently \(D_E=\operatorname{Frac}(C_E)\) exists.

For completeness, the right Ore condition here follows from Noetherianity
without a dimension theorem. If \(aC_E\cap bC_E=0\) for nonzero \(a,b\),
then the right ideals \(b^j aC_E\), \(j\ge0\), have direct sum. In a finite
relation, cancel its lowest power of \(b\); the first summand belongs to
\(aC_E\cap bC_E\), and iteration kills every coefficient. Their finite
partial sums contradict the ascending chain condition. The opposite argument
gives the left Ore condition.

Every homogeneous unit of \(R\) normalizes \(C_E\), hence acts on \(D_E\).
Choose the coordinate complement \(A_{E^c}\). Extending these automorphisms
and the original unit cocycles constructs the crossed product
\[
T_E=D_E*A_{E^c}.
\]
Its homogeneous normal form embeds \(R\) injectively. It is exactly the
right Ore localization \(RS_E^{-1}\), as the following denominator argument
shows.

Write an element of \(T_E\) as a finite sum \(\sum_g u_g d_g\), with
coefficients \(d_g\in D_E\) on the right. Choose one nonzero common right
denominator \(s\in C_E\), so every \(d_gs\) belongs to \(C_E\). Then
\((\sum_g u_gd_g)s\in R\). Thus every element of \(T_E\) has the form
\(rs^{-1}\). In particular, expressing \(s^{-1}r=r't^{-1}\) gives
\(rt=sr'\), with \(t\in S_E\). This proves the right Ore condition for
\(S_E\) in \(R\), with regular denominators, and identifies the constructed
ring with its localization.

Each \(T_E\) is a simple domain. A nonzero two-sided ideal contains a
nonzero fraction and therefore its numerator in \(R\); its contraction is
a nonzero two-sided ideal of the simple ring \(R\). The infinite central
field of \(R\) stays central after localization.

## Enlarging one coordinate

Fix \(j\notin E\). Inside \(T_E\), the ring
\[
P_{E,j}=D_E[z_j^{\pm1};\sigma_j]
\]
is a skew Laurent polynomial ring; \(\sigma_j\) is the automorphism induced
by conjugation. Localizing \(C_{E\cup\{j\}}\) first at \(S_E\) gives
\(P_{E,j}\), by the same common-right-denominator argument. Inside the
division ring \(\operatorname{Frac}(R)\), this implies
\[
\operatorname{Frac}(P_{E,j})=D_{E\cup\{j\}}.
\]
Indeed each division ring contains the coordinate algebra defining the
other, and all the old denominators are already invertible.

The remaining coordinate units normalize \(P_{E,j}\): they normalize
\(D_E\) and send \(z_j\) to a nonzero \(D\)-multiple of itself. Hence
\(T_E\) is a crossed product of \(P_{E,j}\) by the remaining coordinate
subgroup. Repeating the denominator construction gives the actual nested
localization
\[
T_E(P_{E,j}\setminus\{0\})^{-1}=T_{E\cup\{j\}}.
\]
For every right \(R\)-module \(M\), tensor associativity therefore gives
\[
(M\otimes_R T_E)\otimes_{T_E}T_{E\cup\{j\}}
\cong M\otimes_R T_{E\cup\{j\}}.
\]
If this enlarged chart vanishes, every vector of \(M\otimes_R T_E\) is
annihilated by a nonzero element of \(P_{E,j}\), by the Ore zero criterion.

## Finite length at the highest surviving coordinate rank

For a nonzero finitely generated right module \(M\), define
\[
\nu(M)=\max\{|E|:M\otimes_R T_E\ne0\},\qquad \nu(0)=-\infty.
\]
The empty chart is \(T_\varnothing=R\), since \(C_\varnothing=D\) is
already a division ring. Thus every nonzero module survives somewhere, and
\(0\le\nu(M)\le N\).

Suppose \(\nu(M)\le e\), \(|E|=e\), and \(V=M\otimes_R T_E\ne0\).
Every one-coordinate enlargement vanishes, so \(V\) is torsion over each
\(P_{E,j}\). The ring \(T_E\) is spanned by ordered products of these
one-variable algebras over \(D_E\). The ordered torsion lemma therefore
makes \(V\) finite-dimensional over \(D_E\). In particular it has finite
length over \(T_E\): any strict submodule chain is a strict chain of right
\(D_E\)-subspaces.

This argument allows noncentral cocycles. It uses the ordered PBW spanning
form, and does not require the outside coordinate units to commute or an
intermediate orbit span to be invariant under earlier units. There are only
\(2^N\) charts. Thus the highest surviving charts form a finite set and
have finite-length quotients, precisely the two chart conditions of the
common localization theorem, with weight \(|E|\).

Applying that theorem gives the first boxed identity in \(R\), with all
coefficients in the original ring. The opposite ring is again a crossed
product of \(D^{\mathrm{op}}\) by a finite-rank free abelian group and has
the same simplicity and central-field hypotheses. Applying the theorem
there and reversing products gives the second boxed identity. When \(N=0\),
the assertion is immediate in the division ring \(D\).

## Torsion modules

The first identity with \(a=1,B=0\) says that for every \(b\ne0\) there
are \(H,u,v\) with \(1=bu+Hbv\). For torsion elements \(x,y\) of a right
module, choose a common nonzero right annihilator \(b\). Such a common
annihilator exists by the right Ore condition. Set \(z=x+yH\). Then
\[
zbv=y,\qquad z(1-bvH)=x.
\]
Consequently \(xR+yR=zR\). Iteration on a finite generating list proves
cyclicity of every finitely generated torsion right module. The opposite
identity proves the left-module assertion. Further rank and splitting
consequences are recorded in [rank consequences](rank-consequences.md).

## Relation to earlier generation theorems

Jaikin-Zapirain, [*Modules over Crossed Products*](https://doi.org/10.1006/jabr.1998.7733),
already proves controlled stable two-generation for this entire class,
in fact for more general supersolvable crossed products. In the author's
[available version](https://matematicas.uam.es/~andrei.jaikin/preprints/crprod.dvi),
Theorem 2.1 permits simultaneous corrections of two retained generators;
Corollary 2.19 includes stable two-generation of finitely generated torsion
modules. Thus two-generation itself is established prior work here.

The statement proved above keeps the first divisor fixed, prescribes the
affine family \(B+Ra\), and gives cyclicity of all finitely generated torsion
modules. Its precise relation to the complete earlier arguments remains
under comparison. No claim of originality follows merely from the difference
between the displayed statements. The proof is qualitative; effective
division-ring operations and constructive source selection require the
additional data described in [effective construction](effective-construction.md).
