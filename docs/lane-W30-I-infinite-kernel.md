# An infinite operator kernel at a finite-centre critical quotient

Does simplicity and right Noetherianity bound the dimension of the
kernel of a regular operator on simple quotients of its critical
module? Such a bound was used in the finite-centre trace-domain proof.
[Orbit-kernel bound (5)](lane-W30-F-trace-operators.md)

Inside an algebraic closure of \(\mathbb F_5\), put
\[
 K_2=\bigcup_{n\ge0}\mathbb F_{5^{2^n}},\qquad
 K_3=\bigcup_{n\ge0}\mathbb F_{5^{3^n}},\qquad K=K_2K_3 .
\]
Let \(\sigma\) be the fifth-power map on \(K_2\) and the identity on
\(K_3\). Define \(\tau\) by interchanging their roles. Coprime degrees
give linear disjointness at each finite level, so these commuting
automorphisms exist. Set
\[
 B=K[w^{\pm1};\tau],\qquad R=B[u^{\pm1};\sigma],\qquad
 wc=\tau(c)w,\quad uc=\sigma(c)u,\quad uw=wu,\quad d=u-1 .
\]
All modules are right modules.

**Proposition.** The ring \(R\) is a simple Noetherian domain of centre
\(\mathbb F_5\), with a trace nonzero at \(1\). Its quotient \(N=R/dR\)
is \(1\)-critical. There is a simple quotient \(S\) of \(N\) for which
\[
       \dim_{\operatorname{End}_R(S)}\ker_S(\,\cdot d\,)=\infty .
\]
Every division subring of \(R\) is algebraic over \(\mathbb F_5\).
For all \(d_0,a\ne0\) and \(b\in R\), there are \(H,U,V\in R\) with
\(1=d_0U+(b+Ha)d_0V\).

*Proof.* The action of \(\mathbb Z^2\) on \(K\) is faithful: if
\(\sigma^i\tau^j=1\), restriction to the two towers makes \(i\)
divisible by every \(2^n\) and \(j\) by every \(3^n\). Commutation
with \(K\) therefore puts each central element in \(K\), where the
common fixed field is \(\mathbb F_5\) since \(\sigma\tau\) is Frobenius.
Iterated skew Laurent extension gives a Noetherian domain. Simplicity
and the prescribed identity follow from the faithful field
crossed-product theorem with the amenable group \(\mathbb Z^2\).
[Crossed-product theorem, Theorem A](multiaffine-crossed-products-2026-10-31.md)

On each finite subfield of \(K\), the normalized trace to \(\mathbb F_5\)
is defined because its degree divides some \(2^n3^m\). These traces are
compatible in towers, invariant under \(\sigma,\tau\), and take \(1\)
to \(1\). Applying the resulting map on \(K\) to the group-degree-zero
coefficient gives a trace on \(R\): the two products of opposite
monomials have constant coefficients related by a group automorphism.
In the lexicographic order on \(\mathbb Z^2\), the extreme degrees of a
product add, so a unit must be a monomial. A monomial of nonzero degree
and its sum with \(1\) cannot both be units. Thus every division
subring lies in \(K\).

Writing coefficients on the right of powers of \(u\) identifies \(N\)
with \(B\), acting on itself regularly on the right, with \(u\) acting
by \(\sigma^{-1}\). Every nonzero submodule contains \(aB\) for some
\(0\ne a\in B\). Division at both Laurent ends makes \(B/aB\)
finite dimensional over \(K\), so every proper quotient of \(N\) has
finite length. The \(\sigma\)-invariant right ideals
\((w-1)^nB\) form a strictly descending chain by cancellation and
the noninvertibility of \(w-1\). Thus \(N\) is \(1\)-critical.

The quotient by \((w-1)B\) identifies \(S\) with \(K\), with \(u,w\)
acting by \(\sigma^{-1},\tau^{-1}\). It is simple under right
multiplication by \(K\). Its endomorphisms are multiplications by
common fixed scalars, so \(\operatorname{End}_R(S)=\mathbb F_5\).
The kernel of \(d\) contains \(K_3\), of infinite dimension over
\(\mathbb F_5\). \(\square\)
