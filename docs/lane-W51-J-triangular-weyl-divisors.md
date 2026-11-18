# First-order Weyl divisors preserving the transverse degree filtration

Let \(k\) be a field of characteristic zero, \(D\) a commutative
Noetherian \(k\)-domain, and \(B=D[b;\partial]\) a simple differential
polynomial ring. Let \(R=B\otimes_k A_1(k)\), where the Weyl generators
satisfy \([P,w]=1\). Fix \(0\ne c\in D\) with \(cD+(\partial c)D=D\).
Suppose \(m\ge1\) and
\[
       d=P-F,\qquad F=\sum_{l=0}^m f_l(w)b^l,\qquad
       f_l\in c^l D[w]\ (l<m),\qquad f_m=v c^n p(w),                          \tag{1}
\]
where \(v\in D^\times,\ n\ge0\) and \(0\ne p\in k[w]\).
For every \(f,t\in R\) with \(t\ne0\), some \(H,U,V\in R\) satisfy
\[
                              1=dU+(f+Ht)V.                              \tag{2}
\]
In particular (2) holds at \(d=P-wc^n b^m\) for *every* \(n\ge0,\ m\ge1\).
In the Nagata ring \(T_L\) one may take \(c=z_i-s\) for \(i\ge2\),
\(w=x\), \(P=-z_1\) over every field extension \(L/\mathbb Q(s)\).
The offsets and tails in this application may be arbitrary operators
of \(T_L\). [Nagata scalar extension and right clearing](lane-W50-D-differential-euler-divisors.md)

*Proof.* On a simple quotient supported at \(c=0\), the coefficients
of a vector killed by \(d\) can have unbounded polynomial degree.
Their degrees within any fixed distance of the highest transverse
degree have a uniform bound. A two-sided expression for 1 from the
tail detects a nonzero coefficient within a fixed distance of that top.

**The coefficients near the highest transverse degree.** Write
\(R'=R[p^{-1}]\), \(S=R'[c^{-1}]\). In \(S\) the leading
\(b\)-coefficient of \(d\) is a unit, so \(S/dS\) has right Krull
dimension at most two by division and differential simplicity of
\(D[c^{-1}]\). The proof and all localizations are the same as for
[the polynomial Euler divisor, (3)](lane-W50-D-differential-euler-divisors.md).

Consider a simple quotient of \(R'\) with nonzero generator \(e\)
satisfying \(ed=0\) and \(ec^a=0\) for some \(a\ge1\). It extends
to the localization at \(u=\partial c\). With \(Y=u^{-1}b\),
\(\delta=u^{-1}\partial\) and \(V_0=\ker c\), it has transverse
coordinates \(\bigoplus_{j\ge0} V_0Y^j\) by \([Y,c]=1\).
As in [the slice construction, (4)](lane-W50-D-differential-euler-divisors.md),
\(V_0\) is a simple module over
\(\kappa[w,p^{-1}][P;\partial_w]\), where \(\kappa\) is the fraction
field of the image of \(D[u^{-1}]/cD[u^{-1}]\) acting on \(V_0\).
Elements of \(D\) do not raise transverse degree, and \(b=uY\) raises
it by at most one. Their actions on individual coordinates use scalars
in \(\kappa\), independent of \(w\).

Write \(e=\sum_{i=0}^j e_iY^i\) with \(e_j\ne0\), and let
\(L_0=\max_l\deg_w f_l\), omitting zero coefficients. If \(n<m\) and \(j\ge n\), the component of \(eF\) at
degree \(j+m-n\) is
\[
                     (j)_n e_j\bar v\,p(w)\bar u^m\ne0.
\]
Here \((j)_n=j(j-1)\cdots(j-n+1)\), and \((j)_0=1\).
Right multiplication by \(c^n\) lowers degree by exactly \(n\)
on the top component and \(b^m\) raises it by \(m\) with leading
scalar \(\bar u^m\). The images of \(v,u,p\) are units on the slice.
All other terms of (1) preserve or lower degree, contradicting \(ed=0\).
Thus \(j<n\) when \(n<m\), and the leading term of \(F\) kills all
degrees through \(j\). This includes the empty-support case \(n=0<m\).

In either range, the right action of \(F\) on each degree \(i\le j\)
has terms in degrees \(l\le i\), with
coefficients \(q_{il}(w)\in\kappa[w]\) of degrees at most \(L_0\).
Indeed the factor \(c^a\) in \(f_a\) lowers degree by \(a\) (or
kills the vector), and \(b^a\) raises it by at most \(a\).
Every other tail coefficient in \(D\) only lowers or preserves degree.
The highest relation is \(e_j(P-q_{jj}(w))=0\).
Right division by this monic relation identifies \(V_0\) with
\(\kappa[w,p^{-1}]\), taking \(e_j\) to 1, since that cyclic module
is simple by differentiation of ideals. In these coordinates
\(hP=h q_{jj}-h'\). Writing \(h_l\) for the image of \(e_l\) gives
\[
        h_j=1,\qquad
        -h_l'+(q_{jj}-q_{ll})h_l=\sum_{i=l+1}^j h_i q_{il}.             \tag{3}
\]
Downward induction proves
\[
                   h_l\in\kappa[w],\qquad
                   \deg h_l\le (L_0+1)(j-l).                            \tag{4}
\]
If the right side of (3) is polynomial, a pole of \(h_l\) at a
finite point would give a strictly higher pole in its derivative,
which the polynomial multiple cannot cancel. This may be checked
over an algebraic closure. For a polynomial solution, if
\(q_{jj}-q_{ll}\ne0\) its product with a nonzero \(h_l\) has
higher degree than \(h_l'\). If the difference is zero, integration
increases degree by at most one, with constants allowed for a zero
right side. These bounds give (4), including zero coordinates.

For \(r\in R\) denote its order in \(b\) by \(b(r)\) and its total
degree in \(w,P\), with coefficients in \(B\), by \(W(r)\). Bounds
for the zero operator may be replaced by zero. Put \(M=\max(1,L_0)\).
At every index \(l\ge j-K\), the coordinate of \(er\) is polynomial
in \(w\) of degree at most
\[
                       (L_0+1)(K+b(r))+M W(r)\quad(K\ge0).              \tag{5}
\]
Only input indices \(i\ge l-b(r)\) contribute there. Equation (4)
bounds their degrees, and each Weyl generator raises degree by at most
\(M\). The support of \(er\) ends at or before \(j+b(r)\).

**A nonzero coordinate detected by the tail.** By simplicity of \(R\),
choose a finite expression \(1=\sum_i r_i t s_i\), omitting zero terms.
Put \(K=\max_i b(s_i)\). There exist an \(i\) and an index
\(l\ge j-K\) with the \(l\)-th coordinate of \(e r_i t\) nonzero.
Otherwise every summand of \(\sum_i e r_i t s_i\) would have
transverse degree strictly below \(j\).

At any such index consider, for each \(i\), the map of polynomials
\[
            \phi\longmapsto (e r_i\phi(w)t)_l
                =\sum_{a=0}^{W(t)} g_{ia}(w)\phi^{(a)}(w).              \tag{6}
\]
Here the subscript denotes the transverse coordinate. All \(g_{ia}\)
are polynomials. Their degree bound is independent of \(e,j,l\) and
of the field \(\kappa\). Indeed write \(t\) in Weyl normal
monomials over \(B\). Its coefficients probe \(e r_i\) only at
indices at least \(j-K-b(t)\), since the tail part raises transverse
degree by at most \(b(t)\). Use (5) there with \(K+b(t)\) in
place of \(K\). Each Weyl multiplication by \(w\) or
\(P=q_{jj}-d/dw\) then raises the degrees of the coefficients
in the Leibniz expansion by at most \(M\). Thus one may use
\[
       G=(L_0+1)(K+b(t)+\max_i b(r_i))
                 +M\bigl(W(t)+\max_i W(r_i)\bigr).                    \tag{7}
\]
At the index just found, some \(g_{i0}\ne0\), by taking \(\phi=1\).

For any threshold \(A\), choose for each \(i\) a polynomial
\(\phi_i=\sum_n w^n\) with \(W(t)+1\) distinct exponents,
all greater than \(A+W(t)\). Separate all these exponents across the
whole list by more than \(G+W(t)\). Then the sum of (6) at \(\phi_i\)
has a nonzero coefficient above \(A\) whenever some \(g_{ia}\ne0\).
For one exponent \(n\), terms have powers \(n+v-a\), where
\(v\) is a monomial degree of \(g_{ia}\). At fixed shift \(v-a\), the
coefficient is a sum of distinct falling factorials \((n)_a\)
weighted by the coefficients of \(w^v\) in \(g_{ia}\).
Their degrees are distinct and at most \(W(t)\). Values at the chosen
\(W(t)+1\) exponents determine this polynomial. Exponent intervals
are disjoint and lie above \(A\), proving the assertion.

**The integral multiplier.** Filter \(R\) by the maximum of \(b(r)\)
and \(W(r)\). Start at bound \(n_0=0\). At stage \(h\ge1\), choose
\(A_h\) at least the bound in (5) for both \(f\) and every \(r=H't\)
with \(b(H'),W(H')\le n_{h-1}\). This is finite by
\(b(H't)\le n_{h-1}+b(t)\), \(W(H't)\le n_{h-1}+W(t)\).
Use (6)–(7) at this threshold to form \(H_h=\sum_i r_i\phi_i\).
Choose the exponents also separated by more than
\(2\max_i W(r_i)\) and above \(n_{h-1}+\max_i W(r_i)\).
Moving \(P\)'s through \(w^n\) lowers its exponent by at most
\(W(r_i)\); each nonzero \(r_i w^n\) has nonempty support by the
domain property. The disjoint intervals of position exponents ensure
\(W(H_h)>n_{h-1}\). Set \(n_h=\max\{W(H_h),b(H_h)\}\).

The degree spaces at the indices \(n_h\) form an exhaustive increasing
filtration, extended by zero at negative indices. Use
[integral selection with prescribed leading term, (5)](lane-W49-O-integral-selection.md)
on \(S/dS\). For \(I=dR+(f+Ht)R\) this gives
\[
          IS=S,\qquad H=\alpha H_h+H',\qquad
          0\ne\alpha\in k,\qquad b(H'),W(H')\le n_{h-1}.               \tag{8}
\]
If \(IR'\) were proper, the nonzero image of 1 in a simple quotient
would be killed by a power of \(c\) by right clearing from \(S\).
At the index found above, (5) bounds \(e(f+H't)\) by \(A_h\), whereas
(6)–(7) give a nonzero coefficient of \(eH_ht\) above \(A_h\).
This contradicts \(e(f+Ht)=0\). Hence \(IR'=R'\). Clearing a power
of \(p\) in \(R/I\) gives \(I=R\), since \(d\) is monic first-order
in \(P\) and \(F\) commutes with \(p\) and its squarefree part.
[Squarefree exponent calculation, (10)](lane-W49-W-mixed-weyl-boundary.md)

The [double-zero vectors, (11)](lane-W50-D-differential-euler-divisors.md)
attain \(\deg h_{j-r}=2r\) for \(0\le r<j\) at \(F=wz^2b\),
where \(L_0=1\). Thus the distance-dependent estimate (4) is sharp
already for this fixed divisor, while (2) holds with all the stated
coefficient rings and tails.

**One lower coefficient outside the transverse ideal.** Over
\(k=\mathbb Q\) take \(D=k[z,v,v^{-1}]\), \(\partial z=1\),
\(\partial v=v\), and \(c=z\). Then \(B\) is simple. Indeed, on a term
\(a_i(z)v^i\) the derivation acts as \(d/dz+i\) on its polynomial
coefficient. In any nonzero stable ideal start with a Laurent polynomial.
For one chosen exponent \(i\), annihilate the other terms by
\(\prod_{h\ne i}(\partial-h)^{1+\deg a_h}\) over its other nonzero
terms. The \(i\)-th term survives since \(d/dz+i-h\) is injective
there. Repeated \(\partial-i\) yields a nonzero scalar times the unit
\(v^i\). Thus \(D\) is differentially simple. Commuting with \(z\)
lowers positive \(b\)-order by one with nonzero leading term, so
every nonzero ideal of \(B\) meets \(D\) and equals \(B\).

Fix the single divisor
\[
 d=P-F,\qquad F=z b^2+(2wz-1)b+2zv-2w .                              \tag{9}
\]
Here \(m=2,n=1,p=1\) and the leading unit in (1) is 1. Only the condition \(f_1\in zD[w]\) from (1)
fails. For each integer \(N\ge1\), take the simple right module
\(k[w,y]\) where \(w,b\) multiply by \(w,y\), \(P=-\partial_w\),
\(z=\partial_y\), and \(v\) sends \(h(w,y)\) to \(N h(w,y+1)\).
Translation is invertible, commutes with \(z\), and gives
\([b,v]=v\) in right multiplication order. The Weyl actions on the
two variables already make this module simple.

The action of \(F=-2w(1-zb)+2zv-(b-zb^2)\) on the span of \(1,y\)
over \(k[w]\) is
\[
                 (A+By)F=(-2wA+2NB)-Ay.                                \tag{10}
\]
Let \(h_N\) be the monic polynomial of degree \(N\) satisfying
\(h_N''-2wh_N'+2Nh_N=0\). It exists by starting with leading
coefficient 1, setting the coefficient in degree \(N-1\) to zero,
and descending by \((r+2)(r+1)[w^{r+2}]h_N+2(N-r)[w^r]h_N=0\)
for \(0\le r<N\). Then
\[
       e_N=h_N'+h_N y,\qquad e_Nd=e_Nz^2=0,\qquad
                   \deg_w [y^1]e_N=N .                                 \tag{11}
\]
Equation (10) gives the first annihilation and two \(y\)-derivatives
give the second. In fact \(e_Nz=h_N\) and \((e_Nz)P^N=(-1)^NN!\), while one further
right multiplication by \(P\) kills it. The \(z\)-slice is the same untwisted Weyl module
\(k[w]\) for all \(N\), whose Weyl automorphisms are nonzero scalars.
Thus even the highest coefficient at the *fixed* transverse degree
one has unbounded polynomial degree in this family. The ambient ring
has finite right Krull dimension by its commutative finite-dimensional
associated graded ring for differential order, and satisfies the
affine theorem by [the finite-dimension theorem](core-theorem.md).
