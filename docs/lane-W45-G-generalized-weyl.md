# Affine generation in simple generalized Weyl algebras

Let \(C\ne0\) be a unital ring, \(\sigma\) an automorphism of \(C\)
and \(b\) a central element of \(C\). The rank-one generalized Weyl
algebra \(R\) has coefficient ring \(C\) and two generators \(X,Y\)
with relations
\[
 Xc=\sigma(c)X,\qquad Yc=\sigma^{-1}(c)Y,\qquad
 YX=b,\qquad XY=\sigma(b)\quad(c\in C).                                \tag{1}
\]
Here rank one refers to the single pair of generators.
A right ideal is essential if it meets every nonzero right ideal
nontrivially. A regular element is a non-zero-divisor on both sides.

**Theorem.** Suppose \(R\) is simple and right Noetherian, and every
essential right ideal of \(C\) contains a nonzero two-sided ideal of
\(C\). For any finite list of regular \(d_i\), arbitrary \(f_i\) and
nonzero \(t_i\) in \(R\), one common \(H\in R\) gives
\[
                  1=d_i U_i+(f_i+Ht_i)V_i,\qquad U_i,V_i\in R .        \tag{2}
\]
The common multiplier and the second cofactors may all have rank at
most one in the classical quotient ring. The coefficient-ideal
hypothesis holds for every commutative \(C\). Taking \(f_i=B_i d_i\)
and \(t_i=a_i d_i\) gives the affine Stafford identity for arbitrary
offsets \(B_i\) and all \(a_i\ne0\).

*Proof.* Solve first with \(Y\) inverted and clear the denominators
to retain a power of \(Y\). In the ring with \(X\) inverted, place a
second correction high enough in degree that the retained power
still detects every nonzero vector killed by a power of \(X\).

**The Laurent rings.** In \(R_X=C[X^{\pm1};\sigma]\), send
\(Y\) to \(bX^{-1}\). In \(R_Y=C[Y^{\pm1};\sigma^{-1}]\), send
\(X\) to \(\sigma(b)Y^{-1}\). Both maps respect (1) and are unital,
hence injective by simplicity of \(R\). Thus \(X,Y\) are regular
in \(R\). Give \(X\) degree one, \(Y\) degree minus one, and \(C\)
degree zero. Relations (1) put each homogeneous term in
\(CX^j\) for degree \(j\ge0\), or \(CY^{-j}\) for degree \(j<0\).
Distinct degrees are independent by the Laurent embedding.

Every element in either Laurent ring moves into \(R\) by multiplying
on the right or on the left by a sufficiently high power of its
Laurent variable. In particular regular elements of \(R\) remain
regular there. Every right ideal of either Laurent ring is generated
by its contraction to \(R\), by right clearing, and each nonzero
two-sided ideal has nonzero contraction. Both Laurent rings are
therefore simple and right Noetherian. They are strongly graded with
degree-zero ring \(C\), so the [strong grading theorem](lane-W35-Z-strong-grading.md)
applies to each. It allows the multiplier to be supported above
any prescribed degree in the corresponding Laurent variable.

**Powers at the boundary.** Simplicity forces
\[
                       bC+\sigma^j(b)C=C\qquad(j\ge1).                  \tag{3}
\]
Otherwise \(J=\sigma^{1-j}(b)C+\sigma(b)C\) is a proper two-sided
ideal. On the additive group of \(j\) copies of \(C/J\), write
\(e_i(v)\) for \(v\) in position \(i\), \(0\le i<j\).
Define a right action by
\[
\begin{aligned}
 e_i(v)c&=e_i(v\,\overline{\sigma^{-i}(c)}),\\
 e_i(v)Y&=e_{i+1}(v) &&(i+1<j),\\
 e_i(v)X&=e_{i-1}(v\,\overline{\sigma^{1-i}(b)}) &&(i>0).
\end{aligned}                                                           \tag{4}
\]
At the two omitted endpoints set the action equal to zero. Centrality
of the translates of \(b\) gives the two coefficient relations.
In the interior, \(YX\) acts at position \(i\) by
\(\overline{\sigma^{-i}(b)}\), and \(XY\) by
\(\overline{\sigma^{1-i}(b)}\). The endpoint values hold by the
definition of \(J\). Thus (4) is a nonzero right \(R\)-module
annihilated by \(X^j\), contradicting simplicity and regularity of
\(X\). This proves (3).

In any right \(R\)-module define the height of a nonzero vector \(v\)
killed by a power of \(X\) to be the least \(h\ge1\) with \(vX^h=0\).
Give zero height zero. If \(v\) has height \(h\), its last nonzero
translate \(w=vX^{h-1}\) satisfies \(w\sigma(b)=wXY=0\). Now
\[
          (vY)X^{h+1}=0,\qquad
          (vY)X^h=w\sigma^{1-h}(b)\ne0 .                                \tag{5}
\]
Indeed (3) shifted by \(1-h\) makes \(\sigma^{1-h}(b)\) and
\(\sigma(b)\) generate the unit ideal. Equation (5) gives \(vY^m\)
height exactly \(h+m\). Right multiplication by a coefficient cannot
increase the height, since \(cX^h=X^h\sigma^{-h}(c)\).
For a homogeneous term of degree \(k\), the resulting height is at
most \(\max(0,h-k)\). This follows by first multiplying by its left
coefficient and then by the indicated power of \(X\) or \(Y\).
A sum of vectors of height at most \(l\) has height at most \(l\).

**The integral identity.** Fix one input \(d,f,t\) in (2).
In \(R_Y\) choose a multiplier \(H_-\) supported in nonnegative
powers of \(Y\), so \(H_-\in R\). Clear the two right cofactors
by a common power of \(Y\), obtaining in \(R\)
\[
                        Y^m=dA+(f+H_-t)B                                \tag{6}
\]
for \(m\ge0\) and \(A,B\in R\). Now apply the Laurent theorem in
\(R_X\) at the offset \(f+H_-t\). Choose its multiplier \(H_+\)
supported in sufficiently high nonnegative powers of \(X\) that
every degree of \(H_+tB\) exceeds \(-m\). This is possible since
\(tB\) has finite support. Set \(H=H_-+H_+\), and let
\(I=dR+(f+Ht)R\). Clearing the second Laurent identity on the
right by a power of \(X\), and keeping (6) with its original
cofactors, gives
\[
                 X^n\in I,\qquad Y^m+H_+tB=dA+(f+Ht)B\in I .           \tag{7}
\]
If \(v=1+I\) were nonzero in \(R/I\), the first inclusion would
give it a finite height \(h\). In the second inclusion \(vY^m\) has
height \(h+m\), while every term of \(vH_+tB\) has height at most
\(h+m-1\). Their sum cannot vanish. Hence \(I=R\).

The [finite-list reduction, (1)–(3)](lane-W34-S-simultaneous-inputs.md)
now gives (2) with the stated rank bounds. In particular every
finitely generated Goldie-torsion right module is cyclic and every
right ideal has at most two generators, by the
[module and ideal reductions](unmarked-cyclicity-2026-11-01.md).
