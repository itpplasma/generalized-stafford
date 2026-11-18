# Orders of vanishing in quotients of polynomial differential systems

Let \(K\) be a field of characteristic zero. At a point \(a\in K\)
write \(x=w-a\) and \(O=K[w]_{(x)}\), the local ring of rational
functions regular there. Equip \(O^h\), for \(h\ge1\), with an additive
map \(\nabla\) satisfying \(\nabla(fv)=f'v+f\nabla v\), whose matrix
on the standard basis has polynomial entries of degree at most \(L\ge0\).
A differential quotient \(V\) is a quotient with the induced map
\(\nabla\). For a vector in this quotient its order of vanishing is
the largest \(k\) for which it belongs to \(x^kV\).

**Multiplicity estimate.** A nonzero image of a polynomial vector
of degree at most \(G\ge0\) has order of vanishing at most
\[
                       h-1+hG+Lh(h-1)/2 .                               \tag{1}
\]
The bound is uniform in the coefficients of the equation, the field,
the point and the differential quotient.

*Proof.* Let \(g\) be the polynomial lift. Its successive derivatives
span over \(K(w)\) a space of rank \(r\le h\), with basis the first
\(r\) iterates starting at \(g\). The first dependence makes their
span stable under \(\nabla\). Choose a nonzero minor \(m\) of these
columns with size \(r\); its degree is at most \(rG+Lr(r-1)/2\)
by the degree bound on \(\nabla^i g\). Intersect the rational span
with \(O^h\) to give a stable submodule \(E\). Cramer's rule gives
\(mE\subseteq\sum_{i<r}O\nabla^i g\).

The finite module \(V\) is torsion-free over \(O\). Its torsion is
finitely generated and stable under \(\nabla\); its nonzero annihilator ideal
is stable under differentiation, and repeated differentiation reduces
a positive order of vanishing to zero. Thus \(V\) is free over this
discrete valuation ring. If the image of \(g\) has order strictly
above \(r-1+\operatorname{ord}_a m\), all images of \(\nabla^i g\)
for \(i<r\) belong to \(x^{1+\operatorname{ord}_a m}V\). Dividing by
\(m\) gives \(\operatorname{im} E\subseteq xV\). A nonzero stable
submodule cannot lie in \(xV\): differentiating a vector of positive
order lowers its order by exactly one, by the Leibniz rule and
characteristic zero. This would force the image of \(g\) to vanish.
The polynomial degree of the minor gives (1).

**Bounded transverse degree.** Let \(D\) be a commutative Noetherian
domain over a characteristic-zero field \(k\), \(B=D[b;\partial]\)
simple, and \(R=B\otimes_k A_1(k)\) with \([P,w]=1\).
Take \(0\ne c\in D\), \(cD+(\partial c)D=D\), and
\[
 d=P-F,\quad F=\sum_{i=0}^m f_i(w)b^i,\quad f_i\in D[w],\quad
 f_m=v c^n p(w),\quad v\in D^\times,\quad 0\ne p\in k[w],\quad
 m\ge1,\ n\ge0.                                                        \tag{2}
\]
Put \(R'=R[p^{-1}]\). Suppose that in every simple right \(R'\)-module,
each vector \(e\ne0\) killed by \(d\) and by a power of \(c\) satisfies
\(ec^{J+1}=0\) for one fixed \(J\ge0\). Then
\[
           dR+(f+Ht)R=R\quad\text{for some }H\in R
                       \quad(f,t\in R,\ t\ne0).                         \tag{3}
\]

*Proof.* Detect a coefficient of a full tail by its first nonzero
Taylor term. Equation (1) bounds the finite number of derivatives
needed to detect it even if its polynomial degree is unbounded.

Over \(S=R'[c^{-1}]\) the leading \(b\)-coefficient is a unit, hence
\(S/dS\) has finite integer right Krull dimension or is zero.
In a simple module as in the hypothesis the expansion
\(e=\sum_{i=0}^j e_iY^i\) on the kernel of \(c\), with
\(Y=(\partial c)^{-1}b\), has \(j\le J\) and \(e_j\ne0\). The inverse
of \(\partial c\) acts on this module by transversality. Its kernel
of \(c\), denoted by \(V_0\), is simple over
\(\kappa[w,p^{-1}][P;\partial_w]\) for the field \(\kappa\) of scalar
actions from the coefficient ring on the kernel. The action of \(B\)
on transverse indices has entries in \(\kappa\).
[Localization and slice, (3)–(4)](lane-W50-D-differential-euler-divisors.md)

Write \(L=\max_i \deg_w f_i\) over the nonzero coefficients and
\(M=\max(1,L)\). Equating coefficients through degree \(j\) in
\(eP=eF\) gives \(e_iP=\sum_{l\le j} e_l q_{li}(w)\), with
\(q_{li}\in\kappa[w]\) of degree at most \(L\). Terms at higher
indices only impose further relations. Consequently the polynomial
span of the \(e_l\), with \(p\) inverted, is stable under \(P\)
and equals \(V_0\) by simplicity. With \(\nabla=-P\) on the right
it is a quotient of a free differential system of rank \(j+1\)
with polynomial matrix of degree at most \(L\). Fix \(a\in k\) with
\(p(a)\ne0\) and take \(x=w-a\). The module \(V_0\) embeds in
its localization \(V\) at \((x)\): its polynomial torsion is a finitely generated
stable submodule, annihilated by a nonzero differentiation-stable
ideal in \(\kappa[w,p^{-1}]\), which must be the unit ideal.
Thus (1) applies to every nonzero coordinate with a polynomial lift.

For \(r\in R\), let \(W(r)\) be its total degree in \(w,P\) with
coefficients in \(B\), using zero as a bound for \(r=0\).
Every coordinate of \(er\) has a lift of degree at most \(MW(r)\)
in the system on the \(e_i\): the elements of \(B\) combine their
transverse coordinates with scalar coefficients, and each use of
\(w\) or \(P\) adds at most \(M\) to the polynomial degree.
This estimate has no dependence on the transverse order of \(r\).

Choose \(1=\sum_i r_i t s_i\) by simplicity of \(R\). At some index
\(l\) and for some \(i\), \((e r_i t)_l\ne0\). At that same index
write, for all \(i\),
\[
                (e r_i\phi(w)t)_l=\sum_{b=0}^{T} g_{ib}\phi^{(b)},
                                 \qquad T=W(t).                         \tag{4}
\]
Moving \(P\) through scalar polynomials by Leibniz gives these
coefficients in \(V_0\) with polynomial lifts of degrees at most
\(G=M(T+\max_i W(r_i))\), by the same degree estimate. At least one
\(g_{i0}\ne0\). For \(\phi=x^n\), \(n\ge T\), (4) is \(x^{n-T}\)
times
\[
                       v_i(n)=\sum_{b=0}^{T}(n)_b x^{T-b}g_{ib}.       \tag{5}
\]
Here \((n)_b=n(n-1)\cdots(n-b+1)\) and \((n)_0=1\).
Every nonzero \(v_i(n)\) has order between zero and the bound
\(C\) in (1) taken at \(h=J+1\) and degree \(G+T\).
For any \(T+1\) distinct integers, at least one value for the
chosen \(i\) is nonzero by independence of the falling factorials
and torsion-freeness, since \(g_{i0}\ne0\).

For a given threshold \(A\), choose \(T+1\) positive exponents for
each \(i\), all greater than \(A+T\) and all separated by more than
\(C\) over the entire list. Put \(\phi_i=\sum_n x^n\) using its list.
Every nonzero term in (4) for one such power has order in
\([n-T,n-T+C]\). The nonzero term of smallest order therefore survives
in \(\sum_i (e r_i\phi_i t)_l\), giving a nonzero vector of order
above \(A\).

Start with \(n_0=0\). At stage \(h\ge1\) take the threshold \(A_h\)
in (1) with rank \(J+1\) and lift degree
\(M\max(W(f),n_{h-1}+T)\). Use the preceding construction to form
\(H_h=\sum_i r_i\phi_i\), further separating the exponents by more
than \(2\max_i W(r_i)\) and choosing them above \(n_{h-1}+\max_iW(r_i)\).
In normal monomials in \(x,P\) the exponent intervals of all
nonzero \(r_i x^n\) are disjoint. Thus \(n_h=W(H_h)>n_{h-1}\).
Applying [integral selection with prescribed leading term](lane-W49-O-integral-selection.md)
in the filtration by the degree bounds \(n_h\), obtain
\(I=dR+(f+Ht)R\) with \(IS=S\), \(H=\alpha H_h+H'\),
\(0\ne\alpha\in k\), \(W(H')\le n_{h-1}\).
If \(IR'\) is proper, a simple quotient gives a nonzero image \(e\)
of 1 killed by a power of \(c\), by right clearing. At the detected
index, \((e(f+H't))_l\) either vanishes or has order at most \(A_h\)
by (1). The new term is nonzero there and has higher order, contradicting
\(e(f+Ht)=0\). This gives \(IR'=R'\). The original right ideal contains
a power of \(p\); monicity in \(P\) and commutation of \(F\) with
the squarefree part of \(p\) give \(I=R\) by the
[squarefree exponent calculation, (10)](lane-W49-W-mixed-weyl-boundary.md).

**A second-order family.** In (2) set \(m=2\) and take
\[
 f_2=cp(w),\qquad f_1\equiv-J(\partial c)p(w)\pmod {cD[w]},
                 \qquad f_0\in D[w],\qquad J\ge0.                      \tag{6}
\]
The assertion (3) holds. Indeed on a vector of top transverse degree
\(j\), the coefficient of degree \(j+1\) in \(eF\) is
\((j-J)e_j\,\overline{\partial c}^{\,2}p(w)\), by the right action
of \(c\) and \(b=(\partial c)Y\). Both coefficient factors are
invertible there. Thus \(ed=0\) forces \(j=J\).
This covers the [fixed Hermite example, (9)](lane-W51-J-triangular-weyl-divisors.md)
with \(J=1\), and the same family over every Nagata scalar field
\(L/\mathbb Q(s)\) using \(c=z_i-s\), by finite descent and right clearing.

**Failure of a uniform transverse degree.** Take any
characteristic-zero field \(k\), \(D=k[z,v,v^{-1}]\),
\(\partial z=1,\ \partial v=v\), \(c=z\), and the fixed divisor
\[
                      d=P-(z b^2-vb).                                   \tag{7}
\]
The differential operator ring is simple by the
[Laurent coefficient argument](lane-W51-J-triangular-weyl-divisors.md).
For \(N\ge1\) let \(b\) multiply by \(y\), \(z=\partial_y\), and
let \(v\) act by \(N\) times translation \(y\mapsto y+1\).
On \(y^j\), the right action of \(F=z b^2-vb\) has top possible
term \((j-N)y^{j+1}\) and all other terms of degree at most \(j\).
It sends \(k[y]_{\le N}\) into the span of \(y,\ldots,y^N\): both
terms of \(F\) have a final factor \(b\). Hence its kernel contains
a nonzero \(e_N\), whose degree is exactly \(N\) since each smaller
degree is raised. Extend to \(k[w,y]\) with the usual \(w\)-action
and \(P=-\partial_w\). This module is simple by the two Weyl
pairs. Now \(e_Nd=0\), \(e_Nc^{N+1}=0\), and \(e_Nc^N\ne0\).
The same divisor therefore admits no uniform \(J\). Its ambient ring
has finite right Krull dimension and satisfies the affine identity.
