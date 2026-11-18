# The least derivative power for a coefficient

Let \(C\) be a nonzero commutative Noetherian \(\mathbb Q\)-algebra with
derivation \(\delta\). Write \(S=C[X;\delta]\) for the ring of ordinary
differential operators with defining relation \(Xa=aX+\delta(a)\)
for \(a\in C\). Right ideals and modules are used throughout.

**Theorem.** For every \(c\in C\) and integer \(N\ge0\),
\[
       cS+X^N cS=S
       \quad\Longleftrightarrow\quad
       (c,\delta c,\ldots,\delta^N c)=C.                              \tag{1}
\]
Thus the first derivative order giving the unit ideal is the least
admissible power, and every larger power works.

*Necessity.* If the ideal on the right is proper, choose a maximal
ideal containing it and let \(k\) be its residue field. On the
\(k\)-space with basis \(v_i\) for \(i\ge0\), use the right action
\[
 v_i X=v_{i+1},\qquad
 v_i a=\sum_{j=0}^i\binom{i}{j}\overline{\delta^j a}\,v_{i-j}.       \tag{2}
\]
The product rule gives the action of \(ab\) and Pascal's identity
gives \(v_i(Xa)=(v_i a)X+v_i\delta a\). Then \(v_0\ne0\) is killed by
both \(c\) and \(X^N c\), proving the implication.

*Sufficiency.* At a prime where a putative quotient survives, choose a
coordinate transverse to the derivation. Multiplication by that
coordinate measures exactly how differentiation raises the order of
a vector supported there.

Suppose \(e=1+(cS+X^N cS)\ne0\). Choose a prime minimal over the
annihilator of \(e\) as a \(C\)-vector, localize the underlying
\(C\)-module there, and write \((A,\mathfrak m)\) for the local ring.
The derivation extends by the quotient rule. Right multiplication by
\(X\) extends by \((va)X=(vX)a-v\delta a\) to the localized module.
The vector \(e\) survives, and \(e\mathfrak m^h=0\) for some \(h\)
because the radical of its annihilator is \(\mathfrak m\) and
\(\mathfrak m\) is finitely generated. Every vector in the differential
submodule it generates is killed by some power of \(\mathfrak m\):
if \(v\mathfrak m^i=0\), then \((vX)\mathfrak m^{i+1}=0\) by the
product rule. This submodule therefore admits the action of the
completion \(\widehat A\), by reducing coefficients modulo sufficiently
high powers. The derivation and the same relation extend by continuity,
since \(\delta(\mathfrak m^{i+1})\subseteq\mathfrak m^i\).

We have \(c\in\mathfrak m\) since \(ec=0\). Let \(m\) be least with
\(\delta^m c\notin\mathfrak m\). The jet hypothesis gives
\(1\le m\le N\). Put \(s=\delta^{m-1}c\) and
\(D=(\delta s)^{-1}\delta\), so \(s\in\mathfrak m\) and \(Ds=1\).
For \(a\in\widehat A\), define
\[
       P(a)=\sum_{j\ge0}\frac{(-s)^j D^j a}{j!},\qquad
       a=\sum_{j\ge0}\frac{s^j P(D^j a)}{j!}.                        \tag{3}
\]
Both sums converge in the maximal-ideal topology. Differentiating the
first termwise gives \(D P(a)=0\). In the second, the coefficient of
\(s^nD^na\) after substitution is \((1-1)^n/n!\), giving the equality.
In particular \(P(a)\equiv a\pmod{\mathfrak m\widehat A}\).

Put \(B=\ker D\subseteq\widehat A\) and
\(\mathfrak n=B\cap\mathfrak m\widehat A\). These constants commute
with \(X\). Since \(e\mathfrak n^h=0\), there exists \(b\in B\)
with \(v=eb\ne0\) and \(v\mathfrak n=0\): take \(b\) in the last
power of \(\mathfrak n\) acting nontrivially on \(e\), starting at
\(\mathfrak n^0=B\). Both relations \(vc=vX^Nc=0\) are preserved,
and \(vX^i\mathfrak n=0\) for all \(i\).

The change from \(\delta^j\) to \(D^j\) is triangular with unit
diagonal coefficients \((\delta s)^{-j}\). In (3) for \(a=c\), the
first \(m\) Taylor coefficients belong to \(\mathfrak n\), and the
coefficient of \(s^m\) is a unit. Collecting the tail of the series,
\[
          c=b_0+\cdots+b_{m-1}s^{m-1}+s^m u,
          \qquad b_j\in\mathfrak n,\quad u\in\widehat A^\times .       \tag{4}
\]
Hence \(vX^N s^m=0\). For any nonzero vector \(w\) here let \(l\ge1\)
be least with \(ws^l=0\). Such an integer exists by maximal-ideal
torsion. The relation with \(s\) gives
\[
       (wX)s^l=l(ws^{l-1})\delta s\ne0,\qquad
       (wX)s^{l+1}=0.                                                  \tag{5}
\]
Consequently the least killing power for \(vX^N\) is \(l+N>m\),
contrary to (4). This proves (1). For \(N=0\) the unit-ideal
hypothesis already says that \(c\) is a unit.

**One power for an entire coefficient space.** Suppose now that
\(C\) is a domain, its only \(\delta\)-stable ideals are \(0,C\),
and \(k\) is the field of constants of its fraction field.
Assume \(k\subset C\). For any finite-dimensional \(k\)-subspace
\(E\subset C\) there is an integer \(N\) such that for every
finitely generated field extension \(L/k\) and every nonzero
\(c\in E\otimes_k L\), equation (1) holds in
\((C\otimes_k L)[X;\delta]\) with this same \(N\).

Indeed choose a basis \(c_1,\ldots,c_q\) of \(E\), omitting the
vacuous case \(q=0\). The rows \((\delta^j c_i)_{i=1}^q\) span the
full row space over the fraction field. Otherwise their kernel would
contain a nonzero vector of minimal support. Normalize one nonzero
entry to 1. Differentiating its pairings with all rows shows that its
derivative is also in the kernel, with smaller support if nonzero.
All entries would then be constants, contradicting independence of
the basis. The ideal of all maximal minors of the row matrix is
therefore nonzero. Differentiating a determinant replaces one row at a
time by the next, so the ideal is stable and equals \(C\).
Finitely many minors through some row \(N\) generate 1. The adjugate
of each square submatrix gives its determinant times the identity,
so those rows through \(N\) have a left inverse as a matrix with
\(q\) columns. For any nonzero column of scalar coefficients over
\(L\), the entries of its product with that matrix generate the unit
ideal in \(C\otimes_k L\). This ring is Noetherian: a transcendence
basis gives a central polynomial localization followed by a finite
field extension. Equation (1) applies.

**The Nagata differential ring.** Let \(C\) be the rational Nagata
coefficient domain and \(T=C[b;\eta][x;\epsilon]\) the simple
right Noetherian ring in the [ring construction, §§1–2](lane-W5-T-transfinite-testbed.md)
and [operator presentation, (1)](lane-W25-T-differential-jets.md).
Its variables are \(z_i\) for \(i\ge1\). The operator
\(X=b+(1+z_2)x\) induces \(\delta(z_i)=1+z_{i+1}\) for all \(i\).
The cited construction proves differential simplicity and
\(\ker(\delta|_C)=\mathbb Q\). Any constant fraction \(q\) belongs
to \(C\), since \(\{a\in C:qa\in C\}\) is a nonzero stable ideal.

Fix a finite-dimensional rational subspace \(E_0\subset C\) and a
nonnegative integer \(r\). For every finitely generated field
extension \(L/\mathbb Q\), all nonzero \(d,a\in E_0\otimes L\)
and all \(B\in T\otimes L\) of total operator order at most \(r\)
share a single multiplier \(H=X^N\):
\[
                          1=dU+(B+X^N a)dV .                            \tag{6}
\]
To see this, apply the coefficient-space theorem to the span of
products of \(r+2\) members of \(E_0\). The ring \(C\otimes L\)
is a localization of a polynomial ring over \(L\), so
\(c=a d^{r+1}\ne0\). Write \(1=cu+X^N cv\). Since commuting with
\(d\) lowers operator order, the iterated commutator formula gives
\(B d^{r+1}=dP\) for some \(P\in T\otimes L\). Substitution gives
\(U=a d^r u-Pv\) and \(V=d^r v\) in (6).
The [generic specialization argument](lane-W46-P-parametrized-inputs.md)
now bounds both cofactors on every fixed finite-dimensional rational
space of these inputs: apply it with \(H=X^N\) fixed on each stratum.
A search for escaping certificates on this ring must allow a
positive-order anchor or a positive-order tail to leave this class.

**Sharpness.** In \(C=\mathbb Q[z]\) with \(\delta=d/dz\) and
\(c=z^m\), \(m\ge1\), the least exponent in (1) is exactly \(m\).
In characteristic \(p>0\), for \(c=z\) the first derivative is 1
but \(X^p\) commutes with \(z\) in the Weyl algebra, so both terms
lie in the proper right ideal \(zS\) at \(N=p\). This counterexample
concerns the prescribed power in (1).
