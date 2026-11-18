# Prescribed generators over an integral coefficient ring

Let \(C\subseteq A\) be unital rings with the same identity, \(M\) a
finitely generated right \(A\)-module, \(y\in M\), and \(t\in A\).
Write \(CtC\) for finite sums of products \(ctb\), \(c,b\in C\).
A module has finite length if it has a finite composition series.
Its head is its quotient by the intersection of all maximal submodules.

**Theorem.** Suppose \(CtC\) is finitely generated both on the left and
on the right over \(C\). Suppose each finitely generated \(C\)-submodule
of \(M\) has a finite-length semisimple head and each of its simple
quotients \(S\) has infinite dimension over \(\operatorname{End}_C(S)\),
acting on the left. Then
\[
                M=yA+(Mt)A\quad\Longleftrightarrow\quad
                M=(y+vt)A\text{ for some }v\in M.                       \tag{1}
\]
In particular a full tail (\(AtA=A\)) works for every offset \(y\).
For a full tail and \(M=A/I,\ y=f+I\) this gives \(I+(f+Ht)A=A\) for an \(H\in A\).
The simple-quotient dimension hypothesis always holds if \(C\) is
simple and non-Artinian, by the Jacobson density theorem.

Only one finitely generated \(C\)-submodule needs the head and dimension
tests. Choose finitely many \(u_i\in M\) such that
\(M=yA+\sum_i u_i tA\), and put
\[
                U=\sum_i u_i C,\qquad W=yC+UtC .                        \tag{2}
\]
It suffices to test \(W\); the resulting \(v\) belongs to \(U\) and
even satisfies \(W=(y+vt)C\). One can allow finite-dimensional
simple quotients in this test: if the semisimple head has length \(h\)
and \(CtC=\sum_{j=1}^l Ct b_j\) with \(b_j\in C\), it suffices that
\[
                  \dim_{\operatorname{End}_C(S)} S> l h^2               \tag{3}
\]
for each simple type in the head on which some map from \(W\) is
nonzero on \(UtC\).

*Proof.* Every nonzero simple-quotient test on \(UtC\) takes many
independent values as \(u\) ranges over \(U\). The finite head of
\(W\) permits all its tests to be satisfied by one \(u\).

The reverse implication in (1) follows by inclusion. For the forward
implication finite generation of \(M\) gives the list in (2).
The right finite generation of \(CtC\) makes \(W\) finitely generated,
since \(UtC=\sum_i u_i(CtC)\). We may take \(W\ne0\), the zero case
being immediate. Choose \(b_1,\ldots,b_l\in C\) such that
\(CtC=\sum_j Ct b_j\); for the quantitative bound any \(l\) generators
of the specific form \(t b_j\) suffice. For arbitrary left generators
\(r_j=\sum_s c_{js}t b_{js}\) the same proof works with the total
number of displayed \(b_{js}\) in (3).

Fix a simple quotient type \(S\), write \(\Delta=\operatorname{End}_C(S)\),
and let \(\lambda:W\to S\) be \(C\)-linear with \(\lambda(Ut)\ne0\).
The left \(\Delta\)-span \(V_\lambda\) of \(\{\lambda(ut):u\in U\}\)
satisfies
\[
                        S=\sum_{j=1}^l V_\lambda b_j .                  \tag{4}
\]
Indeed a nonzero value \(\lambda(u_0t)\) generates \(S\) over \(C\).
For any \(b\in C\), write \(tb=\sum_j c_j t b_j\); the vectors
\(u_0c_j\) still belong to \(U\). Right multiplication on \(S\)
is \(\Delta\)-linear. Thus \(V_\lambda\) has infinite dimension under
the infinite-dimension hypothesis and dimension \(>h^2\) under (3).

For each of the finitely many types choose a left \(\Delta\)-linear
complement \(H_S\) in \(\operatorname{Hom}_C(W,S)\) to the maps
vanishing on \(UtC\). The space \(P_S=\{\lambda(y):\lambda:W\to S\}\)
has dimension at most the multiplicity of \(S\) in the head.
For \(u\in U\) the maps \(H_S\to S,\ \lambda\mapsto\lambda(ut)\)
form an additive family with one common parameter. Equation (4) and
the [simultaneous additive rank lemma](additive-rank-source-selection-2026-10-31.md)
give one \(v\) such that all these maps are injective modulo \(P_S\).

Here is the finite bound in this application. Work over the product of
the endomorphism division rings and measure dimensions by total module
length. The domain \(\bigoplus H_S\) and the protected space
\(\bigoplus P_S\) have length at most \(h\) each. If the maximum rank
modulo the protected space is \(r<h\) and is below the domain length,
choose a maximizing map \(B\) and a nonzero kernel vector in one factor.
Equation (4) supplies a map \(D\) sending that vector outside the
protected space whenever its current length is at most \(h^2\).
Enlarge the protected space by the two images, adding length at most
\(2r\). The maximum rank must drop: if \(F\) still had rank \(r\)
modulo the enlargement, its image modulo the old space would be
disjoint from both images and their sum. The rank bounds on \(F+B\)
and \(F+D\) would give \(\ker B=\ker F\subseteq\ker D\) modulo the
old space, contrary to the vector chosen. Total protected length
never exceeds \(h+2\sum_{r=1}^{h-1}r=h^2\). A drop to rank zero
contradicts (4) on any nonzero domain factor. This proves injectivity
at the initial space, including the case of zero-dimensional complement.

If a map \(\lambda:W\to S\) kills \(y+vt\), its complement component
evaluates on \(vt\) into \(P_S\), hence is zero. The remaining map
annihilates both \(UtC\) and \(y\) and therefore all of \(W\). A
proper submodule generated by \(y+vt\) would lie in a maximal
submodule since \(W\) is finitely generated. We obtain \(W=(y+vt)C\),
and (2) gives (1).

**One multiplier for a finite list.** Let \(M_i=m_i A\) be cyclic,
let \(y_i\in M_i\), and suppose \(M_i=y_i A+(M_i t_i)A\) for every
index. Under the same hypotheses on \(Ct_i C\) and the finite
\(C\)-submodules of \(M_i\), there is one \(H\in A\) with
\[
                       M_i=(y_i+m_i Ht_i)A\qquad\text{for all }i .
\]
Indeed put \(L=(m_i)_i A\subseteq\bigoplus_i M_i\) and let
\(\pi_i:L\to M_i\) be projection. Lift the finite lists of witnesses
in (2) for all coordinates to \(L\), and let \(U\) be their joint
\(C\)-span. For \(W_i=y_i C+\pi_i(U)t_i C\), apply (4) with
\(\pi_i(U)\) in place of \(U\). In the additive rank argument take
one division-ring factor for each pair consisting of an index and a
simple type in the head of \(W_i\), even when two coordinates share
that type. Every nonzero test in a factor has the same infinite
evaluation dimension when the common parameter ranges over \(U\),
since its projection onto \(\pi_i(U)\) is surjective. The resulting
single parameter belongs to \(L\), hence has the form \((m_i H)_i\).
The finite bound also applies with \(h\) the sum of the head lengths
and with the corresponding \(l_i\) for each coordinate.

**Skew and differential operators.** The result applies to a skew
Laurent extension \(A=C[z,z^{-1};\sigma]\) of a simple non-Artinian
coefficient ring \(C\), at every finitely generated right \(A\)-module
that is locally of finite length over \(C\). Here \(\sigma\) is an
automorphism and \(zc=\sigma(c)z\). More generally it applies to a
crossed product of \(C\) by any group: each homogeneous component
is a simple \(C\)-bimodule generated by one unit on either side.
Thus \(CtC\) is a submodule of a finite semisimple bimodule and a finite
sum of such simple types, giving both finiteness requirements.
For \(A=C[z;\sigma,\delta]\), where
\(zc=\sigma(c)z+\delta(c)\), the degree filtration has the same simple
bimodules as successive quotients. A sub-bimodule of a finite filtered
piece has finite length with those simple types, so the same conclusion
holds there. These module statements require only \(M=yA+(Mt)A\).

For example let \(C\) be the characteristic-zero first Weyl algebra
with \(ba-ab=1\), and let \(\sigma(a)=2a,\ \sigma(b)=b/2\). In the
simple skew Laurent ring \(A=C[z,z^{-1};\sigma]\) the monic element
\(z-1\) and the regular coefficient \(b\) lie in a common proper
right ideal. Nevertheless for every \(n\ge1,\ t\ne0,\ f\in A\),
\[
                            b^n A+(f+Ht)A=A                             \tag{5}
\]
for some \(H\). Indeed \(C/bC\) is the simple polynomial module,
by multiplication and differentiation, and \(C/b^n C\) has a
length-\(n\) filtration. The coefficient modules in \(A/b^n A\)
are its twists, one for each Laurent degree. Their direct sum is
locally of finite length. Apply (1) using simplicity of \(A\).
[Ring, right action and the proper ideal](lane-W34-L-skew-laurent.md)

**A boundary at finite simple dimension.** For every \(m\ge1\) the
infinite-dimension hypothesis cannot be replaced by the lower bound
\(m\), even for a cyclic torsion module over a simple right Goldie ring
and a full nonzero tail. Let \(D\) be the [simple two-sided Ore domain](lane-W37-D-simple-ore-domain.md)
over its central field \(k\) with regular divisor \(d\) requiring three
terms \(u d v\) to express \(1\). Put \(A=M_m(D)\), \(C=M_m(k)\),
and \(M=A/dI_m A\), where \(I_m\) is the identity matrix. Finite
\(C\)-submodules have finite length, and the unique simple right
\(C\)-module has dimension \(m\) over its endomorphism field \(k\). Take \(t=e_{11}d I_m\).
The bimodule \(CtC\) is isomorphic to \(C\) since \(d\) commutes with
its entries, and \(AtA=A\) by simplicity. A zero-offset generator
would give \(I_m=dI_m P+H e_{11}dI_m Q\). Its \(i\)-th diagonal
entry would be \(1=dP_{ii}+H_{i1} d Q_{1i}\), impossible.
The domain \(D\) has an infinite ascending chain of right ideals.
