# Central coefficient selection over arbitrary division rings

Let \(D\) be a division ring with centre \(K\). Let
\(R=D*G=\bigoplus_{g\in G}u_gD\) be a crossed product: the \(u_g\) are
units with \(u_1=1\), they normalize \(D\), and \(u_g u_h\in u_{gh}D^\times\).
Conjugation induces an action of \(G\) on \(K\). All ideals in the
generation statements below are right ideals.

**Theorem 1.** Suppose \(G\) is amenable and its action on \(K\) is
faithful. For every finite list of left regular \(d_i\), nonzero \(t_i\)
and arbitrary \(f_i\) in \(R\), a single \(H\in K\) satisfies
\[
                   d_iR+(f_i+Ht_i)R=R\qquad\text{for every }i.          \tag{1}
\]
Here left regular means that \(d_i x=0\) implies \(x=0\).
In particular, for two-sided regular \(d\), nonzero \(a\) and arbitrary
\(B\), take \(t=ad,\ f=Bd\) to obtain \(1=dU+(B+Ha)dV\).
There is no bound on \([D:K]\).

The finite-dimensional system giving (1) has one scalar variable per
row. In positive characteristic several rows may have to use different
Frobenius powers of the same scalar. A polynomial vector in the kernel
of all the other rows bounds the degrees at which cancellation can occur.

## Field embeddings

**Lemma 2.** Let \(K\) be an infinite field and let \(\sigma_i\) be a
finite list of distinct automorphisms of \(K\). In characteristic \(p>0\)
partition them by the equivalence relation
\(\mathrm{Fr}^a\sigma_i=\mathrm{Fr}^b\sigma_j\) for some \(a,b\ge0\),
where \(\mathrm{Fr}(x)=x^p\). In each class choose the earliest
embedding \(\gamma_c\), so \(\sigma_i=\mathrm{Fr}^{n_i}\gamma_c\) with
distinct \(n_i\ge0\) in that class. In characteristic zero use one
class per embedding and put \(\gamma_c=\sigma_i\). Then
\((\gamma_c(x))_c\), \(x\in K\), is Zariski dense over \(K\).

*Proof.* Common powers cancel by injectivity. No two powers of an
embedding into \(K\) in this list coincide when their exponents differ,
since \(K\) is infinite and the embeddings are onto. This orders the
finite members of each class by Frobenius powers. If a nonzero
polynomial vanishes on all tuples, take one \(P\) of least total
degree. Translation by any such tuple leaves \(P\) unchanged by
minimality. In \(P(X+Y)-P(X)-P(Y)\), each coefficient of a positive
\(X\)-monomial has smaller \(Y\)-degree and vanishes at every tuple.
The constant term also vanishes identically since \(P(0)=0\).
Thus \(P\) is additive. Splitting into its coordinate functions and
applying the binomial theorem, it is a sum of scalar multiples of
single variables in characteristic zero or of their \(p\)-powers
\(X_c^{p^n}\) in characteristic \(p\). The resulting functions on \(K\)
are distinct field embeddings. Their linear independence gives a
contradiction. [Independence of field embeddings, §2](multiaffine-crossed-products-2026-10-31.md)

## Rank under Frobenius substitution

All matrix ranks are over division rings. Indeterminates commute with
the coefficients and with one another. For a matrix whose row \(i\) is
\(a_i+Z_i b_i\) with \(a_i,b_i\) constant rows, a square submatrix is
invertible over \(D(\mathbf Z)\) exactly when choosing one of the two
rows \(a_i,b_i\) at every index can make that submatrix invertible.
In fact an independent list of sums can be replaced row by row by
independent choices: at least one summand lies outside the left span
of the other rows. Conversely, starting with an invertible choice,
replace it one row at a time by the sum with a fresh indeterminate.
Modulo the span of the other rows the sum cannot vanish identically.
Independence of matrices over \(D\) persists under extension of the
division ring by Gaussian elimination.

**Lemma 3.** Suppose the rows in one group use \(Z_i=T^{w_i}\), where
the positive integers \(w_i\), in increasing order, satisfy
\[
                            w_i>\sum_{j<i} w_j.                         \tag{2}
\]
Replacing independent row variables by these powers preserves the rank
of every submatrix. Different groups can use different central
indeterminates. This includes \(w_i=p^{n_i}\) for distinct \(n_i\).

*Proof.* Start with a square submatrix of size \(s\) admitting an
invertible choice of rows. Replace its selected rows in increasing
weight order while preserving invertibility. Before the current
replacement, the other \(s-1\) rows are polynomial in \(T\) of total
row-degree sum at most \(L=\sum_{j<i}w_j\). They have a common
nonzero right kernel vector \(v\) of polynomial degree at most \(L\).
Its \(s(L+1)\) right coefficients over the division ring satisfy at
most \((s-1)(L+1)+L\) homogeneous right-linear equations. As these
rows are independent, \(v\) spans their kernel over \(D(T)\).
At least one of \(a_iv,b_iv\) is nonzero by the previous invertible
choice. Both have degree at most \(L\). Thus
\[
                              a_iv+T^{w_i}b_iv\ne0,                     \tag{3}
\]
which preserves invertibility. For subsequent groups include all
earlier indeterminates in the coefficient division ring. A square
submatrix with no invertible choice remains singular under every
substitution by the independent-row replacement argument. \(\square\)

## A coordinate in the column space

Let \(A,C,E\) be matrices over \(D\) with \(n\) rows and let \(C,E\)
have the same number of columns. Suppose \(A,E\) have independent
columns separately, with more than \(n\) columns in total. For distinct
automorphisms \(\sigma_i\) of the infinite centre \(K\), some \(H\in K\)
makes the column space of
\[
             M(H)=[A,\ C+\operatorname{diag}(\sigma_i(H))E]             \tag{4}
\]
contain a coordinate vector.

Indeed, first use independent central variables \(Z_i\). There is a
nonzero right relation \(A u+(C+\operatorname{diag}(Z_i)E)v=0\),
and \(Ev\ne0\). For any \(j\) with \((Ev)_j\ne0\), differentiating
by \(Z_j\) puts \(e_j(Ev)_j\) in the column space, where \(e_j\) is
the \(j\)-th coordinate vector. The derivation extends to the quotient
division ring by the inverse rule. Thus appending \(e_j\) leaves the
rank unchanged. [Field version of the coordinate argument, Lemma 3.1](multiaffine-crossed-products-2026-10-31.md)

Apply Lemma 3 to \(M\) and \([M,e_j]\) with the groups of Lemma 2.
Both have the same rank \(s\) after the power substitution. For one
invertible \(s\)-square submatrix \(P\), clear a common right
denominator of the entries of \(P^{-1}\) to write \(P Q=q\,1_s\) with
\(Q\) a polynomial matrix and \(q\) a nonzero polynomial over \(D\).
This is possible in the quotient division ring of the Noetherian
domain of central polynomials. A \(K\)-linear coordinate of the
coefficients of \(q\) gives a nonzero polynomial over \(K\).
By Lemma 2 its value at \((\gamma_c(H))_c\) is nonzero for some \(H\).
Then \(P\) remains invertible. The augmented rank is at most \(s\)
under this specialization, since every larger square submatrix had
no invertible choice of rows even with independent variables.
This proves the claim. For finitely many systems, group the union of
their distinct embeddings and avoid the product of their nonzero
coordinate polynomials. Each system uses distinct rows within itself.

## Integral right multipliers

*Proof of Theorem 1.* If \(G\) is finite, injective left multiplication
by \(d_i\) on the finite right \(D\)-space \(R\) is surjective, so
\(H=0\) suffices. Otherwise faithfulness implies \(K\) is infinite.
For one triple \(d,t,f\), write \(S_x\) for the finite group support
of \(x\), and put \(c=|S_t^{-1}S_t|\). Amenability gives a finite
nonempty \(F\subset G\) such that
\[
    W=(\{1\}\cup S_d\cup S_t\cup S_f)F,\qquad |W|<(1+1/c)|F|.
\]
Choose \(J\subset F\), \(|J|\ge |F|/c\), with the sets \(S_tj\) pairwise
disjoint by greedy deletion. In the right \(D\)-basis \((u_w)_{w\in W}\)
take the columns \(du_j\) for \(j\in F\) as \(A\), and \(fu_j,tu_j\)
for \(j\in J\) as \(C,E\). Left regularity and the disjoint supports
give the two independences required by (4). At row \(w\), left
multiplication by \(H\) multiplies its right coefficient on the left by
\(u_w^{-1}Hu_w=\sigma_w(H)\). Faithfulness makes these embeddings distinct.
A coordinate vector in (4) gives \(u_w=dU_0+(f+Ht)V_0\).
Right multiply by \(u_w^{-1}\) to obtain (1). The finite-list claim
follows from the simultaneous choice after (4).
[Finite support construction, §4](centrally-finite-division-mixing-2026-11-01.md)

**Corollary 4.** Let \(R=D*G\) be simple and right Noetherian and
suppose the kernel \(J\) of the action on \(K\) is finite. Then \(R\)
satisfies the unrestricted affine identity for its own elements, with
arbitrary nonzero, possibly singular \(a\). Its finitely generated
Goldie-torsion modules are cyclic and its right ideals are two-generated.

*Proof.* The subring \(T=D*J\) is finite dimensional over \(D\) on
the right, hence Artinian. Its Jacobson radical is nilpotent and
invariant under all homogeneous units, so it would generate a nilpotent
two-sided ideal of \(R\). Thus \(T\) is semisimple. At a primitive
idempotent \(e\) of \(T\), the corner \(eRe\) is a crossed product of
the division ring \(eTe\) by the subgroup of \(G/J\) stabilizing the
isomorphism class of \(eT\). Its action on \(Z(eTe)\) is faithful
already on \(Ke\). These corner constructions require only that \(T\)
be semisimple Artinian and that \(K\) be central in \(T\).
[Corner and homogeneous units, Lemma 3.1](lane-W24-D-finite-kernel.md)

The corner is right Noetherian. Its finite positive uniform dimension
gives the right strong rank condition. A strongly graded ring with a
division identity component and this condition has amenable grading
group. Apply Theorem 1 in the corner and ascend through the full
idempotent. The generator consequences follow by the torsion-module
merge. [Kropholler–Lorensen, Theorem A](https://arxiv.org/pdf/1901.10001#page=2) ·
[Corner transfer, §§4–5](corner-transfer-torsion-absorption-2026-10-31.md) ·
[Generator consequences](unmarked-cyclicity-2026-11-01.md)
