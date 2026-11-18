# A single matrix of integral coefficient parameters for singular tails

Let \(D\) be a division ring, \(C\) an infinite commutative domain
with fraction field \(K\subseteq Z(D)\), and \(G\) a lattice. Suppose
\(T=D*G\) is a crossed product whose conjugations preserve \(C\) and
act faithfully on \(K\). Write \(T_L=D*L\) for a subgroup \(L\).
For a fixed matrix size \(m\ge1\), take finitely many infinite
subgroups \(L_i\), left regular \(d_i\in M_m(T_{L_i})\), arbitrary
\(f_i\in M_m(T_{L_i})\) and nonzero \(t_i\in M_m(T_{L_i})\).
There is one \(P\in M_m(C)\) such that
\[
            d_i M_m(T_{L_i})+(f_i+P t_i) M_m(T_{L_i})=M_m(T_{L_i})
                            \quad\text{for every }i.                     \tag{1}
\]
Here left regular means that left multiplication is injective.
There is no rank or invertibility requirement on \(t_i\).

*Proof.* Vary each matrix entry separately on each group degree. From
one nontrivial column relation, differentiating the entries in one
matrix column recovers every output coordinate at a common group
degree. The rank of this system survives specialization to \(C\).

Fix one input and omit its subscript. In a finite frame \(F\subset L\)
take all \(m|F|\) columns \(d e_a u_g\), where \(a=1,\ldots,m\),
\(g\in F\), \(e_a\) denotes a coordinate column and \(u_g\) a crossing
unit in \(T_L\). These columns are right independent over \(D\), by
left regularity applied to one-column matrices. Choose one \(b\) with
\(te_b\ne0\) and a subset \(F'\subseteq F\) so the translates of the
group support \(S\) of \(te_b\) are disjoint. Greedy deletion gives
\(|F'|\ge |F|/|S^{-1}S|\). For \(g\in F'\) take the columns
\(te_bu_g\) and their offset partners \(fe_bu_g\). All columns live in
the right \(D\)-space on \(m\) coordinates at the degrees of \(BF\),
where \(B\) contains zero and all group supports of the inputs; here
\(BF\) denotes the set of sums of degrees. A large lattice box satisfies
\[
                        m|F|+|F'|>m|BF|.                                \tag{2}
\]
Write \(A,E,B_0\) for the three column matrices from \(d,t,f\).
The columns of \(A\) are independent, as are those of \(E\).

Work over the division ring obtained by adjoining independent central
rational variables to \(D\). At every output degree \(g\), supply an
\(m\)-by-\(m\) matrix \(Z_g\) of fresh variables, and put
\(N=[A, B_0+\operatorname{diag}_g(Z_g)E]\), where the diagonal is in
degree blocks. Equation (2) gives a relation
\(A v+(B_0+\operatorname{diag}_g(Z_g)E)u=0\) in which \(Eu\ne0\).
Choose a nonzero entry \((Eu)_{g,b'}\). Differentiating by the
\((a,b')\) entry of \(Z_g\), for each \(a\), exhibits the coordinate
column \(e_{g,a}(Eu)_{g,b'}\) in the right column space of \(N\).
The inverse rule extends these central partial derivatives to the
division ring. Hence appending all \(m\) coordinate columns at this
one degree leaves the rank unchanged.

We give the specialization details because rows at a given group
degree share the same coefficient automorphism. For each matrix
position \((a,b)\), retain all variables for the other positions as
indeterminates. In the rows affected by \((a,b)\), each row now has
the form \(p_g+Z_{g,ab}q_g\), with only one such row per degree.
The embeddings used there are the restrictions \(\sigma_{-g}\) to
\(K\). Within any system they are distinct. In characteristic \(p>0\)
group the embeddings from all frames by equality up to Frobenius
powers and write each as \(\operatorname{Fr}^{n_g}\gamma\) with
distinct exponents per group of distinct embeddings. Replace
\(Z_{g,ab}\) by \(X_{ab,\gamma}^{p^{n_g}}\). In characteristic zero
use one independent variable per distinct embedding and position.
The [row-rank substitution lemma, Lemma 3](lane-W31-D-division-coefficients.md)
preserves all submatrix ranks, including for the augmented matrices:
in one Frobenius group the increasing weights each exceed the sum
of the preceding ones. Apply it one position and group at a time,
keeping other indeterminates central. Equal degrees in different
systems can share variables, since this rank argument applies to
each system separately.

For each system retain an invertible square minor of full rank
after these replacements. Clearing the entries of its inverse on
the right gives a polynomial matrix \(Q\) and a nonzero polynomial
\(q\in D[\mathbf X]\) with the minor times \(Q\) equal to \(qI\).
Take a nonzero \(K\)-linear coordinate polynomial of each \(q\) on
its finite coefficient span. The tuples \((\gamma(c))_\gamma\), for
\(c\in C\), are Zariski dense over \(K\). The proof of
[Lemma 2](lane-W31-D-division-coefficients.md) applies on \(C\):
additive differences stay on \(C\), and distinct embeddings and their
distinct Frobenius powers remain distinct on its multiplicative
monoid because they extend uniquely to fractions. Character
independence therefore excludes a nonzero additive vanishing
polynomial. The Cartesian product of these dense sets is dense,
by successive specialization in each group of variables. Choose
one \(c_{ab}\in C\) per position avoiding the product of the finitely
many coordinate polynomials. This keeps every chosen minor invertible.

No larger square minor of an augmented matrix can become invertible
under this specialization. For the original independent variables,
each individual row has its own variables and is an affine linear
combination of constant rows. An invertible specialized list could
be replaced row by row by constant choices among its summands while
preserving independence. Conversely an invertible choice of constant
rows gives an invertible list with independent row variables: upon
replacing a row, its affine polynomial modulo the span of the other
rows cannot vanish identically when one of its coefficients has
nonzero image. This proves the upper bound on augmented ranks and
preserves the coordinate inclusions after specialization.

Set \(P=(c_{ab})\). In the right basis \(e_a u_g\), left multiplication
by \(P\) has degree block \((\sigma_{-g}c_{ab})\), as required. The
recovered columns give all \(e_a u_g\) as sums of right column
multiples of \(d\) and \(f+Pt\). Multiply them on the right by
\(u_g^{-1}\) and assemble the cofactors for the \(m\) columns of the
identity matrix. This proves (1).
