# The number of two-sided multiples needed to obtain one

Let \(R\) be a simple right Noetherian ring with classical right
quotient \(M_n(D)\), where \(D\) is a division ring. For \(0\ne a\in R\),
write \(r\) for its matrix rank and \(\ell(a)\) for the smallest \(m\)
such that \(1=\sum_{i=1}^m X_i a Y_i\) with \(X_i,Y_i\in R\).
The ring is \(m\)-simple if \(\ell(a)\le m\) for every \(a\ne0\).
[Cohn, §2, p. 301](https://link.springer.com/content/pdf/10.1007/s00012-005-1908-2.pdf#page=1)

**Theorem 1.** Suppose \(R\) satisfies the affine Stafford identity
for every two-sided regular anchor, nonzero tail and offset. Then
\[
             \left\lceil\frac nr\right\rceil
                  \le\ell(a)\le
             \left\lceil\frac{n+1}{r}\right\rceil .                    \tag{1}
\]
If \(r\) divides \(n\), put \(m=n/r\). The value is \(m\) exactly
when \(a=aba\) for some \(b\in R\) and \(R_R\cong(aR)^m\) as right
modules. Otherwise the value is \(m+1\). The least integer for which
the whole ring is simple in this sense is \(n\) for a simple Artinian
ring and \(n+1\) for every non-Artinian ring under the affine hypothesis.

The upper bound uses \(n\) independent columns to reach a torsion
quotient. A single prescribed source covers that quotient. A scalar
multiple of an identity matrix of size \(r\) then groups every \(r\)
of these columns into one two-sided multiple of \(a\).

*Proof.* Use the column module \(P=Ru\), row module \(L=vR\) and
coefficient ring \(A=vRu\subset D\) of the rank-one construction.
They satisfy \(PL=R,\ LP=A\), span all columns and rows over \(D\)
on the indicated sides, and every finite set of elements of \(D\)
has a common nonzero right denominator in \(A\).
[Rank-one construction, (1)–(5)](lane-W32-R-rank-one-domain.md)

Choose \(l_1,\ldots,l_r\in L\) such that the rows \(l_i a\) are
independent. Solve the resulting \(r\) independent equations over
\(D\) for columns sent to the \(r\) coordinate vectors. Expand these
columns in a right \(D\)-basis from \(P\) and clear one common right
denominator of their coefficients. This gives
\[
        q_j\in P,\quad 0\ne s\in A,\qquad
                  l_i a q_j=\begin{cases}s&i=j,\\0&i\ne j.\end{cases} \tag{2}
\]

Choose a right \(D\)-basis \(p_1,\ldots,p_n\) from \(P\). The right
ideal \(I=\sum_{j=1}^n p_j sL\) localizes to \(M_n(D)\): each
nonzero row of \(L\) generates all rows after localization, and
the columns \(p_j s\) form a basis. Thus \(R/I\) is a cyclic
Goldie-torsion module. Choose \(0\ne p_*\in P,\ 0\ne l_*\in L\).
Prescribed generation at the nonzero tail \(p_*s l_*\in R\)
gives \(I+H p_*s l_*R=R\) for some \(H\in R\). With
\(p_{n+1}=Hp_*\) and suitable \(b_j\in L\), this gives
\[
                           1=\sum_{j=1}^{n+1}p_j s b_j .                \tag{3}
\]
The zero quotient permits \(H=0\).
[Prescribed generation, Theorem S](cyclic-critical-reduction-2026-10-31.md)

Divide the \(n+1\) terms of (3) into lists of \(r\), padding the
last list with zeros. In each list relabel the columns and rows as
\(\tilde p_i,\tilde b_i,\ 1\le i\le r\). Equation (2) gives
\[
       \sum_{i=1}^r\tilde p_i s\tilde b_i
          =\left(\sum_i\tilde p_i l_i\right)a
             \left(\sum_j q_j\tilde b_j\right) .                        \tag{4}
\]
The two outside factors lie in \(PL=R\). This proves the upper bound.
The rank of a sum of \(m\) such products is at most \(mr\), proving
the lower bound.

For the case \(mr=n\) the lower-bound equality criterion holds even
without the affine hypothesis. Factor \(a=UV\) over \(D\) with \(U\)
of size \(n\times r\), \(V\) of size \(r\times n\). If
\(\sum X_i aY_i=1\), the square block matrices with columns \(X_iU\)
and with rows \(VY_i\) multiply to the identity. The product in the
reverse order is also the identity. In particular
\(VY_iX_jU=\delta_{ij}I_r\), hence \(aY_iX_i a=a\).
The maps
\[
 (z_i)_i\longmapsto\sum_i X_i z_i,\qquad
 z\longmapsto(aY_i z)_i                                                \tag{5}
\]
are inverse between \((aR)^m\) and \(R\), by the same block equations.
Conversely if \(a=aba\), the idempotent \(ab\) projects \(R_R\)
onto \(aR\). Each coordinate map \(aR\to R\) of an isomorphism in (5)
therefore extends to left multiplication by some \(X_i\) on \(R\).
The coordinates of the inverse at \(1\) belong to \(aR\), hence
are \(aY_i\). This gives the required expression with \(m\) terms.

In a simple Artinian ring ordinary matrix units show that \(n\)
terms suffice for every \(a\ne0\), and rank one needs \(n\).
This is Cohn's Theorem 1. Over a field Olszewski gives the exact
elementwise matrix bound for any target of prescribed rank.
[Olszewski, Proposition 2, pp. 4–5](https://www.degruyterbrill.com/document/doi/10.1515/dema-1994-0101/pdf#page=4)

For a non-Artinian \(R\), first take
any rank-one \(a\). If it has no inner inverse, (1) and (5) give
\(\ell(a)=n+1\). Otherwise \(e=ab\) is a rank-one idempotent for
an inner inverse \(b\). The corner \(eRe\) is a domain. If it
were a division ring, \(R\) would be simple Artinian by the full
idempotent Morita equivalence. Choose a nonzero nonunit \(a'\in eRe\).
It has rank one and cannot satisfy \(a'=a'b'a'\) in \(R\), since
compressing \(b'\) by \(e\) would invert \(a'\) in \(eRe\).
Thus \(\ell(a')=n+1\). \(\square\)

## The first Weyl algebra

Cohn suggested that the first Weyl algebra over a characteristic-zero
field was unlikely to be \(m\)-simple for any \(m\). Stafford's earlier
Corollary 3.2(b) gives \(A_n=f d_1 A_n+g d_2 A_n\) for any two nonzero
elements of the \(n\)-th Weyl algebra. Taking \(d_1=d_2=d\) gives
two terms in every \(A_n\). A nonunit in a domain needs at least two.
In \(A_1\) one can also prescribe \(f=1\), by finite length and
interpolation on the simple factors of the principal quotient.
[Stafford, Corollary 3.2(b), p. 435](https://doi.org/10.1112/jlms/s2-18.3.429) · [Cohn, §2, p. 303](https://link.springer.com/content/pdf/10.1007/s00012-005-1908-2.pdf#page=3)

Let \(W=k\langle x,y\rangle/(yx-xy-1)\) with \(\operatorname{char}k=0\).
It is a simple domain: iterated commutators with \(x,y\) reduce a
nonconstant leading monomial to a nonzero scalar in any nonzero
two-sided ideal, and the total-degree associated graded ring is
\(k[\bar x,\bar y]\). Fix a nonzero nonunit \(d\) of total degree \(s\).
In the induced order filtration the quotient \(M=W/dW\) has
associated graded module \(k[\bar x,\bar y]/(\bar d)\), where \(\bar d\)
is the leading form. Its cumulative Hilbert polynomial has slope \(s\).
In any finite chain of submodules the induced filtrations give
finitely generated associated graded subquotients, with additive
Hilbert polynomials. Each nonzero subquotient has a polynomial of
degree one with positive integer slope: degree zero would give a
finite-dimensional representation of a commutator equal to \(1\),
contradicting the trace. Thus \(M\) has length at most \(s\).

The quotient by the intersection of its maximal submodules is a
finite direct sum of simple modules. For each occurring simple module
\(S\) with multiplicity \(j\), let \(E=\operatorname{End}_W(S)\).
The space \(S\) has infinite left dimension over \(E\) by Jacobson
density and simplicity of the non-Artinian ring \(W\). The space
\(Sd\) also has infinite dimension since \(1=\sum a_i d b_i\) by
simplicity. In these \(j\) copies choose left \(E\)-independent
vectors in \(Sd\), and lift all their preimages before multiplication
by \(d\) to one \(h\in M\). Their tuple generates the semisimple
quotient, since no nonzero homomorphism to a simple module kills it.
It follows that \(hd\) generates \(M\). Lifting \(h\) gives
\[
                         1=dU+H dV\qquad (H,U,V\in W).                 \tag{6}
\]
A one-term expression would make the nonunit \(d\) invertible in
the domain. Units use one term. Thus every nonzero nonunit has length
two, and (6) prescribes the first left coefficient as \(1\).
