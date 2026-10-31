# Rank openness for Azumaya Weyl families

For Weyl algebras with Azumaya coefficients, ordinary composition rank
need not have open upper-threshold loci, even for the identity matrix.
Multiplication by the coefficient fibre's Schur index repairs this
openness statement over every commutative Noetherian rational base. This
is the topological input to the [generation theorem](azumaya-weyl-generation.md);
openness by itself does not construct its localization or integral corrections.

## 1. Conventions and fibre quotients

Let \(C\) be a nonzero commutative Noetherian \(\mathbb Q\)-algebra,
and let \(B\) be an Azumaya \(C\)-algebra of constant degree \(s\geq1\).
Here Azumaya means étale locally a matrix algebra, and degree \(s\)
means that the underlying locally free \(C\)-module has rank \(s^2\);
see [Stacks, Section 59.62](https://stacks.math.columbia.edu/tag/0A2J).
Put \(R=A_n(B)\), where \(n\geq1\): its variables \(x_i,y_i\) commute
with \(B\), the \(x_i\) commute, the \(y_i\) commute, and
\([y_i,x_j]=\delta_{ij}\), with \([u,v]=uv-vu\) and
\(\delta_{ij}=1\) for \(i=j\), zero otherwise.
All modules are right modules, and matrices act on columns by left
multiplication. Products retain their written order.

Give \(X=\operatorname{MaxSpec}C\) its induced Zariski topology.
For \(\mathfrak m\in X\), put \(k=\kappa(\mathfrak m)=C/\mathfrak m\).
The coefficient fibre is central simple, so write

\[
 B\otimes_C k\cong M_{g_{\mathfrak m}}(\Delta_{\mathfrak m}),
 \qquad \dim_k\Delta_{\mathfrak m}=e_{\mathfrak m}^2,
 \qquad g_{\mathfrak m}e_{\mathfrak m}=s.
\]

Here \(\Delta_{\mathfrak m}\) is central division over \(k\), and its
degree \(e_{\mathfrak m}\) is the Schur index of the coefficient fibre.
For any such division algebra \(\Delta\), the ordered Weyl monomials
give a degree filtration with graded ring
\(\Delta[x_1,\ldots,x_n,y_1,\ldots,y_n]\), whose variables are central.
Leading coefficients show that this graded ring is a domain. It is
Noetherian, being finite over the central polynomial ring over \(k\).
The filtered ring \(A_n(\Delta)\) is therefore a right Noetherian
domain. Goldie's theorem gives its classical right quotient division
ring \(D_\Delta\), obtained by inverting all nonzero elements.

Base change and matrix formation commute with the Weyl presentation.
Thus the closed fibre and its classical right quotient are

\[
 R_{\mathfrak m}:=R\otimes_C k\cong M_{g_{\mathfrak m}}(A_n(\Delta_{\mathfrak m})),
 \qquad Q_{\mathfrak m}=M_{g_{\mathfrak m}}(D_{\Delta_{\mathfrak m}}).
\]

Indeed, for a right Noetherian domain \(W\) with quotient division ring
\(D\), every matrix over \(D\) has a common right denominator from \(W\).
A regular matrix over \(W\) is invertible over \(D\): otherwise a
nonzero right kernel column over \(D\), cleared on the right into
\(W\), gives a nonzero right annihilator matrix. Consequently the
classical quotient of \(M_g(W)\) is precisely \(M_g(D)\).
Here regular means that both left and right multiplication are injective.

For a finite \(a\)-by-\(b\) matrix \(H\) over \(R\), define

\[
 r_{\mathfrak m}(H)=\operatorname{length}_{Q_{\mathfrak m}}
   \operatorname{im}(H:Q_{\mathfrak m}^b\longrightarrow Q_{\mathfrak m}^a),
 \qquad \sigma_{\mathfrak m}(H)=e_{\mathfrak m}r_{\mathfrak m}(H).
\]

Length is composition length. A simple right \(M_g(D)\)-module has
length one, whereas its regular module has length \(g\).
Thus \(r_{\mathfrak m}([1])=g_{\mathfrak m}\), while
\(\sigma_{\mathfrak m}([1])=s\). Neither \(g_{\mathfrak m}\) nor
\(e_{\mathfrak m}\) is assumed locally constant.

## 2. Ordinary composition rank need not be open

Take \(C=\mathbb Q[t,t^{-1}]\) and the quaternion algebra \(B\) with
basis \(1,i,j,ij\) and relations \(i^2=-1\), \(j^2=t\), \(ij=-ji\).
It is Azumaya of degree two. To verify this directly, set
\(C'=C[z]/(z^2+1)\). This is finite free and faithfully flat over
\(C\), and is étale because \(2z\) is invertible. In \(M_2(C')\), put

\[
 I=\begin{pmatrix}z&0\\0&-z\end{pmatrix},\qquad
 J=\begin{pmatrix}0&t\\1&0\end{pmatrix}.
\]

They satisfy the quaternion relations. The elements
\((1+z^{-1}I)/2\) and \((1-z^{-1}I)/2\) are the diagonal matrix units;
their products with \(J\) supply the off-diagonal units, since \(t\)
is invertible. The four basis images are independent, using the units
\(2,z,t\). Hence \(B\otimes_C C'\cong M_2(C')\), as required.

For a nonzero rational \(a\), let \(\mathfrak m_a=(t-a)\).
In the fibre \(E_a=B/\mathfrak m_aB\), quaternion conjugation gives

\[
 (u+vi+wj+zij)\overline{(u+vi+wj+zij)}
       =u^2+v^2-a w^2-a z^2.
\]

If \(a<0\), this rational norm is positive for every nonzero coordinate
tuple. The conjugate divided by the norm is a two-sided inverse, so
\(E_a\) is division. At \(a=1\), the matrices

\[
 i\longmapsto\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 j\longmapsto\begin{pmatrix}1&0\\0&-1\end{pmatrix}
\]

satisfy the relations and generate all four matrix units, so
\(E_1\cong M_2(\mathbb Q)\). The quotient calculation in Section 1 gives
\(Q_{\mathfrak m_a}=D_{E_a}\) for \(a<0\), but
\(Q_{\mathfrak m_1}=M_2(D_{\mathbb Q})\). Therefore
\(r_{\mathfrak m_a}([1])=1\) for \(a<0\) and
\(r_{\mathfrak m_1}([1])=2\).

The locus \(U=\{\mathfrak m:r_{\mathfrak m}([1])\geq2\}\) is not open.
Write \(D(f)=\{\mathfrak p\in\operatorname{Spec}C:f\notin\mathfrak p\}\).
If \(U\) were open, a neighbourhood \(D(f)\cap X\) of \(\mathfrak m_1\)
would lie in \(U\), with \(f(1)\ne0\). A nonzero Laurent polynomial
vanishes at only finitely many nonzero rational numbers. Some negative
rational \(a\) therefore satisfies \(f(a)\ne0\), contradicting that
inclusion. This refutes automatic ordinary composition-rank openness,
without refuting the conditional Artinian rank-exchange theorem.

## 3. Schur-index weighted rank is open

**Theorem.** Under the hypotheses of Section 1, for every finite matrix
\(H\) over \(R\) and every integer \(i\), the set
\(\{\mathfrak m\in X:\sigma_{\mathfrak m}(H)\geq i\}\) is open.
No reducedness or smoothness assumption on \(C\) is needed.

**Proof.** Choose an étale splitting cover for \(B\), refine it by
affine opens \(\operatorname{Spec}C_j\), and select finitely many whose
images cover \(\operatorname{Spec}C\). This is possible because étale
maps are open and the base is quasi-compact; affine restrictions remain
étale. Each \(C\to C_j\) is finitely presented, so each \(C_j\) is
Noetherian. These étale facts are
[Stacks, Lemmas 29.37.2 and 29.37.13](https://stacks.math.columbia.edu/tag/02GH)
and [Definition 10.143.1](https://stacks.math.columbia.edu/tag/00U0);
Noetherianity follows from [Lemma 10.31.1](https://stacks.math.columbia.edu/tag/00FM).
Constant degree gives \(R\otimes_C C_j\cong M_s(A_n(C_j))\).
Flatten \(H\) into an \(sa\)-by-\(sb\) matrix \(H_j\) over \(A_n(C_j)\).

We use [scalar rank openness, Section 3](tensor-rank-preservation.md#3-finite-gaussian-charts):
over \(A\otimes_k C_j\), finite matrix ranks over the closed quotient
division rings have open upper-threshold loci when \(A\) is a domain
containing a transcendental element over the central field \(k\), the
tensor ring is right Noetherian, and every closed fibre is a domain.
Here take \(k=\mathbb Q\), \(A=A_n(\mathbb Q)\), and the first Weyl
coordinate as that element. The ordered monomial basis and degree
filtration verify all these hypotheses, including right Noetherianity
over \(C_j\) and the domain property over each residue field \(L\).
Thus \(\operatorname{rank}_{D_L}(H_j\bmod z)\geq i\) defines an open
subset of \(\operatorname{MaxSpec}C_j\), where \(L=\kappa(z)\).

Fix such a closed point \(z\) over \(\mathfrak m\), and abbreviate
\(g=g_{\mathfrak m}\), \(e=e_{\mathfrak m}\),
\(\Delta=\Delta_{\mathfrak m}\), \(Q=Q_{\mathfrak m}\).
Put \(T=R_{\mathfrak m}\), \(T'=T\otimes_k L\), and
\(Q'=M_s(D_L)\), the classical quotient of \(T'\).
The injective left and right multiplication maps of a regular element
of \(T\) remain injective after tensoring with the field \(L\).
Every such element is therefore regular in \(T'\) and invertible in
\(Q'\). Right Ore localization extends \(T\to T'\to Q'\) to a unital
map \(\phi:Q\to Q'\), which is injective because \(Q\) is simple.

The \(g\) standard primitive idempotents \(p_r\) of \(Q=M_g(D_\Delta)\)
are orthogonal, equivalent, and sum to one. Their images retain these
properties. Hence the isomorphic modules \(\phi(p_r)Q'\) sum to \(Q'\),
whose length is \(s\), and each has length \(s/g=e\).
Every finite-length right \(Q\)-module \(N\) is a sum of copies of
\(p_1Q\), and \((p_1Q)\otimes_Q Q'\cong\phi(p_1)Q'\). Consequently

\[
 \operatorname{length}_{Q'}(N\otimes_Q Q')
       =e\operatorname{length}_Q N. \tag{1}
\]

All \(Q\)-modules are semisimple, so extension to \(Q'\) is exact.
It therefore takes the image of \(H\) over \(Q\) to the image of its
extended matrix over \(Q'\). The Morita functor \(N\mapsto NE_{11}\),
where \(E_{11}\) is the first matrix unit of \(Q'\), takes a simple
module to a one-dimensional right \(D_L\)-space and takes this matrix
map to the flattened map \(H_j\bmod z\). Equation (1) proves

\[
 \operatorname{rank}_{D_L}(H_j\bmod z)=\sigma_{\mathfrak m}(H). \tag{2}
\]

Finally let \(f_j:\operatorname{Spec}C_j\to\operatorname{Spec}C\)
be the splitting maps and put \(Y_j=f_j^{-1}(X)\). Every point of
\(Y_j\) is closed in its étale fibre, a disjoint union of spectra of
finite separable residue-field extensions, and that fibre is closed
in the source ([Stacks, Lemma 29.37.7](https://stacks.math.columbia.edu/tag/02GH)).
Thus \(Y_j\subseteq\operatorname{MaxSpec}C_j\). For every open
\(W\subseteq\operatorname{Spec}C_j\),
\(f_j(W\cap Y_j)=f_j(W)\cap X\). The restrictions to \(Y_j\) are
therefore continuous and open. Their disjoint union maps surjectively
to \(X\), hence is a quotient map. Equation (2) identifies the inverse
image of the desired locus with the scalar open loci restricted to
the \(Y_j\). This proves openness without a Jacobson hypothesis or
the assertion that all maximal ideals of \(C_j\) contract to maximal
ideals of \(C\). Empty matrices have zero image. \(\square\)

## 4. What this supplies

The weights \(w_{\mathfrak m}=e_{\mathfrak m}\) are positive integers
with \(w_{\mathfrak m}g_{\mathfrak m}=s\). The theorem supplies exactly
weighted matrix-rank openness for the Artinian rank-exchange framework.
The quotient embedding and length calculation do not assert that
primitive idempotents remain primitive or identify tensor products of
quotient rings. They do not descend a chosen generating tuple.

Openness alone gives neither a global regular right Ore set nor
surjective fibre maps exhausting simple modules, ideal packing, or
torsion compression. The [generation theorem](azumaya-weyl-generation.md)
proves those additional assertions separately: the localized generator
formula needs no dimension bound, while its integral conclusions require
finite integer dimensions of the selected principal quotients, which
finite Krull dimension of \(C\) supplies. Neither note asserts originality,
formal verification, or human review.
