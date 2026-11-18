# All divisors in the three-dimensional coefficient example

The [simple lattice crossed product](lane-W60-F-all-pair-contacts.md)
whose prime coefficient meets every translate in infinitely many
stabilizer directions satisfies the simultaneous affine Stafford
identity at every nonzero divisor. This follows from the next
criterion in arbitrary coefficient dimension.

Let \(C\) be a commutative Noetherian domain with faithful action
\(\sigma\) of \(G=\mathbb Z^2\) such that the crossed product
\(R=C*G\) is simple. For a prime \(P\) with rank-one stabilizer,
let \(D\) be its real stabilizer line, \(h_D\) a primitive integral
vector along \(D\), and \(\phi\) either unit normal linear functional.
For \(0\ne b\in C\) record its vanishing heights on this orbit by
\[
                  Z_b(P)=\{\phi(g):\sigma_g(b)\in P\}.                   \tag{1}
\]
Changing the orbit representative translates this set. Its diameter
is taken to be zero if it is empty.

**Theorem.** Suppose each \(b\) admits a finite set \(E\subset G\)
and a finite list of exceptional lines such that on all other lines
the following two properties hold.

1. Each \(Z_b(P)\) lies in the union of two translates of \(\phi(E)\).
   The translations may depend on the orbit.
2. The diameters are bounded by finite numbers \(M_D\) depending on
   the line and \(b\), with \(M_D/\|h_D\|\to0\) off finite sets of lines.

Then for every finite list of nonzero \(d_i,a_i\in R\) and arbitrary
\(B_i\in R\) there are a common \(H\in R\) and \(U_i,V_i\in R\) with
\(1=d_iU_i+(B_i+Ha_i)d_iV_i\).

*Proof.* Both ends of a multiplier force a difference of vanishing
heights. If both differences are long, they traverse the same two
finite sets in opposite directions. Adding them restricts the
possible stabilizer lines.

By the [fixed-tail theorem](lane-W38-T-fixed-tail.md) it suffices to
show \(dR+HdR=R\) for each \(d=\sum_{h\in F}b_hu_h\ne0\). Apply the
hypotheses to \(b=\prod_{h\in F} b_h\). List its exceptional lines,
the lines of nonzero differences in \(F-F\) and an arbitrary rational
line for trivial stabilizers. Orient integral normals to these lines
positive on a common lattice vector \(w\). Choose a lattice vector
\(v\) independent of \(w\) and rational \(\varepsilon>0\) so that both
rays \(r_\pm=-w\pm\varepsilon v\) are strictly negative in all
listed normals. Set \(A=1+\max_{e,e'\in E}\|e-e'\|\), enlarging
\(E\) by zero if necessary. Use the [three-vertex
construction](lane-W59-T-all-surface-operators.md) with vertices
\[
             x_0=Lw,\qquad x_\pm=x_0+T r_\pm.                          \tag{2}
\]
Choose \(L\) so that the cone at \(x_0\) contains the closed disk
of radius \(3A\) in its interior. If the line parallel to \(v\)
is unlisted, also require \(|\phi(x_0)|>M_{\mathbb Rv}\) for its
normal. This is possible as \(w,v\) are independent. Construct the
listed monics and reserve an interior point for the field correction.
Then \(T\) can be arbitrarily large along multiples of the denominator
of \(\varepsilon\). The three vertices have unit coefficients, all
other exponents are interior, the disk is inside the triangle, and
the final ideal meets \(C\) nontrivially.

Suppose the quotient survives. The least-height prime and finite
orbit-support argument of the cited construction excludes listed
and trivial stabilizers. For either normal orientation to its unlisted
line \(D\), a uniquely exposed vertex \(x\) forces \(b,\sigma_x b\)
into the same input prime on this orbit: the two leading coefficients
are \(b_h\) and a unit times \(\sigma_x(b_h)\) at the highest exponent
\(h\) of \(d\). Thus \(\phi(x)\) is a difference in the single set
(1) for either fixed choice of orbit representative and unit normal.

The normal to the edge \([x_+,x_-]\) exposes \(x_0\) in the opposite
orientation. The bound chosen at \(L\) excludes this case. For the
normal to a side parallel to \(r_+\) or \(r_-\), the opposite vertex
has absolute projection growing linearly with \(T\), larger than
the fixed bound \(M_D\) for that side. Thus for large \(T\) both
extrema \(x_i,x_j\) are single vertices.

Their projections have opposite signs and absolute values greater
than \(3A\). Write the two covering sets in (1) as translates of
\(\phi(E)\) with translation parameters in increasing order.
A difference of magnitude greater than \(3A\) must cross between
them. Its sign determines the order of crossing since their internal
diameters are less than \(A\). The signed sum of these two opposite
crossings therefore satisfies
\[
   \phi(x_i+x_j)=\phi(e),\qquad e\in (E-E)+(E-E).                        \tag{3}
\]
The projection width of the triangle is at least \(cT\) for a fixed
\(c>0\), since the unit-scale triangle in (2) has positive minimum
width. By (3), the absolute values of the two projections differ
by less than \(2A\). Both exceed \((cT-2A)/2\), so neither vertex
is the fixed \(x_0\). Now (3) puts \(2x_0-2Tw-e\) along \(D\).
For every possible \(e\) this is a nonzero integral vector of norm
at most \(C_1 T\) for some constant \(C_1\) and all large \(T\).
Consequently \(\|h_D\|\le C_1T\). The second hypothesis implies
uniformly for these lines that \(M_D=o(T)\): first bound the ratio
off finitely many lines, then divide the finitely many remaining
bounds by \(T\). This contradicts the linear lower bound for the
projections. It proves the theorem.

**Application to the three-dimensional coefficient ring.** Use
\(B,K,L,X,Y\) and the collections of parallel lines from the cited
example. A rank-one stabilizer of a nonzero prime \(P\subset B[X,Y]\)
forces nonzero contraction to \(B\). Otherwise a nonzero element of
the stabilizer fixes a nonzero proper localized ideal in \(K[X,Y]\),
excluded by the least-leading-monomial argument there. Thus \(P\)
lies above the prime of a collection \(S\) with parallel direction
\(D\). Write \(J\subset G\) for a finite set containing zero and all
indices, including auxiliary indices, in expressions for the coefficients
of a given \(b\ne0\). Exclude the finitely many directions of nonzero
differences in \(J-J\).

We use the following calculation of common zeros. For three shifts
\(g_1,g_2,g_3\), suppose the three sets \(g_i+J\) retain independent
indexed variables under reduction at \(S\), both internally and across
sets. This holds when their normal projections are pairwise disjoint
in an unexcluded direction. It also holds when the three sets are
disjoint as index sets and miss all the lines of \(S\). The three
polynomials \(\sigma_{g_i} b\) then have no common zero in the residue
plane, over any field extension.

To see this, extend the residue coefficient field of \(B\) to the
residue field of the valuation on \(L\): the former embeds in the
latter by restriction. Denominators occurring in the three expressions
remain nonzero by the assumed independence. In the residue plane
translate the polynomial variables to \(U=X-\bar y_0,V=Y-\bar z_0\).
The polynomial for block \(i\) is a nonzero polynomial evaluated at
\(U+\bar y_{g_i},V+\bar z_{g_i}\). Its coefficients use only the
differences within that block and its auxiliary variables. The six
origins \((\bar y_{g_i},\bar z_{g_i})_{i=1}^3\) are jointly
algebraically independent over the field \(k_0\) generated by these
internal differences and auxiliary variables over \(k\). This follows
by the invertible linear change to differences and one origin for
each variable type in each block. A common zero \((U,V)\) would give
three translated pairs each satisfying a nonzero polynomial over
\(k_0\). Their six coordinates have transcendence degree at most
three over \(k_0\). Adjoining \(U,V\) raises this to at most five,
yet the resulting field contains all six independent origins. A
nonzero constant polynomial already has no zero. The contradiction
over the larger residue field also excludes a common zero over the
original one, by faithful field extension.

For \(\sigma_g b\in P\), select a maximal collection of pairwise
disjoint projected blocks \(\phi(g+J)\). The calculation bounds its
size by two. Every other such block meets a selected one, placing
its height in the union of at most two translates of \(\phi(J-J)\).
This proves the first hypothesis of the theorem.

Each such block must meet a line of \(S\) in an actual index.
Otherwise choose \(0\ne h\in G_P\); three sufficiently separated
translates of that block along \(h\) are disjoint as index sets and
still miss the lines of \(S\). The corresponding three polynomials
all belong to \(P\), contrary to the same calculation. The projection
of the lines of \(S\) has diameter at most \(2R_D\) by construction.
Thus (1) has diameter at most \(2R_D+\operatorname{diam}(J)\).
As \(R_D=\lfloor\sqrt{\|h_D\|}\rfloor\), this is
\(o(\|h_D\|)\), proving the second hypothesis and the application.
