# Three two-sided multiples in a simple Ore domain

Let \(w_d(r)\) be the least integer \(b\) for which matrices over a unital
ring satisfy
\[
                         I_r=A(dI_b)B.                                  \tag{1}
\]
Set \(w_d(r)=\infty\) if there is no such factorization.

**Theorem.** There is a countable simple domain \(R\) with left and right
Ore fractions and a nonzero element \(d\) for which
\[
            w_d(1)=3,\qquad w_d(r)\ge (16r+7)/9\quad(r\ge1).            \tag{2}
\]
In particular \(1=dU+HdV\) has no solution in \(R\).
No unital simple right Noetherian subring of \(R\) contains \(d\).

We force every nonzero coefficient to generate the unit ideal with its
translates. At each stage one copy of the coefficient ring suffices to
impose this condition. The other copies retain independent line bundles
that obstruct (1).

**The coefficient ring.** Let \(K=\mathbb Q(s_1,s_2,\ldots)\) be the field
of rational functions in independent variables. Start with the trivial
group \(G_0\) acting on \(C_0=K[u,v,w]\). At step \(i\ge1\) put
\[
          m_i=2^{i+3},\qquad G_i=G_{i-1}\times\mathbb Z/m_i\mathbb Z.
                                                                         \tag{3}
\]
Take \(m_i\) copies of \(C_{i-1}\) in their tensor product over \(K\).
The last cyclic factor rotates the copies, and \(G_{i-1}\) acts on all of
them by its previous action. Embed \(C_{i-1}\) as copy zero. Adjoin
variables \(y_h\) for \(h\in G_i\), permuted by \(g(y_h)=y_{gh}\).
For a chosen nonzero \(f_i\in C_{i-1}\), invert the invariant
\[
                           F_i=\sum_{h\in G_i} y_h h(f_i)                \tag{4}
\]
to obtain \(C_i\). Each \(C_i\) is a localization of a polynomial ring
in finitely many variables over \(K\). Its group permutes the variables,
the copies embed, and (4) is nonzero by independence of the new variables.

Choose the \(f_i\) so every nonzero element of \(C=\bigcup_i C_i\)
occurs. For example, enumerate the nonzero elements of each stage upon
its construction and process the pairs (stage, index) by increasing sum,
using indices starting at one and one pair per step. Each indicated stage
then exists when used. Write \(G=\bigcup_i G_i\). A nonzero \(G\)-stable
ideal contains some \(f_i\), hence contains \(F_i/F_i=1\) by (4).

**The domain and its ideals.** Let \(D\) be the rational Hamilton division
algebra, with \(I^2=J^2=-1\) and \(IJ=-JI\). Define \(R_i\) by adjoining
commuting units \(z_1,\ldots,z_i\) to \(D\otimes_{\mathbb Q} C_i\), with
\[
               z_a c=g_a(c)z_a,\qquad z_a^{m_a}=s_a,                   \tag{5}
\]
where \(g_a\) generates the \(a\)-th cyclic factor. The units commute
with \(D\). As a left coefficient module take the basis
\(z_1^{e_1}\cdots z_i^{e_i}\), \(0\le e_a<m_a\), multiplying by (5).
The actions agree on earlier stages, so these rings embed successively.

Here is a domain containing \(R_i\). Let \(T\) denote its finite set of
coefficient variables before localization, and
\(L=\mathbb Q(T,s_{i+1},s_{i+2},\ldots)\).
The algebra \(D\otimes L\) is a division algebra since its norm is a sum
of four squares over a formally real field. Form the iterated skew Laurent
ring over it with commuting shifts \(z_a\) acting by the same permutations
of \(T\). It is a domain by leading terms. The central Laurent monomials
\(s_a'=z_a^{m_a}\) are algebraically independent over \(L\), by uniqueness
of Laurent expansion. Invert the nonzero \(G_i\)-invariant elements of
\(L[s_1'{}^{\pm1},\ldots,s_i'{}^{\pm1}]\), which are central. Each
nonzero polynomial in that Laurent ring now has an inverse by its orbit
product. Thus the coefficient field contains \(L(s_1',\ldots,s_i')\).
The residue monomials in (5) remain linearly independent over
\(D\otimes L(s_1',\ldots,s_i')\) by clearing a common denominator and
separating exponent classes. Identifying \(s_a'\) with \(s_a\) embeds
\(R_i\) in this domain.

Inverting the nonzero elements of \(C_i^{G_i}\) in \(R_i\) gives a
division ring. Indeed every nonzero coefficient in \(C_i\) becomes
invertible by its orbit product. The field \(\operatorname{Frac} C_i\)
is finite over its fixed field by the finite group fixed-field theorem,
and each invariant fraction can be written with invariant denominator
by the same orbit product. The localized domain is therefore finite
dimensional over a central field. Writing a left or right fraction in
this central localization proves both Ore conditions at the stage.
Every pair in the union \(R=\bigcup_i R_i\) lies in one stage, so \(R\)
is a countable two-sided Ore domain.

Each ideal of \(R\) is tested on coefficients as follows. Choose a nonzero
element of a nonzero two-sided ideal with the fewest nonzero group
coefficients. Multiply by a group unit so the identity coefficient is
nonzero. Commuting with any \(c\in C\) removes that coefficient, so the
commutator vanishes by minimality. Each nonidentity group element moves
a coefficient variable. Comparing its coefficient in the commutator,
using cancellation, removes it from the support. The ideal thus meets
\(D\otimes C\) nontrivially. Conjugation by \(I,J\) acts by signs on
\(1,I,J,IJ\). Averaging with the four sign characters isolates any
nonzero component. Multiplication by the inverse quaternion basis unit
puts a nonzero element in the intersection with \(C\). This intersection
is \(G\)-stable, so it contains \(1\).

**The width.** Take \(d=1+uI+vJ+wIJ\) in \(R_0\).
The explicit quaternion identity gives \(w_d(1)\le3\).
[Three-term identity (5)](lane-W33-D-domain-fullness.md)

Let \(k\) be an algebraic closure of \(K\) and let \(X\) parametrize
rank-one projectors \(P\) on \(k^2\). Write \(E=1-P\).
Put \(N_i=|G_i|\), \(q_0=1\), and \(q_i=(m_i-1)q_{i-1}\).
We construct maps \(\phi_i:C_i\to k[X^{q_i}]\) for which, in a fixed
splitting \(D\otimes k=M_2(k)\), the matrices
\(\phi_i(h(d))\) for \(h\in G_i\) consist of one \(2E\) on each of the
\(q_i\) factors and invertible constant blocks otherwise.
Here \(h\) fixes \(D\) and \(\phi_i\) acts on coefficients.
At stage zero, send \(u,v,w\) to the coordinates of the traceless matrix
\(2E-1\) in the basis \(I,J,IJ\). For the next stage use independent
copies of the preceding map on the first \(m_i-1\) copies of \(C_{i-1}\).
On the last use a \(k\)-point where \(f_i\) and all determinants of
\(h(d)\), \(h\in G_{i-1}\), are nonzero. They are finitely many nonzero
functions on a localization of affine space. The initial determinant is
\(1+u^2+v^2+w^2\), and all coefficient embeddings are injective.
Choose \(h\) translating copy zero to the last with trivial old group
component. Send \(y_h\) to the reciprocal of the evaluated \(h(f_i)\)
and the other new variables to zero. Then \(F_i\) maps to one, which
extends the map to \(C_i\) and proves the assertion.

Represent \(R_i\) over \(k[X^{q_i}]\) by sending coefficients to diagonal
blocks indexed by \(h\in G_i\) and evaluated at \(\phi_i\circ h\).
Represent \(z_a\) on columns by \((z_a v)_h=s_a^{1/m_a}v_{hg_a}\), fixing
one root in \(k\). The permutation and scalar satisfy (5).
The image bundle \(W\) of \(d\) has rank \(2N_i-q_i\). It is the sum of
the \(q_i\) independent complementary lines and a trivial bundle.
For \(h_j=c_1((\operatorname{im} P_j)^\vee)\) on factor \(j\), the
affine bundle \(X^{q_i}\to(\mathbb P^1)^{q_i}\) and the projective bundle
formula give
\[
   \mathrm{CH}^*(X^{q_i})=\mathbb Z[h_1,\ldots,h_{q_i}]/(h_j^2),\qquad
   c(W^{\oplus b})=\prod_{j=1}^{q_i}(1+b h_j).                         \tag{6}
\]
[Projector variety and Chern classes (6)–(7)](lane-W33-F-amplified-fullness.md)

Any witnesses to (1) lie in one stage. In this representation the map
\((dI_b)B\) splits a trivial bundle of rank \(2rN_i\) from \(W^{\oplus b}\)
with retraction induced by \(A\). Its complement has the Chern class in
(6), whose degree-\(q_i\) coefficient is \(b^{q_i}\ne0\). Consequently
\[
 b(2N_i-q_i)-2rN_i\ge q_i,\qquad
 \frac{q_i}{N_i}=\prod_{a=1}^i(1-m_a^{-1})
             \ge 1-\sum_{a=1}^{\infty}m_a^{-1}=7/8.                    \tag{7}
\]
This gives (2), including \(w_d(1)\ge3\) by integrality.
A unital subring containing \(d\) inherits every lower bound in (2),
since its witnesses also work in \(R\). In a simple right Noetherian
subring the nonzero element \(d\) is regular, and the asymptotic
generation theorem gives \(w_d(r)/r\to1\), contrary to (2).
[Asymptotic generation, Proposition 1](lane-W33-F-amplified-fullness.md)

**An ascending chain for every choice of copy numbers.** Keep (4) and
allow any \(m_i\ge2\), even when the product in (7) tends to zero.
In every resulting ring the right ideals generated by the first
\(j\) variables \(y_1^{(1)},\ldots,y_1^{(j)}\) increase strictly.
Here \(y_1^{(i)}\) is the stage-\(i\) variable at the identity of \(G_i\).

Indeed, there is a \(K\)-algebra map \(C_i\to C_{i-1}[Y_i]\) fixing copy
zero and sending \(y_1^{(i)}\) to \(Y_i\). On the other copies choose
\(K\)-points with the last evaluation of \(f_i\) a nonzero scalar \(v\).
Such points exist since each old ring is a localization at finitely many
nonzero polynomials and \(K\) is infinite. For \(h\) rotating copy zero
to the last with trivial old component, send \(y_h\) to
\((1-Y_i f_i)/v\); send the remaining new variables to zero. This gives
\(F_i\mapsto1\). Starting with \(C_0\to K\) at the origin, composition
gives a map \(C\to K[Y_1,Y_2,\ldots]\) carrying each displayed generator
to its corresponding indeterminate. Finally take the identity group
coefficient and then its scalar quaternion coordinate. This additive
projection \(R\to C\) fixes \(C\) and commutes with left multiplication
by \(C\). A right-ideal relation for the next generator would therefore
put \(Y_{j+1}\) in \((Y_1,\ldots,Y_j)\), an impossibility.
