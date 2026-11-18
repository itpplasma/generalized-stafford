# Nonsimple rings with a relative double derivation

Let \(A\) be a nonzero right Goldie ring containing a unital division
subring \(E\), and let \(\sigma\) be an automorphism of \(E\). Write
\(A_\sigma\) for \(A\) with right \(E\)-action \(a\cdot e=a\sigma(e)\).
Suppose an additive derivation \(D:A\to A_\sigma\otimes_E A\) for the
outer actions vanishes on \(E\), and \(x\in A\) satisfies
\[
                    Dx=1\otimes1,\qquad
                    \delta(e)=xe-\sigma(e)x\in E \quad(e\in E).          \tag{1}
\]
Put \(P=E[X;\sigma,\delta]\), with \(Xe=\sigma(e)X+\delta(e)\), and
let \(K\) be its quotient division ring.

**Theorem.** The ring \(A\) is prime and \(X\mapsto x\) embeds \(P\)
in \(A\). Either \(A\) is simple or this embedding identifies it with
an intermediate ring
\[
                                  P\subseteq A\subseteq K .              \tag{2}
\]
Every intermediate ring in (2) is a left and right principal ideal
domain with a derivation satisfying (1). For every \(A\) under (1),
the identity \(1=dU+(B+Ha)dV\) for all regular \(d\), arbitrary \(B\), and nonzero \(a\) holds exactly when \(A\) is simple.
In that case one multiplier suffices for every finite list, including
nonzero zero-divisor tails.

*Proof.* Reduction modulo an ideal bounds the number of tensor factors
in a derivative. A polynomial in the ideal gives lower bounds growing
linearly with its powers unless the whole ring embeds in \(K\).

**Primeness.** Finite right uniform dimension implies direct finiteness:
\(ab=1\) gives \(A=bA\oplus(1-ba)A\) with \(bA\cong A_A\).
The [polynomial argument](lane-W57-R-relative-coefficients.md) uses
direct finiteness, not simplicity: monic minimal relations contradict
(1), and reduction modulo the two principal ideals of an irreducible
polynomial proves that each nonzero element of \(P\) is regular in \(A\).
For nonzero \(a,b\in A\) the middle part of the derivative of \(ax^m b\)
is
\[
                    \sum_{j=0}^{m-1} a x^j\otimes x^{m-1-j} b .         \tag{3}
\]
It has rank \(m\) over \(E\) by that regularity, including in the twisted
first factor. The other terms have rank at most
\(\operatorname{rank}Da+\operatorname{rank}Db\), so \(ax^m b\ne0\)
once \(m\) exceeds this bound. Hence \(A\) is prime. Its classical
right quotient ring \(Q\) is simple Artinian, contains \(K\), and
\(D\) extends to \(Q\to Q_\sigma\otimes_E Q\) by the inverse rule.
Every nonzero ideal contains a regular element by primeness and
Goldie's theorem. [Right Goldie facts](core-theorem.md)

**A polynomial generator for an ideal.** Let \(I\) be a proper nonzero
two-sided ideal, \(B=A/I\), and \(d\in I\) regular. A bar reduces the
first tensor factor modulo \(I\). With
\(g=(\overline{Dd})d^{-1}\in B_\sigma\otimes_E Q\), we have
\[
                       \overline{Da}=g a-\bar a g\qquad(a\in A).        \tag{4}
\]
Indeed the reduced derivative on \(I\) is right \(A\)-linear, so
clearing a common right denominator against \(d\) gives
\(\overline{Db}=g b\) for \(b\in I\). Using \(b=ad\) gives (4).

Let \(V\subseteq Q\) be the left \(E\)-span of the second factors
of \(g\) in a minimal tensor expression, and \(W\subseteq B\) the
right \(E\)-span of the first factors. Twisting leaves this latter
span unchanged. At \(e\in E\) and at \(x\), (4) gives
\[
                 \bar e g=g e,\qquad g x-\bar x g=\bar1\otimes1.       \tag{5}
\]
In particular \(g\ne0\). The second equality implies \(Vx\subseteq V+E\).
There is no nonzero finite-dimensional left \(E\)-space \(V\subseteq Q\)
satisfying \(Vx\subseteq V\). On such a space the tensor rank of \(D\)
would be bounded by the sum of the ranks of the derivatives of a basis.
For \(0\ne b\in V\) the derivative of \(b x^m\) has rank at least
\(m-\operatorname{rank}Db\) by (3), a contradiction. Consequently
\(1\notin V\). Project (5) modulo \(V\) on the second factor. Since
\(1+V\ne0\), this gives \(\bar1\in W\). Extracting coefficients of
the independent second factors in (5) now gives
\(\bar E W\subseteq W,\ \bar x W\subseteq W\). Thus \(\bar P\subseteq W\)
is finite dimensional on the right over \(E\).

Let \(q\) be the monic generator of the nonzero right ideal
\(I\cap P=qP\), and \(l=\deg q\ge1\). By (4),
\[
                  g=(\overline{Dq})q^{-1},\qquad
                      q^{-1} A\subseteq A+K.                            \tag{6}
\]
For the inclusion, take the coefficient at \(\bar x^{l-1}\) in this
expression for \(g\), using a right \(E\)-linear functional on \(B_\sigma\).
It equals \(q^{-1}\), since the powers through \(l-1\) are independent
and \(q\) is monic. In \(ga=\overline{Da}+\bar a g\) the second
factors lie in \(A+K\). Set \(T=A\cap K\). Equation (6) gives \(A=qA+T\).
Moreover \(I\cap T=qT\), since every \(c\in T\) has the form \(rs^{-1}\)
with \(r,s\in P\) and \(s\) a unit in \(T\), by the Bézout argument
in [equation (7)](lane-W57-R-relative-coefficients.md). Hence \(I=qA\).

**Powers of the ideal.** Since \(I=qA\) is two-sided, \(I^n=q^n A\).
We have \(I^n\cap P=q^nP\): if \(r\) is in this intersection, first
write \(r=qr_1\) with \(r_1\in P\); cancelling \(q\) in \(Q\) puts
\(r_1\) in \(I^{n-1}\). Each \(I^n\) is nonzero and proper. In (4)
with \(B_n=A/I^n\) we therefore obtain the tensor
\[
 g_n=(\overline{D(q^n)})q^{-n}
       \in (B_n)_\sigma\otimes_E K,\qquad
                         \operatorname{rank}g_n=nl .                    \tag{7}
\]
Indeed \(q^n\) is monic of degree \(nl\). Group its derivative by
the first factors \(1,x,\ldots,x^{nl-1}\), independent modulo \(I^n\).
Their second factors before multiplication by \(q^{-n}\) are monic
polynomials of the distinct degrees \(nl-1,\ldots,0\), independent on
the left over \(E\). Now if \(a\in A\setminus K\), the map
\(K\to Q/K,\ h\mapsto ha+K\) is injective and left \(E\)-linear,
since any nonzero \(h\in K\) is invertible in \(K\). Project (4) on
the second factor modulo \(K\). The summand \(\bar a g_n\) vanishes
and \(g_n a\) retains rank \(nl\). This forces
\(\operatorname{rank}Da\ge nl\) for every \(n\), impossible. Thus (2)
holds.

**Converse.** For an intermediate ring \(A\), each element has a right
fraction expression in \(P\) with its denominator a unit in \(A\), as
above. Every right ideal is generated by its contraction to \(P\),
hence is principal. Left fractions give the left assertion. Assign
\(DX=1\otimes1,\ D(E)=0\) on \(P\); the twisted balancing respects the
Ore relation. Extend to \(K\) by inversion. The unit-denominator
expressions and the inverse rule give \(D(A)\subset A_\sigma\otimes_E A\).
Finally the [relative generation theorem](lane-W57-R-relative-coefficients.md)
proves the assertion for simple \(A\). In a nonsimple \(A\), (2) gives
a domain and any nonzero \(d\) in a proper two-sided ideal excludes
\(1=dU+HdV\).
