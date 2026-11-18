# Unbounded transverse returns in a positive surface order

There is a simple Noetherian domain with centre \(\mathbb F_5\) in which
every finite list satisfies the affine Stafford identity, yet one
coefficient has prime returns at arbitrarily large distances from the
stabilizer line, even after deleting finitely many lines. Thus the
[bounded-return hypothesis, equation (1)](lane-W59-T-all-surface-operators.md)
can fail inside its conclusion.

*Construction.* Replace each lattice line by two parallel lines. Choose
their spacing successively so that all earlier witnesses remain integral.

Let \(G=\mathbb Z^2\), let \(k=\mathbb F_5\), and use the rational
fields \(K\subset L=K(X)\), the translated independent variables
\(y_i,s_i\), and \(X=y_0\) of the
[single-line construction, equation (1)](lane-W59-F-one-coefficient-all-slopes.md).
For each primitive rank-one subgroup \(D\le G\) choose either all its
cosets or all the translates of
\[
               S_D=D\cup(v_D+D),\qquad
               w_D=\operatorname{dist}(v_D,\mathbb R D)>0 .              \tag{1}
\]
In the second case call \(w_D\) the spacing. Require only finitely many
spacings below any given bound. A shape means one member of this family.
For each shape \(S\), give the differences of its \(y\)-variables
transverse degree one, exactly as for a single line. Write
\(\nu_S\) for the resulting valuation restricted to \(K\). Set
\[
 B=\{0\}\cup\{z\in K^\times:\nu_S(z)\ge0\text{ for every }S\},
 \qquad C=B[X],\qquad R=C*G                                             \tag{2}
\]
with the ordinary translation action and trivial cocycle.

**The coefficient ring.** Each pair of distinct indices belongs to
only finitely many shapes. If the indices are in different components
of a shape, its spacing is at most their distance. Only finitely many
directions qualify, and for each such direction at most two translates
containing the first point occur. If the indices lie on the same
component, their difference determines the direction. Every rational
function consequently has nonzero valuation at only finitely many shapes.

For a single line choose three distinct collinear points on it. For
a paired shape choose three on its first component and one on its
second. Only the chosen shape contains all these points, since two
lines of any other direction cover at most two of the collinear points.
Within the chosen direction, a translated pair containing points
on both components coincides with the original pair. Take the
differences of the selected \(y\)-variables from the first. A sum
of these differences times distinct auxiliary variables \(s_j\) has
at each shape valuation equal to the least of their valuations:
these independent coefficients cannot cancel the lowest homogeneous
part. It gives an element \(p_S\) of order one at \(S\) and zero
at every other shape.

Finite factorization using the \(p_S\) and the fresh-variable Bézout
argument of the single-line construction show that \(B\) is a principal
ideal domain with fraction field \(K\) and primes \((p_S)\).
The stabilizer of each shape is its lattice direction \(D\), since a
nonzero translation of \(G/D\simeq\mathbb Z\) cannot preserve a
nonempty finite set. Thus all primes of \(B\) have infinite orbit.
As in the cited construction, \(C\) has dimension two, \(C\) is
\(G\)-simple, and \(R\) is a simple Noetherian domain with centre \(k\).
Its fraction division ring is the fraction division ring \(Q\) of
\(L*G\): it contains \(K\), \(X\), and the homogeneous units, and
\(R\subset L*G\). In particular \(Q\) is the same countable ring
for all choices of shapes.

**Preservation of witnesses.** If only finitely many directions have
been paired, the bounded-return theorem applies to (2). In its surface
calculation exclude these directions as well: every remaining prime
with nonzero contraction and unexcluded stabilizer contracts to an
ordinary single-line valuation. The same resultant and the same
finite-index support estimate apply there. The
[fractional-input theorem, equation (1)](lane-W45-F-fractional-inputs.md)
therefore supplies integral witnesses for every finite list of fractional
inputs in \(Q\).

Enumerate the primitive directions and enumerate all finite nonempty
lists in \(Q\) of triples \((d_i,f_i,t_i)\) with \(d_i,t_i\ne0\).
At step \(n\), use the order in which only the first \(n-1\) directions
are paired to choose witnesses for list \(n\):
\[
             1=d_i U_i+(f_i+Ht_i)V_i .                                 \tag{3}
\]
Each coefficient of each witness is a polynomial in \(X\) with
coefficients in \(B\). Express the latter as fractions in the original
variables. Choose the spacing for direction \(n\) larger than \(n\)
and the diameters of the finite sets of \(y\)-indices in every such
fraction used so far. Multiples of an integral normal vector permit
arbitrarily large spacings.

For each retained fraction every new pair meets its indices on at
most one component. On this fraction the new valuation then agrees
with the single-line valuation on that component, or is zero if
there are no such indices: in the transverse coordinates based at a
point of intersection the numerator and denominator have the same
lowest degrees as before. All retained witnesses are therefore
integral at every later choice. Directions already paired stay fixed.
In the order (2) with all final spacings, (3) holds for every list,
as an equality in the same division ring. Take \(f_i=B_i d_i\) and
\(t_i=a_i d_i\) for the stated identity.

**Failure of the bound.** For each \(D\) take the maximal ideal
\(P_D=(p_{S_D},X)\) of \(C\). Its stabilizer is precisely \(D\):
contraction gives the upper inclusion, and \(y_h-y_0\) has positive
order at \(S_D\) for \(0\ne h\in D\). Both \(X\) and
\(\sigma_{v_D}(X)=X+(y_{v_D}-y_0)\) belong to \(P_D\), because
\(0,v_D\in S_D\). Their displacement has distance \(w_D\) from
\(\mathbb R D\), with \(w_D\to\infty\) along the enumeration.
