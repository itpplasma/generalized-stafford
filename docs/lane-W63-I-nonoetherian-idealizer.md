# A quadratic divisor with no right Noetherian intermediate idealizer

There is a simple left and right principal ideal domain \(R\) and a
nonzero \(d\in R\) such that \(Y=R/dR\) has composition length two.
For every unital ring
\[
       dR\subseteq U\subseteq P_d=\{r\in R:r dR\subseteq dR\},          \tag{1}
\]
the module \(Y_U\) is cyclic. Even after removing its entire
submodule killed by \(dR\), the quotient is not Noetherian over
\(U\). In particular no \(U\) in (1) is right Noetherian.
This tests enlarging the domain in the
[ordinary cyclicity criterion](lane-W63-C-unmarked-ore-domain-test.md)
while preserving its trace ideal and its integral witnesses.

*Proof.* Use two distinct translation orbits of poles to restrict
the endomorphisms of a nonsplit extension. Its simple quotient then
has infinitely many independent maps that do not lift.

Let \(D_0\) be the quotient division ring of the rational quantum
torus on invertible \(u,w\) with \(wu=2uw\). It exists by the skew
Laurent construction. Write \(C=\{b\in D_0:bu=ub\}\).
The powers \(w^j\), \(j\ge0\), are right independent over \(C\):
they are eigenvectors of the right \(C\)-linear map
\(a\mapsto uau^{-1}\) at the distinct rational eigenvalues
\(2^{-j}\). Adjoin a central variable \(s\) and put
\(D=D_0(s)\), the Ore division ring of rational functions.
Let \(\sigma(s)=s+1\), fixing \(D_0\), and put \(\tau=\sigma^{-1}\).
Then \(D^\tau=D_0\). Indeed in the Laurent expansion at infinity
the difference of a leading term \(a s^m\), \(m\ne0\), starts
with \(-ma s^{m-1}\). In degree zero first subtract its constant.

Take \(R=D[X^{\pm1};\sigma]\), with \(Xb=\sigma(b)X\).
The skew polynomial division algorithm on both sides, followed by
inverting \(X\), gives principal ideals. The ring is simple:
shift a nonzero least-support element of a two-sided ideal to have
nonzero constant term, then commute with \(s\). Every nonzero degree
moves \(s\) by a nonzero integer, so minimality leaves an invertible
constant. Define
\[
   \gamma={1\over s}+{u\over s-1/2},\qquad
                       d=(X-1)\gamma^{-1}(X-1).                        \tag{2}
\]
On the right \(D\)-space with basis \(e_1,e_2\), define the right
action by \(X\) to be \(\tau\)-semilinear, with
\[
                   e_1 X=e_1,\qquad e_2 X=e_2+e_1\gamma .              \tag{3}
\]
It is invertible and defines a right \(R\)-module. The vector \(e_2\)
generates, since \(e_2(X-1)=e_1\gamma\), and \(e_2d=0\). Both the
highest and lowest coefficients of \(d\) in degrees two and zero
are nonzero. Right reduction by its shifts gives representatives on
degrees zero and one, independent since the width of a nonzero product
adds. Thus (3) identifies this module with \(Y=R/dR\). The lower
line and the quotient are both the simple module \(V=eD\) with
\(eX=e\). Write \(\pi:Y\to V\) for the quotient with \(\pi(e_2)=e\).

For \(h\in D\) the sum of residues of \(\tau h-h\) on each rational
orbit \(a+\mathbb Z\) is zero. Expand at each point in the central
variable \(s-a\) and take its coefficient at exponent minus one;
translation shifts this coefficient to the next point, so the sum
telescopes. These sums are finite: a nonzero polynomial denominator
in \(D_0[s]\) can vanish at only finitely many rational numbers,
by applying a nonzero rational coordinate to its coefficients.
In particular \(\gamma\) is not an additive difference, by its
residue at the integer orbit. A splitting of \(\pi\) would give a
fixed lift \(e_2+e_1 h\) of \(e\) under \(X\), requiring
\(\tau h-h=-\gamma\). Thus the extension is nonsplit; its lower
line is its unique simple submodule and its unique nonzero proper
submodule.

Every endomorphism preserves the lower line. Write its columns as
\(e_1 a\) and \(e_1 h+e_2 b\). Commutation with \(X\) gives
\[
              a,b\in D_0,\qquad \tau h-h=a\gamma-\gamma b.              \tag{4}
\]
The integer orbit forces \(a=b\); the half-integer orbit forces
\(au=ub\). Now \(a=b\in C\) and \(h\in D_0\); conversely all these
choices work. Every map \(Y\to V\) kills the lower line, since a
nonzero restriction would split the extension. The maps are precisely
\(e_2\mapsto e c,\ e_1\mapsto0\) for \(c\in D_0\).
Precomposition by (4) acts on these coefficients by right
multiplication by \(b\in C\).

For a right \(R\)-module \(N\) write \(K(N)=\{n:nd=0\}\).
This is its submodule killed by \(dR\) upon restricting to \(U\).
Evaluating at \(e_2\) identifies
\(\operatorname{Hom}_R(Y,N)\) with \(K(N)\). Right multiplication
by \(r\in P_d\) corresponds to precomposition by the endomorphism
sending \(e_2\) to \(e_2r\). This identifies
\(P_d/dR=\operatorname{End}_R(Y)\) in the stated multiplication order.
It follows from (4) that \(K(V)=eD_0\) and
\(\pi K(Y)=eC\). The quotient \(Y/K(Y)\) maps onto \(V/eC\), which
contains the \(U\)-submodule \(eD_0/eC\). In this submodule the
successive right \(C\)-spans of \(w,w^2,\ldots\) give a strictly
ascending chain of \(U\)-submodules for every \(U\) in (1).

Finally \(e s d=-e(\tau(\gamma^{-1})-\gamma^{-1})\ne0\) in \(V\)
by (2). Therefore \(e_2 s d\) generates \(Y\): its image in the
simple quotient is nonzero and the extension is nonsplit. Hence
\(Y=e_2 s dR\) is cyclic already over the smallest unital ring
containing \(dR\). A right Noetherian \(U\) would make every
quotient of this cyclic module Noetherian, contradicting the chain.
The full affine identity in \(R\) also follows at every nonzero
divisor from the [core theorem](core-theorem.md): every principal quotient
has finite right \(D\)-dimension by Laurent division and the
centre contains \(\mathbb Q\).
