# The affine Stafford identity for every operator in the finite-centre ring \(R_P\)

Let \(p\) be prime and \(K=\mathbb F_p(\mu_1,\mu_2)\) the rational function
field in two variables. Put
\[
 A=K[u_1^{\pm1},u_2^{\pm1}],\quad
 T=A[z^{\pm1};\theta],\quad R_P=T[w^{\pm1};\alpha],\quad
 P=\begin{pmatrix}2&1\\1&1\end{pmatrix}.
\]
Here \(za=\theta(a)z\), \(\theta\) fixes \(K\) and
\(\theta(u^v)=\mu^v u^v\) for \(v\in\mathbb Z^2\), with
\(u^v=u_1^{v_1}u_2^{v_2}\) and similarly for \(\mu^v\).
The rule \(wb=\alpha(b)w\) fixes \(z\) under \(\alpha\) and sends the
exponents of \(u^v\) and \(\mu^v\) to \(Pv\). The ring is a simple
right Noetherian domain with centre \(\mathbb F_p\). All ideals in the
identities below are right ideals.
[Ring and centre, §2](lane-L4-rp-candidate.md)

**Theorem.** For every \(0\ne d,t\in R_P\) and every \(f\in R_P\)
there exist \(h_u\in K[u_1]\) and \(h_z\in K[z]\) such that
\[
                   dR_P+(f+(h_u+h_z)t)R_P=R_P.                        \tag{1}
\]
Write \(j_-(b),j_+(b)\) for the smallest and largest \(z\)-degrees of
a nonzero \(b\), and put
\[
 \delta=\max(0,j_+(d))-\min(0,j_-(d)),\qquad
 m=1+\delta+j_+(t)-j_-(t).                                           \tag{2}
\]
One can take \(\deg h_u<m\). In particular, for every \(a\ne0\) and
\(B\in R_P\) there are \(H,U,V\in R_P\) with
\[
                         1=dU+(B+Ha)dV.                              \tag{3}
\]
Take \(f=Bd\), \(t=ad\ne0\), and \(H=h_u+h_z\).

*Proof.* In the localization with coefficient field \(K(u_1,u_2)\),
use two different rectangles for the two right multipliers. The narrow
rectangle bounds the number of independent row values required from
\(h_u\). The other rectangle absorbs the entire support of \(h_z\).

**The first localization.** Let \(E/K\) be a field with an extension
of \(\alpha|_K\), and put \(F=E(u_1,u_2)\), extending \(\theta\) by the
identity on \(E\). After inverting the nonzero Laurent polynomials in
\(u_1,u_2\) over \(E\), the group degrees are \((j,k)\in\mathbb Z^2\)
with units \(g=z^j w^k\). Coefficients are written on the right.
Adjoin independent variables \(X_{i,s}\) for \(0\le i<m\),
\(s\in\mathbb Z\), with \(\alpha(X_{i,s})=X_{i,s+1}\) and
\(\theta(X_{i,s})=X_{i,s}\). Set
\[
                          h_X=\sum_{i=0}^{m-1}u_1^iX_{i,0}.           \tag{4}
\]
For the fixed \(d,t\) of the theorem and *any* offset \(f'\) in the
first localization before adjoining the \(X\)'s, we prove that
\(d,f'+h_Xt\) generate the unit right ideal after adjoining them.

For a finite set of degrees \(D\), let \(\langle D\rangle_F\) be the
right \(F\)-span of its group units. Put \(c=1+\delta\). Choose an
integer interval \(I\) of length \(b\) containing \([0,c-1]\) and
every \(z\)-degree of \(t\) or \(f'\) added to \([0,c-1]\). The empty
support of \(f'=0\) imposes no condition. For \(N\ge1\) set
\[
  D_0=I\times[0,N-1],\qquad D_1=[0,c-1]\times[0,N-1].               \tag{5}
\]
Choose the ambient rectangle \(W\) by adding
\([\min(0,j_-(d)),\max(0,j_+(d))]\) to \(I\) and adding the interval
from the least to the greatest \(w\)-degree in \(\{1,d,t,f'\}\)
to \([0,N-1]\). All intervals here consist of integers. If the latter
degree interval has width \(s\), then \(dD_0,tD_1,f'D_1\), denoting
the three image supports, lie in \(W\), and
\[
  |W|=(b+\delta)(N+s),\quad |D_0|=bN,\quad |D_1|=cN,\quad
  |D_0|+|D_1|-|W|=N-(b+\delta)s.                                   \tag{6}
\]
Choose \(N>(b+\delta)s\). Multiplication on the left by either \(d\)
or \(t\) is injective in this domain. The images
\(D=d\langle D_0\rangle_F\) and \(Q=t\langle D_1\rangle_F\)
therefore have dimensions summing to more than \(|W|\).

Use these spaces in the finite diagonal mixing lemma. With an
independent variable \(Z_g\) at each row of \(W\), it gives a nonzero
minor \(\Delta\) and a polynomial identity in the columns of \(d\) and
\(f'+\operatorname{diag}(Z_g)t\) whose value is \(e_g\Delta\) for
some coordinate unit \(e_g\). Its hypothesis on the offset holds because
the columns for \(t\) are independent, so their images under the offset
map may be prescribed as the corresponding columns for \(f'\).
Only rows in
\[
                          J=\operatorname{supp}(t)+D_1                \tag{7}
\]
contain a variable in the matrix. The determinant \(\Delta\) consequently
depends only on \(Z_g\) for \(g\in J\). For each fixed \(w\)-degree
\(k\), there are at most \(c+j_+(t)-j_-(t)=m\) such rows.
[Diagonal mixing and polynomial certificate, Lemmas 3.1–3.2](multiaffine-crossed-products-2026-10-31.md)

Under left multiplication by \(h_X\) the row at \(g=z^jw^k\) is
multiplied, in right coefficients, by
\[
   g^{-1}h_Xg
       =\sum_{i=0}^{m-1}\big(\alpha^{-k}(\mu_1^{-j}u_1)\big)^iX_{i,-k}.
                                                                        \tag{8}
\]
For fixed \(k\) the nodes are distinct. The first columns of this
Vandermonde matrix give full row rank on \(J\) at \(k\).
Different \(k\)'s use disjoint variable families. The values in (8)
at the rows of \(J\) are thus algebraically independent over \(F\).
They preserve \(\Delta\ne0\). Substitute the actual values at every
row into the polynomial identity, divide by the resulting scalar on
the right, and right-multiply by the inverse of the group unit obtained.
This proves the assertion about \(f'\). The bound \(m\) was fixed before
\(f'\) or its support was chosen.

**The second localization.** Start with the field \(K(X_{i,s})\) and
the offset \(f+h_Xt\). Invert nonzero polynomials in \(z\) over this
field. The resulting ring is a crossed product over \(K(X_{i,s})(z)\)
with group units \(u^a w^k\), \(a\in\mathbb Z^2\), \(k\in\mathbb Z\).
The group \(\mathbb Z^2\rtimes_P\mathbb Z\) is amenable. The two
presentations and the Ore localizations hold over these coefficient
extensions as well.
[Presentations of the two localizations, §§1–2](lane-W3-A-two-charts.md)

The finite matrix for this localization applied to \(d,t,f+h_Xt\)
gives a finite row set and a nonzero minor. Take \(n\ge1\) at least
the number of its rows at any one \(w\)-degree. With fresh independent
variables \(Y_{i,s}\) (\(0\le i<n,\ s\in\mathbb Z\)) obeying the same
shift convention, put \(h_Y=\sum_{i=0}^{n-1}z^iY_{i,0}\).
At a row \(g=u^a w^k\) its coefficient is
\[
             g^{-1}h_Yg=\sum_{i=0}^{n-1}\big(\alpha^{-k}(\mu^a z)\big)^i
                                           Y_{i,-k}.                  \tag{9}
\]
For fixed \(k\) these nodes are distinct by multiplicative independence
of \(\mu_1,\mu_2\). Vandermonde interpolation again preserves the minor,
so \(d,f+(h_X+h_Y)t\) generate in this localization over
\(L=K(X_{i,s},Y_{i,s})\).
[Finite matrix and interpolation, proof of Theorem 1](lane-W27-G-field-chart-source.md)

Now apply the first-localization assertion with \(E=K(Y_{i,s})\)
and \(f'=f+h_Yt\). The value of \(n\) is a fixed integer and the
\(Y\)'s are independent of the \(X\)'s. The same \(h_X+h_Y\) therefore
works in both localizations.

**Return to the ring.** Write \(A_L=L[u_1^{\pm1},u_2^{\pm1}]\) and
\(T_L=A_L[z^{\pm1};\theta]\). Clearing right Ore denominators puts
some nonzero \(a_0\in A_L\) and some nonzero \(c_0\in L[z^{\pm1}]\)
in the right ideal generated by \(d,f+(h_X+h_Y)t\) in
\(T_L[w^{\pm1};\alpha]\). They satisfy \(a_0T_L+c_0T_L=T_L\).
Indeed \(c_0\) has unit extreme \(z\)-coefficients and the
\(\theta\)-eigenvalues of the distinct monomials in \(A_L\) are distinct.
[Complementary right ideals, Lemma 2](lane-W27-G-field-chart-source.md)

The resulting expression for 1 involves finitely many rational parameter
coefficients. Clear them on the right by a common nonzero polynomial,
then specialize the variable families simultaneously along \(\alpha\)-orbits
in \(K\) on which that polynomial is nonzero. This specialization commutes
with multiplication and returns (1), with the degrees displayed in
(4) and (9).
[Specialization and orbit separation for this \(K,\alpha\), §§5–6](lane-L4c-difference-generic-source.md) \(\square\)

**Consequences.** Every finitely generated Goldie-torsion right
\(R_P\)-module is cyclic with a prescribed affine generator, and every
right ideal of \(R_P\) is generated by at most two elements. The
finite-generator merge uses (3) at common regular annihilators.
[Merge and right-ideal consequence, §5](multiaffine-crossed-products-2026-10-31.md)
