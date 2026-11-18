# Affine generation without finite invariant extensions

Let \(R\) be a nonzero simple right Noetherian ring and a crossed
product \(R=\bigoplus_{g\in G}u_g B\) over a locally finite group
\(G\). Thus every finite subset of \(G\) generates a finite subgroup.
The homogeneous units \(u_g\) normalize \(B\), and their products
may differ from the chosen representatives by arbitrary units of \(B\).
Suppose \(B\) is finite as a module over a commutative domain
\(C\subseteq Z(B)\) preserved by all the \(u_g\).
Write \(V_C(c)\) for the prime ideals containing \(c\), and
\(\operatorname{Max} C\) for the maximal ideals with the Zariski topology.

**Theorem.** Fix a regular nonunit \(d\in R\). Suppose some
\(0\ne c\in dR\cap C\) satisfies
\[
       h=\dim(\operatorname{Max} C\cap V_C(c))<\infty.                 \tag{1}
\]
Dimension is the supremum of the lengths of strict chains of nonempty
irreducible closed subsets. For every \(t\ne0\) and \(f\in R\) there are
\(H,U,V\in R\) such that
\[
                         1=dU+(f+Ht)V.                                 \tag{2}
\]
Every regular \(d\) has a nonzero right multiple \(c=dp\) in \(C\) by the
[coefficient argument, equation (15)](lane-W40-L-singular-selection.md).
Condition (1) is the additional hypothesis at this anchor.
If (1) holds for every nonzero nonunit of \(C\), substituting
\(f=B_1d\) and \(t=ad\) proves the full affine identity at every anchor
and every nonzero \(a\), including zero divisors. Regular means a
non-zero-divisor on both sides. A unit anchor gives (2) directly.

*Proof.* We retain just the finitely many coefficients of a multiplication
table and the input elements. This produces the bounded central supports
required by the [finite central selection theorem, §1](lane-W40-L-singular-selection.md).

First \(B\) is right Noetherian. For a right ideal \(J\subseteq B\), the
degree-zero part of \(JR\) is \(J\). Also, for every radical ideal
\(I\subseteq C\),
\[
                            IB\cap C=I.                                 \tag{3}
\]
Indeed, at a prime \(\mathfrak p\supseteq I\), the finite module
\(B_{\mathfrak p}\) over \(C_{\mathfrak p}\) contains its nonzero identity,
since \(C\hookrightarrow B\) remains injective after localization.
Nakayama's lemma gives \(I B_{\mathfrak p}\ne B_{\mathfrak p}\).
Consequently every element of \(IB\cap C\) belongs to \(\mathfrak p\).
Intersecting the primes gives (3). Ascending chains of radical ideals
in \(C\) therefore stabilize, so \(\operatorname{Spec} C\) is
topologically Noetherian.

Write \(c=dp\). Given a finite subset of \(R\), take a finite subgroup
\(F\) containing the degrees of its elements and of \(d,p,c\).
Set \(Z=C^F\). Conjugation induces an action of \(F\) on \(C\)
because every unit twist commutes with \(C\).
The orbit polynomial makes each element of \(C\) integral over \(Z\).
Choose homogeneous right \(C\)-module generators of
\(\bigoplus_{g\in F}u_g B\), including \(1\). Express the input
elements, \(d,p,c\), and all pairwise products of these generators in
this list. Adjoin their coefficients, \(c\) itself and their
\(F\)-translates to \(Z\). The resulting \(F\)-stable ring \(C'\subseteq C\)
is finite over \(Z\) by integrality and finite generation. The right
\(C'\)-span \(A\) of the generators is closed under multiplication:
moving a coefficient past a homogeneous generator applies a group
translate. Thus \(A\) is a unital subring containing the finite subset
and \(d,p,c\), and is module-finite over its central subring \(Z\).

The element \(n=\prod_{g\in F}g(c)\) belongs to \(Z\cap cA\).
Since \(cA\subseteq dA\), it annihilates \(A/dA\). Contraction of
maximal ideals restricts to a closed surjection
\[
  \operatorname{Max} C\cap V_C(c)\longrightarrow
                     \operatorname{Max} Z\cap V_Z(n).                  \tag{4}
\]
Indeed, any maximal ideal above a maximal ideal containing \(n\)
contains some \(g(c)\). Translating it back gives a maximal ideal
containing \(c\) with the same contraction. For any ideal \(I\supseteq(c)\)
the image of \(\operatorname{Max} C\cap V_C(I)\) is
\(\operatorname{Max} Z\cap V_Z(I\cap Z)\) by integral lying over for
\(C/I\). This proves closedness. A closed surjection from a Noetherian
space cannot increase dimension: starting with the largest member of
a chain of irreducible closed sets, choose a component of its preimage
mapping onto it, then repeat within that component. Closedness and
finiteness of the components guarantee such a choice at each step.
Thus (4) has Noetherian target of dimension at most \(h\).
The maximal support of the finite \(Z\)-module \(A/dA\) is closed in
that target and obeys the same bound. The subrings \(A\) are cofinal
and \(h\) is independent of their choice. The selection theorem gives (2).

**A single-anchor obstruction.** In the rational Weyl algebra
\(\mathbb Q\langle x,\partial\mid\partial x-x\partial=1\rangle\),
no unital subring \(A\) finite over a commutative central subring
contains \(x\) together with coefficients witnessing \(1=\sum_i u_i x v_i\).
Every element commuting with a nonconstant polynomial \(p(x)\) lies in
\(\mathbb Q[x]\): for an element of highest derivative order \(j>0\)
and leading coefficient \(f_j(x)\), the commutator with \(p(x)\) has
nonzero leading coefficient \(j f_j p'\) at order \(j-1\). A central
subring of \(A\) therefore lies in \(\mathbb Q[x]\). If it contains a
nonconstant polynomial then \(A\subseteq\mathbb Q[x]\), where evaluation
at zero excludes the fullness identity. Otherwise finite generation over
a subring of \(\mathbb Q\) contradicts the rational linear independence
of the powers of \(x\). Yet \(1=x(-\partial)+\partial x\) in the Weyl
algebra. Even the coefficients of a fullness certificate for this one
element can escape every such subring.
