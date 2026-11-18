# One rank-one test for a finite family of affine identities

Let \(R\ne0\) be simple and right Noetherian. Its classical quotient
ring is \(Q=M_n(D)\) for a division ring \(D\). Rank means matrix
rank in \(Q\). Take a nonempty finite list \((d_i,f_i,t_i)\) with
\(d_i\) two-sided regular, \(f_i\in R\), and \(t_i\ne0\).

**Theorem.** If \(D\) is infinite there are a regular \(d_*\in R\),
rank-one elements \(c,a_*,w_i\in R\), and \(r_i,e_i\in R\) such that
\[
              d_*=d_i r_i,\qquad f_i w_i=d_i e_i,\qquad
                       c t_i w_i=a_* \quad\text{for every }i.          \tag{1}
\]
Thus **every** solution of the single zero-offset equation
\[
                            1=d_*U+X a_* V                              \tag{2}
\]
gives solutions of all the prescribed equations, by the formula
\[
        1=d_i(r_iU-e_iV)+\bigl(f_i+(Xc)t_i\bigr) w_iV .                \tag{3}
\]
The common multiplier \(Xc\) and all second right cofactors \(w_iV\) have
rank at most one. The construction of (1) is unconditional.

The proof uses a common row and column to turn all nonzero tails,
including singular matrices with disjoint images, into nonzero
elements of a single right Ore domain.

*Proof.* Choose any rank-one element \(uv\in R\), with column \(u\)
and row \(v\). Write \(P=Ru,\ L=vR,\ A=vRu\subset D\), and
\(T=Z(R)+A\). Then \(T\) is a right Ore domain with quotient division
ring \(D\). The column lattice \(P\) spans all columns over \(D\)
and is closed under right multiplication by \(T\). The row lattice
\(L\) spans all rows over \(D\) and is closed under left multiplication
by \(T\). The products \(PL\subset R\) and \(LP\subset A\) retain
their indicated order. Since its right fraction division ring is
infinite, \(T\) is infinite.
[Row and column lattices, (1)–(5)](lane-W32-R-rank-one-domain.md)

Choose \(p\in P\) such that \(t_i p\ne0\) for all \(i\). Each map
\(p'\mapsto t_i p'\) has an infinite additive image: it is nonzero
by the spanning property, and its image contains all right
\(T\)-multiples of a nonzero column. The finitely many kernels of
infinite index cannot cover \(P\). Applying the same argument on
the left to the maps \(l'\mapsto l't_i p\) gives \(l\in L\) with
\[
                              \lambda_i=l t_i p\ne0
                          \qquad\text{for every }i.                    \tag{4}
\]
[Finite coset avoidance, Lemma 3](ideal-exchange-2026-10-31.md)

Write the column \(d_i^{-1}f_i p\) as a finite right \(D\)-linear
combination of elements of \(P\). Clear a common right denominator
of its coefficients in \(T\) to obtain \(b_i\ne0\) in \(T\) with
\(f_i p b_i\in d_iP\). Since \(\lambda_i\in A\) and \(T\) is
right Ore, the elements \(\lambda_i b_i\) admit a common nonzero
right multiple
\[
                           \tau=\lambda_i b_i q_i,\qquad q_i\in T.      \tag{5}
\]
Choose any nonzero \(p_*\in P,\ l_*\in L\), and put
\[
             c=p_*l,\qquad w_i=p b_i q_i l_*,
                   \qquad a_*=p_*\tau l_* .                            \tag{6}
\]
These are rank-one elements of \(R\). Equation (5) gives
\(c t_i w_i=a_*\), and \(f_i p b_i\in d_iP\) gives
\(f_i w_i\in d_iR\). The right Ore condition for regular elements of
\(R\) gives a common regular right multiple \(d_*\) of the \(d_i\).
This proves (1), and substitution gives (3). \(\square\)

**Equivalence for every simple right Noetherian ring.** The unrestricted
affine identity for \(R\) is equivalent to a single multiplier of rank
at most one working for every member of any given finite list, with
second right cofactors also of rank at most one. To obtain (2) from the
unrestricted identity, take anchor \(d_*\), tail \(a_*\), and offset zero,
and absorb the repeated \(d_*\) into \(V\). Conversely a one-element
list with \(f=Bd\), \(t=ad\) gives the original identity. If \(D\)
is finite, \(R\) is finite and each regular \(d_i\) is a unit, so one
may take the common multiplier and all second cofactors zero.

In particular it suffices for a counterexample to exhibit a finite
list for which every common rank-at-most-one multiplier fails at some
index. Formula (1) converts that list into one regular anchor and one
nonzero rank-one tail at which the zero-offset identity fails for
every multiplier.
