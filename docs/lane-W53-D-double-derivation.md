# Prescribed generators from a double derivation on a right Ore domain

Let \(k\) be a central field of a right Ore domain \(A\), and \(Q\) its
division ring of right fractions. A *double derivation* is a \(k\)-linear
map \(\delta:A\to A\otimes_k A\) with
\(\delta(ab)=a\delta(b)+\delta(a)b\), where left multiplication acts on
the first tensor factor and right multiplication on the second.
Suppose some \(x\in A\) satisfies \(\delta(x)=1\otimes1\).

**Theorem.** If \(A\) is simple or noncommutative, then for every \(d,t\ne0\) and
\(f\in A\) there exist \(H,U,V\in A\) with
\[
                           1=dU+(f+Ht)V.                                \tag{1}
\]
One \(H\) works for any finite list of these data. There is no
restriction on the characteristic or the dimensions of the quotients
\(A/dA\). For the affine Stafford identity put \(t=ad,\ f=Bd\).

More generally, for any right Ore domain with such a double derivation,
failure for a finite list implies that for one of its divisors \(d\)
there is a simple right \(A\)-module \(M\) with a nonzero vector killed
by \(d\). Already over \(k[x]\), \(M\) is simple and finite dimensional.

*Proof.* A right Ore relation puts the derivative of any failed
generator into a fixed tensor subspace. Widely spaced powers of \(x\)
then force relations on a whole simple module. These relations produce
a finite-dimensional quotient.

The element \(x\) is transcendental over \(k\). Otherwise, applying
\(\delta\) to its monic minimal polynomial of degree \(l\ge1\) gives a
nonzero tensor: in the basis \(1,x,\ldots,x^{l-1}\) in both factors
the coefficient of \(1\otimes x^{l-1}\) is 1. Let \(K=k(x)\subseteq Q\).
All tensors below are over \(k\). For a right \(A\)-module \(M\) define
on \(M\otimes Q\) the operator
\[
       \Theta(v\otimes b)=v\otimes b x-vx\otimes b .
\]
For \(m\in M\) the map \(a\otimes b\mapsto ma\otimes b\) commutes
with \(\Theta\); we write \(mZ\) for its value at a tensor \(Z\).
For a fixed nonzero \(d\) set
\[
     S_d(a)=\delta a-(\delta d)d^{-1}a,\qquad
     E_d(a)=a\otimes1+\Theta S_d(a)\quad\in A\otimes Q.                \tag{2}
\]
If \(md=my=0\), then \(m S_d(y)=0\). Indeed choose \(q\ne0,b\in A\)
with \(yq=db\). Differentiating gives
\(m(\delta y)q=m(\delta d)b\), so the claimed equality follows on
right multiplication by \(q^{-1}\).

**The small simple quotient.** Form the right ideal \(J_d\) generated
by \(d\) and all \((1\otimes\lambda)E_d(a)\), with \(a\in A\) and
\(\lambda:Q\to k\) any \(k\)-linear functional. If \(J_d\) is proper,
take a simple quotient \(M\) of \(A/J_d\) with generator \(m\) the
image of 1. Functional separation gives
\[
                 mE_d(a)=0,\qquad ma\otimes1=-\Theta(mS_d(a))
                              \quad(a\in A).                            \tag{3}
\]
For each \(v=ma\in M\), equation (3) gives a unique tensor \(J(v)\)
with \(\Theta J(v)=v\otimes1\), and it belongs to \(M\otimes K\).
To see this, use a right \(K\)-basis of \(Q\) containing 1. On each
coordinate identify \(K\) with \(k(X)\) by \(x\mapsto X\).
There \(\Theta=X-R_x\), where \(R_x\) acts by \(v\mapsto vx\).
It is injective: clear a scalar polynomial denominator and take the
highest power of \(X\). Thus only the coordinate of 1 can occur.
Clearing a denominator \(p(X)\ne0\) in that coordinate and evaluating
\(\sum v_i X^i\mapsto\sum v_i x^i\) gives \(v p(x)=0\), since the
evaluation annihilates \((X-R_x)M[X]\).

From (2)–(3), \(J(ma)=-m S_d(a)\) and
\(S_d(ab)=S_d(a)b+a\delta b\). Consequently
\[
                     J(v)b-J(vb)=v\delta b\in M\otimes A .              \tag{4}
\]
Choose a nonzero \(v\in M\) with monic irreducible annihilating
polynomial \(h\in k[X]\). Such a vector exists in every nonzero
finite-dimensional cyclic \(k[x]\)-submodule by taking a simple
submodule. If \(l=\deg h\), the vectors \(v,\ldots,vx^{l-1}\)
are independent. In the coordinate \(K=k(X)\), the unique solution is
\[
       J(v)=\frac{1}{h(X)}
                  \left(\frac{h(X)-h(R_x)}{X-R_x}\right)v ,            \tag{5}
\]
where the inner fraction denotes polynomial division before applying
the operator. The coefficient of \(vx^{l-1}\) is \(1/h(X)\).
Choose a linear functional on \(M\) selecting that coefficient.
Because \(J(vb)\in M\otimes K\), applying the functional to (4) yields
\[
                      h(x)^{-1}b\in A+K\quad(b\in A).                  \tag{6}
\]
Put \(C=A\cap K\). Thus \(A=h(x)A+C\) and \(C\cap h(x)A=h(x)C\).
The ring \(C\) is a localization of \(k[x]\): a reduced fraction
\(p/q\in C\) gives \(1/q\in C\) by Bézout. Since \(vh(x)=0\),
the right ideal \(h(x)A\) is proper. Hence \(C/h(x)C=k[X]/(h)\)
under the natural map. The map \(C/h(x)C\to A/h(x)A\) is bijective
as a right \(k[x]\)-module. Right multiplication on \(v\) now gives
an isomorphism \(A/h(x)A\to vA=M\), since the source is already
simple over \(k[x]\). Also \(md=0\). A simple \(A\) cannot have this
module: a nonzero finite-dimensional unital representation is faithful
by simplicity, whereas \(k[x]\subseteq A\) is infinite dimensional.

**One multiplier.** Suppose \(J_d=A\) for each divisor in the list.
Choose finitely many elements \(a_i\in A\) so that for each \(d\),
the coefficients of the corresponding \(E_d(a_i)\), together with
\(d\), generate the unit right ideal. The union of the lists suffices.
We claim that \(H=\sum_i a_i x^{N_i}\) works for sufficiently large,
widely separated positive integers \(N_i\).

For each datum set \(y=f+Ht\). If \(dA+yA\ne A\), let \(m\) be the
image of 1 in a nonzero simple quotient of \(A/(dA+yA)\). Then
\(mS_d(y)=0\). The identity
\(\delta(x^n)=\sum_{j=0}^{n-1}x^j\otimes x^{n-1-j}\)
telescopes under \(\Theta\). It gives
\[
\begin{split}
 0 &=m\Theta\big(S_d(y)t^{-1}\big)\\
   &=\sum_i mE_d(a_i)x^{N_i}
      + m\Theta\big(S_d(f)t^{-1}+H(\delta t)t^{-1}\big)-mH\otimes1 .
                                                                         \tag{7}
\end{split}
\]
In the last term inside \(\Theta\), \(H\) multiplies only the first
tensor factor. Fix a right \(K\)-basis as above. In its coordinates,
all second factors of the unshifted tensors \(E_d(a_i)\) and of the
last two terms of (7) use finitely many rational functions in \(X\).
For the last two terms these functions can be fixed before choosing
\(H\), since \(\Theta\) adds only a right factor \(x\) or acts on the
first factor. Take one common polynomial denominator for these functions
over the whole list of data and a degree bound \(L\) for their cleared
numerators. In each basis coordinate the resulting vector polynomials
in (7) have disjoint allowed degree intervals \([0,L]\) and
\([N_i,N_i+L]\) on setting \(N_i=i(L+1)\) for \(i=1,2,\ldots\).
Thus \(mE_d(a_i)=0\) for every \(i\), contrary to the choice of the
coefficients generating with \(d\). This proves (1) and the obstruction
asserted for arbitrary domains.

**The nonsimple case.** In fact every nonsimple right Ore domain with
this double derivation is a localization of \(k[x]\). To prove this,
let \(I\) be a nonzero proper two-sided ideal, write \(B=A/I\), and
choose \(0\ne d\in I\). A bar on a tensor reduces its first factor
modulo \(I\). The map \(u\mapsto\overline{\delta u}\) on \(I\) is right
\(A\)-linear. Right Ore clearing therefore gives
\(\overline{\delta u}=g u\) for \(u\in I\), with
\(g=(\overline{\delta d})d^{-1}\in B\otimes Q\). Using \(u=ad\)
and cancelling \(d\) on the right yields, for every \(a\in A\),
\[
                  \overline{\delta a}=g a-\bar a g.                     \tag{8}
\]
At \(a=x\) this is \(g x-\bar x g=\bar1\otimes1\). Use the right
\(K\)-basis of \(Q\) as in (3), now with *left* multiplication by
\(\bar x\) in place of \(R_x\). Injectivity forces \(g\in B\otimes K\)
and denominator clearing gives a nonzero polynomial killing \(\bar1\)
under left multiplication by \(\bar x\). Let \(p\) be the monic minimal
polynomial of \(\bar x\), of degree \(l\ge1\). Formula (5) gives the
coefficient \(1/p(X)\) of \(\bar x^{l-1}\) in \(g\), in the independent
list \(\bar1,\ldots,\bar x^{l-1}\). By (8), \(g a\) belongs to
\(B\otimes(A+K)\); extraction gives \(p(x)^{-1}A\subseteq A+K\).
Thus \(A=p(x)A+C\), with \(C=A\cap K\). Since \(C\) is a localization
of \(k[x]\) and the kernel on \(k[x]\) is \((p)\), one has
\(I\cap C=p(x)C\): multiplying a fraction by its unit denominator
reduces this assertion to polynomials. Hence
\[
                I=p(x)A,\qquad A/I\cong k[X]/(p).                       \tag{9}
\]
Indeed, every inverted denominator is coprime to \(p\), since its
image is already a unit in the localization and cancelling any common
prime factor in \(I\cap k[x]\) would contradict minimality of \(p\).

For \(r\ge1\), the ideal \(I^r=p(x)^r A\) is nonzero and proper; the
equality follows from \(Ap(x)\subseteq p(x)A\). Each quotient by \(I^r\)
is commutative by (9). Their intersection is zero: a nonzero intersection
would itself contain \(q(x)\ne0\) by (9), and
\(q(x)/p(x)^r\in C\) for every \(r\ge1\). The exponent at a prime
factor of \(p\) is negative for large \(r\), whereas this prime is not
inverted in \(C\). Thus every commutator in \(A\) vanishes.

Finally if \(A\) is commutative, apply \(\delta\) to \(ax=xa\) and
map to \(Q\otimes_K Q\). The terms in \(\delta a\) cancel, giving
\(a\otimes1=1\otimes a\). A basis of \(Q\) over \(K\) containing 1
now gives \(a\in K\). Thus \(A=C\). This proves the dichotomy and
the noncommutative case of (1). Conversely the polynomial ring has
the double derivation with \(\delta x=1\otimes1\), which extends to
each of its localizations by the inverse rule; a nonfield localization
fails (1) at \(d=t\) any nonzero nonunit and \(f=0\).

**Universal matrix localizations.** Let \(K_0\) be any division ring
contained in a ring \(R_0\). Adjoin indeterminates in an infinite set
\(X\) freely to \(R_0\) subject only to commuting with \(K_0\), then invert
any set of square matrices over this tensor ring by universal
localization. If the resulting unital ring \(A\) is a nonzero right
Ore domain, then (1) holds simultaneously for every finite list.
In fact any \(x\in X\) outside the finite supports of the data is a
valid choice of \(H\). This includes the right principal Bézout domains
of arbitrary Krull dimension described in Cohn's rational-hull
construction. A right principal ideal domain is right Ore: two
disjoint nonzero principal right ideals would embed \(A^2\) in \(A\),
contradicting finite uniform dimension of the Noetherian module \(A_A\).
[Cohn, Oberwolfach 18/1986, “The rational hull of a semifir”, printed p. 4](https://oda.mfo.de/bitstream/handle/mfo/876/full-text.pdf?isAllowed=y&sequence=1)

For this assertion use \(A\otimes_{K_0}A\) as outer bimodule. Send
\(x\) to \(1\otimes1\) by a derivation killing \(R_0\) and all
other letters. The defining relations hold since
\(a\otimes1=1\otimes a\) for \(a\in K_0\).
This derivation extends to the localization: use the homomorphism
to upper triangular pairs with two identical diagonal entries and
the derivative above the diagonal. A matrix with invertible diagonal
blocks is invertible there, its upper block on inversion being
\(-U^{-1}(\delta U)U^{-1}\). Each datum uses finitely many letters,
including the supports of the inverted matrices in its expression.
For a fresh \(x\), differentiating \((f+xt)q=db\) as above gives
\[
                       1\otimes tq=d\delta b-(f+xt)\delta q.           \tag{10}
\]
Since \(tq\ne0\), a left \(K_0\)-linear functional
\(A\to K_0\) taking it to 1 extracts (1) in the original order.
This argument also works for a ring with a classical right quotient
ring at any two-sided regular \(d\) and any nonzero \(t\), using a
regular right denominator \(q\). The nonzero ring contains the image
of \(K_0\) as a division subring.

**A limit of the hypothesis.** The characteristic-zero first Weyl
algebra \(W=k\langle z,P\mid [P,z]=1\rangle\) satisfies (1), but has
no double derivation with a slice over \(k\).
[Weyl affine theorem](lane-W46-W-common-weyl-direction.md)
Identify the outer bimodule with the regular left module of
\(W\otimes_k W^{\rm op}\). Write \(L_a,R_a\) for the two actions and
put \(X=L_z-R_z,\ Y=L_P-R_P\). For any double derivation, its values
\(p=\delta z,q=\delta P\) satisfy \(Yp=Xq\) by the defining relation.
The commuting pair \(X,Y\) has respective Weyl partners \(L_P,-R_z\):
these commute with each other, with the opposite position, and have
commutator 1 with their own position. The linear change is invertible.
In the normal basis with the partner powers on the right, the
coefficient ring is \(k[X,Y]\). Comparing coefficients in \(Yp=Xq\)
therefore gives \(p=Xu,q=Yu\) for a single tensor \(u\).
The derivation is inner, \(\delta a=au-ua\).
For any \(a\in W\), take the commutative field \(k(a)\) in the
fraction division ring. Project its first tensor factor left
\(k(a)\)-linearly onto \(k(a)\) fixing 1, project the second right
\(k(a)\)-linearly in the same way, and multiply their images.
This functional sends \(au-ua\) to zero and \(1\otimes1\) to one.
Thus no inner double derivation has a slice.
