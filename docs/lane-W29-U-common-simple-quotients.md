# Separating the simple quotients shared by two right ideals

Let \(R\) be a simple non-Artinian unital ring. For a right ideal \(L\)
and a simple right module \(S\), put
\[
 E_S=\operatorname{End}_R(S),\qquad S[L]=\{v\in S:vL=0\}.
\]
The division ring \(E_S\) acts on the left. Evaluation at \(1+L\)
identifies \(\operatorname{Hom}_R(R/L,S)\) with \(S[L]\).

**Theorem.** Suppose \(R\) contains an idempotent different from \(0,1\),
or is a left and right order in a matrix ring over a division ring of
matrix size at least two. Let \(I,J\) be nonzero right ideals. Suppose
\[
       \sum_{[S]}\min\{\dim_{E_S}S[I],\dim_{E_S}S[J]\}<\infty .       \tag{1}
\]
The sum runs over simple isomorphism types. There is \(X\in R\) such that
\[
                         X^2=0,\qquad I+(1+X)J=R.                     \tag{2}
\]

*Proof.* On each common simple type, move the smaller space away from
the larger one. The inverse \(1-X\) permits either space to be moved
with the same choice of \(X\).

We use two finite interpolation facts. In pairwise nonisomorphic simple
modules \(S_i\), one right multiplier takes any finite, left
\(E_{S_i}\)-independent tuple in each \(S_i\) to any prescribed tuple.
Indeed, the vector of all entries generates the product of the specified
copies: a proper submodule of that finite semisimple module is killed
by a nonzero map to some \(S_i\), giving a dependence in that type.
Each \(S_i c\), for \(0\ne c\in R\), has infinite left dimension. If
\(S_i\) were finite-dimensional, interpolation on a basis and faithfulness
would make \(R\) simple Artinian. The equality \(RcR=R\) then rules
out finite dimension of \(S_i c\). [Finite interpolation](lane-W28-F-fixed-multipliers.md)

Choose \(0\ne d\in I\) and \(0\ne t\in J\). For each common type \(i\), mark the smaller of
\(W_i=S_i[I]\) and \(V_i=S_i[J]\), choosing the \(W\)-side in a tie.
Denote the marked space by \(U_i\). Condition (1)
leaves only finitely many nonzero \(U_i\), each finite-dimensional. We
construct \(a,b\in R\) with
\[
    ba=0,\qquad bd\ne0,\qquad bt\ne0,\qquad
    v\longmapsto va\ \text{injective on every }U_i.                    \tag{3}
\]
If there are no common types, \(I+J=R\) and \(X=0\) suffices.

First suppose \(p^2=p\ne0,1\) and write \(q=1-p\). Choose \(r\) by
interpolation so that each \(U_i q\) maps under \(r\) injectively
into \(S_i p\) with image disjoint from \(U_i p\). In one type \(i\),
for each \(s\in\{d,t\}\) with \(ps\ne0\), add an input \(\xi_s\in S_iq\).
Take the extra inputs independent modulo \(U_iq\) and prescribe
\((\xi_s r)ps\ne\xi_s s\), using the infinite dimension of \(S_i ps\).
Set \(h=1+qrp,\ a=hph^{-1},\ b=1-a\).
For \(v\in U_i\), \(vhp=vp+(vq)rp\) vanishes only when \(v=0\).
Also \(h^{-1}=1-qrp\) and \(b=q-qrp\). If \(ps=0\) then \(bs=s\).
Otherwise \(\xi_s bs=\xi_s s-(\xi_s r)ps\ne0\). This proves (3).

For the second ring hypothesis let \(Q=M_l(D)\) be the common quotient
ring, acting on columns over \(D\) on the left. Choose a rank-one
\(c\in R\) by clearing a right denominator of a rank-one matrix.
Interpolation gives \(r_0\in R\) such that \(r_0c\) acts injectively
on each \(U_i\). The simultaneous annihilator of bases of the \(U_i\)
contains a regular element \(k\): it is an intersection of finitely
many maximal right ideals, each essential since \(R_R\) has zero
socle. An essential right ideal of a semiprime right Goldie ring
contains a regular element. [Goldie input](core-theorem.md)
Take \(a=r_0c\). Its image must avoid the rank-one images among \(d,t\).
If it equals one such line \(L_1\), take \(L_2\) to be the other forbidden
line when distinct, or any line different from \(L_1\) otherwise.
Choose a rank-one \(C\in R\) with image \(k^{-1}L_2\) by clearing a
right denominator. Simplicity gives \(Crc\ne0\) for some \(r\in R\).
Both \(a\) and \(kCrc\) factor through the same line \(\operatorname{im}c\).
On a basis vector of that line their two factors take nonzero values
in \(L_1,L_2\), respectively. Their sum spans a third line.
Replacing \(a\) by \(a+kCrc\) therefore avoids both forbidden lines
and preserves its action on the \(U_i\). Choose a matrix with kernel
exactly \(\operatorname{im}a\). It kills \(a\) and kills neither \(d\)
nor \(t\). Clearing a left denominator gives \(b\in R\) as in (3).

Put \(X=a z b\). At a marked \(W\)-side,
choose \(z\) to send a basis of \(U_i a\), after multiplication by \(bt\),
to vectors independent modulo \(W_i t\). The infinite dimension of \(S_i bt\)
allows this. At a marked \(V\)-side, impose the same requirement with \(bd\)
and \(V_i d\). Interpolation supplies one \(z\) for all types. Thus
\[
 \begin{aligned}
 &w\longmapsto w(1+X)t &&\text{is injective on }W_i
                                       &&(W\text{-side}),\\
 &v\longmapsto v(1-X)d &&\text{is injective on }V_i
                                       &&(V\text{-side}).
 \end{aligned}                                                         \tag{4}
\]
Since \(ba=0\), \(1-X\) inverts \(1+X\). In either line of (4),
\(W_i(1+X)\cap V_i=0\). This intersection also vanishes for every
type absent from either quotient. A proper right ideal in (2) would
lie in a maximal right ideal, giving a nonzero vector of one such
intersection. \(\square\)

**Affine consequence.** For \(N=R/I,\ e=1+I,\ f\in R,\ t\ne0\), put
\(L=\{v\in R:efv=0\}\). If \(J=tL\ne0\) satisfies (1), the same
unit \(H=1+X\) gives \(I+(f+Ht)R=R\), since
\(e(f+Ht)L=eHtL\). For zero offset \(J=tR\).

**Example with two unbounded families.** Let \(A\) be the complex Weyl
algebra in variables \(x_1,x_2\), with derivatives \(\partial_1,\partial_2\).
There is a principal maximal right ideal \(sA\), where \(s\) has
\(\partial_1\)-degree one and leading coefficient \(-1\).
With \(g_0=x_2^2+1,\ g_1=x_2^2\), Coutinho's Example 4.2(1)
gives the simple derivation \(\partial_1+(x_1g_1+g_0)\partial_2\).
The Main Theorem of Doering, Lequain and Ripoll gives \(f\in\mathbb C[x_1,x_2]\)
such that this derivation plus \(f\) generates a maximal left ideal.
Apply the anti-involution fixing both variables and negating both
derivatives. [Coutinho, Theorem 2.2 and Example 4.2(1)](https://doi.org/10.1017/S0017089507003370) · [Doering, Lequain and Ripoll, Main Theorem, pp. 269–270](https://doi.org/10.1017/S0017089506003053)

In \(R=M_2(A)\) take \(d=\operatorname{diag}(x_1,s)\) and
\(t=\operatorname{diag}(x_1-1,s)\). Both quotients have finite
semisimple quotients of arbitrarily large length. For \(c=0,1\),
\(A/(x_1-c)A\) surjects onto the simple modules of polynomials in
\(\partial_1,\partial_2\) where \(x_1,x_2\) act by the corresponding
derivatives plus \(c,\lambda\), respectively, for every \(\lambda\in\mathbb C\).
Different \(\lambda\) give nonisomorphic modules, as \(x_2-\lambda\)
acts locally nilpotently at just that value. Finite sets of these
nonisomorphic quotients give a surjection onto their direct sum.

On any simple quotient of \(A/(x_1-c)A\), \(x_1-c\) acts locally
nilpotently: commuting it past a polynomial reduces the
\(\partial_1\)-degree in the commutator. The two values of \(c\) have
disjoint simple types. In \(S=A/sA\), no power of \(x_1-c\) kills
\(1+sA\), by \(\partial_1\)-degree. Under the matrix equivalence,
the only common simple type is the row module \(S^2\). In each
quotient it occurs with multiplicity one as a simple quotient.
Here \(dR+tR\ne R\), and \(1+E_{21}\) works in (2): it takes a row
\((0,v)\) in the common type to \((v,v)\), outside the other
annihilator space if \(v\ne0\).

**A simple cokernel at infinite common multiplicity.** In the same Weyl
domain \(A\), take \(I=x_1 A,\ t=x_1,\ e=1+I\). The module \(A/I\) is
1-critical. Its submodules correspond to right ideals of the first
Weyl algebra in \(x_2,\partial_2\), by extracting the coefficients
in \(\partial_1\). For \(H_0=\partial_1 x_2\) we have \(eH_0t=e x_2\).
Its cokernel corresponds to the simple quotient by \(x_2\) in that first
Weyl algebra. Yet \(S[I]=S[tA]\) for every simple \(S\). In each of the
point modules at \((0,\lambda)\) above, this space contains all powers
of \(\partial_2\), independent over its endomorphism ring \(\mathbb C\).
Indeed an endomorphism sends \(1\) to a polynomial killed by both shifted
coordinate operators, hence to a constant. Even with \(H_0t\) used as
the new tail, the two annihilator spaces at \((0,0)\) are
\(\mathbb C[\partial_2]\) and \(\mathbb C[\partial_1]\).
Right \(H_0t\) acts there by differentiating in \(\partial_2\) and then
by the operator multiplying the coefficient of \(\partial_1^j\) by \(j+1\).
The two spaces intersect in the constants and both have infinite dimension.
Here \(H=\partial_1\) gives
\(eHt=e\), whereas a square-zero element of a domain must vanish.
[Submodule lattice and criticality, Example 1.6(a)](lane-W12-B-generic-Mt.md)
