# Two conjugation tests for a prospective width-three subdomain

Let \(p\) be prime and \(n>p\) range over primes. Put
\(K=\mathbb F_p((x))\). In the prime-degree construction below,
\(S\) is a nonprincipal ultraproduct of domains and \(d\in S\) needs
three two-sided multiples to express \(1\). A unital simple right Ore
subdomain \(T\subset S\) containing \(d\) would inherit this lower
bound. Write \(F\) for its right fraction division ring and
\(L=C_F(d)=\{a\in F:ad=da\}\).
[Construction and width](lane-W33-P-polynomial-fullness.md)

**Theorem.** \(L\) is a field. For every \(y\in F\setminus L\), the
conjugates
\[
                    d^j y d^{-j}\qquad(j\in\mathbb Z)                   \tag{1}
\]
are linearly independent over \(L\), both on the left and on the
right. Moreover
\[
                   [y,dyd^{-1}]\ne0,\qquad [a,b]=ab-ba.                \tag{2}
\]
Consequently \(d\) cannot normalize a commutative subfield on which
it acts nontrivially. Its own centralizer has no normalizer outside
\(L^\times\). Both restrictions concern elements of \(F\), including
elements outside the order \(T\).

Use two different substitutions for the same element \(d\).
A ramified uniformizer has conjugation orbits of unbounded linear
dimension. A constant with multiplicative order prime to \(n\)
cannot act nontrivially on a commutative subfield of degree \(n\).

**Two embeddings.** Let \(D_n=\mathbb F_{p^n}((u;\alpha))\) be the
skew Laurent series division ring with \(\alpha(c)=c^p\) and
\(u^n=x\). It has dimension \(n^2\) over its centre \(K\). Each
noncentral \(b\in D_n\) has degree \(n\) over \(K\): its degree
divides \(n^2\) and is at most \(n\) by reduced Cayley–Hamilton.
The extension \(K(b)/K\) is separable since \(n\ne p\).
Its centralizer is \(K(b)\). Indeed if an additional element
commuted with \(b\), together they would generate a larger
commutative subfield. Its dimension would divide \(n^2\) and exceed
\(n\), so it would equal the noncommutative \(D_n\).

The degree-\(n\) reduced characteristic polynomial of \(b\) has
\(n\) distinct roots. Substituting \(d_n=b\) is therefore a point
of the open set defining \(S_n\); a nonzero chart coefficient
supplies the auxiliary variables in its defining equation. Each
such substitution gives a unital homomorphism \(S_n\to D_n\).
Take either \(b=u\) or a constant
\(b=\lambda_n\in\mathbb F_{p^n}\setminus\mathbb F_p\). Both are
noncentral. Each sequence gives a homomorphism to the ultraproduct
of the \(D_n\). Its restriction to \(T\) is injective by simplicity
and hence extends to an embedding of \(F\), by right Ore.
[Open-set specializations](lane-W33-P-polynomial-fullness.md#units-in-a-prospective-simple-subdomain)

**The ramified substitution.** The centralizer of \(u\) in \(D_n\) is
\(L_n=\mathbb F_p((u))\), as can also be seen coefficientwise.
Thus \(L\) embeds in an ultraproduct of fields, and is commutative.
Conjugation \(A_n(y)=uyu^{-1}\) is linear over \(L_n\) on either
side, and \(A_n^n=1\). Its fixed space is \(L_n\). For \(y\notin L_n\)
the minimal polynomial of the vector \(y\) under \(A_n\) divides
\(X^n-1\) and has a factor other than \(X-1\), since \(X^n-1\) is
square-free. Every such irreducible factor over \(L_n\) has degree
\[
              f_n=\min\{m>0:p^m\equiv1\pmod n\}.                       \tag{3}
\]
Indeed the nontrivial roots are primitive \(n\)-th roots of unity.
They lie in the constant extension \(\mathbb F_{p^{f_n}}\). A basis
of this extension over \(\mathbb F_p\) remains linearly independent
over \(\mathbb F_p((u))\) by comparing Laurent coefficients.
For any bound \(M\), only finitely many primes divide
\(\prod_{j=1}^M(p^j-1)\), so \(f_n\) tends to infinity.

If \(y\notin L\), its image fails to commute with \(u\) on a set of
indices in the ultrafilter. A finite nonzero relation in (1) would
there give an annihilating polynomial over \(L_n\) of bounded degree.
Shift the indices to start at zero by applying a power of \(A_n\),
which fixes the coefficients. This contradicts (3) on either side.
If \(y\in F^\times\) normalizes \(L\), put \(c=ydy^{-1}\in L\).
Then \(dyd^{-1}=dc^{-1}y\); (1) forces \(y\in L\).

**The constant substitution.** Now \(d_n=\lambda_n\) has order
dividing \(p^n-1\), prime to \(n\) since \(p^n-1\equiv p-1\pmod n\).
Suppose \([y,dyd^{-1}]=0\) but \([y,d]\ne0\). On a set of indices
in the ultrafilter, \(y_n\) is noncentral and
\(\lambda_n y_n\lambda_n^{-1}\in K(y_n)\). Its field over \(K\)
also has degree \(n\), hence is \(K(y_n)\). Thus \(\lambda_n\)
normalizes this field. The order of the induced automorphism divides
\(n\) by the fixed-field theorem for the finite cyclic group it
generates, and divides \(p^n-1\). The automorphism is the identity,
contradicting \([y_n,\lambda_n]\ne0\). This proves (2).
A commutative subfield normalized nontrivially by \(d\) would contain
a pair \(y,dyd^{-1}\) violating (2). \(\square\)

**Homogeneous elements in a quotient field.** In particular, suppose
\(F=K'(z;\sigma)\) is the division ring of fractions of a skew
Laurent ring over a commutative field \(K'\). The distinguished \(d\)
cannot equal \(b z^m\) with \(b\in K'^\times\). It is noncentral
in \(F\), since a nonzero central element of the simple ring \(T\)
is a unit, contradicting its width. If \(\sigma^m\) acts nontrivially
on \(K'\), \(d\) normalizes this field nontrivially, violating (2).
If \(\sigma^m\) fixes \(K'\), then \(z^m\) is central in \(F\).
Noncentrality forces \(\sigma(b)\ne b\). In that case \(z\) conjugates
\(d\) to a different commuting element. To apply (1), note that
\(d z d^{-1}=d(zdz^{-1})^{-1}z\), a left \(L\)-multiple of \(z\).
The obstruction therefore applies even if \(T\) itself has no grading.

**Infinite conjugation orbits at a nonunit.** In the four-unit domain
of the construction below take \(e=z^{-1}\). Its right fraction
division ring is \(F'=K'(z;\sigma)\), where \(K'\) is the fraction
field of the commutative degree zero ring and
\((K')^{\sigma^m}=k=\mathbb F_5\) for every \(m\ne0\). Indeed \(R\)
contains \(z^{-1}\) and its degree zero ring. Thus its fraction
division ring contains \(z\) and \(K'\). The element \(e\) is a
nonunit since it has negative degree.
[Four-unit domain, (1)–(5)](lane-W35-U-central-units.md)

In \(F'\) the independence in (1) holds with \(e\) in place of \(d\).
Embed \(F'\) in the skew Laurent series field over \(K'\), with
coefficients on the left. Every element commuting with \(e\) has
all its coefficients in \(k\). For \(y\) outside its centralizer,
let \(h\) be its first coefficient outside \(k\). Suppose a finite
left relation among \(e^jye^{-j}\) has nonzero coefficient series,
and let \(i\) be the least degree occurring among them. Reading
degree \(i+\nu\), where \(\nu\) is the degree of this coefficient of
\(y\), gives
\[
                     \sum_j a_j\sigma^{i-j}(h)\in k,                    \tag{4}
\]
where the \(a_j\in k\) are not all zero. Contributions from
higher coefficient degrees involve only earlier coefficients of
\(y\), all in \(k\). For a right relation the same calculation
has exponents \(-j\) in (4). A recurrence (4) puts all positive
shifts of \(h\) in the \(k\)-span of \(1\) and finitely many shifts.
That span is a finite set, so \(h\) is periodic, contrary to the
fixed-field property.

The other test fails here: \(s_0^2\) and \(e s_0^2e^{-1}=s_{-1}^2\)
are distinct commuting coefficients. There is an explicit two-term
identity at \(e\). In the first coefficient round choose \(X,Y\)
with \(s_{-1}^2X+s_0^2Y=1\). Both are invariant under sign changes.
The degree-one elements \(U=s_0^2\sigma(X)z\) and \(H=s_0^2Yz\)
satisfy
\[
                             eU+He=1.                                  \tag{5}
\]
Thus right Noetherianity, simplicity, scalar units and a nonunit do
not by themselves force a finite relation in (1).

A simple right Noetherian domain containing the width-three element
is still required for a counterexample to the unrestricted affine
identity. The division-ring tests are necessary conditions on such
an embedding.
