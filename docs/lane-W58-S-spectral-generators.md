# Prescribed generators from disjoint polynomial annihilators

Let \(k\) be a central field in a unital algebra \(A\) and \(x\in A\).
Use either the additive operator \(T(a)=ax-xa\), or, for a unit \(x\),
the multiplicative operator \(T(a)=x^{-1}ax\). Assume \(T\) is locally
algebraic: every element belongs to a finite-dimensional \(T\)-invariant
\(k\)-subspace. The spectrum of a locally algebraic operator is the union
of the roots in an algebraic closure of \(k\) of the minimal polynomials
of individual vectors. In a right module, the operator attached to \(x\)
is right multiplication by \(x\).

**Theorem.** Suppose \(A\) is simple and \(T\) has infinite spectrum.
Let \(M_i=m_i A\) be a finite list of Noetherian cyclic right modules,
with \(m_i p_i(x)=0\) for some nonzero \(p_i\in k[X]\). For arbitrary
\(y_i\in M_i\) and nonzero \(t_i\in A\), one \(H\in A\) satisfies
\[
                    M_i=(y_i+m_i Ht_i)A\qquad\text{for every }i.       \tag{1}
\]
In particular, in a simple right Noetherian algebra this proves
\[
           1=d_i U_i+(B_i+Ha_i)d_i V_i                                \tag{2}
\]
simultaneously for every finite list of regular \(d_i\), nonzero \(a_i\)
and arbitrary \(B_i\), provided \(p_i(x)\in d_i A\) for some nonzero
\(p_i\in k[X]\). Apply (1) to \(A/d_i A\) with
\(y_i=B_i d_i+d_i A\) and \(t_i=a_i d_i\).

*Proof.* Choose successive corrections with disjoint polynomial
annihilators. Polynomial remainders recover them individually from their sum.

**Transport of roots.** Let \(P(v)\) denote the roots of the minimal
polynomial of right multiplication by \(x\) on the cyclic \(k[x]\)-space
of a vector \(v\), and let \(D(a)\) denote the roots for \(a\) under
\(T\). Write \(E*F\) for the pairwise sums of two root sets in the
additive case and the pairwise products in the multiplicative case.
Then
\[
                             P(va)\subseteq P(v)*D(a).                  \tag{3}
\]
Indeed, on the tensor product of the two finite cyclic spaces the
operator is the sum of the operators on the two factors, or their
tensor product, respectively. Multiplication intertwines this operator
with right multiplication by \(x\), by \((va)x=(vx)a+vT(a)\) or
\((va)x=(vx)T(a)\). Triangularization over the algebraic closure gives
(3), including generalized roots. All roots in the multiplicative
case are nonzero. Equation (3) makes the action on each \(M_i\)
locally algebraic. Its submodules, sums of finitely many such modules
and their quotients inherit local algebraicity.

**Finite-spectrum quotients.** A nonzero right \(A\)-module \(N\) on
which \(x\) is locally algebraic cannot have finite spectrum \(E\).
Indeed \(N\) is faithful by simplicity. Its scalar extension to an
algebraic closure stays faithful over the extended algebra: expand the
finitely many coefficients of an element in a \(k\)-linearly independent
list of scalars and test on vectors of \(N\). Every generalized
eigenvector of \(T\) of weight \(\gamma\) in the extended algebra sends
the primary space at \(\lambda\) into the primary space at
\(\lambda*\gamma\), by the tensor argument. The primary spaces sum to
the whole module, by polynomial factorization on each finite cyclic
space. A nonzero generalized eigenvector must therefore act nontrivially
on at least one primary space. In the two cases, respectively, this gives
\[
           \operatorname{Spec}(T)\subseteq E-E\quad\text{or}\quad
           \operatorname{Spec}(T)\subseteq E/E ,                        \tag{4}
\]
contrary to infinitude.

**Selection over the ground field.** In \(M=\bigoplus_i M_i\) let
\(m=(m_i)_i\), \(L=mA\), and let \(\pi_i:L\to M_i\) be projection.
For any finite root set \(F\), the primary vectors of \(L\) whose roots
avoid \(F\) generate \(L\) over \(A\). Here primary means annihilated
by a power of one monic irreducible polynomial over \(k\).
Indeed quotient by the \(A\)-span of these vectors. Every element
decomposes over \(k\) into finitely many primary vectors by the Chinese
remainder theorem. The quotient therefore has spectrum among the roots
of the finitely many irreducibles meeting \(F\), and (4) forces it to vanish.

For each index \(j\) and finite \(F\), one consequently has
\[
         M_j=\sum_{v}\pi_j(v)t_j A ,
         \qquad v\in L\text{ primary with }P(v)\cap F=\varnothing .    \tag{5}
\]
To see this, choose \(1=\sum_b c_b t_j e_b\) by simplicity. Omit from
the possible roots of an input \(u\) the finitely many \(\lambda\)
with \((\{\lambda\}*D(c_b))\cap F\ne\varnothing\) for some \(b\).
The remaining primary inputs generate \(L\) by the preceding paragraph.
Equation (3) decomposes each \(u c_b\) into primary vectors permitted
in (5). Multiplying the identity by \(\pi_j(u)\) proves (5).

Begin with the submodules \(y_i A\). At a stage let \(E\) contain all
roots of the offsets and all roots of corrections already used, in all
coordinates. Choose a finite forbidden set \(F\) containing every
\(\lambda\) with \((\{\lambda\}*D(t_i))\cap E\ne\varnothing\) for
some \(i\). If a coordinate span is proper, (5) supplies one permitted
primary \(v=m h\) for which \(\pi_j(v)t_j\) enlarges that span. Adjoin
\(m_i h t_i A\) in each coordinate. These sums grow strictly in the
Noetherian module \(M\), so they exhaust every coordinate after finitely
many steps. In each coordinate the nonzero summands' vectors have
pairwise coprime minimal polynomials by (3). Chinese remainders in
\(k[X]\) supply a right multiplier in \(k[x]\) recovering each vector
from their sum. Taking \(H\) to be the sum of the chosen \(h\)'s proves (1).

**Exact scope of the separation step.** For any locally algebraic right
module \(L\), the primary vectors outside every finite root set generate
\(L\) over \(A\) if and only if \(L\) has no nonzero quotient of finite
spectrum. The forward implication follows by applying the condition to
the spectrum of the quotient. The converse is the primary-decomposition
argument above. Thus (1) still holds if this quotient condition is known
for \(L=(m_i)_i A\) and each tail is full, meaning \(At_i A=A\).
If \(T\) has finite spectrum and \(L=mA\ne0\), then (3) bounds the
spectrum of \(L\) by \(P(m)*\operatorname{Spec}(T)\). In that case
\(L\) itself prevents separation.

For example, in the first Weyl algebra over \(\mathbb Q\) with \(ba-ab=1\), the simple
polynomial right module has \(a\) acting by multiplication by \(u\) and
\(b\) by minus differentiation. For \(x=b\) both the additive operator
on the algebra and the module operator have only root zero. Every
nonzero polynomial has a finite annihilating power of \(b\), and those
powers are unbounded. Outside the single root zero there are no sources.

In the simple skew Laurent extension of that Weyl algebra by a unit
\(z\) with \(zaz^{-1}=2a,\ zbz^{-1}=b/2\), take \(x=z\). Conjugation
is diagonal on the Laurent monomials and the powers of \(a\) realize
all weights \(2^{-n}\), \(n\ge0\). Formula (2) applies at every
nonzero \(p(z)\), including \(z-1\), for all offsets and all nonzero
tails. The ideal generated on the right by \(b,z-1\) is proper.
The [coefficient theorem](lane-W58-C-coefficient-generators.md) gives
prescribed generation at every \(b^n\), \(n\ge1\), in the same ring.
[Right action and simplicity](lane-W34-L-skew-laurent.md)
