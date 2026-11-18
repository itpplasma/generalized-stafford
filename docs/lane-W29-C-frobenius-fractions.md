# Fraction fields at algebraic points of the Frobenius covering model

Can the covering model contain a simple right Noetherian domain with the
same failure of generation? Let \(K\) be algebraically closed of
characteristic \(p>0\), let \(O=K[z^{\pm1/p^\infty}]\), and set
\[
 B=O[u^{\pm1};\phi],\qquad c u=u c^p,\qquad t=u^h-z,\qquad q=p^h
 \quad (h\ge1).
\]
Coefficients in a Laurent expansion stand on the right. Evaluation at
\(z=\alpha\in K^\times\), including all unique \(p\)-power roots, gives
a homomorphism \(\rho_\alpha:B\to K[u^{\pm1};\phi]\).
The covering model uses \(h=1\) for \(p\ge3\) and \(h=2\) for \(p=2\).
In that model every element of the form \(nt\) in its distinguished cyclic
module fails to generate. A simple right Noetherian subring containing
\(t\) and meeting \((u-1)B\) nontrivially would give a counterexample.
[Covering model, Theorem 3.2, Remark 3.5 and Corollary 4.3](lane-W21-D-independence.md)

**Theorem.** Let \(R\subset B\) be a unital right Ore domain containing
\(t\). Fix \(\alpha\ne0\) of degree \(m\) over \(\mathbb F_p\), with
\(\gcd(m,h)=1\). Suppose \(\rho_\alpha\) is injective on \(R\).
Write \(F\) for the right division ring of fractions of \(R\). Then
\[
 \rho_\alpha(F)\cap K\ \subseteq\ \mathbb F_{p^{hm}}.                 \tag{1}
\]
For every \(r\in R\setminus\mathbb F_q[t]\), at least two coefficients
of \(\rho_\alpha(r)\) are transcendental over \(\mathbb F_p\). Every
unit of \(R\) belongs to \(\mathbb F_q^\times\). For \(h=1,\alpha=1\)
the scalar intersection in (1) is exactly \(\mathbb F_p\), and
\(R^\times=\mathbb F_p^\times\).

Every simple right Noetherian subring containing \(t\) satisfies the
hypotheses at every such \(\alpha\). It is a right Ore domain by Goldie's
theorem, and the kernel of each unital evaluation is a proper two-sided
ideal. [Goldie input](core-theorem.md)

*Proof.* Compare conjugation in the evaluated division ring with
conjugation before evaluation. Put \(L=\operatorname{Frac}(O)\).
The least \(u\)-exponent gives a discrete valuation \(v\) on the skew
Laurent series division ring over \(L\). Nonzero series have invertible
leading monomials, and a series of positive order admits the geometric
series for \(1/(1-y)\). The residue at order zero is the constant
coefficient in the commutative field \(L\). Right fractions embed \(F\)
both into this division ring and, by \(\rho_\alpha\), into the skew
rational division ring over \(K\).

The \(q\)-orbit of \(\alpha\) has length \(m\) and equals its \(p\)-orbit.
Consequently \(P(X)=\prod_{j=0}^{m-1}(X+\alpha^{q^j})\) belongs to
\(\mathbb F_p[X]\). For \(T=P(t)\) we have
\[
 \rho_\alpha(T)=u^{hm},\qquad v(T)=0,\qquad \overline T=P(-z)\ne0.   \tag{2}
\]
For the first identity put \(w=u^h\) in
\(\mathbb F_{p^m}[w^{\pm1};c w=w c^q]\).
This ring is free on \(1,w,\ldots,w^{m-1}\) as a right module over the
commutative ring \(\mathbb F_{p^m}[w^{\pm m}]\). The matrix of left
multiplication by \(w-\alpha\) has diagonal entries
\(-\alpha^{q^j}\), consecutive shifts \(1\), and corner \(w^m\).
Its characteristic polynomial is \(P(X)-w^m\), also for \(m=1\)
where the corner and diagonal add. Cayley–Hamilton gives (2).

Set \(Q=p^{hm}\). If \(c=\rho_\alpha(x)\in K\), then
\[
 c u^{hm}=u^{hm}c^Q,\qquad xT=T x^Q.                                \tag{3}
\]
Every nonzero solution \(y\in F\) to \(yT=T y^Q\) has
\(v(y)=Qv(y)\), hence \(v(y)=0\). By (2), its residue satisfies
\(\bar y=\bar y^Q\). The element \(x^Q-x\) is another solution of
(3), since powers of \(x\) commute. If nonzero it has positive order,
which is impossible. Thus \(x^Q=x\), proving (1).

We next compute the centralizer in \(B\) of each nonconstant
\(g(t)\), \(g\in\mathbb F_p[X]\). Put \(b=g(t)\).
Its residue \(g(-z)\) is transcendental over \(\mathbb F_p\).
For a nonzero Laurent series \(y\) of order \(j\) commuting with \(b\),
comparison at order \(j\) gives
\[
                   \phi^j(g(-z))=g(-z),\qquad j=0.                   \tag{4}
\]
Hence reduction embeds the entire division-ring centralizer of \(b\)
in \(L\). It is commutative, so its elements commute with \(t\).
In \(B\), the components of an element commuting with \(t\), grouped
by exponents modulo \(h\), commute with \(t\) separately. Each nonzero
component has least exponent zero by (4) applied to \(t\). Thus only
multiples of \(h\) occur. If the largest exponent is \(h d\), its
coefficient \(\lambda\) satisfies \(\lambda^q=\lambda\) by comparison
at exponent \(h(d+1)\) in the commutator with \(t\).
Subtract \(\lambda t^d\) and induct on the largest exponent. Conversely
\(\mathbb F_q[t]\) commutes with \(t\). We obtain
\[
                         C_B(g(t))=\mathbb F_q[t].                     \tag{5}
\]
For \(h=1\) this also gives a valuation proof of the
[centralizer formula, Proposition 3.2](lane-W22-C-covering-subrings.md).

If \(u^k c\in\rho_\alpha(F)\), \(c\in K^\times\), raise it to the
\(hm\)-th power and multiply on the left by \(u^{-khm}\), available by
(2). The resulting scalar is
\[
               \prod_{j=0}^{hm-1}\phi^{jk}(c)\in\mathbb F_Q.          \tag{6}
\]
It is a strictly positive rational power of \(c\) with denominator a
power of \(p\), including when \(k<0\). Thus \(c\) is algebraic over
\(\mathbb F_p\).

Write \(\rho_\alpha(r)=\sum_k u^k c_k\). If all its coefficients are
algebraic, choose a positive multiple \(M\) of \(hm\) such that all
\(c_k^{p^M}=c_k\). Then \(r\) commutes with \(T^{M/(hm)}\) by
injectivity, so \(r\in\mathbb F_q[t]\) by (5). If exactly one
coefficient \(c_k\) is transcendental, choose \(M\) fixing the others.
Since \(u^M\in\rho_\alpha(F)\),
\[
 u^{-M}\rho_\alpha(r)u^M-\rho_\alpha(r)
       =u^k(c_k^{p^M}-c_k)\in\rho_\alpha(F).                           \tag{7}
\]
Its coefficient is transcendental, contrary to (6). Finally the image of
a unit of \(R\) is a unit of \(K[u^{\pm1};\phi]\). Width, the difference
of the greatest and least exponents, adds under nonzero products, so
this unit is a monomial. By (6) and (5) it belongs before evaluation
to \(\mathbb F_q[t]\). Each nonconstant polynomial in \(t\) has positive
width in \(B\) and cannot be a unit there. This proves the unit claim.
\(\square\)

For \(h=1\) the test holds at every nonzero algebraic point. For \(h=2\)
it holds, in particular, at every nonzero algebraic point of odd degree.
An element of the larger simple domain would have to pass all these tests
at once. The argument leaves open elements with two or more transcendental
coefficients at each of those points.
