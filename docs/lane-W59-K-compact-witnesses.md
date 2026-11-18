# Finite witness lists in a compact family of simple Noetherian rings

Use the [surface orders](lane-W59-D-unbounded-returns.md) with group
\(G=\mathbb Z^2\), ground field \(k=\mathbb F_5\), and common fraction
division ring \(Q\). For each primitive lattice line \(D\) through zero,
choose a primitive integral normal vector \(n_D\). A finite spacing
parameter \(m_D\ge1\) specifies the pair of cosets displaced by
\(v_D=m_D n_D\), while \(m_D=\infty\) specifies ordinary single lines.
Write \(R_m\) for the resulting order. Every choice gives a simple
Noetherian domain since \(\|n_D\|\) tends to infinity off finite sets.

Put \(A_0=k[y_i,s_i:i\in G]*G\), the skew group ring of the ordinary
polynomial ring on the independent indexed variables, contained in every
\(R_m\). The variables \(y_i=X+(y_i-y_0)\) are integral everywhere.
For \(0\ne d\in A_0\) call a triple \((H,U,V)\in Q^3\) a witness if
\[
                          1=dU+HdV .                                    \tag{1}
\]
A choice of spacings accepts a witness if all three entries belong to
\(R_m\).

**Theorem.** Some order in this family violates the unrestricted affine
Stafford identity if and only if there is one \(0\ne d\in A_0\) such that
every finite list of its witnesses is rejected in its entirety by some
choice of spacings. The choices used to reject finite lists may be
required to have only finitely many paired directions.

With the product topology in which each positive integer is isolated
and the integers converge to \(\infty\) in each coordinate, the orders
satisfying the identity form a dense countable intersection of open sets.
The choices that pair every direction also form a dense countable
intersection of open sets. In particular, the identity holds for a
residual set of choices with unbounded transverse returns at \(X\).

*Proof.* A witness involves finitely many indexed variables. Whether
all its entries are integral depends on only finitely many directions
and finitely many spacing tests within those directions.

The product of the one-point compactifications of the positive
integers over all primitive lines is compact and metrizable. For
each fixed \(q\in Q\), the set of parameters for which \(q\in R_m\)
is both open and closed. If \(q\) does not lie in the common ring
\(K[X]*G\), it belongs to none. Otherwise its coefficients as Laurent
terms and as polynomials in \(X\) are unique. For any nonzero scalar
coefficient in \(K\), fix a fractional expression and let \(J\) be the
finite union of the \(y\)-indices of its numerator and denominator.
If \(J\) has at most one point all shape orders on this scalar are
zero. Otherwise, put \(M=\operatorname{diam}J\). Only directions
parallel to a difference of distinct points of \(J\) or satisfying
\(\|n_D\|\le M\) can have a shape meeting \(J\) twice. This is a
fixed finite list. In each listed direction with spacing
\(m_D\|n_D\|>M\), every pair meets \(J\) on at most one component.
The valuation there agrees with the single-line valuation on that
component, and every single line occurs as a component. All sufficiently
large integer parameters therefore impose exactly the same integrality
test as \(\infty\). This proves the assertion.

For each \(d\) let \(O_d\) be the union over all its witnesses of the
sets of profiles accepting their three entries. Each such set is
open and closed. By compactness \(O_d\) covers the parameter space
if and only if a finite list of witnesses covers it. The set rejecting
a finite list is open, so if nonempty it meets the dense set of choices
with only finitely many paired directions.

Every nonzero principal right ideal of \(R_m\) meets \(A_0\): for any
\(0\ne r\in R_m\), clear the denominators of its finitely many right
Laurent coefficients in \(L=k(y_i,s_i:i\in G)\) by one nonzero polynomial
\(c\in k[y_i,s_i:i\in G]\). Then \(0\ne rc\in A_0\) and \(c\in R_m\).
Thus the [fixed-tail equivalence](lane-W38-T-fixed-tail.md), applied
in each domain with \(z=1\), identifies the full affine identity with
membership in every \(O_d\). This proves the equivalence in the theorem.

Every \(O_d\) is dense because it contains all finite-pair choices, which
satisfy the identity by the [bounded-return proof](lane-W59-D-unbounded-returns.md).
There are countably many \(d\in A_0\). The sets where a given direction
is paired are open and dense. Baire's theorem gives the asserted
residual intersection, and the primes \((p_{S_D},X)\) on this intersection
give return distances at least \(\|n_D\|\) in every direction.
