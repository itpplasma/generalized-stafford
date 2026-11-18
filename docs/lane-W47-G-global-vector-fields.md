# A common vector field for affine coefficient divisors

Let \(X\) be a smooth geometrically integral affine variety of dimension
\(n\ge1\) over a characteristic-zero field \(k\), with coordinate ring
\(C\). Write \(R=D_k(X)\) for its ring of differential operators.
An algebraic vector field is a \(k\)-derivation of \(C\). On a symplectic
\(X\), a closed nondegenerate regular two-form identifies the differential
of each \(h\in C\) with its Hamiltonian vector field.

**Theorem.** Given a finite-dimensional subspace \(E\subset C\), there are
an integer \(N\ge1\) and a finite-dimensional space \(W\) of vector fields
such that, for every finite list of nonzero \(c_i\in E\), a nonempty
Zariski open subset of \(W\) consists of fields \(v\) satisfying
\[
                    c_iR+v^N c_i R=R\qquad\text{for every }i.           \tag{1}
\]
If \(X\) is symplectic, \(W\) may consist entirely of Hamiltonian fields.
One may take \(N=nM\), where \(M\ge1\) bounds the order of vanishing of
nonzero members of \(E_{\bar k}\) at geometric points. The power
and the parameter space are independent of the length of the list.
The open subset contains a \(k\)-rational field since \(k\) is infinite.

*Proof.* Bound the contact of an integral curve of a variable vector
field with each prescribed zero set. Work over an algebraic closure for
the dimension estimates.

**Uniform multiplicities.** There is an integer \(M\ge1\) bounding
the order of vanishing of every nonzero member of \(E_{\bar k}\) at
every point. Indeed in \(X_{\bar k}\times\mathbb P(E_{\bar k})\) the
locus where the Taylor coefficients through order \(j\) vanish is
closed. In an étale coordinate chart these are the iterated coordinate
derivatives of the universal linear combination, evaluated at the point.
These descending closed loci have empty intersection: every nonzero
function stays nonzero in the completed regular local ring of every
closed point, by integrality and the Krull intersection theorem.
Noetherianity gives the bound. For \(E=0\) the assertion is vacuous.

**Contact at one point.** Take \(N=nM\) and fix \(0\ne c\in E\)
and a geometric point \(P\) of its zero set.
In formal parameters at \(P\), the lowest term of \(c\) is a nonzero
homogeneous polynomial of degree \(1\le m\le M\). Make a linear change of
parameters so this polynomial is nonzero on the last coordinate axis. An arc of order
\(N\) at \(P\) has coordinates
\(u(t)=\sum_{b=1}^N u_b t^b\) modulo \(t^{N+1}\),
with \(u_b\in\bar k^n\). Fix the first \(n-1\) coordinate series.
Substituting them in the Taylor polynomial of \(c\) through degree
\(N\) leaves a polynomial \(F(t,Z)\) in the last coordinate. The
coefficient of \(Z^m\) in \(F(0,Z)\) is nonzero.

Put \(q=\lfloor N/m\rfloor\). Among series \(z(t)\in t\bar k[t]\)
of degree at most \(N\) with \(F(t,z(t))\equiv0\pmod{t^{N+1}}\),
there are at most \(m\) choices for the first \(q\) coefficients.
Indeed, suppose \(m+1\) solutions \(z_0,\ldots,z_m\) have distinct
truncations through \(q\). Divide \(F(t,Z)\) by the monic polynomial
\(\prod_{j=0}^m(Z-z_j)\) in \(\bar k[t][Z]\). Reduction modulo \(t\)
shows its remainder has nonzero coefficient of \(Z^m\) modulo \(t\).
Interpolation over \(\bar k(t)\) gives that coefficient as
\[
                   \sum_{i=0}^m
                    \frac{F(t,z_i)}{\prod_{j\ne i}(z_i-z_j)}.           \tag{2}
\]
Every difference in a denominator has order at most \(q\), so every
term has order at least \(N+1-mq\ge1\), a contradiction.
The fibre over the first \(n-1\) series therefore has dimension at
most \(N-q\). The contact locus has codimension at least \(q\ge n\)
in the full arc space at \(P\). For \(c=Z^m\) the bound \(q\) is
attained, since precisely the first \(q\) coefficients must vanish.

**Vector fields realizing the arcs.** Choose algebra generators for
\(C\) and a finite generating set of its module of derivations.
Take their products, each derivation multiplied by all monomials of
degree at most \(N\) in the algebra generators, and let \(W\) be
the \(k\)-span. At each geometric point these give every vector field
jet through order \(N-1\): the differences of the algebra generators
from their values generate the maximal ideal, and the derivations
generate the tangent module. In the symplectic case take for \(W\)
the Hamiltonian fields of all polynomials of degree at most \(N\) in
the generators. Those functions realize all scalar jets through order \(N\).

For a field with \(v(P)\ne0\), its integral arc is determined through
order \(N\) by \(u'(t)=v(u(t))\), \(u(0)=0\). The map to arcs with
\(u_1\ne0\) is surjective with fibres of constant dimension.
In coordinates \(u_1=v(P)\). For \(2\le b\le N\) the new component
of degree \(b-1\) of the field contributes to \(b u_b\) by evaluation
on \(b-1\) copies of \(u_1\), surjectively onto the tangent space.
All remaining terms depend on earlier jets. For a Hamiltonian field,
the new scalar term is homogeneous of degree \(b\). Its symmetric
tensor contracted with \(b-1\) copies of \(u_1\) ranges over all
covectors: in coordinates with \(u_1\) the first basis vector, use
the monomials \(x_1^b\) and \(x_1^{b-1}x_j\) for \(j>1\).
The inverse two-form at \(P\) maps these onto all tangent vectors.
Terms involving derivatives of the form use only earlier scalar jets.
The same computation at \(b=1\) gives arbitrary \(v(P)\). At each
successive step the new coefficients therefore solve an affine
linear system of constant rank \(n\), proving the fibre assertion.

The fields with \(v(P)=0\) have codimension \(n\). Among the others,
the contact bound and the fibre assertion give codimension at least \(n\) for the
fields satisfying \(v^j(c)(P)=0\) for \(0\le j\le N\), since
\([t^j]c(u(t))=v^j(c)(P)/j!\). The points of \(V(c)\) have dimension
at most \(n-1\). The closed incidence of bad fields and points in
\(W\times V(c)\) thus has dimension less than \(\dim W\), so the
closure of its projection is proper. Intersect the good open sets
for the finite list. They are defined over \(k\), and for each good
field the jets through \(N\) generate \(C\) by faithful scalar extension.

Apply the [coefficient jet theorem, (1)](lane-W47-J-coefficient-jets.md)
in \(C[Y;v]\) and send \(Y\) to the actual differential operator \(v\).
Conversely, for any fixed field and exponent, if its jets of \(c\) all
vanish at one geometric point, evaluation there kills the images of
both \(c\) and \(v^N c\) acting on every regular function, by Leibniz.
The identity operator sends 1 to 1, so (1) fails even in the full
ring of differential operators.

**Affine inputs.** Given a finite-dimensional \(E_0\subset C\) and
an order bound \(r\ge0\), apply the theorem to the span of products
of \(r+2\) members of \(E_0\). Any finite list of nonzero
\(d_i,a_i\in E_0\) and operators \(B_i\in R\) of order at most \(r\)
then admits a common \(v^N\) and cofactors in \(R\) satisfying
\[
                    1=d_i U_i+(B_i+v^N a_i)d_iV_i .                      \tag{3}
\]
Indeed \(c_i=a_i d_i^{r+1}\) is nonzero, and commuting with \(d_i\)
lowers differential order. The substitution in the
[Nagata application, (6)](lane-W47-J-coefficient-jets.md) proves (3).

**A degeneracy divisor.** On the affine plane with coordinates \(x,y\),
the Poisson bracket \(\{x,y\}=x\) is symplectic off the line \(x=0\).
Every Hamiltonian field preserves \((x)\), since
\(\{h,x\}=-x\,\partial h/\partial y\). For \(c=x\), all its iterated
derivatives along every Hamiltonian field thus vanish on that line.
Evaluation there rules out (1) for every Hamiltonian field and every
power. The full differential-operator ring admits the multiplier
\(\partial/\partial x\), by the relation \([\partial/\partial x,x]=1\).

Global Stafford gives an unrestricted source at every nonzero
differential operator. Here the divisors and prescribed tails are
functions, and the common source is a power of one global vector
field. The symplectic conclusion concerns Hamiltonian derivations
acting on functions on smooth affine \(X\). Symplectic Stafford's
fixed-symbol selection concerns lifts in a filtered quantization.
[Global Stafford, Theorem 6.3](https://github.com/itpplasma/global-stafford/blob/d559ad489c1895db1ddbfa232570680ce08eaf16/notes/source-changing-descent-2026-09-07.md) · [Symplectic Stafford, fixed-symbol Theorem A](https://github.com/itpplasma/symplectic-stafford/blob/c495a2c4c702c25cdb236034273c71cf94e86476/docs/hamiltonian-jet-source-selection-2026-09-07.md)
