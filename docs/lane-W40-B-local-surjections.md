# Affine generation from finite algebras over commutative subrings

Let \(R\) be a nonzero simple right Noetherian ring. Suppose there is
an integer \(h\ge0\) such that every finite subset of \(R\) lies in a
unital subring \(A\) finite as a module over a commutative Noetherian
subring \(C\subseteq Z(A)\) of Krull dimension at most \(h\). All
identities agree. The subrings \(A,C\) may depend on the finite subset.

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
a commutative Noetherian central subring \(C\). For \(d,t\in A\) set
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

If \(\dim C\le h\) and (3) holds with \(j=h+1\) at all primes, then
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
ring of that block. Equations (3)–(4) prove (4) in \(R\).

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
domain \(C_0\subseteq Z(B_0)\), of finite transcendence degree \(h\)
over a field \(k\subseteq C_0\cap Z(R)\). Then (1) holds for every
nonzero tail, including singular tails, with arbitrary unit twists
in \(B_0\).

To verify the theorem's hypothesis, put the given supports in a finite
subgroup \(G_0\). Choose a finite homogeneous right \(C_0\)-module
generating list of \(R_{G_0}=\bigoplus_{g\in G_0} u_g B_0\) that
includes \(1\). Express the given elements and every pairwise product
of list members in that list. Adjoin their finitely many coefficients
and all their \(G_0\)-translates to \(k\), obtaining a finitely
generated stable subalgebra \(C'\subseteq C_0\). The conjugations on
\(C_0\) give a group action because the twists lie in \(B_0^\times\).
The right \(C'\)-span \(A\) of the list is a subring: a coefficient
moves through a homogeneous member by the corresponding group action,
and every product has its chosen expression over \(C'\).

Put \(C=(C')^{G_0}\subseteq Z(A)\). Each generator of \(C'\) is a
root of its monic orbit polynomial with coefficients in \(C\). The
\(k\)-algebra generated by all coefficients of those finitely many
polynomials is Noetherian and \(C'\) is module-finite over it.
Its submodule \(C\) is therefore finite as well. In particular \(C\)
is an affine domain of dimension at most \(h\), and \(A\) is finite
over \(C\). This argument applies also to the [rank-two circle grading](lane-W39-C-circle-grading.md),
whose homogeneous constants contain no rank-one element.
