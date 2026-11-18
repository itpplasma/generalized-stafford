# Auxiliary coordinates in every fullness identity

Consider either the [one-kernel stage](lane-W33-P-polynomial-fullness.md)
or the [two-projector stage](lane-W42-F-three-powers.md) of matrix
size \(n\ge5\), with \(n\) odd in the two-projector construction. Let \(L\) be the field of constants, with the
independent coordinates of the companion adjoined as rational
functions in the two-projector case. Let \(D\) be the constant
central division algebra of degree \(n\) extended to \(L\).
Write \(\mathbf x=(x_1,\ldots,x_{n^2})\) for the independent
coordinates of the divisor \(d=\sum_i x_i u_i\) in an \(L\)-basis
\((u_i)\) of \(D\). Put \(P=L[\mathbf x]\), \(F=L(\mathbf x)\).
After this extension of the constants the stage ring is
\[
 S=D\otimes_L B,\qquad B=P[\mathbf y]/(\textstyle\sum_j b_jy_j-1),
                                                                         \tag{1}
\]
where the common zero set of the \(b_j\in P\) is the excluded
locus. The variables \(\mathbf y\) are the auxiliary coordinates.
The reduced norm of an element of the stage fraction algebra is the
determinant after splitting the central division algebra. It lies
in the centre, which is the fraction field of \(B\).

**Theorem.** An element \(w\in S\) has reduced norm algebraic over
\(F\) if and only if \(w\in D[\mathbf x]\). In particular every
identity
\[
                         1=\sum_{i=1}^{r} a_i d b'_i,
                         \qquad a_i,b'_i\in S                           \tag{2}
\]
has a coefficient whose reduced norm is transcendental over \(F\).
This holds for arbitrary degrees of the coefficients in all the
coordinates. The coefficient with transcendental reduced norm
retains that norm under any conjugation in the fraction algebra.

*Proof.* First observe that the open set in (1) meets the generic
point of every hypersurface of \(\operatorname{Spec}P\).
For the two-projector stage this is the generic-companion hypersurface
calculation in the [proof about units](lane-W44-O-divisor-independent-fractions.md).
In the one-kernel stage, after splitting, the excluded ranks
\(\operatorname{corank}D'\ge2\) for a variable matrix \(D'\)
have codimension four. Matrices with an eigenspace of dimension at
least three have codimension at least eight: for each scalar
\(\lambda\) the condition \(\operatorname{corank}(D'-\lambda I)\ge3\)
has codimension nine, and \(\lambda\) ranges over one dimension.
Thus neither locus can contain a hypersurface.

Choose a nonzero \(b_j\). Over \(F\), (1) eliminates \(y_j\) and
leaves a polynomial algebra in the other auxiliary variables over
the division algebra \(D_F=D\otimes_L F\). Its centre has a purely
transcendental fraction field over \(F\), so a norm algebraic over
\(F\) belongs to \(F\). For every free auxiliary variable \(z\)
and nonzero \(w\) in this polynomial algebra,
\[
                   \deg_z\operatorname{Nrd}(w)=n\deg_z w.               \tag{3}
\]
Indeed over the rational functions in the other variables the
leading coefficient is a nonzero element of a division algebra.
Its reduced norm is the nonzero coefficient of the highest
possible determinant degree. Hence \(w\) has no auxiliary variables
over \(F\). Each coordinate of \(w\in D_F\cap S\) is in
\(P[1/b_j]\) on every nonempty chart, by eliminating \(y_j\) there.
Every irreducible polynomial is avoided by at least one chart
denominator, so the intersection of the chart rings inside \(F\)
is \(P\). This gives \(w\in D[\mathbf x]\); the case \(w=0\) and
the reverse implication are immediate. If all coefficients in (2)
had algebraic norm, setting \(\mathbf x=0\) in the resulting
polynomial identity would give \(1=0\) in \(D\). Conjugation
preserves each reduced norm.

**Order of a pole.** Choose any chart at the generic point and keep
its free auxiliary variables independent. There is an integer
valuation \(v\) of the stage fraction division algebra with
\(v(d)=1\) and
\[
     v(\operatorname{Nrd}(w))=n v(w)\qquad(w\ne0).                       \tag{4}
\]
For each choice of chart and each expression (2), some coefficient
has reduced norm of value at most \(-n\). The coefficient may depend
on the chart.

Indeed substitute \(x_i=t z_i\) with \(z_i\) algebraically
independent over \(L\) and the remaining free variables independent
of all these parameters. This embeds the stage fraction algebra in
the Laurent series division ring in the central variable \(t\) over
the constant division algebra extended by the \(z_i\) and free
variables. Take the lowest power of \(t\). Its leading coefficient
is invertible, which proves (4) by taking determinants after
splitting. If every nonzero coefficient of (2) had nonnegative
value, the sum would have positive value. Values are integers,
giving the asserted pole. A coefficient with that pole has
transcendental norm by the theorem, since a polynomial in
\(\mathbf x\) has nonnegative value here.

Consequently in either stage-order ultraproduct, a unital simple
subdomain containing \(d\) must supply a fixed finite fullness
identity having a coefficient with such norm dependence at an
ultrafilter-large set of indices. Allowing all rational functions
of the divisor and companion coordinates in each individual
coefficient, even up to rational conjugacy and without a bound on
expression length, cannot supply the identity inside the orders.
