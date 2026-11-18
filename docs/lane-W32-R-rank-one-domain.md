# A rank-one domain for the unrestricted affine identity

Let \(R\) be a nonzero simple right Noetherian ring, with centre \(k\).
Its classical right quotient ring is \(Q=M_n(D)\) for a division ring
\(D\). We use columns over \(D\) on the right and rows over \(D\) on the
left. The field \(k\) embeds in \(Z(D)\). Choose any \(c\in R\) of
matrix rank one. Such an element exists by clearing a regular right
denominator of a rank-one matrix in \(Q\). Write \(c=uv\) with a
nonzero column \(u\) and a nonzero row \(v\). Set
\[
 P=Ru,\qquad L=vR,\qquad A=vRu\subset D,\qquad T=k+A\subset D .         \tag{1}
\]
Throughout, products of additive subgroups denote **finite sums** of
products. A regular element is regular on both sides.

**Theorem 1.** The unital domain \(T\) is right Ore with quotient
division ring \(D\). If \(1\in A\), then \(T=A\) is simple. Otherwise
\(A\) is its only nonzero proper two-sided ideal and \(T/A=k\).
The following two statements are equivalent.

1. For every regular \(d\in R\), \(0\ne a\in R\) and \(B\in R\) there
   are \(H,U,V\in R\) with \(1=dU+(B+Ha)dV\).
2. For every \(0\ne\delta,\alpha\in T\) and \(\beta\in T\), there is
   \(\eta\in T\) such that
   \[
                    A\subset\delta T+(\beta+\eta\alpha)\delta T .       \tag{2}
   \]

In (2) one can in fact choose \(\eta\in A\) and obtain
\(A=\delta A+(\beta+\eta\alpha)\delta A\). In statement 1 one can
choose \(H\) of matrix rank at most one. The single domain \(T\)
serves every input triple in \(R\), including singular \(a\).

The proof views a row modulo \(\delta L\) as a torsion module over
\(R\), and a column modulo \(dP\) as a torsion module over \(T\).
The products in (1) send generators of these two modules back to the
original rings.

## Rows, columns and right denominators

Simplicity gives \(R c R=R\). In particular there are finitely many
\(p_j\in P,\ l_j\in L\) such that
\[
                 1_Q=\sum_j p_j l_j,\qquad PL=R,\quad LP=A.            \tag{3}
\]
It follows that \(P\) spans all columns over \(D\) and \(L\) spans
all rows. The spaces \(P,L\) are respectively right and left
\(T\)-modules: \(p(l p')=(p l)p'\) and \((l p')l'=l(p'l')\).
Equation (3) gives \(PA=P,\ AL=L,\ A^2=A\). It also shows that \(P\)
is finitely generated over \(T\), with generators \(p_j\), since
\(p=\sum_j p_j(l_jp)\). The module \(L=vR\) is cyclic over \(R\).

For \(0\ne a_0=vru\in A\), the matrix \(u a_0 v\) is nonzero and
lies in \(R\), since it is \(crc\). Hence
\[
                    A a_0 A=vR(u a_0 v)Ru=vRu=A .                     \tag{4}
\]
Thus \(A\) is a simple ring, possibly without identity. It is
nonzero by (3), and an ideal in \(T\). Every nonzero ideal of \(T\)
meets \(A\) since \(T\) is a domain. If \(1\notin A\), then
\(A\cap k=0\), giving the asserted ideal structure.

For \(z\in D\) choose \(q\in Q\) with \(vq=zv\). Clear a regular
right denominator \(s\in R\) so that \(qs\in R\). Since \(vs\ne0\)
and \(P\) spans all columns, some \(r\in R\) has
\[
                   b=vsru\ne0,\qquad zb=v(qs)ru\in A,\quad b\in A .    \tag{5}
\]
This realizes every \(z\) as a right fraction. Applied to
\(z=\delta^{-1}\alpha\), (5) gives the right Ore condition. The
product on \(A\) identifies it with the local algebra at \(c\):
\(crc\mapsto vru\) carries \((crc)\mathbin{\star}(csc)=cr c s c\)
to ordinary multiplication. This construction does not require
\(c\) to be an idempotent. [Aranda Pino et al., §2, p. 621](https://ems.press/content/serial-article-files/38310#page=11)

## The two transfers

Assume statement 1. Given data in (2), the cyclic right \(R\)-module
\(N=L/\delta L\) is Goldie-torsion. Indeed each of \(L,\delta L\)
localizes to the full simple row module over \(Q\), so the quotient
localizes to zero. Equivalently, for \(l\in L\) write
\(l=\delta v q\) with \(q\in Q\), then clear a regular right
denominator of \(q\). Choose any \(p\in P\setminus\{0\}\) and
\(l_0\in L\setminus\{0\}\). The outer product
\(p\alpha\delta l_0\in R\) is nonzero. Prescribed generation in \(N\),
equivalent to statement 1, gives \(y\in L\) with
\[
 \begin{aligned}
 L&=\delta L+\big(\beta\delta l_0+y(p\alpha\delta l_0)\big)R,\\
  &=\delta L+(\beta+(yp)\alpha)\delta L .                               \tag{6}
 \end{aligned}
\]
The second equality holds by inclusion in \(L\) and containment of
the preceding generator. Right multiplication by \(P\) gives the
strengthening of (2) with \(\eta=yp\in A\).
[Prescribed torsion-module generation, Theorem S](cyclic-critical-reduction-2026-10-31.md)

For the converse we use the following consequence of (2) in the
right Ore domain \(T\). For every finitely generated torsion right
\(T\)-module \(C\), \(x\in C\) and \(0\ne t\in T\), some \(h\in C\)
satisfies
\[
                              CA\subset(x+ht)T .                        \tag{7}
\]
Here torsion means that each element has a nonzero right annihilator.
To merge two elements \(x_0,x_1\), take \(b\ne0\) killing both,
using right Ore. By (2) with \((\delta,\alpha,\beta)=(b,t,0)\),
\(A\subset bT+\eta t bT\). For \(z=x_0+x_1\eta t\),
this gives \(x_1 A\subset zbT\), hence \(x_0 A\subset zT\)
because \(\eta t A\subset A\). Thus \((x_0T+x_1T)A\subset zT\).
Starting with \(x\), merge a finite generating list this way.
Whenever \(C_{\rm old}A\subset x_0T\), the step retains
\(C_{\rm old}A^2\), which equals \(C_{\rm old}A\) by (3). The
successive sources remain in \(x+Ct\), proving (7).

Given a regular \(d\), nonzero \(a\) and offset \(B\) in \(R\), put
\(C=P/dP\). It is finitely generated over \(T\) by (3). Since \(d\)
is invertible in \(Q\), each \(d^{-1}p\) is a finite right
\(D\)-linear combination of the \(p_j\). Clearing their common right
denominator in \(T\) proves that \(C\) is torsion. Also \(CA=C\).
Choose \(p_0\in P\) with \(adp_0\ne0\), then \(l\in L\) with
\(t=l a d p_0\ne0\), using the two span statements. Apply (7) at
the class \(x=Bd p_0+dP\) and lift the resulting \(h\) to \(p\in P\).
We get
\[
 \begin{aligned}
 P&=dP+\big(Bd p_0+p(l a d p_0)\big)T,\\
  &=dP+(B+(p l)a)dP,\\
 R&=dR+(B+(p l)a)dR .                                                   \tag{8}
 \end{aligned}
\]
The last line follows by multiplying by \(L\) and using \(PL=R\).
Here \(H=p l\in R\) has rank at most one. Membership of \(1\)
gives the integral \(U,V\) in the stated order. \(\square\)

## A test for failure

**One-element criterion.** For the fixed \(A\) in (1), the two
statements of Theorem 1 are also equivalent to
\[
        \text{for every }0\ne s\in A\text{ there is }h\in A
                      \text{ with } A=sA+hsA .                         \tag{9}
\]
This requires only the ordinary multiplication of nonzero elements
in the domain \(A\), which may lack an identity.

*Proof.* Equation (6) with \(\delta=s,\ \beta=0,\ \alpha=1_T\)
gives (9). Conversely take \(0\ne\delta,\alpha\in T\) and a fixed
\(0\ne b\in A\). Use (9) at the nonzero element
\(s=\delta b\alpha\delta\in A\). Its two occurrences give
\[
                  sA\subset\delta T,\qquad
               hsA=(h\delta b)\alpha\delta A
                            \subset (h\delta b)\alpha\delta T .        \tag{10}
\]
This is precisely (2) with zero offset. Only that case is used to
prove (7), which gives (8) for every offset in \(R\). \(\square\)

**Corollary 2.** If the least nonzero ideal \(A\) needs more than
two generators as a right ideal of \(T\), statement 1 fails for
\(R\). More precisely, for every \(0\ne\delta\in A\), statement 1
implies \(A=\delta T+\eta\delta T\) for some \(\eta\in A\).
Take \(\alpha=1,\ \beta=0\) in (2); both generators belong to \(A\).
If \(A\) is proper it cannot be principal: \(A=bT\) would give
\(b\in A^2=bA\), forcing \(1\in A\) by cancellation.

For \(R\) a domain and \(0\ne c\in R\), choose \(u=1,\ v=c\).
Then \(A=cR\) and \(T=k+cR\). The least number of generators of \(A\) as a right ideal of \(T\)
equals the least number of terms in
\[
                         1=\sum_j r_j c s_j,\qquad r_j,s_j\in R .       \tag{11}
\]
Indeed generators \(cr_j\) of \(A\) over \(T\) extend on the right
by \(L=cR\), giving \(cR=\sum_j c r_j cR\). Cancel \(c\) to get (11).
Conversely (11) yields \(cR=\sum_j c r_j cR=\sum_j(cr_j)A\).
Thus the test is necessary even in a domain. The reduction leaves
(9) to be proved for each such \(A\). Simplicity gives the finite
sums in (4) without giving the two prescribed summands in (9).
[Fullness-length obstruction, §4](integral-marked-obstructions-2026-11-01.md)

## Right Noetherianity of the auxiliary domain

**Proposition 3.** The ring \(T\) is right Noetherian if and only if
for every right \(R\)-submodule \(U\subset L\) the following space
is finite-dimensional over \(k\):
\[
              \{a\in A:aL\subset U\}\big/UP .                          \tag{12}
\]
For \(R\) a domain with \(u=1,\ v=c\), this is equivalent to finite
\(k\)-dimension of the kernel of right multiplication by \(c\) on
every cyclic right \(R\)-module.

*Proof.* For any right \(T\)-ideal \(X\subset A\), the group \(XL\)
is a right \(R\)-submodule of \(L\). For fixed \(U\), write
\(S_U=\{a\in A:aL\subset U\}\). The ideals with \(XL=U\) are exactly
the intermediate \(k\)-spaces
\[
                               UP\ \subset X\ \subset S_U .            \tag{13}
\]
Indeed \(XA=(XL)P\subset X\), \((UP)L=U\), and \(S_U A\subset UP\).
The last inclusion makes every intermediate space stable under \(T\).
The cyclic \(R\)-module \(L\) is Noetherian. In an ascending chain
of ideals \(X\) the submodules \(XL\) therefore stabilize, and (13)
proves that \(A_T\) is Noetherian exactly under (12). The quotient
\(T/A\) is zero or \(k\), which gives the criterion for \(T\).
In the domain case \(P=R,\ L=cR,\ UP=U\) and \(aL\subset U\)
means \(ac\in U\). Left multiplication by \(c\) identifies \(R_R\)
with \(cR\), giving the cyclic-module formulation. \(\square\)

For example let \(R\) be the rational second Weyl algebra, with
\(y_i x_i-x_i y_i=1\) and commuting generators of different indices.
On the cyclic right module \(\mathbb Q[y_1,y_2]\), \(y_i\) acts by
multiplication and \(x_i\) by differentiation. For \(c=x_1\) the
kernel contains \(\mathbb Q[y_2]\). Thus the auxiliary domain
\(\mathbb Q+x_1R\) is not right Noetherian. The affine identity
holds in \(R\) by the Weyl theorem, so (2) holds in this domain.
[Weyl application](core-theorem.md)
