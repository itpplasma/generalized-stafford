# Coefficient fields in different skew Laurent presentations

Let \(D=E(w;\tau)\) be the division ring of fractions of a skew
polynomial ring over a commutative field \(E\), with
\(w e=\tau(e)w\) for an automorphism \(\tau\) of \(E\).
Let \(k\subseteq E\) be a central field of \(D\). Suppose \(D\) has a
surjective integer valuation \(v:D^\times\to\mathbb Z\), trivial on
\(k\), with commutative residue field \(L\). Identify \(k\) with its
residue. Fix \(\pi\) of value 1, and let \(\sigma\) be the automorphism
of \(L\) induced by conjugation by \(\pi\). Write
\(\overline E\) for the residue field of the restriction to \(E\).

**Proposition.** If \(v(E^\times)\ne0\) and \(\overline E=k\), then
for every \(a\in L\) transcendental over \(k\) the field \(L\) is
finite over \(k(a)\).

*Proof.* Right multiplication by a lift of \(a\) preserves the degree bound
on a subspace of bounded codimension. The same bound on residues
controls growth under multiplication by \(a\).

Choose \(u\in D\) of value zero with residue \(a\). Write
\(u=A^{-1}B\) as a left fraction of skew polynomials, and let \(q\)
be the larger degree of \(A,B\). Put \(V_N=\sum_{i=0}^N Ew^i\).
For \(N\ge q\), the left \(E\)-subspace \(V_{N-q}A\) has codimension
\(q\) in \(V_N\) and its right product by \(u\) lies in \(V_N\).

Write \(v(E^\times)=m\mathbb Z\) with \(m>0\). For a left
\(E\)-subspace \(V\subset D\) and \(0\le j<m\), define
\[
  W_j(V)=\{\overline{t\pi^{-j}}:t\in V,\ v(t)\ge j\}\subseteq L,
                  \qquad v(0)=+\infty .                                \tag{1}
\]
It is a \(k\)-space. If \(V'\subset V\) has finite codimension
\(r\) over \(E\), then \(W_j(V')\) has codimension at most \(r\)
in \(W_j(V)\) over \(k\). Indeed lift any independent residue classes
modulo \(W_j(V')\). A nonzero left \(E\)-linear relation on the lifts
modulo \(V'\) can be divided on the left by a coefficient of smallest
value. The coefficients then have residues in \(k\), one of them 1.
Equation (1) gives a forbidden residue relation. Taking \(V'=0\)
also bounds \(\dim_k W_j(V_N)\) by \(N+1\).

Put \(W=W_j(V_N)\), \(W'=W_j(V_{N-q}A)\), and \(a_j=\sigma^j(a)\).
Right multiplication by \(u\) sends leading coefficients in \(W'\)
to their multiples by \(a_j\) in \(W\). Hence
\[
                    \dim_k(W+a_j W)-\dim_k W\le q .                    \tag{2}
\]
If \(W\) contains \(r\) elements independent over \(k(a_j)\), their
first \(l+1\) powers of \(a_j\) times those elements give
\(r(l+1)\) independent vectors over \(k\). The space
\(\sum_{i=0}^l a_j^i W\) has dimension at most \(\dim_k W+lq\), since
each new summand adds at most the bound in (2). Letting \(l\) grow
gives \(r\le q\). The spaces are increasing with \(N\), so their
union spans a \(k(a_j)\)-space of dimension at most \(q\).

Let \(H\subseteq L\) be the sum over \(0\le j<m\) of these spans
after applying \(\sigma^{-j}\). It is finite-dimensional over
\(k(a)\). For any \(b\in L^\times\) choose a lift of value zero
and write it as \(P^{-1}Q\) with \(P,Q\) skew polynomials of equal
value. Multiply both on the left by a member of \(E^\times\) so
their common value is some \(j\in[0,m-1]\). In (1) their nonzero
coefficients satisfy
\[
              \overline{Q\pi^{-j}}
                    =\overline{P\pi^{-j}}\,\sigma^j(b).
\]
Thus every \(b\in L^\times\) is a ratio of two elements of \(H\).
This makes \(L\) generated over \(k(a)\) by any basis of \(H\).
If \(b\) were transcendental over \(k(a)\), choose a basis over
\(k(a)(b)\) in the span of \(H\) and clear the finitely many
denominators in the coordinates of a \(k(a)\)-basis of \(H\).
The cleared coordinates are polynomials in \(b\) of some bounded
degree \(M\). Thus \(b^{M+1}H\cap H=0\), contrary to the ratio
property at \(b^{M+1}\). Hence \(L/k(a)\) is algebraic and finitely
generated, proving the proposition.

**Corollary.** Suppose \(L\) has transcendence degree at least two
over \(k\) and \(L^{\sigma^m}=k\) for all nonzero integers \(m\).
Then every commutative-coefficient presentation \(D=E(w;\tau)\)
over \(k\) satisfies
\[
  v(E^\times)=0,\qquad v(w)=\varepsilon\in\{-1,1\},\qquad
       (E,\tau)\xrightarrow[\mathrm{residue}]{\ \sim\ }(L,\sigma^\varepsilon).
                                                                         \tag{3}
\]
For the last map the residue of \(e\in E\) is taken in the valuation
ring, including zero.

Indeed, if \(e\in E^\times\) had nonzero value \(m\), conjugation
by \(e\) would act as \(\sigma^m\) on residues because \(L\) is
commutative. It fixes \(\overline E\), giving \(\overline E=k\)
and contradicting the proposition. Thus residue embeds \(E\) in
\(L\). If \(v(w)=0\), conjugation by \(w\) would act trivially on
this image, making \(\tau\) the identity and \(D\) commutative,
contrary to the nontrivial residue action of \(\pi\). When \(v(w)\ne0\),
the values of distinct terms in a skew polynomial are distinct.
Every value on \(D^\times\) is a multiple of \(v(w)\), so
\(v(w)=\pm1\). The image of \(E\) is stable under both \(\sigma\)
and its inverse by conjugating with \(w^{\pm1}\). To obtain any
nonzero residue, write a lift as a left fraction of polynomials with the
same value. Their terms of least value have the same exponent \(i\)
of \(w\). The residue is therefore the image under \(\sigma^{-i v(w)}\)
of a ratio of coefficients from \(E\). This proves surjectivity
and the compatibility in (3).

**Finite base fields and the dimension bound.** If \(k\) is finite,
the corollary only requires \(L\ne k\) and \(L^{\sigma^m}=k\)
for every nonzero \(m\). Any element of \(L\) algebraic over \(k\)
has finite orbit, so there is a transcendental \(a\). A nontrivial
restriction to \(E\) would again give \(\overline E=k\) and
\(r=[L:k(a)]<\infty\). For every \(b=\sigma^j(a)\) we also have
\([L:k(b)]=r\). The irreducible polynomial relation \(P(a,b)=0\)
over \(k\) has degree at most \(r\) in each variable: by Gauss's
lemma these degrees are \([k(a,b):k(b)]\) and \([k(a,b):k(a)]\).
Over the finite field there are only finitely many nonzero polynomials
of these bidegrees. None becomes identically zero on substituting
\(X=a\), so they allow only finitely many values of \(b\). This
contradicts the infinite orbit of \(a\).

Over \(k=\mathbb Q\) transcendence degree one can occur with
\(v(E^\times)\ne0\) even when every nonzero power of \(\sigma\)
has fixed field \(k\). Take \(L=k(b)\) for an indeterminate \(b\),
\(\sigma(b)=2b\), and the valuation at \(z=0\) of
\(D=L(z;\sigma)\). A rational function fixed by a nonzero power
of this scaling has no zero or pole outside zero and infinity,
so is a monomial, and invariance makes it constant. For any
\(m\ge1\) put \(t=bz^m\). Then \(ztz^{-1}=2t\) and
\[
                  D=k(t)(z;\ t\mapsto2t),\qquad v(t)=m.                \tag{4}
\]
Indeed \(t^i z^j=2^{mi(i-1)/2} b^i z^{mi+j}\) for \(i\ge0\).
For fixed \(mi+j\) the distinct powers of \(b\) are independent,
giving the skew polynomial presentation after clearing coefficient
denominators. Since \(b=t z^{-m}\), its division closure is all of
\(D\). The restricted value group is \(m\mathbb Z\) and its residue
field is \(k\).
