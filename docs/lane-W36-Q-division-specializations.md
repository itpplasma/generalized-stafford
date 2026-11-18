# Two conjugation tests for a prospective width-three subdomain

Let \(p\) be prime and \(n>p\) range over primes. Put
\(K=\mathbb F_p((x))\). In the prime-degree construction below,
\(S\) is a nonprincipal ultraproduct of domains and \(d\in S\) needs
three two-sided multiples to express \(1\). A unital simple right Ore
subdomain \(T\subset S\) containing \(d\) would inherit this lower
bound. Write \(F\) for its right fraction division ring and
\(L=C_F(d)=\{a\in F:ad=da\}\).
[Construction and width](lane-W33-P-polynomial-fullness.md)

**Theorem.** \(L\) is a field. Let \(s\) be any element of \(L\)
outside the centre of \(F\). Then \(C_F(s)=L\). For every
\(y\in F\setminus L\), the conjugates
\[
                      s^j y s^{-j}\qquad(j\in\mathbb Z)                 \tag{1}
\]
are linearly independent over \(L\), both on the left and on the
right. Moreover
\[
                      [y,sys^{-1}]\ne0,\qquad [a,b]=ab-ba.             \tag{2}
\]
Thus no noncentral member of \(L\) normalizes a commutative subfield
on which it acts nontrivially. Its own centralizer has no normalizer
outside \(L^\times\). The distinguished element \(d\) is noncentral:
a nonzero central element of the simple ring \(T\) would be a unit.

Use two different substitutions for \(d\). In a ramified maximal
subfield the conjugates of every generator have large orbits over
the subfield. In an unramified maximal subfield a noncentral element
cannot have central \(n\)-th power. These facts apply to the image
of \(s\) under the respective embeddings of \(F\).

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
\(L_n=\mathbb F_p((u))\), as seen coefficientwise. Thus \(L\) is
commutative. In each of the two embeddings, a noncentral \(s\in L\)
has noncentral components on a set in the ultrafilter: specialize
a witness to \([s,h]\ne0\). Its components commute with those of
\(d\), so they generate the same degree-\(n\) field over \(K\) and
have the same centralizer. Pulling this equality back gives
\(C_F(s)=L\).

In the ramified embedding write \(s_n\in L_n\) for the image at
such an index. The \(K\)-embeddings of \(L_n\) send \(u\) to
\(\zeta u\) for the \(n\)-th roots of unity \(\zeta\). Write
\(s_{n,\zeta}\) for the corresponding images of \(s_n\).
These are all distinct since \(K(s_n)=L_n\).
The primitive roots of unity first appear in
\(\mathbb F_{p^{f_n}}\), where
\[
           f_n=\min\{m>0:p^m\equiv1\pmod n\}\longrightarrow\infty .   \tag{3}
\]
Indeed only finitely many primes divide \(\prod_{j=1}^M(p^j-1)\)
for fixed \(M\). The constant extension
\(\mathbb F_{p^{f_n}}((u))/L_n\) has degree \(f_n\) by coefficient
comparison. Its Galois group permutes the embeddings by
\(\zeta\mapsto\zeta^p\). Thus each \(s_{n,\zeta}\) for \(\zeta\ne1\)
has orbit of length \(f_n\) over \(L_n\).

Conjugation \(A_n(y)=s_n y s_n^{-1}\) is linear over \(L_n\) on
either side. On the left vector space it is killed by the separable
polynomial with roots \(s_n/s_{n,\zeta}\). Indeed right multiplication
by \(s_n^{-1}\) is killed by its minimal polynomial over \(K\),
and left multiplication by \(s_n\) is scalar. On the right vector
space the same argument gives roots \(s_{n,\zeta}/s_n\). In either
case the root \(1\) has multiplicity one and every other root has
orbit of size \(f_n\). A vector outside \(L_n\) is not fixed under
\(A_n\), so its minimal annihilating polynomial has degree at least
\(f_n\). A nonzero finite relation in (1) would impose a uniform
degree bound on a set of indices in the ultrafilter. Shift the
indices to start at zero by applying a power of \(A_n\), which fixes
the coefficients. This proves (1). If \(y\in F^\times\) normalizes
\(L\), then \(c=ysy^{-1}\in L\) and \(sys^{-1}=sc^{-1}y\).
By (1), \(y\in L\).

**The unramified substitution.** The constant \(\lambda_n\) generates
\(U_n=\mathbb F_{p^n}((x))\) over \(K\). This field has no nontrivial
\(n\)-th root of unity. Its residue field has order \(p^n\) and
\(p^n-1\equiv p-1\pmod n\). A root of order dividing \(n\) with
residue \(1\) equals \(1\), since after factoring \(X^n-1\) at \(1\)
the second factor has nonzero residue \(n\). If \(s_n\in U_n^\times\)
has \(s_n^n\in K\), the ratios \(\gamma(s_n)/s_n\) for the
constant-field Galois group are such roots. Hence \(s_n\in K\).

Suppose \([y,sys^{-1}]=0\) but \([y,s]\ne0\). On a set in the
ultrafilter, \(s_n\in U_n\setminus K\) and \(s_ny_ns_n^{-1}\)
belongs to \(E_n=K(y_n)\). Its field over \(K\) still has degree
\(n\), so \(s_n\) normalizes \(E_n\). The induced automorphism has
order dividing \(n\) by the fixed-field theorem. Consequently
\(s_n^n\in C_{D_n}(E_n)=E_n\). But \(E_n\) differs from \(U_n\)
because \(y_n\) does not commute with \(s_n\). Their intersection
is \(K\), by prime degree. Thus \(s_n^n\in K\), a contradiction.
This proves (2). A commutative subfield normalized nontrivially by
\(s\) would contain a pair \(y,sys^{-1}\) violating (2). \(\square\)

**Homogeneous elements in a quotient field.** Suppose
\(F=K'(z;\sigma)\) is the division ring of fractions of a skew
Laurent ring over a commutative field \(K'\). Then \(L\) contains
no noncentral element conjugate in \(F\) to \(b z^m\), \(b\in K'^\times\).
This rules out every noncentral rational function over the centre
of a homogeneous element as the distinguished \(d\), also after conjugation.

Indeed the two tests transport under conjugation. For \(s=bz^m\),
if \(\sigma^m\) acts nontrivially on \(K'\), then \(s\) normalizes
this field nontrivially, violating (2). Otherwise \(z^m\) is central,
so noncentrality forces \(\sigma(b)\ne b\). In that case
\(c=zsz^{-1}\) commutes with \(s\) and differs from it. Thus
\(szs^{-1}=sc^{-1}z\) violates (1) with \(y=z\). If \(d\) is a
rational function over the centre of a homogeneous element, that
element belongs to \(L\) and is noncentral. The argument uses only
the fraction division ring and the distinguished element.

**A coefficient test for mixed fractions.** In the same presentation
\(F=K'(z;\sigma)\) with \(K'\) commutative, write
\[
             d=A B^{-1},\qquad A=\sum_i a_i z^i,\quad B=\sum_i b_i z^i
                    \quad(a_i,b_i\in K').                              \tag{4}
\]
For **each** such presentation there is a common exponent \(i\) with
\(a_i,b_i\ne0\) and \(a_i/b_i\) noncentral in \(F\). In particular a
Laurent polynomial candidate must have a nonzero, noncentral constant
coefficient. This test applies also to a presentation of any conjugate
of \(d\), by composing the embedding with the inverse conjugation.

To prove it, use the substitution \(d_n=\lambda_n\) and the valuation
\(v(u)=1\) on \(D_n\). Its residue field is \(\mathbb F_{p^n}\), and
\(v(K^\times)=n\mathbb Z\). The automorphism \(\sigma\) is nontrivial
since \(F\) is noncommutative. Choose \(c\in K'\) with
\(zcz^{-1}\ne c\). On a set of indices in the ultrafilter,
\(E=K(c_n)\) is maximal, contains all the finitely many specified
coefficients of \(A,B\), and is normalized nontrivially by the image
\(w\) of \(z\). Indeed \(wc_nw^{-1}\) commutes with \(c_n\), has
degree \(n\) over \(K\), and belongs to \(E\). Conjugation by \(w\)
therefore induces an automorphism \(\gamma\) of order \(n\) on \(E\)
with fixed field \(K\).

First \(v(E^\times)=n\mathbb Z\). Otherwise take \(t\in E\) with
\(n\nmid v(t)\). The powers \(1,t,\ldots,t^{n-1}\) form a \(K\)-basis
by their distinct values modulo \(n\). In an element of value zero
only its constant basis term can have value zero. Thus the residue
of \(E\) is \(\mathbb F_p\). The residue of \(\gamma(t)/t\) lies in
\(\mathbb F_p^\times\) and its \(n\)-th power is \(1\), by multiplying
its \(n\) conjugates. Hence it is \(1\). All \(\gamma^j(t)\) have
the same leading term as \(t\), so
\(n^{-1}\sum_{j=0}^{n-1}\gamma^j(t)\in K\) has value \(v(t)\), a
contradiction. With value group \(n\mathbb Z\), the residue of \(E\)
cannot be just \(\mathbb F_p\): subtracting consecutive terms in
\(\mathbb F_p x^j\) would express every element as a Laurent series
in the complete field \(K\). Hence its residue is \(\mathbb F_{p^n}\).
The automorphism \(\gamma\) acts nontrivially on the residue, since
otherwise averaging an element with residue outside \(\mathbb F_p\)
would give an element of \(K\) with that residue. Conjugation by \(w\)
acts on residues by the \(v(w)\)-th power of Frobenius, by the leading
term multiplication in \(D_n\). It follows that \(n\nmid v(w)\).

For large \(n\) the values \(v(a_iw^i)\) are distinct modulo \(n\)
within \(A\), and likewise within \(B\). Each sum has a unique least
term. The equality \(A_n=\lambda_n B_n\), with \(v(\lambda_n)=0\),
forces the two least exponents to agree modulo \(n\), hence to be the
same exponent \(i\) in the fixed finite supports. The leading-term
quotient is the residue of \(a_{i,n}/b_{i,n}\) and equals
\(\lambda_n\notin\mathbb F_p\), since the matching powers of \(w\)
cancel on the right. If all the ratios at common exponents were
central in \(F\), their images would lie in \(K\) on a set of indices
in the ultrafilter. Indeed they commute with \(c_n,w\), which
generate \(D_n\) over \(K\): their algebra is a division subalgebra
by finite dimension, of dimension divisible by \(n\) and dividing
\(n^2\), and strictly contains \(E\). Every value-zero element of
\(K\) has residue in \(\mathbb F_p\), giving the contradiction.

**Infinite conjugation orbits at a nonunit.** In the four-unit domain
of the construction below take \(e=z^{-1}\). Its right fraction
division ring is \(F'=K'(z;\sigma)\), where \(K'\) is the fraction
field of the commutative degree zero ring and
\((K')^{\sigma^m}=k=\mathbb F_5\) for every \(m\ne0\). Indeed \(R\)
contains \(z^{-1}\) and its degree zero ring. Thus its fraction
division ring contains \(z\) and \(K'\). The element \(e\) is a
nonunit since it has negative degree.
[Four-unit domain, (1)–(5)](lane-W35-U-central-units.md)

In \(F'\) the conjugates \(e^jye^{-j}\) of each \(y\notin C_{F'}(e)\)
are linearly independent over \(C_{F'}(e)\) on both sides.
Embed \(F'\) in the skew Laurent series field over \(K'\), with
coefficients on the left. Every element commuting with \(e\) has
all its coefficients in \(k\). For \(y\) outside its centralizer,
let \(h\) be its first coefficient outside \(k\). Suppose a finite
left relation among \(e^jye^{-j}\) has nonzero coefficient series,
and let \(i\) be the least degree occurring among them. Reading
degree \(i+\nu\), where \(\nu\) is the degree of this coefficient of
\(y\), gives
\[
                     \sum_j a_j\sigma^{i-j}(h)\in k,                    \tag{5}
\]
where the \(a_j\in k\) are not all zero. Contributions from
higher coefficient degrees involve only earlier coefficients of
\(y\), all in \(k\). For a right relation the same calculation
has exponents \(-j\) in (5). A recurrence (5) puts all positive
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
                             eU+He=1.                                  \tag{6}
\]
Thus right Noetherianity, simplicity, scalar units and a nonunit do
not by themselves force a finite relation in (1).

**A mixed element satisfying the coefficient test.** In the same
four-unit domain put \(v=s_0^2+z^{-1}\). Its two degrees make it a nonunit by width additivity. It satisfies the
necessary coefficient condition following (4) in the displayed skew presentation,
for every conjugate and every right fraction of that conjugate.
Moreover \(C_{F'}(v)\) contains no noncentral conjugate of a
homogeneous element in this presentation.

Indeed for \(g\in(F')^\times\), let \(h\) be its highest degree.
Read highest and lowest terms using the skew series expansions in
\(z^{-1}\) and \(z\), respectively. The highest degree of
\(v_g=g^{-1}vg\) is zero, with coefficient
\(\sigma^{-h}(s_0^2)\), and the lowest degree is \(-1\). Thus for
\(v_g=AB^{-1}\), the highest terms of \(A=v_g B\) and \(B\) have
the same degree, with coefficient ratio \(\sigma^{-h}(s_0^2)\).
This ratio is noncentral. If \(b z^m\) commutes with \(v_g\), the
highest terms force this same ratio to be fixed by \(\sigma^m\).
It is aperiodic, so \(m=0\). The lowest terms then give
\(\sigma^{-1}(b)=b\), hence \(b\in\mathbb F_5\). This proves the
two assertions. The affine identity holds at \(v\) by the strong
grading theorem. Tests (1)–(2) on all nonhomogeneous centralizer
elements at \(v\) remain undecided.

A simple right Noetherian domain containing the width-three element
is still required for a counterexample to the unrestricted affine
identity. The division-ring tests are necessary conditions on such
an embedding.
