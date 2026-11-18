# One prescribed tail in a simple right Goldie ring

Let \(R\) be a nonzero simple right Goldie ring, in particular any
nonzero simple right Noetherian ring. Its classical right
quotient ring is \(Q=M_n(D)\), where \(D\) is a division ring. Rank means
matrix rank in \(Q\). Fix **any** nonzero \(z\in R\) and write
\(r=\operatorname{rank}(z)\). Let \(\mathcal V\) consist of two-sided
regular elements of \(R\). Assume it is right cofinal, meaning that
every regular principal right ideal meets \(\mathcal V\).

**Theorem.** The following conditions are equivalent.

1. For every \(v\in\mathcal V\) there are \(U,X,V\in R\) with
   \[
                             1=vU+XzvV.                              \tag{1}
   \]
2. For every nonempty finite list of regular \(d_i\in R\), arbitrary
   \(f_i\in R\) and \(t_i\in R\) of rank at least \(r\), there are
   \(H,U_i,V_i\in R\) with
   \[
            1=d_iU_i+(f_i+Ht_i)V_i,\qquad
            \operatorname{rank}(H),\ \operatorname{rank}(V_i)\le r
                      \quad\text{for every }i.                        \tag{2}
   \]

In particular fix any rank-one \(z\in R\), before choosing the inputs.
Equation (1) is equivalent to the unrestricted identity
\(1=dU+(B+Ha)dV\) for regular \(d\), nonzero \(a\) and arbitrary
\(B\). Such a \(z\) exists by clearing a regular right denominator of
a rank-one matrix in \(Q\). A failure of the unrestricted identity
in \(R\) therefore gives a failure with \(a=z\), \(B=0\) and
\(d\in\mathcal V\).

*Proof.* We find an integral left multiplier that maps all tail images
onto the prescribed image of \(z\). We then clear a single right
denominator for all the sections of these maps.

If \(D\) is finite, \(R\) is finite and its regular elements are units,
so take \(H=V_i=0\). Suppose \(D\) is infinite. Choose a rank-one
outer product \(u\ell\in R\). The columns \(P=Ru\) span all columns
over \(D\) on the right, and the rows \(L=\ell R\) span all rows on
the left. Also \(PL\subseteq R\), and \(L\) is stable under left
multiplication by the infinite subring \(Z(R)+\ell Ru\subseteq D\).
Indeed its right fraction ring is \(D\).
[Row and column lattices, equations (3)–(5)](lane-W32-R-rank-one-domain.md)

Choose regular \(b_i\) clearing \(d_i^{-1}f_i\) on the right, so that
\(f_i b_i=d_i e_i\) with \(e_i\in R\). Choose \(p_1,\ldots,p_r\in P\)
such that \(z p_j\) form a basis of the column image of \(z\).
Choose rows \(l_1,\ldots,l_r\in L\) in order so that for each \(i\)
the rows \(l_j t_i b_i\) are left independent. At step \(j\), map
\(L\) by right multiplication by \(t_i b_i\) modulo the left span
of the preceding images. This additive map is nonzero since \(L\)
spans all rows and \(\operatorname{rank}(t_i b_i)\ge r\). Its image
contains all left multiples of a nonzero class by the infinite
subring above. Its kernel therefore has infinite additive index.
Finitely many such kernels cannot cover \(L\).
[Finite coset avoidance, Lemma 3](ideal-exchange-2026-10-31.md)

The matrix
\[
                       p=\sum_{j=1}^r(z p_j)l_j\in R                 \tag{3}
\]
has rank \(r\), and every \(p t_i b_i\) has image equal to the image
of \(z\). Indeed its factorization has the independent columns
\(z p_j\) on the left and \(r\) independent rows on the right.
For a section \(\sigma_i\) of \(p t_i b_i\) on this image, the
matrix \(A_i=\sigma_i\circ z\) has rank \(r\) and \(p t_i b_i A_i=z\).

The right Ore condition gives a common regular right denominator for
all \(A_i,d_i^{-1}\). Choose a right multiple \(v\in\mathcal V\) of
that denominator. With \(q_i=A_i v\) and \(h_i=d_i^{-1}v\) we have
\[
       q_i,h_i\in R,\qquad p t_i b_i q_i=zv,\qquad d_i h_i=v.       \tag{4}
\]
For any solution of (1), substitute
\[
             H=Xp,\qquad V_i=b_i q_iV,\qquad
             U_i=h_i U-e_i q_i V .                                   \tag{5}
\]
Equations (3)–(4) give (2) in the indicated multiplication order,
including both rank bounds. Conversely take the one input
\((d,f,t)=(v,0,zv)\) in (2). For the final assertion specialize (2)
at \(t=ad,\ f=Bd\), and specialize the unrestricted identity at
\(d=v,\ a=z,\ B=0\). \(\square\)

**Bad anchors.** If (1) fails at \(v\), it fails at every regular
\(w=vb\), since a solution at \(w\) would give
\(1=v(bU)+Xzv(bV)\). If the unrestricted identity fails, any finite
list of prescribed rank-one elements therefore has a common regular
anchor at which they all fail: take a common regular right multiple
of their individual bad anchors. In a domain take \(z=1\). A bad
anchor for (1) then fails for **every** nonzero \(a\) and every offset
\(B\) in the original identity, since \(B+Ha\) is an allowed left
multiplier of \(v\).

This occurs in the [simple Ore domain with an element requiring three
two-sided multiples](lane-W37-D-simple-ore-domain.md): a sum
\(vU+XvV\) at its displayed element \(v\) would use only two. The
domain has an infinite strictly ascending chain of right ideals.

When \(n>1\) one may prescribe a square-zero rank-one \(z\). In the
lattices used in (3), fix a nonzero \(l\in L\). Its column kernel
contains a nonzero \(y\). Express \(y\) as a finite right \(D\)-linear
combination of columns in \(P\). Clearing the coefficients on the right
in \(Z(R)+\ell Ru\) gives a nonzero column \(p\in P\) in that kernel,
since \(P\) is a right module over this ring. The integral outer product
\(z=pl\) has rank one and \(z^2=p(lp)l=0\).

**Transfer along a finite extension.** Let \(S\subseteq R\) be a
unital semiprime right Goldie subring, with classical quotient
\(Q(S)\). Assume \(R\) is finitely generated as a right \(S\)-module
and the regular elements of \(S\) are regular in \(R\). If (1) has
solutions in \(S\) for one \(0\ne z\in S\) and every regular
\(v\in S\), then (2) holds in \(R\) with \(r=\operatorname{rank}_Q(z)\).

Indeed, for regular \(d\in R\), left multiplication by \(d\) on
\(R_S\) is injective. Flatness of the classical right localization
preserves this injection on \(R\otimes_S Q(S)\), which has finite
length over \(Q(S)\). The induced map is surjective. The module
\(R_S\) embeds in its localization since the denominators act
injectively on the right. Represent a preimage of \(1\) by a right
fraction \(xv^{-1}\), with \(x\in R\) and \(v\) regular in \(S\).
Then \(dx=v\) in \(R\), proving right cofinality. Apply the theorem.
