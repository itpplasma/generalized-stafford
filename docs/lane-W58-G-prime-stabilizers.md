# Affine generation from stabilizers of coefficient primes

Let \(C\) be a commutative Noetherian domain and \(G=\mathbb Z^r\),
\(r\ge1\), acting faithfully on \(C\) by automorphisms \(\sigma_g\).
Let \(A=C*G\) be a simple crossed product: it has a left \(C\)-basis of
units \(u_g\), with \(u_g b=\sigma_g(b)u_g\) and
\(u_gu_h\in C^\times u_{g+h}\). For a prime ideal \(P\) let
\(G_P=\{g:\sigma_g(P)=P\}\).

**Theorem.** Suppose there are finitely many nonzero homomorphisms
\(\phi_i:G\to\mathbb Z\) such that every nonzero prime ideal \(P\)
satisfies \(G_P\subseteq\ker\phi_i\) for some \(i\).
Then for any finite list of nonzero \(d_j,t_j\in A\) and arbitrary
\(f_j\in A\), a single \(H\in A\) satisfies
\[
                   A=d_j A+(f_j+H t_j)A\quad\text{for every }j.        \tag{1}
\]
The centre can be finite. In particular \(f_j=B_jd_j,\ t_j=a_jd_j\)
gives the affine Stafford identity for arbitrary \(B_j\) and nonzero
\(a_j,d_j\).

*Proof.* Put an operator with highest term one into the corrected ideal
for each of the listed directions. Then put a nonzero coefficient into
the same ideal. If the quotient survives, a coefficient prime in its
support selects a direction in which the highest term cannot cancel.

The ring is a Noetherian domain, by iterated skew Laurent extension and
the ordered group basis. Its nonzero elements are right Ore. It suffices
to prove (1) for one input by the
[finite-list reduction](lane-W34-S-simultaneous-inputs.md). Choose
\(w\in G\) outside the finitely many kernels and orient the characters
so \(\phi_i(w)>0\). For the empty list of characters omit the steps
involving \(w\) and use \(u_0=1\) in the localization step.

**Highest terms in several directions.** Fix a current multiplier \(H\),
write \(g=f+Ht\), and put \(I=dA+gA\). For one character \(\phi\),
let \(J\) be the graded right ideal of highest \(\phi\)-degree parts
of elements of \(I\), including their sums. Each homogeneous element
of \(J\) is the highest part of an actual expression \(dU+gV\):
in a fixed degree add the corresponding expressions, after homogeneous
right multiplication as necessary. The domain property gives the
product rule for highest parts. Retain expressions for a finite
homogeneous generating set of \(J\) by Noetherianity. For each earlier
direction retain an expression of highest part one.

If \(J\ne A\), choose \(V_0\ne0\) with \(dU_0+gV_0=0\) by right Ore
(and use \(V_0=1\) if \(g=0\)). Write \(a\ne0\) for the highest
\(\phi\)-part of \(tV_0\). Simplicity gives
\(1=\sum_b p_b a q_b\). Taking the degree-zero part gives such an
expression with \(p_b,q_b\) homogeneous for \(\phi\). For all large
\(N\), the correction \(h_b=u_{-Nw}p_b\) has degrees so low in
every listed direction that replacing \(g\) by \(g+h_b t\) preserves
all retained highest parts, for every \(b\). But
\[
           u_{-Nw}=\sum_b h_b a q_b,\qquad
           dU_0+(g+h_b t)V_0=h_b t V_0 .                               \tag{2}
\]
Since the leftmost element is a unit, some \(h_b a\notin J\). It is
the actual highest part of the new expression at right. Thus the
new graded ideal properly contains \(J\). The ascending chain condition
forces \(J=A\), yielding an expression with highest part exactly one.
Process the finite list of characters in order.

**A coefficient in the same ideal.** Put \(K=\operatorname{Frac}(C)\)
and \(S=K*G\). The [field calculation, Lemmas 2.1 and 3.2 and Section 4](multiaffine-crossed-products-2026-10-31.md)
gives the following precise specialization. For \(d,e\ne0\) and any
\(g\in S\), some \(b\in C\) satisfies
\[
                              S=dS+(g+b e)S .                           \tag{3}
\]
Indeed the proof uses the image of a finite group frame under left
multiplication by \(d\), and disjointly supported columns of left
multiplication by \(e\). The offset columns are their corresponding
\(g\)-images. This construction uses only regularity of \(d\) and
nonvanishing of \(e\), with no factorization of \(e,g\). It gives a
nonzero multiaffine determinant in distinct maps
\(\sigma_h:C\to K\). Lemma 2.1 works on the domain \(C\): additive
finite differences reduce the degree, and distinct multiplicative
characters on \(C\setminus\{0\}\) are linearly independent over \(K\)
by the same minimal-relation argument. Thus the determinant can be
specialized with \(b\) in \(C\) itself.

Take \(e=u_{-Nw}t\) for \(N\) large enough that \(b u_{-Nw}t\)
preserves every retained highest part for every \(b\in C\).
Use the resulting multiplier \(H+b u_{-Nw}\) in \(I\).
The two right cofactors in (3) have a common nonzero right denominator
in \(C\), by writing the finitely many coefficients on the right.
Thus \(I\cap C\) contains a nonzero element.

**Support at one prime orbit.** Suppose \(v=1+I\ne0\). Its proper
annihilator in \(C\) is nonzero. Choose a prime \(P\) of least height
over this ideal. Heights of primes in a commutative Noetherian ring
are finite by the height theorem applied in the local ring.
On the orbit of \(P\) the set
\[
        E=\{Q\in G P : (vC)_Q\ne0\}                                   \tag{4}
\]
is nonempty and finite: any such \(Q\) has the same height as \(P\)
and contains the annihilator, hence is one of its finitely many
minimal primes. Choose a listed \(\phi\) killing \(G_P\).
The integer \(\ell(\sigma_g(P))=-\phi(g)\) is well-defined. For each
homogeneous right multiplier in \(C u_h\), the support of its product
with \(v\) in this orbit is contained in \(\sigma_{-h}(E)\), since
\(u_h b=\sigma_h(b)u_h\). Its heights \(\ell\) are therefore at most
\(\max_E\ell+\phi(h)\).

The retained expression for \(\phi\) gives \(v+\sum_{\phi(h)<0}v b_h u_h=0\),
with \(b_h\in C\). Localize this equality of right \(C\)-module vectors
at a prime in \(E\) of maximum \(\ell\). Every lower summand vanishes,
while \(v\) survives, a contradiction. This proves (1).

**The two finite-centre orders.** Both rings in the
[periodic-module example](lane-W58-P-periodic-modules.md) satisfy (1)
at every nonzero divisor. In the second ring, which has a one-dimensional
module over its coefficient division ring, use its subring
\[
                 A=K[Z^{\pm1}]*\langle s,X\rangle ,\qquad
                        \langle s,X\rangle\cong\mathbb Z^2.             \tag{5}
\]
Here \(K=\mathbb F_5(t_i,v_i:i\in\mathbb Z)\), \(s\) shifts only the
\(v_i\), and \(X\) acts by (5) of the periodic-module example on \(K\)
and sends \(Z\) to \(t_0^{-1}Z\). The actions commute and are faithful
as a group action, by their separate shifts of the two index families.

A nonzero prime of \(K[Z^{\pm1}]\) has an irreducible generator with
extreme coefficients nonzero and degree \(n>0\) after normalization.
If \(g=s^a X^b\) fixes the prime, then \(g(Z)=q Z\) for \(q\in E^\times\),
where \(E=\mathbb F_5(t_i:i\in\mathbb Z)\) and the sum of all
\(t_i\)-orders of \(q\) is \(-b\). For the ratio \(r\in K^\times\)
of constant to highest coefficient, invariance gives
\[
                               g(r)/r=q^n .                              \tag{6}
\]
If \(a\ne0\), all iterates \(g^j(r)/r\) lie in \(E\). Shifting the
finitely many \(v_i\) occurring in \(r\) to disjoint indices shows
\(r\in E\): the two rational function fields on disjoint sets of
\(v_i\)'s intersect in \(E\), and multiplication by elements of \(E\)
does not change the field containing \(r\). The sum of the orders on
the left of (6) is then zero, forcing \(b=0\). Hence no stabilizer
contains an element with both coordinates nonzero. Being a subgroup,
it lies in one of the two coordinate axes. Every nonzero prime orbit
is infinite. A nonzero proper invariant ideal of the Laurent principal
ideal domain would permute a finite nonempty set of prime factors,
which is impossible. The crossed product is simple: in a nonzero ideal
choose a nonzero element of smallest support and shift a term to the
identity degree. Commutation with coefficients forces all other
degrees to vanish by faithfulness. The intersection with the coefficient
ring is then nonzero and invariant, hence contains one.

Apply the theorem with the two coordinate characters. The original
ring contains \(A\) and lies in its quotient division ring: it is
obtained by adjoining the fractions of \(K[s^{\pm1};\rho]\). The
[fractional-input theorem](lane-W45-F-fractional-inputs.md) transfers
(1), with witnesses in \(A\). This proves the full identity also on the
side of the example where the monic and regular coefficient belong
to a proper right ideal.
