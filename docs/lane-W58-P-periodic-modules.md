# Periodic coefficient modules and two Laurent variables

Let \(C\) be a nonzero semiprime right Noetherian ring,
\(\sigma\) an automorphism, and \(R=C[z^{\pm1};\sigma]\), with
\(zc=\sigma(c)z\). A right \(C\)-module is torsion if every element is
annihilated by an element of \(C\) regular on both sides. A Laurent
polynomial is monic if its highest coefficient is one.

**Proposition.** The following are equivalent.

1. A proper right ideal of \(R\) contains a monic Laurent polynomial
   and a regular element of \(C\).
2. Some nonzero finitely generated torsion right \(C\)-module \(N\)
   admits an injective additive map \(F:N\to N\) with
   \(F(nc)=F(n)\sigma^{-1}(c)\).

If \(R\) is simple and condition 2 fails, then for every finite list of
regular \(d_i\in R\), nonzero \(t_i\in R\) and arbitrary \(f_i\in R\)
one \(H\in R\) satisfies
\[
                 R=d_iR+(f_i+Ht_i)R\qquad\text{for all }i.              \tag{1}
\]

*Proof.* A monic relation bounds the forward orbit of a vector.
Conversely, the ascending chain condition supplies the monic relation
inside a finitely generated forward orbit.

For a proper ideal \(I\) as in 1, put \(v=1+I\) and shift the monic
relation on the right to lowest exponent zero. If its highest exponent
is \(m\), then \(m>0\) and \(N=\sum_{j=0}^{m-1}v z^j C\) contains every
\(v z^j\), \(j\ge0\). Right multiplication by \(z\) restricts to the
injection specified in 2. If \(vc=0\) for regular \(c\in C\), then
\(v z^j\sigma^{-j}(c)=0\). Torsion is closed under finite sums and
coefficient multiples by the right Ore property.

Conversely embed \(N\) in the additive direct limit of its iterates under
\(F\). On the copy at level \(j\ge0\) set
\[
             [n,j]c=[n\sigma^{-j}(c),j],\qquad [n,j]z=[F(n),j].
\]
The identification \([n,j]=[F(n),j+1]\) respects these actions.
The inverse of \(z\) sends \([n,j]\) to \([n,j+1]\), and
\(([n,j]z)c=([n,j]\sigma(c))z\). This gives a right \(R\)-module
extending the original \(C\)-action at level zero. For \(n\ne0\) the
ascending chain of spans of \(n,F(n),\ldots\) stabilizes inside the
Noetherian module \(N\). Its dependence relation is monic in \(z\)
and the right annihilator of \([n,0]\) also contains a regular
coefficient. This proves the equivalence. Under simplicity the
[leading-coefficient and localization argument](lane-W34-L-skew-laurent.md)
constructs the two elements in 1 inside the corrected ideal for one
input without any condition on torsion modules. Exclusion of 1
therefore gives the single-input result, and the
[finite-list reduction](lane-W34-S-simultaneous-inputs.md) gives (1).

**Two Laurent variables.** Let \(D\) be any division ring and let
\(R\) be a simple crossed product of \(D\) by \(\mathbb Z^2\). Thus
\(R\) has the left \(D\)-basis \(X^i Z^j\), \(i,j\in\mathbb Z\),
where \(X,Z\) are units satisfying
\[
       Xb=\tau(b)X,\qquad Zb=\eta(b)Z,\qquad ZX=cXZ                    \tag{2}
\]
for automorphisms \(\tau,\eta\) of \(D\) and some \(c\in D^\times\).
Write \(G\) for the abelianization of \(D^\times\) with the additional
relations \([b]=[\tau(b)]=[\eta(b)]\). The coefficient \(c\) may be
noncentral, and the automorphisms need only commute up to conjugation.

**Theorem.** If \(R\) has no nonzero right module of finite right
\(D\)-dimension, then (1) holds. In particular it holds if \([c]\)
has infinite order in \(G\). More precisely, a proper right ideal
containing a nonzero coefficient in \(D[X^{\pm1};\tau]\) and a monic
polynomial in \(Z\) exists exactly when there is such a module.
Every positive finite dimension \(r\) of such a module satisfies
\[
                                    [c]^r=1\quad\text{in }G.            \tag{3}
\]

*Proof.* Take \(C=D[X^{\pm1};\tau]\) and \(z=Z\). Finitely generated
torsion \(C\)-modules have finite right \(D\)-dimension: for any nonzero
Laurent annihilator, shifting to lowest degree zero and using both
invertible extreme coefficients expresses all translates of its cyclic
vector in the span of a finite interval. Conversely each finite-dimensional
right \(R\)-module is torsion over \(C\) by dependence of the powers of
\(X\) on each vector. In the proposition, \(F\) acts on the finite
\(D\)-space \(N\) semilinearly for \(\eta^{-1}\). Its injectivity implies
surjectivity, so \(N\) itself carries the extended \(R\)-action.

In a right \(D\)-basis, right multiplication by \(X,Z\) sends a column
\(v\) to \(P\tau^{-1}(v),Q\eta^{-1}(v)\), respectively, with
\(P,Q\in\mathrm{GL}_r(D)\). Apply \((vZ)X=((vc)X)Z\) to the standard
basis columns. Entrywise application of the automorphisms gives
\[
             P\tau^{-1}(Q)=Q\eta^{-1}(P)
                       \big(\eta^{-1}\tau^{-1}(c)I_r\big).             \tag{4}
\]
The Dieudonné determinant maps invertible matrices multiplicatively to
the abelianization of \(D^\times\). It commutes with automorphisms and
takes a diagonal matrix to the product of its diagonal classes, as seen
from triangular elimination. In \(G\) the determinants of \(P,Q\)
cancel in (4), giving (3). This proves the theorem.
[Determinant convention](lane-W6-P-polygon-anchors.md)

**A finite-centre example with unbounded coefficients in every lattice
direction.** Take \(k=\mathbb F_5\), \(E=k(t_i:i\in\mathbb Z)\) and
\(K=E(v_i:i\in\mathbb Z)\), all variables algebraically independent.
Let \(\rho\) shift the indices of the \(v_i\) and fix \(E\). Put
\(D=\operatorname{Frac}(K[s^{\pm1};\rho])\). Let \(\tau\) shift the
\(t_i\) and fix every \(v_i\) and \(s\). In (2) take
\(\eta=1,\ c=t_0\). These rules define an iterated skew Laurent domain:
the automorphism of \(C\) fixes \(D\) and sends \(X\) to \(t_0X\).
The skew Hilbert basis theorem makes \(R\) right and left Noetherian.

The lowest \(s\)-coefficient of an element of \(D^\times\) is defined by
embedding \(D\) in the skew Laurent series field over \(K\); a series
with nonzero lowest term is inverted by the geometric series. At the
lowest coefficient \(b\), take the sum of its orders at all primes
\(t_i\) in the rational function field \(K\). This defines a homomorphism
\(\chi:D^\times\to\mathbb Z\): in a product the lowest coefficient is
\(b\rho^j(b')\), and \(\rho\) preserves all the orders. The sum is finite,
invariant under \(\tau\), and takes \(c\) to one. Thus \([c]\) has
infinite order.

The centre of \(D\) is \(E\). A series commuting with \(K\) can have
no nonzero exponent since no nonzero power of \(\rho\) fixes \(K\).
Its constant coefficient must be fixed by \(\rho\) to commute with \(s\);
the invariant field is \(E\) by shifting any finite set of variables
to disjoint indices. All nonzero powers of \(\tau\) act nontrivially on
\(E\), hence are outer on \(D\). Consequently \(C\) is simple.
We use here the elementary skew Laurent test: over a simple coefficient
ring with every nonzero power of the automorphism outer, an element of
minimal Laurent width in a nonzero ideal can be normalized by a sum
of coefficient multiples to constant coefficient one. A commutator
with a coefficient then has smaller width and vanishes. Each nonzero
remaining coefficient intertwines the identity with a nonzero power
of the automorphism, so it is normal and a unit by simplicity. This
contradicts outerness. [Minimal-width argument](lane-W34-L-skew-laurent.md)

All units of \(C\) are monomials by the two extreme exponents. If a unit
of \(C\) fixes \(D\) by conjugation, its exponent is zero by outerness
of \(\tau^j\), and it lies in \(E^\times\). Conjugation by such a unit
\(u\) sends \(X\) to \((u/\tau(u))X\). This coefficient has \(\chi=0\),
whereas \(\chi(t_0^m)=m\). Thus every nonzero power of conjugation by
\(Z\) is outer on \(C\). The same minimal-width argument proves
simplicity of \(R\) and forces its centre into the centre of \(C\),
namely \(E^\tau=k\). Formula (1) applies to every regular divisor.
Substituting \(f_i=B_i d_i,\ t_i=a_i d_i\) gives the simultaneous
affine identities.

For any nonzero primitive lattice direction \((a,b)\), put
\(w=X^aZ^b\). Its coefficient ring \(D[w^{\pm1}]\) is an Ore domain.
If \(a\ne0\) it is simple by outerness of every nonzero power of
\(\tau^a\). Its proper right ideal \((w-1)D[w^{\pm1}]\) is essential
and contains no nonzero two-sided ideal. If \(a=0\), then \(b=\pm1\)
and \(w\) commutes with \(D\). Every nonzero two-sided ideal of the
coefficient ring contains a nonzero polynomial over \(E\): normalize
a minimum-width element to a monic polynomial with nonzero constant,
then commute it with \(D\) to see that every coefficient is central.
But the proper right ideal \((w-v_0)D[w^{\pm1}]\) contains no such
polynomial. Indeed evaluation of a Laurent polynomial with right
coefficients at \(v_0\) kills every right multiple of \(w-v_0\),
and \(v_0\) is transcendental over \(E\). Thus changing the lattice
basis never supplies the bounded coefficient hypothesis.

**The same coefficient division ring with a periodic module.** Keep
\(D,\rho,\eta,c\) from the example, and change only the automorphism
of \(D\) used by \(X\). Take
\[
       \tau'(t_i)=t_{i+1},\qquad \tau'(v_i)=t_0^{-1}v_i,
                   \qquad \tau'(s)=s .                                 \tag{5}
\]
The formula on \(K\) is an automorphism (the inverse takes \(v_i\)
to \(t_{-1}v_i\)) commuting with \(\rho\), so it extends to \(D\).
The tests for simplicity and centre use only the action on \(E\)
and the exclusion of \(t_0^m=u/\tau'(u)\) with \(u\in E^\times\).
The sum of the \(t_i\)-orders on \(E\) still excludes this equality
for \(m\ne0\). The new simple Noetherian ring again has centre
\(\mathbb F_5\) and unbounded coefficient rings in every primitive
direction, by the same argument.

This time \(c=v_0/\tau'(v_0)\), so \([c]=1\) in \(G\).
There is a one-dimensional right module over \(D\): on its underlying
space \(D\), coefficients act on the right and the two operators are
\[
                      nX=(\tau')^{-1}(n),\qquad nZ=v_0 n .             \tag{6}
\]
Both are bijective. The relation \((nZ)X=((nc)X)Z\) follows from
\((\tau')^{-1}(v_0)=v_0(\tau')^{-1}(t_0)\). Thus the vector one is
annihilated by the regular coefficient \(X-1\) and by the monic
polynomial \(Z-v_0\). This is an obstruction at the final inference
of the Laurent proof.

For every primitive \((a,b)\) with \(a\ne0\), every nonzero anchor
in \(C'=D[(X^aZ^b)^{\pm1}]\) in the new ring nevertheless satisfies
the affine identity for every offset and tail. Indeed \(C'\) is
simple and non-Artinian by the outer action on \(E\). For \(d\in C'\)
nonzero, \(C'/dC'\) has finite right \(D\)-dimension by the two
extreme coefficients. In \(R/dR\) the summands for a complementary
lattice direction restrict to twists of this finite-length module.
Apply the [coefficient theorem](lane-W58-C-coefficient-generators.md)
to their locally finite-length direct sum.
