# Uniform arithmetic certificates for bounded Weyl inputs

## Setting and input

Write

\[
A_n(k)=k\langle x_1,\ldots,x_n,\partial_1,\ldots,\partial_n\rangle,
\qquad [\partial_i,x_j]=\delta_{ij},
\]

with all other generator commutators zero. The Bernstein piece \(F_dA_n(k)\)
is the span of the normally ordered monomials \(x^\alpha\partial^\beta\)
with \(|\alpha|+|\beta|\leq d\). These monomials are a basis over every
field, in every characteristic. All the ideals in this note are right
ideals, and the displayed products retain their order.

The characteristic-zero input is the bounded-input theorem and its finite
direction construction in
[One Weyl coordinate for bounded affine inputs](lane-W46-W-common-weyl-direction.md),
at generalized-stafford commit
`1cf478eb457586a95379fb4e7dd2696ed8455a5c`.
For integers \(n,D,s\geq1\) and \(N\geq8nD\), that result supplies a finite
menu of linear Weyl coordinates such that every list of at most \(s\)
triples

\[
d_i,f_i,t_i\in F_DA_n(k),\qquad d_i\ne0,\quad t_i\ne0,
\]

over any characteristic-zero field admits a *single* menu member \(\ell\)
and right cofactors satisfying

\[
1=d_iU_i+(f_i+\ell^Nt_i)V_i \qquad\text{for every }i.                 \tag{1}
\]

There is no cofactor degree bound in that input. The
[parameter-space note](lane-W46-P-parametrized-inputs.md) gives a
characteristic-zero bounded-witness statement, with the multiplier also
allowed to vary. The result below retains the fixed finite menu, bounds
the cofactors, and gives an effective finite set of exceptional
characteristics. It uses the characteristic-zero input; it does not provide
a new proof of Stafford's theorem or assert novelty for the general
spreading-out method.

## 1. An integral menu

Put \(m=2n\) and

\[
L=sN(N+1)^{2n-2}.
\]

For each integer \(0\leq j\leq L\), define

\[
w_j=(1,j,j^{N+1},\ldots,j^{(N+1)^{2n-2}})
      =(u_{j,1},\ldots,u_{j,n},v_{j,1},\ldots,v_{j,n})
\]

and

\[
\ell_j=\sum_{a=1}^n v_{j,a}x_a-
             \sum_{a=1}^n u_{j,a}\partial_a\in A_n(\mathbb Z).       \tag{2}
\]

In particular \(u_{j,1}=1\). Each \(\ell_j\) is part of an integral
symplectic coordinate system, so its reduction is a linear Weyl coordinate
over every field. An explicit completion is

\[
x'_1=\ell_j,\quad \partial'_1=x_1,\qquad
x'_a=x_a-u_{j,a}x_1,\quad
\partial'_a=\partial_a-v_{j,a}x_1\quad(2\leq a\leq n).              \tag{3}
\]

The relations \([\partial'_a,x'_b]=\delta_{ab}\), and vanishing of the
other commutators, follow directly from the defining Weyl relations. The
inverse change has integral coefficients:

\[
\begin{aligned}
x_1&=\partial'_1,&
x_a&=x'_a+u_{j,a}\partial'_1,\\
\partial_a&=\partial'_a+v_{j,a}\partial'_1\quad(a\geq2),&
\partial_1&=v_{j,1}\partial'_1+
  \sum_{a=2}^n v_{j,a}x'_a-
  \sum_{a=2}^n u_{j,a}\partial'_a-x'_1.
\end{aligned}                                                       \tag{4}
\]

The first momentum axis in these coordinates is exactly the vector
\(w_j\) in the original coordinates. Thus (2) is an explicit integral
version of the menu in the cited bounded-input theorem. To recall why its
size works, a nonzero homogeneous polynomial of degree \(N\), restricted
to the vectors \(w_j\), becomes a nonzero one-variable polynomial of
degree at most \(N(N+1)^{2n-2}\). Distinct monomials remain distinct by
base-\(N+1\) expansion after the first coordinate is set to 1. The product
of at most \(s\) such restrictions therefore has at most \(L\) roots in
characteristic zero. One of the \(L+1\) directions makes all the
normalizing top symbols nonzero. The common-right-multiple construction
and the monic Stafford38 identity in the cited theorem then give (1) with
this same menu. No coefficients or denominators in the menu depend on the
inputs.

## 2. Uniform arithmetic theorem

**Theorem 1.** Fix integers \(n,D,s\geq1\) and \(N\geq8nD\), and use the
menu (2). There are an integer \(E\geq0\) and a nonzero integer \(M\),
depending only on \((n,D,s,N)\), such that the following holds.

For every field \(k\) of characteristic zero, or of characteristic
\(p\nmid M\), and every list of at most \(s\) triples
\(d_i,f_i,t_i\in F_DA_n(k)\) with \(d_i,t_i\ne0\), there is one index
\(j\in\{0,\ldots,L\}\) and cofactors
\(U_i,V_i\in F_EA_n(k)\) satisfying

\[
1=d_iU_i+(f_i+\ell_j^Nt_i)V_i\qquad\text{for all }i.                \tag{5}
\]

There is an algorithm, using finite rational linear algebra and integer
polynomial arithmetic, which halts with such \(E\) and \(M\). It can
also return a finite collection of polynomial tests and rational formulas
for the cofactor coefficients, at least one of which applies to every
eligible field-valued input. No numerical upper bound or practical running
time for this algorithm is asserted.

*Proof.* First bound the cofactors at the generic points of a finite
parameter stratification in characteristic zero. Then express failure of
the bounded linear systems by finitely many polynomial conditions. Exact
Nullstellensatz identities exclude those conditions outside finitely many
characteristics.

### Step 1: all generic residue fields, not only closed points

It suffices to consider lists of exactly \(s\) inputs: pad a shorter list
by triples \((1,0,1)\). Put

\[
h_D=\binom{D+2n}{2n}.
\]

The coefficient vectors of all the triples form the affine space
\(\mathbb A^{3sh_D}_{\mathbb Z}\). Let \(X\) be the open subscheme where
the coefficient vector of each \(d_i\) and each \(t_i\) is nonzero.
Its field-valued points are precisely the admissible lists. The generic
fiber \(X_{\mathbb Q}\) is Noetherian of finite dimension.

Let \(Y\) be any nonempty irreducible reduced closed subscheme of
\(X_{\mathbb Q}\), and let \(K\) be its function field. At the generic
point of \(Y\), all the universal \(d_i,t_i\) are nonzero. The
characteristic-zero input therefore gives (5) for some index \(j\), with
cofactors in \(A_n(K)\). Each cofactor has only finitely many PBW terms.
On a nonempty affine open subset of \(Y\), clear the finitely many
denominators of their coefficients. The identities then hold over a
nonempty open subset of \(Y\), since its coordinate ring injects into
\(K\).

Apply this argument to the finitely many irreducible components, remove
the resulting open subsets, and repeat on the remaining proper closed
subsets. Induction on dimension produces finitely many locally closed
pieces covering \(X_{\mathbb Q}\), with one menu index and rational
cofactor formulas on each piece. Let \(E\) be the largest PBW degree of
these finitely many cofactors. Every point of \(X_{\mathbb Q}\), including
every generic point of every closed subset, has a solution with this
bound. In particular the assertion holds for every characteristic-zero
field and every one of its admissible lists. This is not an inference from
an increasing constructible exhaustion of complex closed points.

### Step 2: bounded witnesses are finite linear systems

For a proposed bound \(E\) and each menu index \(j\), expand the
coefficients of all \(U_i,V_i\) in the PBW basis of \(F_E\). The equations
(5) become one block diagonal linear system

\[
\mathcal A_{j,E}(c)z=b,                                             \tag{6}
\]

where \(c\) denotes all input coefficients. There are \(2s h_E\) unknowns
and at most \(s h_{N+D+E}\) coefficient equations. The vector \(b\)
has one entry 1 in the constant-term row of each block and zeros elsewhere.
The entries of \(\mathcal A_{j,E}\) are polynomials with integer
coefficients in \(c\): the PBW multiplication constants and the menu (2)
are integral. The output bound \(N+D+E\) includes every term in (5).
PBW freeness shows that these systems represent the identities exactly,
in every characteristic.

Over any field, (6) is inconsistent exactly when

\[
\operatorname{rank}[\mathcal A_{j,E}\mid b]
  >\operatorname{rank}\mathcal A_{j,E}.                             \tag{7}
\]

Ranks are expressed by vanishing and nonvanishing of minors. For example,
rank exactly \(r\) is described by vanishing of all minors of size
\(r+1\) and nonvanishing of at least one minor of size \(r\); use the
constant minor 1 when \(r=0\). Taking the finite disjunction over ranks
expresses (7) as a finite Boolean combination of integer polynomial
equations and inequations.

Consequently the locus of admissible inputs on which *every* menu index
fails is a finite union of sets of the form

\[
f_{\alpha,1}(c)=\cdots=f_{\alpha,r_\alpha}(c)=0,
\qquad g_\alpha(c)\ne0,                                           \tag{8}
\]

with integer polynomials. The polynomial \(g_\alpha\) is the product of
the finitely many required nonzero minors and selected nonzero input
coefficients. The conditions \(d_i,t_i\ne0\) are included by taking the
finite disjunction over a nonzero coefficient of each vector.

For the bound \(E\) in Step 1, none of the systems (8) has a solution over
\(\overline{\mathbb Q}\). By the Hilbert Nullstellensatz, for every
\(\alpha\) there is an exact polynomial identity

\[
1=\sum_{a=1}^{r_\alpha}
  q_{\alpha,a}(c,y)f_{\alpha,a}(c)
 +q_{\alpha,0}(c,y)(y g_\alpha(c)-1),                              \tag{9}
\]

with \(q_{\alpha,a}\in\mathbb Q[c,y]\). Here adjoining \(y\) encodes the
inequality. The Nullstellensatz gives the unit ideal after extension to
\(\overline{\mathbb Q}\); faithful flatness of a field extension, or
Gaussian elimination on the finite coefficient equations for such an
identity, brings it back to \(\mathbb Q\).

Clear the rational denominators in (9). This gives a nonzero integer
\(m_\alpha\) in the ideal generated by the integer polynomials
\(f_{\alpha,a}\) and \(y g_\alpha-1\). Let
\(M=\prod_\alpha m_\alpha\), with \(M=1\) if the union has no clauses.
If \(p\nmid M\), the same integer identities show that (8) has no solution
over an algebraic closure of any characteristic-\(p\) field. Thus at least
one system (6) is consistent there. It is already consistent over the
original field: the two ranks in (7) do not change under field extension.
This gives the cofactors in \(A_n(k)\), rather than only after extending
\(k\).

The standard commutative-algebra input here is
[the Stacks Project, Theorem 10.34.1, Tag 00FV](https://stacks.math.columbia.edu/tag/00FV).

### Step 3: an algorithm that terminates

For each pair of nonnegative integers \((E,B)\), form the finitely many
failure clauses (8), and ask whether every identity (9) can be obtained
with each \(q_{\alpha,a}\) of total degree at most \(B\). This is a finite
linear system over \(\mathbb Q\), with computable integer coefficients.
Enumerate pairs \((E,B)\) by increasing \(E+B\). Steps 1 and 2 show that
some pair succeeds. When it does, the exact rational solutions give the
integers \(m_\alpha\) and hence \(M\). This proves termination without
assuming an unproved bound on cofactor or Nullstellensatz degrees.

Finally, for the resulting \(E\), enumerate the consistent ranks, a
nonzero pivot minor, and the menu index. On each resulting locus, Gaussian
elimination or Cramer's rule gives rational formulas for a solution of
(6), with the chosen pivot minor as denominator. The integer minors give
the promised tests. This assertion is about field-valued inputs; it does
not assert that every family over a ring with nilpotents factors through
one of these rank strata. \(\square\)

**Corollary 2 (the affine same-divisor form).** Fix \(n,D,s\geq1\) and
\(N\geq16nD\). There are \(E\) and a nonzero integer \(M\) as above such
that, over every field of characteristic zero or \(p\nmid M\), every list
\(d_i,a_i,B_i\in F_DA_n(k)\), with \(d_i,a_i\ne0\), admits one menu index
and cofactors of Bernstein degree at most \(E\) satisfying

\[
1=d_iU_i+(B_i+\ell_j^Na_i)d_iV_i\qquad\text{for all }i.             \tag{10}
\]

*Proof.* Apply Theorem 1 with degree bound \(2D\) to
\(f_i=B_id_i\) and \(t_i=a_id_i\). Products of nonzero elements in a Weyl
algebra are nonzero over every field, because its Bernstein associated
graded algebra is a polynomial domain. The equality
\(f_i+\ell_j^Nt_i=(B_i+\ell_j^Na_i)d_i\) preserves the displayed order.
\(\square\)

## 3. Why the characteristic restriction is necessary

The following obstruction concerns the prescribed pure power. It is
stronger than the observation that positive-characteristic Weyl algebras
are not simple.

**Proposition 3.** Let \(k\) have odd prime characteristic \(p\), let
\(n\geq1\), and let \(N\geq p\). For every linear Weyl coordinate
\(\ell\),

\[
1\notin x_1A_n(k)+\ell^Nx_1A_n(k).                                \tag{11}
\]

Thus no menu of such powers, finite or infinite, can satisfy Theorem 1
in this characteristic, even for the single degree-one input
\(d=t=x_1,\ f=0\). Every exceptional integer \(M\) in Theorem 1 must be
divisible by every odd prime at most \(N\).

*Proof.* Use the ordinary polynomial representation only as a witness
to failure of the identity, not as a faithful model of the Weyl algebra.
Let

\[
V=k[X_1,\ldots,X_n]/(X_1^p,\ldots,X_n^p),
\]

with \(x_i\) acting by multiplication by \(X_i\) and \(\partial_i\) by
differentiation. The defining relations hold and differentiation preserves
the quotient ideal. Each \(x_i^p\) and each \(\partial_i^p\) acts by zero.

If \(u=\sum a_ix_i\) and \(v=\sum b_i\partial_i\), the commutator
\([v,u]=c\) is scalar. For odd prime \(p\), the Weyl binomial identity
gives

\[
(u+v)^p=u^p+v^p.                                                   \tag{12}
\]

For completeness, over the integral algebra with \([v,u]=c\) central,
the normally ordered coefficient of \(u^av^bc^r\) in \((u+v)^p\), where
\(a+b+2r=p\), is

\[
\frac{p!}{a!b!r!2^r}.
\]

These are integers (choose the \(r\) unordered pairs among \(p\) positions,
then the two types of remaining single positions), and every coefficient
except those of \(u^p,v^p\) is divisible by \(p\): all denominator
factors are prime to the odd prime \(p\). The normal-ordering formula
follows, for example, by induction from \(vu=uv+c\). This proves (12).
Since the \(x_i\) commute among themselves, and so do the \(\partial_i\),
the two terms on the right act by zero on \(V\). Hence every linear
\(\ell\) satisfies \(\ell^pV=0\), and \(\ell^NV=0\) when \(N\geq p\).

If (11) failed, applying its identity to \(V\) would give
\(V=x_1V\). But \(x_1V\) is proper: the class of 1 is not divisible by
\(X_1\). This is a contradiction. \(\square\)

If \(p\mid N\), the same failure holds in characteristic \(p\), including
\(p=2\), without using (12). For any linear \(\ell\), \(\ell^p\) is
central: \((\operatorname{ad}\ell)^p=\operatorname{ad}(\ell^p)\) and
\(\operatorname{ad}\ell\) has square zero on each Weyl generator.
Consequently \(\ell^N\) is central and
\(x_1A+\ell^Nx_1A=x_1A\), a proper right ideal.

There is also an obstruction to dropping the degree restriction while
allowing arbitrary multipliers. In every characteristic \(p>0\), the
nonzero element \(d=x_1^p\) is central and is not a unit. For all \(H\),

\[
dA_n(k)+HdA_n(k)=dA_n(k)\ne A_n(k).                               \tag{13}
\]

Thus bounded-input transfer in large characteristic cannot be silently
applied to input families containing these degree-\(p\) central elements.

## 4. What this supplies for the transfer question

For fixed \((n,D,s,N)\), Theorem 1 supplies an actual uniform cofactor
bound, finite exceptional characteristics, and a finite algebraic
selection procedure. In particular, coefficient values and field
extensions do not require enlarging the bounds. This is a positive
arithmetic strengthening of the characteristic-zero bounded-input result.

The missing DC2/JC2 input is still different: a bound or recovery theorem
for the marked ambient inclusion, or for the global polynomial source.
The certificates above hold internally in the Weyl algebra and transport
through any homomorphism. They do not imply that the image contains any
additional ambient generator, that a localized ambient module is finite,
or that an arithmetic-support invariant is uniformly bounded. Proposition
3 shows a specific reason that a fixed-degree transfer cannot simply be
reused when the prescribed exponent grows with the characteristic. Equation
(13) separately rules out unrestricted positive-characteristic affine
generation. Neither obstruction refutes DC2, JC2, or universal torsion
cyclicity over simple right Noetherian rings.
