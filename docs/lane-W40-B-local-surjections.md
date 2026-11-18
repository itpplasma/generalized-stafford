# Affine generation from finite algebras over commutative subrings

Let \(R\) be a nonzero simple right Noetherian ring. Suppose there is
an integer \(h\ge0\) such that every finite subset of \(R\) lies in a
unital subring \(A\) finite as a module over a commutative subring
\(C\subseteq Z(A)\) whose spectrum is topologically Noetherian of
Krull dimension at most \(h\). All identities agree.
The subrings \(A,C\) may depend on the finite subset.

**Theorem.** For every regular \(d\in R\), nonzero \(a\in R\) and
\(B\in R\), there are \(H,U,V\in R\) with
\[
                        1=dU+(B+Ha)dV .                                \tag{1}
\]
Here regular means a non-zero-divisor on both sides. The scalar field,
if present, can be finite. Every finite Goldie-torsion right module is
cyclic and every right ideal has at most two generators, by the
[prescribed-generation equivalence](cyclic-critical-reduction-2026-10-31.md)
and the [complement argument](unmarked-cyclicity-2026-11-01.md).

We retain the prescribed tail in a family of right module maps. On
each simple block of a finite algebra, the rank of that tail dominates
the dimension missed by the anchor. Baidya's theorem chooses one map
in the same family that generates over the whole algebra.

**The local calculation.** Let \(A\) be a module-finite algebra over
a commutative central subring with Noetherian spectrum \(C\). For \(d,t\in A\) set
\(N=A/dA\). Consider the \(C\)-submodule
\[
   F=\{f_H:A\to N,\quad x\mapsto Htx+dA\ :\ H\in A\}
                  \subseteq\operatorname{Hom}_A(A,N).                 \tag{2}
\]
It is finite over \(C\) as an image of \(A\). Fix a prime
\(\mathfrak p\subset C\), write \(\kappa(\mathfrak p)\) for its residue
field, and form \(A(\mathfrak p)=A\otimes_C\kappa(\mathfrak p)\).
Its quotient by its Jacobson radical is a finite product of matrix
algebras over division rings. In each block \(M_s(D)\), denote the
images of \(d,t\) by \(d_0,t_0\), and put
\[
          e=s-\operatorname{rank}(d_0),\qquad b=\operatorname{rank}(t_0).
\]
The local capacity \(\partial_{\mathfrak p}(F)\) is the largest number
of maps from \(F\) whose column surjects from \(A_{\mathfrak p}\) onto
that many copies of \(N_{\mathfrak p}\), allowing infinity. For every
positive integer \(j\),
\[
   \partial_{\mathfrak p}(F)\ge j
     \quad\Longleftrightarrow\quad b\ge je
                  \quad\text{in every block}.                         \tag{3}
\]

Indeed, modulo the radical, surjectivity on a block asks that the
stack of maps \(\pi H_i t_0:D^s\to D^s/\operatorname{im}d_0\) be
onto the \(j\)-fold direct sum, where \(\pi\) is the projection. This
follows by reading a matrix one column at a time. The stack factors
through \(\operatorname{im}t_0\), giving necessity. If \(b\ge je\),
choose a surjection from that image onto the direct sum of quotients.
Lift its components to \(D^s\) and extend them from the image to
endomorphisms \(H_i\) of \(D^s\). These choices lift in all blocks
at once, first to \(A(\mathfrak p)\) and then to \(A_{\mathfrak p}\).
Multiplication by central denominators outside \(\mathfrak p\) puts
the lifts in \(A\) without affecting local surjectivity. Nakayama's
lemma first for the radical of the finite-dimensional fibre algebra,
then for the finite cokernel over \(C_{\mathfrak p}\), proves (3).

If \(X=\operatorname{Supp}_C N\) has dimension at most \(h\) and
\(b\ge(h+1)e\) in every block above every prime of \(X\), then
one \(f_H\in F\) is surjective. In Baidya's Theorem 1.13(1), take
both source modules equal to \(A_A\), target \(N\), both families
equal to \(F\), one desired map, and basic set
\(X=\operatorname{Supp}_C N\). This closed subset of the Noetherian
spectrum is basic: a prime that is an intersection of primes
containing \(\operatorname{Ann}_C N\) contains that annihilator.
The required local capacity is \(1+\dim_X(\mathfrak p)\le h+1\).
The resulting cokernel vanishes at every prime in its support.
Lifting \(1+dA\) gives
\[
                             1=dU+HtV\quad\text{in }A.                 \tag{4}
\]
If \(N=0\), take \(H=0\).
[Baidya, Definition 1.1, Definition 1.5 and Theorem 1.13(1), pp. 4–7](https://arxiv.org/pdf/1710.06010v2#page=7)

Conversely, if \(X\) has finite dimension and (4) fails, some prime
\(\mathfrak p\in X\) and some block there satisfy
\[
      e>0,\qquad
      \left\lfloor b/e\right\rfloor\le\dim_X(\mathfrak p).             \tag{4a}
\]
Here \(\dim_X(\mathfrak p)\) is the dimension of the closure of that
point in \(X\). Indeed otherwise (3) gives the pointwise hypothesis
of Baidya's theorem at every prime. This locates a defect at a prime
of large closure dimension when the ranks in (6) are available.

**Uniform local capacities.** Fix any regular \(d\in R\) and nonzero
\(t\in R\). Simplicity gives \(1=\sum_{i=1}^{l}u_i t v_i\). The
[asymptotic factorization for regular elements, Proposition 1](lane-W33-F-amplified-fullness.md)
gives positive integers \(m,q\) and matrices over \(R\) such that
\[
       I_m=P(dI_q)Q,\qquad 1-m/q<1/[l(h+1)].                         \tag{5}
\]
Place all entries and fullness witnesses, together with \(d,t\), in
one subring \(A\) as in the theorem. In *every* matrix block of *every*
fibre of this stage, the same identities give
\[
      s\le lb,\qquad sm\le q(s-e),\qquad
               (h+1)e<s/l\le b .                                      \tag{6}
\]
They are rank inequalities for right vector spaces over the division
ring of that block. The local criterion therefore gives (4) in \(A\subseteq R\).

For an offset \(B\), clear a right denominator of \(d^{-1}Bd\) in
the classical right quotient ring. Thus \(Bd w=dE\) for a regular
\(w\in R\) and \(E\in R\). Apply (4) with \(t=adw\ne0\) to obtain
\[
             1=dU'+HadwV'=d(U'-EV')+(B+Ha)d(wV').                     \tag{7}
\]
This proves (1).

**Locally finite crossed products.** Let
\(R=\bigoplus_{g\in G}u_g B_0\), where every finite subset of \(G\)
generates a finite subgroup and the homogeneous units normalize
\(B_0\). Suppose \(B_0\) is module-finite over a preserved commutative
domain \(C_0\subseteq Z(B_0)\). Either of the following hypotheses
suffices for (1) at every nonzero tail, with arbitrary unit twists.

1. The zero set \(V(c)\subseteq\operatorname{Spec} C_0\) has finite
   Krull dimension for every nonzero nonunit \(c\in C_0\).
2. The domain \(C_0\) has finite transcendence degree over a field
   \(k\subseteq C_0\cap Z(R)\).

The second hypothesis implies the first.
In any finite chain of primes of a domain over \(k\), take elements
witnessing all strict inclusions. Their finitely generated
\(k\)-subalgebra retains the chain by contraction and its dimension
is at most \(\operatorname{trdeg}_k C_0\). The first hypothesis allows the bounds to depend on \(c\) even at
infinite transcendence degree.

The degree-zero ring \(B_0\) is right Noetherian: extending a right
ideal to \(R\) and taking its degree-zero part recovers it. The spectrum
of \(C_0\) is therefore topologically Noetherian. Indeed, for a radical
ideal \(I\subseteq C_0\) one has \(IB_0\cap C_0=I\). At a prime
\(\mathfrak p\supseteq I\), the finite \((C_0)_{\mathfrak p}\)-module
\((B_0)_{\mathfrak p}\) contains the identity and is nonzero.
Nakayama's lemma excludes \(I(B_0)_{\mathfrak p}=(B_0)_{\mathfrak p}\).
Every element of \(IB_0\cap C_0\) thus lies in all such primes.

The nonzero elements of \(C_0\) are regular and meet every regular
principal right ideal of \(R\): coefficient torsion is a proper
invariant ideal, and a regular denominator acts injectively, hence
bijectively, after passing from a finite group stage to its right
coefficient fraction space.
[Coefficient reduction](lane-W37-L-locally-finite-degrees.md)
By the [fixed-tail theorem](lane-W38-T-fixed-tail.md) it suffices to
solve (4) with \(d=c\in C_0\setminus\{0\}\) and \(t=zc\) for a fixed
rank-one \(z\in R\). A unit \(c\) needs no construction.

For a nonunit put \(h=\dim V(c)\), and choose the witnesses in (5)
and the fullness witnesses for \(t\) in \(R\). Put their supports and
the inputs in a finite subgroup \(G_0\). Its action on \(C_0\) is
genuine since the twists belong to \(B_0^\times\). Set
\(C=C_0^{G_0}\). The extension \(C\subseteq C_0\) is integral by
the monic orbit polynomials. Its map of spectra is surjective, so
\(\operatorname{Spec} C\) is topologically Noetherian.

Choose homogeneous right \(C_0\)-module generators of the finite group
stage, including \(1\). Express each witness, the inputs and each
pairwise product of generators in this list. Adjoin all coefficients
of these expressions and \(c\), with their finitely many translates,
to \(C\), to obtain a stable ring \(C'\subseteq C_0\) finite over \(C\).
The right \(C'\)-span \(A\) of the list is a subring since coefficients
move through homogeneous elements by the group action. It contains
the witnesses and is module-finite over its central subring \(C\).

The central element \(n(c)=\prod_{g\in G_0}g(c)\) lies in \(cA\),
so it annihilates \(A/cA\). Under the integral map of spectra the
preimage of \(V_C(n(c))\) is the finite union of the translates of
\(V_{C_0}(c)\). Lying over and going up lift every finite prime chain
in \(V_C(n(c))\) to this union. Its dimension is at most \(h\).
Thus \(\dim\operatorname{Supp}_C(A/cA)\le h\), and (3)–(6) give (4).
In particular this argument covers the [rank-two circle grading](lane-W39-C-circle-grading.md),
whose homogeneous constants contain no rank-one element.

**An anchor with no such finite subring.** In the first rational Weyl
algebra \(R=\mathbb Q\langle x,\partial\mid\partial x-x\partial=1\rangle\),
no module-finite algebra over a central subring inside \(R\) contains
both \(x\) and a fullness identity \(1=\sum_i u_i x v_i\).
Indeed any element commuting with a nonconstant polynomial \(p(x)\)
lies in \(\mathbb Q[x]\). In the normal form \(\sum_j f_j(x)\partial^j\),
a term of highest derivative order \(j>0\) contributes
\(j f_j p'\partial^{j-1}\) to the commutator, which cannot vanish.
If a subring \(A\) contains \(x\), its central coefficient ring lies
in \(\mathbb Q[x]\). If it contains a nonconstant polynomial, all
of \(A\) lies in \(\mathbb Q[x]\), where \(x\) is not full. Otherwise
it lies in \(\mathbb Q\), and a finite module over it cannot contain
the \(\mathbb Q\)-linearly independent powers of \(x\). Thus even the
finite-subring step tailored to this one anchor requires extra structure. The same anchor has the integral
certificate \(1=x(-\partial)+\partial x\) in the Weyl algebra.
