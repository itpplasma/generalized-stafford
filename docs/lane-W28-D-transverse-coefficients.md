# Generators at a transverse coefficient of a differential operator ring

Let \(C\) be a unital algebra over a central field \(k\) of characteristic
zero, let \(\partial\) be a \(k\)-derivation of \(C\), and put
\(R=C[y;\partial]\), with \(yc=cy+\partial(c)\). A regular element
is regular on both sides.

**Theorem.** Let \(d\in Z(C)\). Suppose \(R/dR\) is a Noetherian
right \(R\)-module, \(A=C/dC\) is left Noetherian, and the image of
\(\partial(d)\) in \(A\) is a unit. For every \(f,t\in R\) with
\(RtR=R\), there is \(H\in R\) such that
\[
                         dR+(f+Ht)R=R.                               \tag{1}
\]
No bound on the Krull dimension of \(A\) is required.

*Proof.* In \(M=R/dR\), choose polynomial coordinates in which right
multiplication by \(d\) is differentiation. Corrections with zero
coefficients in any prescribed finite set of degrees generate \(M\)
together. Each such correction can be added while retaining the
previously generated submodule.

The case \(dR=R\) is immediate. Write \(e=1+dR\), \(d'=\partial(d)\).
The derivation preserves the centre. Left multiplication by \(A\) is
well defined on \(M\), and the usual left-coefficient normal form gives
\[
                 M=\bigoplus_{j\ge0} A e y^j .                        \tag{2}
\]
For a central coefficient \(c\in C\), multiplication by \(c\) on a
polynomial of degree \(j\) has leading-degree action given by
\(\bar c\in A\). This follows by iterating \(yc=cy+\partial c\).
Consequently \(d\) lowers degree on \(M\), and right multiplication
by \(d'\) preserves every degree filtration and is bijective on each
filtered piece, by triangularity with invertible diagonal \(\bar d'\).

Write \((d')^{-1}\) for the inverse of this action on \(M\). It
preserves every right \(R\)-submodule of \(M\). In fact, choose
\(b\in C\) lifting the inverse of \(\bar d'\), so \(1-bd'\in dC\).
As \(d,d'\) are central in \(C\), if \(m d^s=0\) then
\[
          m(d')^{-1}=m b\sum_{i=0}^{s-1}(1-bd')^i .                   \tag{3}
\]
All maps involved commute with the left \(A\)-action. Use right
operator notation and put \(v=(d')^{-1}y\), applying the inverse
before multiplication by \(y\). The relations give
\[
       v d-d v=1,\qquad M=\bigoplus_{j\ge0} A e v^j,\qquad
       (e v^j)d=j e v^{j-1}.                                         \tag{4}
\]
The middle equality follows in (2) by triangular change of basis: the
coefficient of \(e y^j\) in \(e v^j\) is \((\bar d')^{-j}\).
In the last equality the right side is zero for \(j=0\).
Right action by \(d v\) has eigenvalue \(j\) on degree \(j\).
Every right \(R\)-submodule is stable under \(v\) by (3), so Lagrange
interpolation in \(dv\) recovers any chosen degrees of one of its
elements. Multiplication by \(v\) takes degree \(j\) to degree
\(j+1\), with inverse \((j+1)^{-1}d\) between these components.

For a finite set \(F\) of degrees, let \(\pi_F\) project onto the
corresponding summands in (4). We claim
\[
               Z_F=(Mt)\cap\ker\pi_F \quad\Longrightarrow\quad
               Z_F R=M .                                              \tag{5}
\]
The submodule \(Z_F R\) is left \(A\)-stable. In the quotient
\(Q=M/Z_F R\), the left \(A\)-module \(Qt\) is a quotient of
\(Mt/Z_F\cong\pi_F(Mt)\). The latter is finitely generated over
\(A\), as a submodule of a finite free left \(A\)-module. Write
\(1=\sum_i a_i t b_i\) since \(RtR=R\). Then
\(Q=\sum_i(Qt)b_i\) is finitely generated over \(A\). On the other
hand \(Z_F R\) splits by degree by (4) and the interpolation above,
and the induced adjacent degree components of \(Q\) are isomorphic
under \(v\). If \(Q\ne0\), it is a direct sum of infinitely many
nonzero left \(A\)-modules, impossible for a finitely generated left
module. This proves (5).

Among \(mR\) for \(m\in ef+Mt\), take a maximal one by
Noetherianity of \(M_R\). If \(mR\ne M\), (5) with
\(F=\operatorname{supp}(m)\) supplies \(z\in Z_F\setminus mR\).
Interpolation on the disjoint supports recovers \(m\) and \(z\) from
\(m+z\). Thus \(mR\subsetneq(m+z)R\), contradicting maximality in
the same affine family. Lifting the coefficient of \(t\) from \(M\)
gives (1). \(\square\)

**Corollary.** Suppose \(R\) is simple and right Noetherian and \(C\)
is left Noetherian. If \(x\in Z(C)\) satisfies \(\partial(x)=1\),
(1) holds for all \(t\ne0\) and \(f\in R\) at every regular
\(d=g(x)\) for \(0\ne g\in k[X]\). In particular
\(1=dU+(B+Ha)dV\) for every \(B\in R\) and \(0\ne a\in R\).

*Proof.* For each irreducible factor \(h\) of \(g\), its derivative
is coprime to \(h\) in characteristic zero. Evaluating a Bézout
identity at \(x\) makes \(\partial(h(x))=h'(x)\) invertible modulo
\(h(x)C\). The factors commute, so regularity of the product implies
regularity of each. Every nonzero tail generates \(R\) as a two-sided
ideal, so the theorem applies to each factor. For \(D=d_1d_2\), left
multiplication by \(d_1\) identifies \(A_2=R/d_2R\) with the kernel of
\(R/DR\to R/d_1R\). Suppose (1) holds for \(d_1,d_2\). In \(R/DR\),
choose \(m\in (1+DR)f+(R/DR)t\) generating modulo \(A_2\). Right
multiplication by the central coefficient \(D\) lowers polynomial degree
on \(R/DR\), so \(mb=0\) for some regular power \(b=D^s\).
As \(tb\ne0\), choose \(n\in A_2\) with \(A_2=(ntb)R\). The element
\(m+nt\) lies in the original affine family, generates modulo \(A_2\),
and satisfies \((m+nt)b=ntb\). Thus it generates \(R/DR\). Taking
\(f=Bd\), \(t=ad\ne0\), gives the ordered identity. A nonzero constant
\(g\) gives a unit.
[Extension argument, §1.1](lane-L1b-fs-delta1.md) \(\square\)

For example, in the first Weyl algebra over \(\mathbb Q\) with
\(yx-xy=1\), take \(d=x^2+1\). The inverse of \(d'=2x\) modulo
\(d\) is \(-x/2\). No \(s\in R\) satisfies \([s,d]=1\): if
\(s=\sum_{j=0}^n c_j(x)y^j\) with \(n>0\), the top coefficient of
\([s,d]\) is \(2nxc_n(x)\) in degree \(n-1\); degree zero \(s\)
commutes with \(d\). Formula (3) supplies the inverse action on the
quotient. A general critical cyclic quotient has no specified
degree projections or Noetherian left coefficient module as in (2).
