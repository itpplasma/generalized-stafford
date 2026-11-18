# A mixed shift satisfying the centralizer tests

Let \(k\) be a field. Let \(L\) be a rational function field over \(k\)
on independent variables in disjoint infinite shift orbits, with
\(\sigma\) shifting each orbit by one. Fix one orbit \((a_i)_{i\in\mathbb Z}\)
with \(\sigma(a_i)=a_{i+1}\). In the division ring of fractions
\(D=L(z;\sigma)\) of the skew Laurent ring, where \(z c=\sigma(c)z\),
put \(d=z+a_0\) and \(K=k(d)\). Write \([u,v]=uv-vu\).

**Theorem.** The centralizer of \(d\) in \(D\) is \(K\). For each
\(y\in D\setminus K\) the map of \(k\)-spaces
\[
       K\otimes_k K\longrightarrow D/K,\qquad
                        u\otimes v\longmapsto u y v+K                   \tag{1}
\]
is injective. For every \(s\in K\setminus k\) and every such \(y\),
\[
                         [y,sys^{-1}]\ne0 .                             \tag{2}
\]
For \(s=d\) the assertion after subtracting an element commuting
with \(y\) fails: take \(y=c=a_0\). Then \(d-c=z\) sends \(a_0\)
to the commuting element \(a_1\) by conjugation.

*Proof.* The first coefficient outside \(k\) in a series in \(d\)
detects the kernel in (1). For (2) compare the leading coefficients
of \(y\) and its conjugate. At degree zero their next coefficients
would have to sum a finite difference that the independent variables
exclude.

For a rational function in \(L\) its support is the finite set of
variables on which it depends in reduced form. Translates by a
large nonzero power of \(\sigma\) have disjoint supports. In particular
if \(c\notin k\), its distinct shifts are linearly independent
modulo \(k\): enclose its nonempty support on one orbit in the smallest
interval and inspect the largest index in the last shift. More
generally \(\sigma^m(c)\in k(c)\), with \(m\ne0\), forces \(c\in k\),
since iteration places a far translate in the original function field.

Work in the formal skew Laurent series in \(z^{-1}\) bounded above
in \(z\)-degree. Each nonzero series also has a unique expansion
\(\sum_{i\le m} c_i d^i\), with \(c_i\in L\): the leading term of
\(d^i\) is \(z^i\), so remove each coefficient in descending order.
Products are well-defined degree by degree. If all \(c_i\in k\) and
the element belongs to \(D\), it lies in \(K\). Indeed write it as
a left fraction with denominator \(q=\sum q_jd^j\in L[z;\sigma]\)
and polynomial numerator. The powers of \(d\) form a left \(L\)-basis
of the skew polynomial ring by their leading terms. The product by
\(q\) on the left gives \(\sum_j q_j c_{i-j}=0\) for all sufficiently
negative \(i\). Apply a \(k\)-linear functional on \(L\) nonzero on
some \(q_j\). The resulting nonzero scalar polynomial times the
original series is a scalar Laurent polynomial in \(d\).

To test (1), multiply on the left and right by common polynomial
denominators in \(K\). A putative kernel tensor would give a nonzero
\(P(X,Y)=\sum p_{ij}X^iY^j\in k[X,Y]\) with
\(\sum p_{ij}d^i y d^j\in K\). Let \(n\) be the highest degree of a
coefficient \(c_n\notin k\) in the \(d\)-series of \(y\). Subtract
the finite sum of scalar terms above it. For \(l=\deg P\) the term
of degree \(n+l\) in the resulting relation has coefficient
\[
                       \sum_{i+j=l}p_{ij}\sigma^i(c_n)\in k .           \tag{3}
\]
Independence of the shifts contradicts the definition of \(l\).
This proves (1). Applying it to \(d\otimes1-1\otimes d\) proves the
centralizer assertion. For any nonconstant \(s\in K\), the same test
gives \(C_D(s)=K\). It also gives independence of all the conjugates
\(s^j y s^{-j}\) over \(K\) on either side, since the distinct
powers of \(s\) are independent over \(k\).

For (2), suppose \(y'=sys^{-1}\) commutes with \(y\). Let
\(m=\deg y\), \(h=\deg s\), and \(c\in L^\times\) the leading
coefficient of \(y\), in either series convention. Consider first
\(m\ne0\). If \(h\ne0\), the leading coefficient of \(y'\) is
\(\sigma^h(c)\). Commutation makes \(\sigma^h(c)/c\) fixed by
\(\sigma^m\), hence scalar. This makes \(\sigma^h(c)\in k(c)\),
so \(c\in k\). If \(h=0\), write \(s=\alpha+\beta d^e+\cdots\)
with \(\alpha,\beta\in k^\times\) and \(e<0\). A nonscalar \(c\)
would give \(y'-y=[s,y]s^{-1}\) degree \(m+e\) and leading coefficient
\((\beta/\alpha)(\sigma^e c-c)\). Comparing the leading coefficients
of \(y(y'-y)=(y'-y)y\) gives, on setting \(r=\sigma^e(c)/c\),
\[
                        \sigma^m(r)=1/(2-r).                            \tag{4}
\]
Indeed the equality before division is
\(1-1/\sigma^m(r)=r-1\). Thus \(r\in k\), whence
\((r-1)^2=0\) and \(c\in k\), including in characteristic two.

With scalar leading coefficient, subtract from \(y\) its finite
leading polynomial in \(d,d^{-1}\) down to the first nonscalar
coefficient \(b\). This polynomial commutes with \(s\), so the
leading coefficient of \(y'-y\) is a nonzero scalar multiple of
\(\sigma^j(b)-b\), where \(j=h\) for \(h\ne0\), and \(j=e\)
otherwise. Commuting with the original \(y\), whose leading degree
is \(m\ne0\) and leading coefficient is scalar, makes this coefficient
fixed by \(\sigma^m\). It cannot be scalar by independence of the
shifts of \(b\). This settles all nonzero \(m\).

For \(m=0\) a scalar leading coefficient can be subtracted from both
\(y,y'\), reducing to negative degree. Suppose \(c\notin k\).
Every nonzero element commuting with \(y\) has degree zero, since
its degree \(j\) must satisfy \(\sigma^j(c)=c\). When \(h=0\),
\(y'-y\) has negative degree or vanishes. Commutation forces it to
vanish, contradicting \(C_D(s)=K\).

It remains to treat \(m=0\), \(h\ne0\), \(c\notin k\). Write
\(y=c+v z^{-1}+\cdots\). In the expansion of \(s\) in powers of
\(z\), its two highest terms are \(\alpha(z^h+Bz^{h-1})\), where
\(\alpha\in k^\times\) and, for some \(\eta\in k\),
\[
 B=\eta+
 \begin{cases}
   \sum_{i=0}^{h-1}a_i,& h>0,\\
   -\sum_{i=h}^{-1}a_i,& h<0 .
 \end{cases}                                                          \tag{5}
\]
This follows from the two top powers of \(d^h\) by multiplying by
\(d=z+a_0\) in either direction. Set \(u=c-\sigma^{-1}(c)\ne0\).
The two leading coefficients of \(y'\) at degrees zero and minus one
are \(\sigma^h c\) and \(\sigma^h v-B\sigma^h u\). The coefficient
of \(z^{-1}\) in \([y,y']\) would therefore give
\[
                 (\sigma^h-1)(v/u)=B .                                 \tag{6}
\]
If \(v/u\) uses any variable on the indicated orbit, the support of
its difference in (6) on that orbit has span at least \(|h|\) (maximum
index minus minimum). Both outermost variables occur in only one
summand. If it uses none, neither does the difference. Formula (5)
has nonempty support of span \(|h|-1\). This contradiction finishes
(2).

**A simple Noetherian order.** Take \(k=\mathbb F_5\) and the order \(R_{s_0}\) in the
[generalized Weyl algebra construction, (5)](lane-W45-F-fractional-inputs.md).
Its coefficient ring is the shifted principal ideal domain containing
the prime elements \(s_i,t_i\) from the [coefficient construction](lane-W35-U-central-units.md).
Its fraction field is rational on infinite shift orbits, including
the orbit of \(s_0\). Indeed each round adds an independent variable
for every ordered pair, and no such pair is periodic. The order
contains \(z\) and \(s_0\). Its only units are \(k^\times\). Hence
\(d=z+s_0\) is a nonzero nonunit. The affine identity holds throughout
this simple right Noetherian domain by the generalized Weyl theorem.
It is not finitely generated over \(k\), since any finite list of
coefficients uses only finitely many shift orbits and the coefficient
ring contains the independent first-round variables in infinitely many
orbits.

This pair also satisfies the coefficient-ratio test in *every*
commutative-coefficient skew Laurent presentation of its fraction
division ring. Let \(D=E(w;\tau)\) be any such presentation and let
\(v\) be the valuation at \(z=0\) in the original variables. Its
residue field is \(L\), its residue action is \(\sigma\), and the
fixed field of each nonzero power is \(k\) by finite support. The
[valuation corollary, (3)](lane-W55-V-skew-field-valuations.md)
therefore gives \(v(E^\times)=0\) and \(v(w)=\pm1\). The prime field
\(k=\mathbb F_5\) belongs to every \(E\).

For any \(g\in D^\times\), the value of \(g d g^{-1}\) is zero
and its residue is \(\sigma^{v(g)}(s_0)\notin k\). In a right
fraction \(g d g^{-1}=A B^{-1}\) of Laurent polynomials in \(w\),
the terms of smallest value in \(A,B\) consequently have the same
exponent. In \(A=(g d g^{-1})B\) the ratio of their left coefficients
has residue \(\sigma^{v(g)}(s_0)\), since the common power of \(w\)
cancels on the right. This ratio is noncentral. Indeed the centre of
\(D\) is \(k\): in the series in \(z\), commuting with \(L\) forces
every nonzero exponent to vanish, and commuting with \(z\) forces
the remaining coefficient into \(k\). The
[centralizer translates theorem](lane-W55-F-centralizer-translates.md)
excludes this pair from both proposed counterexamples even though
(1), (2) and the coefficient-ratio test hold.
