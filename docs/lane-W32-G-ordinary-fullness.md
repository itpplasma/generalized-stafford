# Two-sided multiples and two generators for right ideals

Let \(R\ne0\) be simple and right Noetherian. An element is **regular**
if it is a non-zero-divisor on both sides. A right module is
**Goldie-torsion** if each element is killed on the right by a regular
element. Write \(Q=M_n(D)\) for the classical right quotient ring,
where \(D\) is a division ring. Consider the condition
\[
 \text{for every regular }s\in R,\quad
 1=f_1 s v_1+f_2 s v_2\quad\text{for some }f_i,v_i\in R.                \tag{1}
\]
The unrestricted affine Stafford identity implies (1) by taking its
tail equal to \(1\) and its offset equal to zero.

**Theorem 1.** Condition (1) implies that every right ideal of \(R\)
has at most two generators. More generally, for a finitely generated
right module \(M\), let \(m\) be the least number of generators of
\(M\otimes_R Q\) over \(Q\). If \(m>0\), then \(M\) has at most \(m+1\)
generators. If \(m=0\), then \(M\) is a quotient of a projective module
\(P\) satisfying \(P\oplus R\cong R^2\), and has at most two generators.

The two free left factors in (1) let two generators absorb a third.
For a module of positive rank a relation over \(Q\) supplies the same
operation after clearing one right denominator.

*Proof.* Suppose \(M\) is torsion and \(x,y,z\) belong to a finite
generating list. Right Ore gives a common regular \(s\) with \(xs=ys=0\).
Use (1) to recover \(z\) from two corrected generators:
\[
              (x+zf_1)s v_1+(y+zf_2)s v_2=z .                         \tag{2}
\]
They then recover \(x,y\) as well. Iterate until at most two generators
remain. Present \(M\) by two generators \(x,y\), allowing zeros, and
choose \(s\) killing both. The maps
\[
 i:R\longrightarrow R^2,\quad i(b)=(s v_1 b,s v_2 b),\qquad
 p:R^2\longrightarrow R,\quad p(b_1,b_2)=f_1 b_1+f_2 b_2              \tag{3}
\]
satisfy \(pi=1_R\). The presentation kills \(i(R)\), so it factors
through \(P=R^2/i(R)\) with the asserted splitting.

Now let \(m>0\). A generating \(m\)-tuple of \(M\otimes_R Q\) may be
chosen in \(M\) by clearing regular right denominators. Denote the
lifts by \(z_1,\ldots,z_m\) and let \(Z=\sum_j z_jR\). The quotient
\(M/Z\) is torsion, so two further elements \(x,y\) suffice by (2).
Choose regular \(s\) with \(xs,ys\in Z\). With the coefficients of
(1), write
\[
                    x s v_1+y s v_2=\sum_{j=1}^m z_j t_j .             \tag{4}
\]
Put \(x'=x+z_m(1-t_m)f_1\) and \(y'=y+z_m(1-t_m)f_2\). Then
\[
            x' s v_1+y' s v_2-\sum_{j<m}z_j t_j=z_m .                 \tag{5}
\]
Thus \(z_1,\ldots,z_{m-1},x',y'\) generate \(M\).
Every right ideal \(I\) is finitely generated and its localization
is a right ideal of \(M_n(D)\), hence cyclic. Any nonzero \(I\)
has nonzero localization, since \(R\) embeds in \(Q\). This proves
the right-ideal assertion. \(\square\)

**Proposition 2.** Condition (1) is equivalent to the following
three-to-two reduction. If \(x,y,z\in R\), \(z\) is regular and
\(d_1,d_2\in R\) are regular, there exist \(h_1,h_2\in R\) such that
\[
 xR+yR+zR=(x+z h_1 d_1)R+(y+z h_2 d_2)R .                            \tag{6}
\]
It suffices in the forward direction that \(xQ+yQ\subset zQ\).

*Proof.* Set \(x_1=x,\ x_2=y\). Since \(x_i\in zQ\), clear a common
regular right denominator \(b\) with \(x_i b\in zR\). The regular
elements \(d_1b,d_2b\) have a regular common right multiple
\[
                          s=d_1 b q_1=d_2 b q_2 .                      \tag{7}
\]
Apply (1) to \(s\) and put \(k_i=bq_i v_i\). Then
\[
             \sum_i f_i d_i k_i=1,\qquad \sum_i x_i k_i=zt             \tag{8}
\]
for some \(t\in R\). The choice \(h_i=(1-t)f_i\) gives
\[
                      \sum_i(x_i+zh_i d_i)k_i=z .                     \tag{9}
\]
The right side of (6) therefore contains \(x,y,z\). Conversely, set
\(x=y=0,\ z=1,\ d_1=d_2=s\) in (6). \(\square\)

For Weyl algebras over a characteristic-zero field Stafford states (6)
for arbitrary nonzero tails and all \(z\) in Theorem 3.1, p. 434.
Corollary 3.2(b), p. 435,
gives (1) by taking the two tails equal. He notes the converse
deduction on p. 436. Equations (7)–(9) implement it for regular
tails in a right order, including rings with zero divisors.
[Stafford, Theorem 3.1 and Corollary 3.2(b)](https://doi.org/10.1112/jlms/s2-18.3.429)

The open input for Theorem 1 is (1) for arbitrary simple right
Noetherian rings. Its universal proof would give two generators for
every right ideal. A single regular element requiring three two-sided
multiples would refute the unrestricted affine identity. For torsion
cyclicity under (1), the remaining question is whether all torsion
quotients of the projectives in (3) are cyclic.
[Rank-dependent bound](lane-W32-F-fullness-rank.md) · [One-element affine criterion](lane-W32-R-rank-one-domain.md)
