# Affine generation and simplicity in right Noetherian algebras with a double derivation

Let \(A\) be a nonzero associative unital algebra over a central field
\(k\). A double derivation \(\delta:A\to A\otimes_k A\) satisfies
\(\delta(ab)=a\delta(b)+\delta(a)b\), with outer multiplication, and
is \(k\)-linear. Suppose \(\delta(x)=1\otimes1\) for some \(x\in A\).
An element is regular if both its left and its right annihilator are zero.

**Theorem.** If \(A\) is right Noetherian, it is either a localization
of \(k[x]\) or a noncommutative simple ring. In the latter case every
finite list of regular \(d_i\), arbitrary \(f_i\), and nonzero \(t_i\)
in \(A\) admits a single \(H\in A\) and cofactors \(U_i,V_i\in A\) with
\[
                         1=d_iU_i+(f_i+Ht_i)V_i.                         \tag{1}
\]
In particular \(f_i=B_i d_i,\ t_i=a_i d_i\) gives the affine Stafford
identity for arbitrary nonzero \(a_i\), including zero divisors.
The same conclusions hold for every right Goldie algebra, meaning
that the right regular module has finite uniform dimension and its
right annihilators satisfy the ascending chain condition. A
localization of \(k[x]\) satisfies the unrestricted (1) exactly when
it is a field.

*Proof.* First show that a nonzero pair of elements can always be
joined by a power of \(x\). This gives primeness and classical
fractions. To select a multiplier at a singular tail, differentiate
the second tensor factor of a right Ore relation. A coefficient of
the resulting tensor extracts a power of \(x\) without a tail factor.

**Primeness.** In any directly finite \(A\) as above, every nonzero
polynomial in \(x\) is regular. Direct finiteness means that \(ab=1\)
implies \(ba=1\). Transcendence follows by differentiating a monic
minimal polynomial, since before its degree the powers of \(x\) are
independent in each tensor factor. For a monic irreducible \(p\in k[X]\)
of degree \(l\), either \(p(x)\) is a unit or both principal one-sided
ideals it generates are proper. Their contractions to \(k[x]\) then
equal \((p)\). If \(p(x)b=0\), differentiate and reduce the first
factor modulo \(p(x)A\). The resulting coefficient of \(x^{l-1}\)
in the independent list \(1,x,\ldots,x^{l-1}\) of that quotient
is \(b\), hence \(b=0\). For \(b p(x)=0\) use the second factor
modulo \(A p(x)\), obtaining the same conclusion. Factorization over
\(k\) proves regularity.

Write \(r(a)\) for the tensor rank of \(\delta a\), the least number
of simple tensors in an expression for it, with \(r(0)=0\).
For \(a,b\ne0\) and every \(N>r(a)+r(b)\),
\[
                            a x^N b\ne0.                                 \tag{2}
\]
Indeed the derivative of this product has a middle sum
\(\sum_{j=0}^{N-1}a x^j\otimes x^{N-1-j}b\) of rank exactly \(N\):
the two lists are each independent by polynomial regularity. The other
two terms together have rank at most \(r(a)+r(b)\). This proves (2)
and hence primeness. Every right Noetherian ring is right Goldie. Finite right uniform
dimension already gives direct finiteness: if \(ab=1\), then
\(A=bA\oplus(1-ba)A\) with \(bA\cong A_A\), so \((1-ba)A=0\).
The resulting prime right Goldie ring has
classical right quotient \(Q\) simple Artinian. Every nonzero two-sided
ideal contains a regular element: it meets every nonzero right ideal
by primeness, and an essential right ideal contains a regular element
by Goldie's theorem. [Right Goldie facts](core-theorem.md)

**The nonsimple case.** Put \(K=k(x)\subset Q\) using regularity. For a
nonzero proper two-sided ideal \(I\), choose regular \(d\in I\). The
proof of the [ideal classification, (8)–(9)](lane-W53-D-double-derivation.md)
applies verbatim with this \(Q\): right Ore clearing expresses the
reduced derivative as \(\overline{\delta a}=g a-\bar a g\),
where \(g=(\overline{\delta d})d^{-1}\). The only inverses used
there are those of \(d\), regular right denominators and nonzero
polynomials in \(x\). The right \(K\)-vector space \(Q\) still has
a basis containing 1. Thus \(I=p(x)A\) and \(A/I\cong k[X]/(p)\)
for a monic polynomial of positive degree. The powers of \(I\) remain
nonzero since \(p(x)\) is regular. Their intersection is zero by
the same exponent argument in the localization \(A\cap K\) of \(k[x]\):
any nonzero intersection would itself contain a nonzero polynomial
divisible in that localization by every power of \(p\). Consequently
\(A\) is commutative, and primeness makes it a domain. Differentiating
\(ax=xa\) and passing to \(Q\otimes_K Q\) puts every \(a\) in \(K\),
as in the cited proof. This last argument applies also to a commutative
simple ring. The converse for a nonfield localization follows on
taking a nonzero nonunit \(d=t\) and \(f=0\).

**Selection at singular tails.** Suppose \(A\) simple. The double
derivation extends to \(Q\to Q\otimes_k Q\) by universal localization
at regular elements: use the upper triangular representation with
two equal diagonal blocks and the derivative in the upper block.
For each regular \(d\) put
\[
 S_d(a)=\delta a-(\delta d)d^{-1}a,qquad
 E_d(a)=a\otimes1+\Theta S_d(a),\qquad
 \Theta(u\otimes v)=u\otimes vx-ux\otimes v .                          \tag{3}
\]
Both tensors belong to \(A\otimes_k Q\). For an element \(m\) of a
right module, write \(m(u\otimes v)=mu\otimes v\).
The right ideal generated by \(d\) and all the first-factor coefficients
of \(E_d(a)\), \(a\in A\), is \(A\). Here coefficients are obtained by
applying arbitrary \(k\)-linear functionals in the second factor.
The [small simple quotient proof, (2)–(6)](lane-W53-D-double-derivation.md)
uses only regularity of \(d\), regular right denominators and the field
\(K\) in \(Q\). In particular a proper ideal would give a nonzero
finite-dimensional unital right \(A\)-module already simple over
\(k[x]\). This contradicts simplicity since \(A\) contains \(k[x]\).

An empty list is vacuous. For a nonempty finite list choose common \(a_1,\ldots,a_r\in A\) whose
coefficients in (3) generate with each corresponding \(d\). For
\(H=\sum_i a_i x^{N_i}\), suppose \(m\) is the nonzero image of 1 in
a simple quotient of \(A/(dA+yA)\) at some datum \(y=f+Ht\). From
\(yq=db\) with \(q\) regular, differentiating and using \(md=my=0\)
gives \(m S_d(y)=0\), as in the domain proof. All products below
preserve their indicated order.

The elements \(x^j t\), \(j\ge0\), are \(k\)-linearly independent
because \(t\ne0\) and every nonzero polynomial in \(x\) is regular.
There is a \(k\)-linear functional \(\lambda:Q\to k\) which vanishes
on all second factors of one fixed tensor expression for \(\delta t\)
and satisfies \(\lambda(x^j t)=1\) at a single index \(j=s\),
zero at all others. Indeed the intersection of the finite span of
those factors with \(k[x]t\) is supported on finitely many indices.
Choose \(s\) outside them and extend the compatible functional from
the sum of the two spaces. Define
\[
                           L(v)=(1\otimes\lambda)\delta v\quad(v\in Q).
\]
Leibniz gives \(L(x^N t)=x^{N-1-s}\) for \(N>s\), and zero for
\(0\le N\le s\). For any fixed \(v\in Q\) and \(N>s\),
\[
                 L(v x^N t)=v x^{N-1-s}+b_{v,N},                        \tag{4}
\]
where the errors \(b_{v,N}\) lie in the fixed finite-dimensional span
of the first factors in \(\delta v\). They come from
\((1\otimes\lambda)((\delta v)x^N t)\).

Expand \(S_d(y)\) using the product rule in (3). For \(N_i>s\) put
\(n_i=N_i-1-s\). Apply \(1\otimes L\) to \(mS_d(y)=0\). Equations
(3)–(4) give
\[
 0=\sum_i\left(mS_d(a_i)x^{n_i}
          +\sum_{j=0}^{n_i-1} ma_i x^j\otimes x^{n_i-1-j}\right)+Z.    \tag{5}
\]
The second factors in \(Z\) lie in a fixed finite-dimensional
\(k\)-subspace of \(Q\), independent of the exponents and of \(m\).
Specifically (4) gives such errors for the second factors of
\(S_d(a_i)\); \(S_d(f)\) and \(\delta t\) contribute the images
under \(L\) of their finitely many second factors. The term
\(H\delta t\) has \(H\) on the first factor only. The inner sum in
(5) comes from \(a_i\delta(x^{N_i})t\); it is empty if \(n_i=0\).

Applying \(\Theta\) to the inner sum gives
\(ma_i\otimes x^{n_i}-ma_i x^{n_i}\otimes1\). Thus
\[
                          0=\sum_i mE_d(a_i)x^{n_i}+Z',                 \tag{6}
\]
where the second factors of \(Z'\) are again in a fixed finite space:
they belong to the previous space, its right multiple by \(x\), or
\(k\cdot1\). In a right \(K\)-basis of \(Q\), clear the finitely many
rational denominators in the coordinates of that space and of the
\(E_d(a_i)\). After clearing, their polynomial degrees are bounded
by a fixed integer \(B\). Each datum has its own \(s,B\), chosen before
\(H,m\). Choose \(N_1>1+\max(s+B)\) and successive gaps larger than
every \(B\). In (6) the resulting intervals \([n_i,n_i+B]\) are disjoint
from each other and from \([0,B]\). Hence every \(mE_d(a_i)=0\), contrary
to the generating condition in (3). This proves (1).
