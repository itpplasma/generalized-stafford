# The exact number of affine multipliers needed for every offset

Let \(R\) be a nonzero simple unital ring, \(d\in R\) a two-sided regular
nonunit, and \(0\ne a\in R\). Set \(N=R/dR\), a cyclic right module,
and \(e=1+dR\). Write \(s(N)\) for the supremum of the lengths of
the finite semisimple quotients of \(N\). The length of a semisimple
module is the number of simple summands, counted with multiplicity.

**Theorem.** The least cardinality of a finite set
\(\mathcal H\subset R\) with the following property is \(s(N)+1\) if
\(s(N)<\infty\). If \(s(N)=\infty\), no finite set has the property.
\[
 \forall B\in R\quad \exists H\in\mathcal H,\ U,V\in R:
             \qquad 1=dU+(B+Ha)dV.                                    \tag{1}
\]
The right factor \(V\) may depend on \(B\) and \(H\).

*Proof.* A choice of offset can make one proposed multiplier vanish in
each of a list of simple quotients. In the reverse direction we choose
the corrections in independent vector spaces inside each simple summand.

Suppose \(N\) maps onto \(S_1\oplus\cdots\oplus S_r\), with \(S_i\)
simple and coordinate maps \(p_i\). For any \(H_1,\ldots,H_r\), choose
\(eB\) by surjectivity such that
\[
       p_i(eB)=-p_i(eH_i a),\qquad
       p_i\big(e(B+H_i a)d\big)=0\qquad (1\le i\le r).                \tag{2}
\]
Each proposed generator then lies in a proper submodule. This gives
the lower bound, including the case of unbounded lengths.

Now let \(s=s(N)<\infty\) and choose a quotient map \(p:N\to Q\) of
semisimple length \(s\). Its kernel lies in every maximal submodule
\(L\) of \(N\). Otherwise \(\ker p\) maps onto \(N/L\), so the joint map
onto \(Q\oplus N/L\) is surjective, contradicting maximality of \(s\).
Hence any element generating \(Q\) after projection generates \(N\):
every proper submodule of the finitely generated module \(N\) lies
in a maximal one.

Write \(Q=\bigoplus_i S_i^{m_i}\) with the \(S_i\) simple and pairwise
nonisomorphic, and put \(E_i=\operatorname{End}_R(S_i)\), acting on
the left. A vector generates \(Q\) exactly when its \(m_i\) entries
in \(S_i\) are left \(E_i\)-linearly independent for each \(i\).
Indeed a proper cyclic submodule is killed by a nonzero map \(Q\to S_i\)
for some \(i\), and such a map gives precisely a dependence of the entries.

Each \(S_i\) has infinite dimension over \(E_i\). Otherwise the
generation criterion applied to a basis in \(S_i^{\dim_{E_i}S_i}\)
would realize every \(E_i\)-linear transformation of \(S_i\) by right
multiplication. The action is faithful by simplicity of \(R\). Its image
would thus identify \(R\) with the opposite of a finite matrix ring over
a division ring, in which every regular element is a unit. Set \(t=ad\ne0\).
The space \(S_i t\) also has infinite dimension over \(E_i\): writing
\(1=\sum_j u_j t v_j\) by simplicity gives \(S_i=\sum_j(S_i t)v_j\).

For each \(i\), choose \(s+1\) blocks of \(m_i\) vectors in \(S_i t\)
whose union is independent over \(E_i\). For \(1\le j\le s+1\) let
\(q_j\in Qt\) have the \(j\)-th block in every group of summands.
Choose \(H_j\) with \(p(eH_j)t=q_j\) by surjectivity. Given \(B\), the
entries of \(p(eBd)\) in \(S_i\) span a space \(W_i\) of dimension at
most \(m_i\). The spans of the blocks form a direct sum, so at most
\(m_i\) of them meet \(W_i\) nontrivially. Since \(\sum_i m_i=s\),
some \(j\) avoids all these intersections. Independence of each block
modulo \(W_i\) shows \(p(eBd)+q_j\) generates \(Q\). Thus
\(e(B+H_j a)d\) generates \(N\), giving (1). \(\square\)

**Corollary (finite tests at zero offset).** Let \(R\) be simple and
non-Artinian, \(N=R/I\ne0\) a cyclic right module, \(e=1+I\), and
\(t\ne0\). If \(s(N)<\infty\), there is \(H\) with \((eHt)R=N\).
If \(s(N)=\infty\), then for every finite family of simple quotients
there is \(H\) for which \(eHt\) generates their joint image and
vanishes in another simple quotient.

*Proof.* Write \(q:N\to Q\) for the map onto the image in the finite
direct sum of specified simple quotients. This image is semisimple.
The independence criterion above gives \(u\in Q\) with \((ut)R=Q\):
choose the coordinates in \(S_i t\) independently for each simple type.
When \(s(N)<\infty\), apply this to a quotient of maximum length and
lift \(u\) as above. When \(s(N)=\infty\), some maximal submodule \(L\)
fails to contain \(\ker q\). Otherwise every finite semisimple quotient
would factor through \(Q\), bounding its length. Thus \(N\) maps onto
\(Q\oplus N/L\). Lift \((u,0)\) to \(eH\). Its right multiple by \(t\)
has images \(ut\) and zero, respectively. \(\square\)

**Two applications.** In the rational first Weyl algebra
\(R=\mathbb Q\langle x,y\rangle/(yx-xy-1)\), let
\(d=\prod_{i=1}^r(x-c_i)\) for \(r\ge1\) distinct \(c_i\in\mathbb Q\)
and take \(a=1\). Polynomial remainders in each left coefficient
identify \(N\) with \(\bigoplus_i R/(x-c_i)R\). Each summand is
\(\mathbb Q[y]\), with right \(y\) acting by multiplication and right
\(x\) by \(c_i+\mathrm d/\mathrm dy\). Each is simple because successive
derivatives give a constant from every nonzero polynomial. Thus \(s(N)=r\).
The summands are pairwise nonisomorphic: right \(x-c_i\) acts locally
nilpotently on summand \(i\) and injectively on every other summand.
An optimal set is \(H_j=j y\) for \(0\le j\le r\). In summand \(i\)
the correction \(eH_j d\) is the scalar \(j d'(c_i)\). An offset kills
at most one choice there.

In the finite-centre ring \(R_P\), take \(d=w-1\). Here \(N\) identifies
with the coefficient ring \(T\) as a right \(T\)-module. For every
monic irreducible \(\pi\in\mathbb F_p[z]\) other than \(z\), \(\pi T\) is a
maximal \(R_P\)-submodule. Any finite list of distinct such polynomials
gives a surjection \(T\to\bigoplus_i T/\pi_iT\): for prescribed
representatives \(b_i\), lift them by \(\sum_i l_i(z)b_i\) with
\(l_i\equiv\delta_{ij}\pmod{\pi_j}\). Hence \(s(N)=\infty\).
For every fixed \(a\ne0\), every finite-dimensional space over the
centre misses all admissible \(H\) at some offset, even with \(U,V\)
unrestricted. The identity itself holds for every offset in this ring.
[Polynomial quotients, §3 (R1–R5)](lane-W21-E-window-sieve.md) ·
[All operators in \(R_P\)](lane-W27-R-mixed-ends.md)
