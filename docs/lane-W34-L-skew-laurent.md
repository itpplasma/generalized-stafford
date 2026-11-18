# The affine Stafford identity in simple skew Laurent rings

Let \(C\ne0\) be a semiprime right Noetherian ring with identity and
\(\sigma\) an automorphism. A right ideal is **essential** if it meets
every nonzero right ideal nontrivially. Assume that each essential
right ideal of \(C\) contains a nonzero two-sided ideal. This holds
for every commutative Noetherian domain. Write
\[
 R=C[z,z^{-1};\sigma],\qquad zc=\sigma(c)z .
\]
All modules are right modules. An element is regular if it is regular
on both sides. The degree of a nonzero Laurent polynomial is its
largest exponent, with coefficients written on the left.

**Theorem.** If \(R\) is simple, then for every finite list of regular
\(d_i\in R\), nonzero \(t_i\in R\), and arbitrary \(f_i\in R\), a single
\(H\in R\) satisfies
\[
             d_iR+(f_i+Ht_i)R=R\qquad\text{for every }i.               \tag{1}
\]
All exponents of \(H\) can be required to lie below any given integer,
or, by using \(z^{-1}\) as generator, above any given integer.
In \(1=d_iU_i+(f_i+Ht_i)V_i\), one can also require \(H\) and every
\(V_i\) to have matrix rank at most one in the classical quotient ring
of \(R\).
For \(t=ad\) and \(f=Bd\), (1) gives \(1=dU+(B+Ha)dV\) for all
nonzero \(a\) and all \(B\). Consequently every finitely generated
Goldie-torsion module is cyclic and every right ideal has at most two
generators.
[Module consequences](unmarked-cyclicity-2026-11-01.md) · [Prescribed generation](cyclic-critical-reduction-2026-10-31.md)

For one input, the proof puts an operator with leading coefficient one
in the right ideal. A correction in lower degrees preserves that
coefficient and makes the ideal contain a regular element of the
coefficient ring. Together these two properties force the ideal to
contain one. A single rank-one test handles a finite list.

**Leading coefficients.** The skew Laurent extension is right
Noetherian by the skew Hilbert basis theorem and localization at \(z\).
Its regular elements are right Ore by Goldie's theorem. Every nonzero
two-sided ideal of \(C\) stable under \(\sigma\) is \(C\), since extending
a proper invariant ideal to \(R\) gives a proper two-sided ideal.
Thus, for any \(0\ne a\in C\) and any integer \(M\),
\[
                 \sum_{k<M} C\sigma^k(a)C=C.                          \tag{2}
\]
Indeed the sum over all integers contains \(1\). Shift its finite
expression by a sufficiently negative power of \(\sigma\).

For a right ideal of \(R\), its leading coefficients together with
zero form a right ideal of \(C\): multiply on the right by powers of
\(z\) to put leading terms in degree zero before adding or multiplying
by a coefficient. Fix a single input \(d,f,t\). Start with \(H=0\),
put \(g=f+Ht\), and choose a finite generating set for the leading
coefficient ideal \(J\) of \(dR+gR\). Retain expressions \(dU+gV\)
realizing its nonzero generators. If \(J\ne C\), use right Ore to
choose \(dU_0+gV_0=0\) with \(V_0\) regular. The operator \(tV_0\)
is nonzero, with leading coefficient \(a\). For each cutoff \(M\),
(2) gives \(k<M\) and \(b\in C\) with \(b\sigma^k(a)\notin J\).
Replace \(H\) by \(H+bz^k\). Then
\[
                   dU_0+(g+bz^kt)V_0=bz^ktV_0.                         \tag{3}
\]
For \(k\) sufficiently low, all retained expressions keep their
leading coefficients. The coefficient from (3) strictly enlarges
\(J\). The ascending chain condition gives \(J=C\) after finitely
many corrections. Retain one expression with leading coefficient \(1\).

**A regular coefficient in the ideal.** Let \(Q\) be the classical
right quotient ring of \(C\) and \(S=Q[z,z^{-1};\sigma]\), extending
\(\sigma\) to \(Q\). Every finite list in \(S\) has a common regular
right denominator in \(C\): write coefficients on the right and use
the right Ore property in \(C\). Every nonzero two-sided ideal of
\(S\) therefore meets \(R\), so \(S\) is simple. It is not Artinian:
left multiplication by \(z-1\) is injective and its image omits
\(1\), by comparison of the two extreme exponents.

Write \(M=S/dS\). It has finite length over the semisimple Artinian
ring \(Q\). Indeed left multiplication by \(d\) is injective after
clearing a right denominator. If its extreme
exponents are \(l,u\), the image of the interval \([-n,n]\) in
\(M\) has \(Q\)-length at most
\[
                        (u-l)\operatorname{length}_Q Q                 \tag{4}
\]
for large \(n\). Subtract the length of the injected interval
\([-n-l,n-u]\), multiplied by \(d\), from that of \([-n,n]\).
The intervals exhaust the quotient. In particular the \(S\)-module
\(M\) has finite length.

Let \(L\) be any integer. Write \(R_{\le L}\) for the additive group
of elements supported at exponents at most \(L\), and
\(R^-=C[z^{-1};\sigma^{-1}]\). The image \(M_0\) of \(R_{\le L}\)
in \(M\) is a right \(R^-\)-module. Its right \(Q\)-span is invariant under
\(z^{-1}\). The injective semilinear action of \(z^{-1}\) preserves
\(Q\)-length, so finite length makes the span invariant under \(z\)
as well. It contains the image of the unit \(z^L\), and hence is all
of \(M\). In particular for each \(m\in M\) some regular \(c\in C\)
satisfies \(mc\in M_0\).

The quotient of \(M\) by its radical is a finite direct sum of simple
\(S\)-modules. For a single coordinate of type \(E\), let \(A\subset E\)
be the vectors attainable from \(M_0\) with all other coordinates
zero. This is a nonzero right \(R^-\)-submodule: lift a nonzero
coordinate to \(M\) and clear its denominator, which acts by a unit
of \(Q\). Put \(\Delta=\operatorname{End}_S(E)\). For every nonzero
\(t\in R\), the left \(\Delta\)-span of \(At\) is infinite dimensional.
Otherwise use \(1=\sum_j p_jtq_j\) in \(R\) and take \(N\) large
enough that \(z^{-N}p_j\in R^-\) for every \(j\). Then
\[
                    Az^{-N}\subseteq\sum_j(At)q_j                     \tag{5}
\]
has finite-dimensional span, hence so does \(A\). This span is
stable under \(R^-\). Every regular element of \(C\) and the unit
\(z^{-1}\) act injectively and therefore bijectively on it. It is
thus an \(S\)-submodule and equals \(E\). By the Jacobson density
theorem a simple ring acting faithfully on a simple module of finite
dimension over its endomorphism ring is simple Artinian, a
contradiction.

For each simple type choose the attainable coordinates \(v\) one at
a time, requiring its component of \(g+dS\) plus \(vt\) to lie outside
the left span of the previously chosen components of that type.
This is possible by (5). Sum the individual coordinate lifts to get
one \(K\in R_{\le L}\). The coordinates of each type are left-linearly
independent in the corrected vector, so no nonzero map to a simple
module kills it. Hence
\[
                             dS+(g+Kt)S=S .                            \tag{6}
\]
Choose \(L\) low enough to preserve the monic expression from (3),
and replace \(H\) by \(H+K\). Clearing a common regular right
denominator in (6) gives a regular element of \(C\) in the right ideal.

**Descent to the coefficient ring.** Let \(I=dR+(f+Ht)R\),
\(c\in I\cap C\) regular in \(C\), and \(v=1+I\) in \(R/I\).
By shifting a monic element of \(I\) on the right and writing
coefficients on the right, we have a relation
\[
             v z^m+\sum_{j=0}^{m-1}v z^j a_j=0,\qquad a_j\in C.       \tag{7}
\]
If \(m=0\), then \(I=R\). Otherwise the right \(C\)-module
\(N=\sum_{j=0}^{m-1}v z^j C\) contains \(v z^j\) for all \(j\ge0\),
by shifting (7) repeatedly. Each \(v z^j\) for \(0\le j<m\)
is killed by the essential right ideal \(\sigma^{-j}(c)C\).
Their intersection is essential, hence contains a nonzero two-sided
ideal \(J\) of \(C\). Two-sidedness gives \(NJ=0\). Therefore
\[
                        v\sigma^j(J)=0\qquad(j\ge0).                    \tag{8}
\]
The sum of these translates is \(C\), since a finite expression
using all integer translates of \(J\) can be shifted to nonnegative
indices. Thus \(v=0\), proving the single-input assertion.

For the finite list use (1)–(3) of the rank-one reduction below.
Its single zero-offset test has a regular anchor \(d_*\) and a nonzero
rank-one tail \(a_*\). The result just proved gives its multiplier
\(X\) with arbitrarily low degree. The common multiplier for the list
is \(Xc_*\), where the rank-one element \(c_*\) is fixed before \(X\)
is chosen. Its degree is at most \(\deg X+\deg c_*\) when it is
nonzero. Each second right cofactor has the form \(w_i V\) with
\(w_i\) of rank one. If the quotient division coefficients are finite,
every regular anchor is already a unit. This proves (1). \(\square\)
[Finite list, equations (1)–(3)](lane-W34-S-simultaneous-inputs.md)

The coefficient hypothesis enters only after (7). Without it, the
construction still gives a monic element and a regular coefficient
for each single input. A nonzero module finite over \(C\) and torsion over
its classical quotient can have zero two-sided annihilator.

## A faithful torsion module at the last step

For arbitrary semiprime right Noetherian coefficients, a proper ideal
left by the first two steps gives a nonzero finitely generated
Goldie-torsion \(C\)-module \(N\) with zero two-sided annihilator.
Indeed the generators in (7) have regular right annihilators. Their
finite \(C\)-span is torsion by right Ore. Any nonzero two-sided
annihilator of \(N\) would give (8) and force \(v=0\). Right
multiplication by \(z\) maps \(N\) injectively into itself, and
\(R/I=\bigcup_{j\ge0}Nz^{-j}\).

Such a module occurs even when the skew Laurent ring is simple
and right Noetherian. Let \(C\) be the rational Weyl algebra
\(\mathbb Q\langle x,y\rangle/(yx-xy-1)\), and take
\(\sigma(x)=2x,\ \sigma(y)=y/2\).
This algebra \(C\) is simple by successive commutators, and its
standard polynomial filtration shows that its only units are the
nonzero scalars. For completeness, a nonzero two-sided ideal of
\(R=C[z^{\pm1};\sigma]\) has an element of least exponent width.
Shift its lowest exponent to zero. Using simplicity of \(C\), take
a sum of two-sided coefficient multiples to make its constant term
\(1\). Commuting the result with any \(b\in C\) lowers the width
unless the commutator is zero. Thus each remaining coefficient \(a_i\)
satisfies \(a_i\sigma^i(b)=b a_i\) for every \(b\). A nonzero
\(a_i\) is normal and hence a unit by simplicity. Being scalar,
it would force \(\sigma^i(x)=x\), impossible for \(i\ne0\).
The ideal therefore contains \(1\).
[Weyl algebra conventions and simplicity](lane-W32-F-fullness-rank.md#the-first-weyl-algebra)

On \(\mathbb Q[u]\) define the right action of the three generators by
\[
           w x=uw,\qquad w y=-w',\qquad w z=w(u/2).                    \tag{9}
\]
These operators satisfy the Weyl and skew commutation relations.
The vector \(1\) is killed by both \(y\) and \(z-1\), so
\(yR+(z-1)R\) is proper although it contains the regular coefficient
\(y\) and the monic operator \(z-1\). This cyclic module is faithful
over \(C\) by simplicity, and every polynomial is killed by a power of
\(y\). At \(d=y,\ f=z-1,\ t=y\) a different multiplier
does succeed: \(H=2xz\) gives
\[
                    f+Ht=z-1+xyz=yxz-1.                               \tag{10}
\]
