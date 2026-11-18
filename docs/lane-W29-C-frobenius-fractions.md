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
Let \(k\subset K\) be the algebraic closure of \(\mathbb F_p\) in \(K\).
For every \(r\in R\setminus\mathbb F_q[t]\), the coefficients of
\(\rho_\alpha(r)\) span a space of dimension at least two in \(K/k\)
over \(k\). Every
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

Write \(K(u;\phi)\) for the skew rational division ring. We claim that
for \(A,B_0,C\in k(u;\phi)\) with \(A,B_0\ne0\) and \(c\in K\),
\[
           A c B_0+C\in\rho_\alpha(F)\quad\Longrightarrow\quad c\in k. \tag{6}
\]
Take a positive multiple \(M\) of \(hm\) fixing the finitely many
coefficients in rational presentations of \(A,B_0,C\) under
\(\phi^M\). Conjugation \(\sigma(y)=u^{-M}y u^M\) fixes these three
fractions and preserves \(\rho_\alpha(F)\) by (2). Put \(P_0=p^M\).
If \(c\notin k\), then \(s=c^{P_0}-c\) is transcendental. For
\(Y=A c B_0+C\) we have
\[
 \begin{aligned}
 \Delta&=\sigma(Y)-Y=A s B_0\ne0,\\
 Z&=\Delta^{-1}\sigma(\Delta)=B_0^{-1}s^{P_0-1}B_0,\\
 \sigma(Z)&=Z^{P_0}.
 \end{aligned}                                                         \tag{7}
\]
Both \(\Delta,Z\) belong to \(\rho_\alpha(F)\). The last equality lifts
to (3) with \(T^{M/(hm)}\) in place of \(T\) and \(P_0\) in place of
\(Q\). The same order and residue argument gives \(Z^{P_0}=Z\). Thus
\(s^{P_0-1}\) is algebraic, a contradiction.

If the coefficients of \(\rho_\alpha(r)\) are all in \(k\), a positive
multiple \(M\) of \(hm\) fixes them under \(\phi^M\). Then \(r\)
commutes with \(T^{M/(hm)}\) by injectivity, so \(r\in\mathbb F_q[t]\)
by (5). If their span in \(K/k\) has dimension one, write them as
\(a_i c+b_i\) with \(a_i,b_i\in k\) and \(c\notin k\).
This gives (6) with \(A=\sum_i u^i a_i\ne0,\ B_0=1,\ C=\sum_i u^i b_i\),
a contradiction. Finally the image of a unit of \(R\) is a unit of
\(K[u^{\pm1};\phi]\). Width, the difference of greatest and least
exponents, adds under nonzero products, so this image is a monomial.
Its coefficients span a space of dimension at most one in \(K/k\), so
its preimage lies in \(\mathbb F_q[t]\). Each nonconstant polynomial in
\(t\) has nonzero constant coefficient \(g(-z)\) and positive width
in \(B\), so cannot be a unit. This proves the unit claim.
\(\square\)

**Consequence for the proposed counterexample.** In the two covering
cases \(q\ge3\). On \(O\), the right action of \(t\) is \(f\mapsto f^q-zf\).
Starting with \(1\), the polynomials \(1\cdot t^i\) have distinct degrees,
zero at \(i=0\) and \(q^{i-1}\) at \(i\ge1\). Thus
\(\mathbb F_q[t]\cap(u-1)B=0\). For a nonzero witness
\(d\in R\cap(u-1)B\) the coefficients of \(\rho_\alpha(d)\) sum to
zero since \(\rho_\alpha(d)\in(u-1)K[u^{\pm1};\phi]\). Their classes
in \(K/k\) span dimension at least two and sum to zero, so at least
three are transcendental. For \(h=1\) this holds at every nonzero
algebraic point. For \(h=2\) it holds at every nonzero algebraic point
of odd degree. Existence of a subring meeting these tests remains open.
