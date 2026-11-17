# One integral source for a field chart and a shift chart

Let \(p\) be a prime, \(K=\mathbb F_p(\mu_1,\mu_2)\), and
\(A=K[u_1^{\pm1},u_2^{\pm1}]\). In the finite-centre test ring put
\[
 T=A[z^{\pm1};\theta],\qquad R=R_P=T[w^{\pm1};\alpha].
\]
Here \(z b=\theta(b)z\), \(\theta(u^v)=\mu^v u^v\), and \(\theta\)
fixes \(K\). The automorphism \(\alpha\) fixes \(z\) and acts on both
\(\mu^v\) and \(u^v\) by \(v\mapsto Pv\), for the hyperbolic matrix
\(P\) of the test ring. The vectors \(v\) are in \(\mathbb Z^2\);
\(\mu^v=\mu_1^{v_1}\mu_2^{v_2}\), and \(u^v\) is defined similarly.
All modules are right modules. The ring \(R\) is a simple Noetherian
domain. A chart below is a right Ore localization of \(R\).
[Ring hypotheses and orbit separation, §6](lane-L4c-difference-generic-source.md)

**Theorem 1.** Let \(d=\sum_{j=l}^u w^j d_j\ne0\), with nonzero
end coefficients in \(T\). Suppose at least one end \(d_l\) or \(d_u\)
has either of the following properties.

1. It consists of a single \(z\)-degree.
2. Its highest or its lowest \(z\)-coefficient is a unit of \(A\).

Then for all \(f\in R\) and \(0\ne t\in R\) some \(H\in R\) has
\[
                         dR+(f+Ht)R=R.                              \tag{1}
\]
In particular this covers every operator, of any \(w\)-width, with
one end invertible in the larger coefficient ring obtained from \(T\)
by inverting \(K[z^{\pm1}]\setminus\{0\}\). Such an end in \(T\) is
\(u^v g(z)\) for some nonzero \(g(z)\in K[z^{\pm1}]\).
Taking \(f=Bd,\ t=ad\) gives the ordered Stafford identity for all
nonzero \(a\) and all \(B\).
[Localized unit convention, §0](lane-W9-R1-unit-end-r1.md)

**Lemma 2 (one-sided coefficient denominators).** Let \(S_+\) be the
operators in \(T\) whose highest \(z\)-coefficient is a unit of \(A\),
and \(S_-\) those whose lowest coefficient is a unit. Each is an
\(\alpha\)-stable right Ore set. For each sign,
\[
                cT+bT=T\qquad(0\ne c\in A,\ b\in S_\pm).            \tag{2}
\]
These conclusions also hold after extending \(K\) by independent
variables fixed by \(\theta\), with \(\alpha\) acting as a shift on
their indices.

*Proof.* For \(b\in S_+\), positive \(z\)-shifts of any finite list in
\(T/bT\) eventually enter a fixed finitely generated \(A\)-module by
the high-end recurrence. For \(m\in T/bT\) its entire positive orbit
therefore spans a finitely generated \(A\)-module: add the finitely many
early shifts and use Noetherianity. The successive spans stabilize.
A monic polynomial in \(z\) kills \(m\), proving the right Ore relation.
The set is multiplicative by the skew product rule, consists of regular
elements, and is preserved by \(\alpha^{\pm1}\).

In \(Q=T/(cT+bT)\) put \(e=1+cT+bT\) and \(V=\sum_{j\ge0}ez^jA\).
The preceding recurrence makes \(V\) finite over \(A\). Finitely many
shifts generate it. Each is killed by a translate \(\theta^{-j}(c)\);
their product annihilates \(V\) over the commutative domain \(A\).
Let \(J=\operatorname{ann}_A(V)\). From \(Vz\subseteq V\) one obtains
\(\theta(J)\subseteq J\); the ascending chain
\(J\subseteq\theta^{-1}(J)\subseteq\cdots\) stabilizes, giving equality.
Distinct monomials \(u^v\) have distinct \(\theta\)-eigenvalues \(\mu^v\),
so a finite Vandermonde system extracts a unit from any nonzero stable
ideal. Thus \(V=0\), hence \(e=0\). Using \(z^{-1}\) gives the low-end
case. All arguments survive the stated field extension. \(\square\)

*Proof of Theorem 1.* One localized calculation permits an arbitrary
finite enlargement of the source family. In the other, monomials with
new coefficient variables give independent diagonal entries for one
finite matrix.

Write \(M=R/dR\) and \(e=1+dR\). Simplicity gives a finite list
\(r_i\in R\) such that \(\sum_i(er_i t)R=M\). Let \(X_{ij}\)
(\(j\in\mathbb Z\)) be algebraically independent and \(E=K(X_{ij})\).
Extend \(\alpha\) by \(X_{ij}\mapsto X_{i,j+1}\), and let the variables
commute with all of \(T\). Write
\[
                         f'=f+\sum_i r_i X_{i0}t .                   \tag{3}
\]
The zero quotient already satisfies (1). Use the following pair of
coefficient sets and fields in the two cases. The last column gives a
scalar \(v\) in the **original ring** for the second calculation.

| End hypothesis | Denominators making a \(w\)-end invertible | Coefficient field of the other chart over \(E\) | \(v\) |
| --- | --- | --- | --- |
| One \(z\)-degree | \(A\setminus\{0\}\) | \(E(z)\) | \(z\) |
| Unit high or low \(z\)-coefficient | \(S_+\) or \(S_-\) | \(E(u_1,u_2)\) | \(u_1\) |

Over the field \(E(u_1,u_2)\) the chart is a crossed product by the
commuting shifts \(z,w\). Over \(E(z)\) its group has normal forms
\(u^a w^k\), \(a\in\mathbb Z^2,\ k\in\mathbb Z\). Both groups are
polycyclic and amenable. Their actions on their respective fields
are faithful: \(w^k\) is detected on \(K\) for \(k\ne0\); for \(k=0\)
a nonzero power of \(z\) scales \(u_1\) nontrivially, and a nontrivial
\(u^a\) scales \(z\) by \(\mu^{-a}\).
[Chart presentations, §§1–2](lane-W3-A-two-charts.md)

In this field chart apply the finite-matrix construction with left
multipliers \(d,t,f'\). It uses injectivity of \(d\), nonvanishing of
\(t\), and finite supports. In the proof of the field theorem its
symbols \(e,f\) play precisely the roles of \(t,f'\). It gives a finite
set \(W\) of group elements and a nonzero polynomial \(\Delta\) in
the row variables \(Z_g\), over the chart coefficient field. For a scalar
\(h\) in an extended coefficient field, the condition
\(\Delta((g^{-1}(h))_{g\in W})\ne0\) puts \(1\) in the right ideal
generated by \(d,f'+ht\) in the extended chart. This follows from the
polynomial identity of Lemma 3.2 and right multiplication by the
inverse of the target group unit.
[Finite-matrix certificate, §§3–4](multiaffine-crossed-products-2026-10-31.md)

Partition \(W\) by the \(w\)-degree \(k\). Choose \(m\) at least the
largest part size, take fresh independent variables \(Y_{ij}\)
(\(0\le i<m,\ j\in\mathbb Z\)), and set \(L=E(Y_{ij})\) with the
same shift convention. Put
\[
              h=\sum_{i=0}^{m-1} v^iY_{i0},\qquad
              g^{-1}(h)=\sum_{i=0}^{m-1}g^{-1}(v)^iY_{i,-k}.         \tag{4}
\]
In a fixed part the values \(g^{-1}(v)\) are pairwise distinct: for
\(g=z^j w^k\) they are \(\alpha^{-k}(\mu_1^{-j}u_1)\); for
\(g=u^a w^k\) they are \(\alpha^{-k}(\mu^a z)\).
The first columns in each part form a square Vandermonde matrix with
nonzero determinant. Different parts use disjoint variables. The row
values in (4) are consequently algebraically independent over the
coefficient field before adjoining the \(Y\)'s. They preserve the
nonzero minor \(\Delta\). Thus the image of \(f'+ht\) generates the
quotient by \(d\) in the field chart over \(L\).

For the other chart, put \(M_L=M\otimes_K L\) and
\(Y=(e(f'+ht))R_L\), where \(R_L=(T\otimes_K L)[w^{\pm1};\alpha]\);
the product notation here means the class of \(f'+ht\) in \(M_L\).
The full source in (3)–(4) has initial coefficient vectors
\(er_i,ev^j\). Their multiples by \(t\) still generate \(M\), since
the original \(er_i t\) do. By the chosen unit \(w\)-end, all large
shifts of the correct sign bring the coefficients in the expansion of
this source, and the offset, into a fixed finite \(T\)-module after
clearing a right denominator in the second column of the table.
The shift extraction, equations (3)–(4) of the complementary-denominator
proof, therefore puts each coefficient in \(Y\) after right multiplication
by a denominator in that set. Consequently \(Y\) generates the localized
quotient in this chart as well. This uses a single chart from that proof;
the size of the enlarged source family is arbitrary.
[Integral shift extraction, Theorem 1](lane-W26-B-complementary-denominators.md)

Let \(A_L=L[u_1^{\pm1},u_2^{\pm1}]\) and \(T_L=T\otimes_K L\).
The class of \(e\) in \(M_L/Y\) is killed by one denominator from
each chart over \(L\). In the second row of the table these lie in
\(A_L\setminus\{0\}\) and \(S_\pm(T_L)\), so (2) kills the class.
In the first row they lie in \(L[z^{\pm1}]\setminus\{0\}\) and
\(A_L\setminus\{0\}\); every nonzero element of \(L[z^{\pm1}]\)
has unit extreme coefficients in \(A_L\), so (2) applies again.
Thus \(e\in Y\). The integral equality over \(L\) involves only
finitely many rational coefficients. Clear their denominators on the
right and specialize all variable families simultaneously by the
orbit-separation property of \(K,\alpha|_K\). This gives (1) in \(R\).
[Specialization, §§5–6](lane-L4c-difference-generic-source.md) \(\square\)

A remaining end pattern has at least two \(z\)-degrees at both \(w\)-ends,
with a nonunit coefficient at both extreme \(z\)-degrees of each end.
The theorem gives no obstruction to a generator at these operators.
