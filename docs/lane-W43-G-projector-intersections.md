# Common multiples on the two-projector variety

A common right multiple of two matrices has image in both column
spaces. For algebraic families the intersection of those column
spaces in one fibre can be much larger than the possible image of
any common multiple defined over the whole family.

Let \(F\) be an algebraically closed field, \(k\ge2\), and put
\(E=E_1\oplus E_2\oplus F\) with \(\dim E_1=\dim E_2=k\) and
\(n=2k+1\). Let \(X\) parametrize a rank-one projector on each
\(E_i\). Over \(X\) let \(W\) be the sum of their two complementary
hyperplanes and the last coordinate line. Fix \(H\in\mathrm{GL}(E)\)
for which the last standard column is cyclic, meaning that its
translates by powers of \(H\) span \(E\).

**Theorem.** There is a point \(p\in X\) such that every regular
matrix family \(C\) with image in both \(W\) and \(HW\) satisfies
\[
                         \operatorname{rank} C(p)\le k+1.                \tag{1}
\]
Here regular means that the entries are regular functions on \(X\).
The bound uses only variation of the two projectors. It applies to
any enlargement of a ring whose matrix representation extends over
this same family.

*Proof.* Find a row relation at a point of rank loss and vary one
hyperplane in that relation. There is a point \(p\) with
\(W(p)+HW(p)\ne E\). Otherwise the bundle map from two copies of \(W\)
onto the trivial bundle with fibre \(E\), given by \((a,b)\mapsto a+Hb\),
would be surjective. Its kernel would have rank \(n-4\) and total
Chern class \(c(W)^2\). Equation (4) of the
[two-projector computation](lane-W42-F-three-powers.md) gives its
nonzero coefficient \(k^2\) in degree \(n-3\) in the integral Chow
ring. This contradicts the kernel rank in every characteristic.

Write the annihilator of \(W(p)\) as the span of nonzero covectors
\(\alpha\in E_1^*,\ \beta\in E_2^*\), extended by zero on the
other summands. A row annihilating both \(W(p)\) and \(HW(p)\) gives
\[
       \ell=s\alpha+t\beta\ne0,\qquad
       \ell H=s'\alpha+t'\beta.                                         \tag{2}
\]
The two rows in (2) are independent. A left eigenvector of \(H\)
killing the last column would kill its entire orbit. In particular,
\((s,s')\ne(0,0)\). Write \(Y=H^{-1}C\), so that both \(Y\) and \(HY\)
have image in \(W\).

For any \(\eta\in E_1^*\) move \(\alpha\) to
\(\alpha_\epsilon=\alpha+\epsilon\eta\) with \(\epsilon^2=0\).
This is a variation on \(X\). If the first projector is \(z\alpha\),
\(\alpha z=1\), use \(z_\epsilon=z(1-\epsilon\eta z)\) for the
new column to retain \(\alpha_\epsilon z_\epsilon=1\). Leave the
second projector fixed. At this lift both
\((s\alpha_\epsilon+t\beta)H Y_\epsilon\) and
\((s'\alpha_\epsilon+t'\beta)Y_\epsilon\) are zero.
The image conditions are bundle identities, hence also hold after
this substitution. Pointwise inclusion also gives these identities,
since the projector variety is smooth and reduced. Subtracting and applying (2) cancels the
coefficient involving the variation of \(Y\). This gives
\[
                    \eta(sH-s'I_n)Y(p)=0\quad(\eta\in E_1^*).           \tag{3}
\]
If \(s=0\), the rows on the left span a space of dimension \(k\)
before multiplication by \(Y(p)\). Otherwise any row in that kernel would be a left eigenvector
killing the last column, so the map on \(E_1^*\) is injective.
In both cases (3) gives
\[
                         \operatorname{rank} C(p)\le n-k=k+1.           \tag{4}
\]

**Consequence for right Noetherian domains.** Let \(R\) be a
nonzero simple right Noetherian domain with nonzero \(a,b\).
Suppose that for every finite subset of \(R\) there are some \(k\ge2\)
and a unital subring containing that subset and
\(a,b\), with a unital matrix representation over \(F[X]\) as above
in which \(a\) has image in \(W\) and \(b\) has image in \(HW\).
These hypotheses are inconsistent.

Indeed the right Ore condition gives \(0\ne w=aU=bV\) in \(R\).
The [asymptotic factorization for regular elements, Proposition 1](lane-W33-F-amplified-fullness.md)
gives fixed integers \(r,q>0\) and matrices with
\(I_r=P(wI_q)Q\) and \(r/q>3/4\). Put all their entries and
\(U,V,w\) in the finite subset. At the point in (4), evaluation gives
\[
                   nr\le q\operatorname{rank} w(p)\le q(k+1),           \tag{5}
\]
where \((k+1)/(2k+1)<3/4\) for every \(k\ge2\).
This contradiction persists if extra denominator and fullness
generators are adjoined while retaining the representations.

**Variable multipliers.** For a regular matrix family \(H\) and
regular \(Y\) with both \(Y,HY\) taking values in \(W\), the same
calculation at any relation (2), with \(H=H(p)\) there, gives
\[
      [\eta(sH(p)-s'I_n)+\ell\,\dot H(\eta)]Y(p)=0.                    \tag{6}
\]
Here \(\dot H(\eta)\) is its first-order variation along the specified
lift of the first projector. If the two maps
\(\eta\mapsto\eta(sH(p)-s'I_n)\) and
\(\eta\mapsto\ell\dot H(\eta)\) have kernel dimension \(m\) and
image dimension \(b_0\), respectively, the sum has rank at least
\(k-m-b_0\). Consequently
\[
                \operatorname{rank}(H(p)Y(p))\le n-k+m+b_0.             \tag{7}
\]
If the common multiple in (5) is represented by \(HY\) with
\(Y,HY\) in \(W\), (7) therefore requires
\[
             m+b_0\ge k-n(1-r/q).                                      \tag{8}
\]
This bound applies at every indicated relation point in a
representation containing the witnesses for that particular
\(r/q\). Along such choices with \(r/q\to1\) and \(n\to\infty\),
it gives \(m+b_0\ge k-o(n)\).
