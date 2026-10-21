# Quantitative bounds for polarized Weyl charts

Let \(R=A_n(k)\), with \(n\ge1\), over a characteristic-zero field. All
modules are right modules with bounded-below good Bernstein filtrations.
Write \(v=2n\), fix \(n\le e\le v-1\), and let \(M_1,\ldots,M_t\) be
finitely generated modules of Bernstein dimension at most \(e\). The
[normalization theorem](effective-weyl-normalization.md) makes them finite
over a degree-one coefficient algebra
\[
C_e=A_{e-n}(k)[x_{e-n+1},\ldots,x_n],\qquad
B=\operatorname{gr}C_e\cong k[y_1,\ldots,y_e].
\]
This document bounds the coordinate search, identifies the resulting
division-ring ranks exactly, and substitutes those ranks into the
[controlled source construction](controlled-chart-sources.md). These bounds
apply to individual nodes of the [Weyl algorithm](effective-weyl-algorithm.md).

## Support degrees and a finite coordinate grid

Over an algebraic closure, list every irreducible component \(Y_\alpha\) of
the reduced projective supports \(\mathbb P\operatorname{Supp}(\operatorname{gr}M_i)\).
Repeated components in different modules may be counted again. Put
\[
d_\alpha=\dim Y_\alpha,\quad \delta_\alpha=\deg Y_\alpha,\quad
\Delta_{\rm geom}=\sum_\alpha\delta_\alpha,\quad
\Theta=\sum_\alpha(d_\alpha+1)\delta_\alpha\le e\Delta_{\rm geom}.
\]
Empty projective supports contribute zero. Components of every dimension
enter this sum: a line together with arbitrarily many isolated points has
fixed leading Hilbert degree but unbounded \(\Delta_{\rm geom}\). Embedded
components and nilpotent structure add no points requiring avoidance.

For an integer \(\Delta\ge\Delta_{\rm geom}\), define
\[
Q=v(e\Delta+1),\qquad N=n(2n+1).
\]
There is a symplectic normalizing coordinate change for the whole family of
the form
\[
g=(I-X)^{-1}(I+X),\qquad
X=\begin{pmatrix}A&B_0\\ C_0&-A^T\end{pmatrix},
\quad B_0=B_0^T,\ C_0=C_0^T,
\]
whose \(N\) independent parameters lie in \(\{0,\ldots,Q\}\).
Thus at most \((Q+1)^N\) candidates suffice. When \(\Theta\) is known,
the sharper \(Q=v(\Theta+1)\) suffices.

**Proof.** An irreducible projective \(d\)-fold of degree \(\delta\) has a
Chow form in \(d+1\) hyperplane rows, homogeneous of degree \(\delta\) in
each row. It vanishes precisely when the hyperplanes meet on the variety.
These are the incidence and degree properties in Dalbec and Sturmfels,
[*Introduction to Chow Forms*, Theorem 1.1 and Corollary 2.1](https://math.berkeley.edu/~bernd/chowforms.pdf),
printed pp. 38 and 42; bracket multilinearity gives the row multidegrees.
The algebraic statements extend from subfields of \(\mathbb C\) to any
characteristic-zero field by descending the finitely many coefficients to
a finitely generated \(\mathbb Q\)-field, embedding it in \(\mathbb C\), and
base changing the incidence and polynomial identities.

Fix the ordered \(e\) coordinate rows defining the standard \(C_e\). For
each component use its first \(r_\alpha=d_\alpha+1\) rows after applying
\(g\). The restricted Chow polynomial is nonzero on \(\operatorname{Sp}_v\):
for a fixed projective point \([z]\), the map \(g\mapsto[gz]\) is surjective
with constant fiber dimension, and vanishing of these independent rows has
codimension \(r_\alpha\). Incidence with \(Y_\alpha\), of dimension
\(r_\alpha-1\), therefore has dimension at most \(\dim\operatorname{Sp}_v-1\).
Its projection is closed because \(Y_\alpha\) is projective. Avoidance is
consequently a nonempty open condition. The symplectic group is irreducible,
so all these finitely many conditions hold together. Avoidance by the smaller
row set implies avoidance by all \(e\) rows, as normalization requires.

Write \(h=\det(I-X)\) and \(U=\operatorname{adj}(I-X)(I+X)\).
Both \(h\) and each entry of \(U\) have parameter degree at most \(v\).
The identity \(X^TJ+JX=0\) gives
\[
(I+X)^TJ(I+X)=(I-X)^TJ(I-X).
\]
Since \(I-X\) and \(I+X\) commute, \(g=U/h\) is symplectic when \(h\ne0\).
The inverse rational map \(X=(g-I)(g+I)^{-1}\) is defined on the nonempty
open \(\det(g+I)\ne0\); hence the Cayley image is dense.

If \(F_\alpha\) denotes the component's Chow form, multihomogeneity gives
\[
F_\alpha(g_{\rm rows})=
h^{-r_\alpha\delta_\alpha}F_\alpha(U_{\rm rows}).
\]
The numerator is nonzero by density, of degree at most
\(v r_\alpha\delta_\alpha\). Thus
\[
P=h\prod_\alpha F_\alpha(U_{\rm rows})\ne0,\qquad
\deg P\le v(1+\Theta)\le Q.
\]
A nonzero polynomial of total degree at most \(Q\), even over an extension
of \(k\), cannot vanish on \(\{0,\ldots,Q\}^N\): induct on the variables
using the univariate root bound. A point with \(P\ne0\) supplies the chart.
The support avoidance gives finite generation over \(C_e\) by the graded
fiber and filtered lifting arguments of the normalization theorem. \(\square\)

The search need not construct Chow forms or factor geometric components.
For each candidate, test whether
\(\operatorname{gr}M_i/B_+\operatorname{gr}M_i\) is finite-dimensional.

## A presentation bound for all component degrees

Let \(G_i=\operatorname{gr}M_i\), with an actual finite homogeneous
presentation over \(S=k[z_1,\ldots,z_v]\). Its zeroth Fitting ideal has
the same support as \(G_i\). Let \(D_i\ge1\) bound the degrees of explicit
homogeneous generators of that ideal. If there are \(b_i\) target
generators and all matrix entries have polynomial degree at most \(d_i\),
one can take \(D_i=\max(1,b_i d_i)\): the maximal minors have this bound.
In a shifted presentation each minor is homogeneous, because every term
has degree equal to the sum of its source shifts minus its target shifts.
Unit Fitting ideals may be omitted. Then
\[
\Delta_{\rm geom}\le\Delta_{\rm eff}:=\sum_i D_i^{v-1}.
\]
This gives a computable choice \(Q=v(e\Delta_{\rm eff}+1)\) without
requiring irreducible factorization over \(k\).

**Proof of the mixed-dimensional bound.** Suppose \(Z\subseteq\mathbb P^s\)
is defined by homogeneous forms of degree at most \(D\ge1\). Their
degree-\(D\) multiples have base locus exactly \(Z\): outside \(Z\), multiply
a nonvanishing generator by a suitable coordinate monomial. Start with
\(\mathbb P^s\), and retire each current irreducible component contained
in \(Z\). A generic form in this degree-\(D\) linear system avoids all the
remaining components, by finite prime avoidance over the algebraic closure.
Intersect the remaining positive-dimensional components properly with it;
remove outside zero-dimensional components by nonvanishing there.

Give a component \(W\) weight \(\deg(W)D^{\dim W}\). A proper degree-\(D\)
hypersurface section has total component degree at most \(D\deg W\), by
the Hilbert-polynomial exact sequence for a nonzero form on its coordinate
domain. Including intersection multiplicities can only increase that bound.
The children's total weight is therefore at most the parent's. Retired
components retain their weights. Every component of \(Z\) is eventually
retired: it remains inside a current component until retirement, and a
retired component of \(Z\) containing it must equal it by maximality.
Dimensions strictly decrease on every continuing branch. The initial weight
is \(D^s\), which bounds the sum of all retired component degrees. Apply
this with \(s=v-1\) to each Fitting support. \(\square\)

## Rational coordinate heights

At a grid point, every entry of \(I-X\) has absolute value at most \(Q+1\).
Determinant expansion bounds \(|h|\) by \(v!(Q+1)^v\) and every adjugate
entry by \((v-1)!(Q+1)^{v-1}\). The identity
\[
U=2\operatorname{adj}(I-X)-hI
\]
therefore bounds its entries by \(2v!(Q+1)^v\). Since \(h\) is a nonzero
integer, reducing each entry of \(g=U/h\) gives numerator and denominator
of absolute value at most
\[
H_{\rm coord}=2v!(Q+1)^v.
\]
For standard \(J\), \(g^{-1}=J^{-1}g^TJ\) only permutes entries and signs,
so the same bound applies to inverse coordinates. Binary digit lengths are
at most \(1+\lfloor\log_2 H_{\rm coord}\rfloor\), apart from a sign bit.

## Division-ring rank equals Bernstein multiplicity

For a normalized module \(M\), put \(D_e=\operatorname{Frac}(C_e)\) and
\(r=\dim_{D_e}(M\otimes_{C_e}D_e)\). Define \(\operatorname{mult}_e(M)\)
as \(e!\) times the coefficient of \(t^e\) in the eventual cumulative
Hilbert polynomial \(\dim_k F_tM\); it is zero below dimension \(e\).
Then
\[
r=\operatorname{mult}_e(M).
\]
This is the usual Bernstein multiplicity when \(\dim M=e\), independent
of the normalizing symplectic chart.

**Proof.** Two good bounded-below \(C_e\)-filtrations on a finite module
differ by bounded shifts: lift finite homogeneous generating lists for each
associated graded module and compare the degrees of their lifts in the
other filtration. Principal-symbol subtraction gives each filtration piece
as the sum of these lifts times the corresponding pieces of \(C_e\).
Thus their growth polynomials have the same degree and leading coefficient.
For a submodule of \(M\), the induced graded module is a submodule of the
finite \(B\)-module \(\operatorname{gr}M\), so is finite; its induced and
quotient filtrations are good. Their graded sequence is exact, and their
cumulative Hilbert functions add.

A finite \(C_e\)-module \(Q\) killed by localization has growth
\(O(t^{e-1})\). Indeed, each chosen generator has a nonzero right
annihilator \(c\) and its cyclic module is a quotient of \(C_e/cC_e\).
Since \(\operatorname{gr}C_e=B\) is a domain, degrees add and
\(\operatorname{gr}(cC_e)=\sigma(c)B\); this quotient has dimension at
most \(e-1\). Sum the finitely many cyclic modules and compare good
filtrations. No common annihilator for the entire module is needed.

Choose lifts \(m_1,\ldots,m_r\in M\) of a right \(D_e\)-basis. They give an
injection \(C_e^r\to M\), since any relation remains a relation after
localization. Its image \(L\) has torsion quotient by exact Ore localization.
A shifted free filtration on \(L\) has cumulative leading term
\(rt^e/e!\). Its induced filtration is good and has the same leading term
by bounded-shift comparison. Additivity and the lower growth of \(M/L\)
prove the formula. Arbitrary basis lifts need not have independent principal
symbols; the comparison of filtrations is essential here. \(\square\)

## Exact computation from a graded Gröbner basis

Take a homogeneous module Gröbner basis of the relations of an actual
presentation of \(G=\operatorname{gr}M\) in \(\bigoplus_j S(-s_j)\).
Write its initial submodule as \(\bigoplus_j I_j e_j\), with monomial
generator lists \(U_j\). With \(\operatorname{lcm}(\varnothing)=1\), put
\[
P_M(z)=\sum_j z^{s_j}\sum_{F\subseteq U_j}(-1)^{|F|}
z^{\deg\operatorname{lcm}(F)}.
\]
Inclusion–exclusion on divisible monomials gives
\(\operatorname{Hilb}_G(z)=P_M(z)/(1-z)^v\). Redundant generators are
allowed; \(I_j=0\) contributes \(z^{s_j}\), and \(I_j=S\) contributes zero.
Negative shifts give a Laurent polynomial regular at \(1\). For \(c=v-e\),
the dimension bound implies a zero of order at least \(c\), and
\[
r=\operatorname{mult}_e(M)=\frac{(-1)^c}{c!}P_M^{(c)}(1).
\]
Indeed, the cumulative Hilbert series has one further factor \((1-z)^{-1}\),
so this limit is exactly \(e!\) times its growth coefficient. Below dimension
\(e\) the derivative is zero. The presentation must describe the actual
associated graded module; arbitrary principal parts of relations do not
suffice. A cheaper bound is
\(r\le\dim_k(G/B_+G)\), from lifting its homogeneous basis to generators.

## Source degree at a normalized test

Let the normalized original module \(M\) have dimension \(e\), and suppose
its localized test \(V=M\otimes_R T_e=e_0T_e\) is cyclic. For nonzero
\(a,b\in R\), the differential source theorem uses \(p=ab\), in this order.
Let \(\mu\) be its actual order in the complementary partials. For any
prescribed offset \(o\in V\), it constructs an original-ring source
\(H=\sum_{i=1}^r w_i f_i(x)\) such that \((o+e_0Hp)T_e=V\), where
\(|w_i|\le r-1\) and \(\deg f_i\le\mu+r-1\). Linear symplectic changes
preserve Bernstein degree, so the rank identity gives
\[
\deg_B H\le\mu+2\operatorname{mult}_e(M)-2,\qquad
\mu\le\deg_B(a)+\deg_B(b).
\]
Zero-rank tests are omitted. Here multiplicity controls source degree, while
\(\Delta_{\rm geom}\) controls support avoidance and coordinate search;
their definitions and uses differ. These statements bound normalization
enumeration, coordinate heights and the source at a specified test. Later
node multiplicities, Ore arithmetic and final certificate coefficient sizes
require separate bounds.
