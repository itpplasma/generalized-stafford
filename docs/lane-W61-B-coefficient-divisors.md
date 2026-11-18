# Prescribed generators at coefficient divisors in any lattice rank

Let \(C\) be a commutative Noetherian domain of finite Krull dimension
\(n\), and let a lattice \(G=\mathbb Z^r\), \(r\ge1\), act faithfully
on \(C\) by automorphisms \(\sigma_g\). Suppose the crossed product
\(R=C*G\) is simple. Write \(u_g\) for its basis units, so
\(u_g a=\sigma_g(a)u_g\) for \(a\in C\), and the multiplication of
basis units has a unit cocycle. Then for every nonzero \(b\in C\),
arbitrary \(f\in R\) and nonzero \(t\in R\), some \(H\in R\) satisfies
\[
                         1\in bR+(f+Ht)R.                               \tag{1}
\]
The support of \(H\) may be taken in any specified translate of an
open cone of positive angle in \(G\otimes\mathbb R\). Every finitely
generated right \(R\)-module whose elements have nonzero coefficient
annihilators has a generator in \(y+Mt\) for every offset \(y\in M\)
and every nonzero \(t\in R\).

*Proof.* Give the multiplier many groups of homogeneous terms. On each
coefficient localization, one group supplies an invertible matrix of
right coefficients, and every interfering term lands in the divisor
ideal. Two successive choices of lattice positions control interference
within groups and between groups.

**A finite intersection bound.** Let \(Y\) be a proper closed subset
of \(\operatorname{Spec} C\). For each integer \(m\ge1\) one can
choose \(g_1,\ldots,g_m\in G\) such that, at every prime \(P\),
\[
 \#\{a\in\{-1,0,1\}^m:P\in\sigma_{\sum_i a_i g_i}Y\}\le 3^n.           \tag{2}
\]
At each step the next variable can be required to lie in any prescribed
open cone translated by a fixed lattice vector and to avoid a finite
set of positions. Interpret \(\sigma_s V(a)=V(\sigma_s a)\).

Indeed \(C\) has no proper nonzero \(G\)-invariant ideal. As in the
[translated-box argument](lane-W59-A-uniform-directions.md),
for any proper closed set \(Z\) and any prime \(P\), each of the sets
\(\{g:P\in\sigma_{kg} Z\}\), \(k=\pm1,\pm2\), has zero upper density
in translated lattice boxes with all sides tending to infinity.
The same proof applies to the finite-index subgroup \(kG\): among
positive-measure closed sets of an invariant mean, a minimal one has
finite orbit by disjointness in measure, hence finite orbit also under
\(G\), contrary to simplicity of the action. Boxes of arbitrary size
fit inside the specified cone.

At step \(i\) consider all nonempty intersections of nonempty families
of translates indexed by subsets of \(\{-1,0,1\}^{i-1}\). There are
finitely many. For each ordered pair of these closed sets \(A,B\)
and each \(k=\pm1,\pm2\), choose \(g_i\) so that no irreducible
component of \(A\) is contained in \(\sigma_{kg_i}B\), by the preceding
avoidance at its generic point. For any nonempty collection of full
coefficient vectors, split it by last coordinate. If at least two
groups occur and the total intersection is nonempty, its dimension
is strictly smaller than the dimension of the intersection for
each group with that coordinate deleted. Indeed the other group
removes every component, after translating back; translation preserves
dimension. Repeat, discarding any coordinate on which all vectors
agree. Every branch from a nonempty total intersection can split at
most \(n\) times, since at a split the dimension strictly increases
towards the leaves and is at most \(n\). With at most three children
at any split, there are at most \(3^n\) leaves. Applying this to all
vectors whose translates contain \(P\) gives (2).

**The local matrices.** Right-multiply \(f+Ht\) by a nonzero scalar
\(c\in C\) such that \(fc\in bR\): take the product of \(\sigma_{-k}b\)
over exponents \(k\) of \(f\). It suffices to treat zero offset
and tail \(tc\ne0\). Right multiplication by a basis unit allows
us to assume the new tail \(t\) has finite support \(F\) containing
zero. Put \(p=|F|\), \(q=3^n\), take \(2q+1\) groups of \(p\)
slots each, and denote the group of slot \(i\) by \(j(i)\).

Choose internal positions \(v_i\in G\) by (2) for the proper closed
set \(\bigcup_{h\in F}V(\sigma_{-h}b)\), taking all positions distinct.
At a prime \(P\) discard a group for internal interference if, for
distinct slots \(i,k\) in that group and \(h\in F\),
\[
                           \sigma_{v_i-v_k-h}b\in P.                     \tag{3}
\]
At most \(q\) groups are discarded: one offending ordered pair
from each gives a distinct vector in (2).

In each group form the \(p\)-row matrix of right coefficients on
\(F\) of the columns
\[
                          c_i u_{v_i}t u_{v_i}^{-1},\quad c_i\in C.     \tag{4}
\]
Its determinant \(\delta_j\) can be made nonzero. In row \(h\) of
column \(i\) the coefficient is a nonzero scalar times
\(\sigma_{-h}(c_i)\), because conjugation by a basis unit preserves
every support degree and the cocycle is a unit. The maps on
\(C\setminus\{0\}\) in the distinct rows are distinct multiplicative
characters by faithfulness, hence linearly independent over the
fraction field. Thus the possible values of each column span the
whole column space over that field. Choose the columns successively
outside the span of those already chosen.
[Character independence](multiaffine-crossed-products-2026-10-31.md)

Finally choose one external shift \(w_j\) per group. Use (2) with
the union of \(V(\delta_j)\) and all \(V(\sigma_{v_i-v_k-h}b)\)
for slots in different groups and \(h\in F\). This finite union is
proper since \(C\) is a domain. Define
\[
                         H=\sum_i u_{w_{j(i)}}c_i u_{v_i}.              \tag{5}
\]
The shifts can be chosen so all slot positions are distinct and lie
in the required cone: choose the external shifts in a narrower cone
sufficiently far inside it. Discard a group \(j\) at \(P\) if
\(\sigma_{w_j}\delta_j\in P\) or if, for a slot \(i\) in it and
\(k\) in a different group \(l\),
\[
                      \sigma_{w_j-w_l+v_i-v_k-h}b\in P.                \tag{6}
\]
At most \(q\) groups are discarded here. For each group its failure
uses the vector \(e_j\) or \(e_j-e_l\) in (2), where \(e_j\) is the
\(j\)-th coordinate vector. Distinct source groups give distinct
vectors. At least one group at each prime survives both tests.

For a slot \(i\) of that group \(j\), use the actual right multiple
\(Ht u_{v_i}^{-1}u_{w_j}^{-1}\). Its own summand is the conjugate
by \(u_{w_j}\) of (4). Every other summand in degree \(s\) belongs
to \((bR)_P\) after localization as a right \(C\)-module: the row of
\(bR\) in that degree has right coefficient ideal
\(\sigma_{-s}(b)C\), a unit ideal locally by (3) and (6).
The surviving columns therefore agree modulo \((bR)_P\) with the
conjugates of (4). Their determinant is \(\sigma_{w_j}(\delta_j)\)
times a unit, because conjugating each right basis element \(u_h\)
multiplies the transformed row by a unit. These columns span every
row in \(F\) over \(C_P\), in particular the degree-zero basis vector.
The class of one in \(R/(bR+HtR)\) vanishes at every prime as a
right coefficient-module vector and hence vanishes. This proves (1).

For the module assertion, a finite generating list gives a finite
filtration by cyclic factors. Each factor is a quotient of some
\(R/bR\) with \(b\ne0\) in \(C\). The prescribed generator property
passes to quotients and is closed under extensions of finitely generated
torsion modules over the right Ore domain \(R\), by the
[annihilator calculation](cyclic-critical-reduction-2026-10-31.md).
