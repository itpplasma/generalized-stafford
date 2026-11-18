# One simple direction in a strongly graded order

Let \(R=\bigoplus_{g\in G}R_g\) be unital and strongly graded by
\(G=\mathbb Z^r\), \(r\ge1\), and let \(B=R_0\) be right Noetherian.
Thus \(R_gR_h=R_{g+h}\), where products mean finite sums of products.
Let \(C\subseteq Z(B)\) be a commutative Noetherian domain with the
same identity. Suppose its nonzero elements are regular in \(B\) and
\(B_K=B\otimes_C K\) is simple Artinian, where \(K=\operatorname{Frac}C\).
Assume the action on the neutral centre preserves \(C\) and acts
faithfully there. In detail, write \(pc=\sigma_g(c)p\) for
\(p\in R_g,c\in C\). Suppose for some primitive \(w\in G\) the only
\(\sigma_w\)-invariant ideals of \(C\) are zero and \(C\).

Then \(R\) is simple right Noetherian, and for every nonempty finite
list of two-sided regular \(d_i\), arbitrary \(f_i\) and nonzero
\(t_i\) there are one \(H\) and separate \(U_i,V_i\) in \(R\) with
\[
                          1=d_iU_i+(f_i+Ht_i)V_i.                        \tag{1}
\]
The matrix ranks of \(H,V_i\) in the classical quotient ring can
all be at most one. In particular (1) applies to
\(f_i=B_i d_i,\ t_i=a_i d_i\) with \(a_i\ne0\), including singular
tails. Neither finite dimension of \(B_K\) over its centre nor
homogeneous units in \(R\) are required.

*Proof.* After neutral localization choose a matrix description
in which every regular right ideal contains a divisor with invertible
homogeneous terms. On these divisors carry a fixed integral rank-one
tail through the face construction. This supplies the cofinal test
for all the original inputs.

**The generic grading.** Each component is an invertible
\(B\)-bimodule, finite projective on both sides, by multiplication of
opposite components. The successive strong integer gradings over
a basis give right Noetherianity, also for every subgroup ring
\(R_L=\bigoplus_{g\in L} R_g\).
[Component and leading-ideal arguments](lane-W58-Z-two-strong-gradings.md)
The nonzero elements of \(C\) are regular on each component by
projectivity; the coefficient commutation rule and finite support
give two-sided Ore localization. Denote the graded localization by
\(S\). Every finite list of elements of \(S\) has a common right
denominator in \(C\setminus\{0\}\), and likewise on the left.

Write \(B_K=M_m(D)\) for a division ring \(D\), and choose matrix
units \(E_{ab}\). The generic grading is strong and every component
contains a unit. Indeed its invertible bimodule is free of rank one
as a right \(B_K\)-module: the equivalence given by tensoring
preserves simple modules and the finite length of the regular
module, and \(B_K\) has only one simple type. A right generator \(v\)
also generates on the left since the left action is the full ring
of right module endomorphisms. Both opposite component products
contain one, giving both a left and a right inverse of \(v\).
Its conjugation sends the chosen matrix units to a second system.
A change of right \(D\)-basis conjugates that system back to the
first: choose a basis vector in the first primitive image and use
the matrix units to obtain the other basis vectors. Thus a generic
unit of each degree can be chosen to commute with all \(E_{ab}\).
With these choices
\[
                 S_L=M_m(T_L),\qquad T_L=E_{11}S_L E_{11}=D*L,          \tag{2}
\]
where the copy of \(D\) has identity \(E_{11}\). The coefficient
action on \(K\) agrees with the given faithful action. For \(L\ni w\)
the rings \(S_L\) are simple: in \(D*L\) a least-support ideal element
can be shifted to have constant term one, and commutators with \(K\)
force its support to be just zero. A nonzero two-sided ideal of
\(R_L\) extends to the full generic ring: the two-sided ideal it
generates there contains one, and clearing left and right scalar
denominators on the finite expression puts a nonzero element of
\(C\) in the original ideal. Its intersection with \(C\) is
\(\sigma_w\)-invariant since \(R_w R_{-w}=B\). Thus \(R_L\) is simple.

**Cofinal divisors and the fixed integral tail.** Call a nonzero
integral divisor admissible here if each of its nonzero homogeneous
terms is invertible in \(S\). Every sum on a nonempty subset of its
support is regular: order the lattice and multiply its highest term
against the highest term of any nonzero factor, on either side.
In particular all faces used below are regular.

Every regular \(d\in R\) has an admissible right multiple. It is
regular also in \(S\), by the right and left fraction descriptions.
In \(M_m(\operatorname{Frac} T_G)\) clear a common nonzero right
denominator \(b\in T_G\) in all entries of \(d^{-1}\).
Then \(d^{-1}\operatorname{diag}(b,\ldots,b)\in S\). Clear a further
nonzero scalar right denominator \(c\in C\) in that cofactor.
The resulting right multiple of \(d\) is \(\operatorname{diag}(b,\ldots,b)c\);
each nonzero homogeneous component is invertible in \(S\) by (2).
Choose once and for all a nonzero scalar multiple
\(z=c_0 E_{11}\in B\) by clearing a denominator. Its Goldie rank is
one since the regular scalar localization and \(R\) have the same
classical quotient ring.

**Integral selection.** For finitely many \(L_i\ni w\) and admissible
\(d_i\in R_{L_i}\), we prove that one \(H\in R_{\mathbb Zw}\), supported
below any prescribed \(w\)-degree, gives
\[
                       R_{L_i}=d_iR_{L_i}+H z d_i R_{L_i}.              \tag{3}
\]
Use the proof of [one-direction generation](lane-W62-P-one-simple-direction.md)
with the following changes to its three steps.

1. For a nonzero \(x\in R_L\), the subgroup \(BxR_L\) of finite sums
   contains a nonzero central coefficient \(b\in C\). In the generic
   ring \(B_K x S_L\), a least-support nonzero element can be
   right-shifted to have nonzero constant term. Commutation with \(K\)
   then forces this element into \(B_K\) by faithfulness, even if a
   homogeneous coefficient has a kernel: a nonzero scalar difference
   is invertible. Simplicity of \(B_K\) puts one in \(B_K x S_L\).
   Clear a common scalar on the left of all left factors and one on
   the right of all right factors to get \(b\in BxR_L\).
   In the compact construction select the degree \(kw\) as before
   so \(\sigma_{kw}(b_j)\notin J_j\cap C\) for each deficient pair.
   The maps \(R_{kw}\to R_{L_j}/J_j,\ h\mapsto h x_j+J_j\) have infinite
   additive images. Write \(b_j=\sum_l a_l x_j r_l\) with \(a_l\in B\)
   and \(1=\sum_n p_n q_n\) from the components of degrees \(kw,-kw\).
   Then \(\sigma_{kw}(b_j)=\sum_{n,l}p_n a_l x_j r_l q_n\).
   Left multiplication by any \(c\in C\) uses only left factors
   \(c p_n a_l\in R_{kw}\). Finite images would force the nonzero
   cyclic coefficient module of \(\sigma_{kw}(b_j)+J_j\) to be finite,
   which was excluded in the cited proof. Finite coset avoidance
   supplies a single homogeneous correction outside all the kernels.
   For the Ore cancellation take \(V_0\) regular by clearing the
   regular right denominator of \(d_i^{-1} H z d_i\) in the Goldie
   ring of \(R_{L_i}\). Now \(z d_i V_0\ne0\). If the product of the
   correction with its highest part is outside the current initial
   right ideal, it is nonzero and is exactly the new highest part.
   Thus the compact ascending-chain argument works also for singular
   highest parts.
2. To translate a support, including a face, multiply on the right
   by a homogeneous integral element of the required degree invertible
   in \(S\); one exists by clearing a scalar denominator of a generic
   unit. This preserves all support degrees up to translation and
   preserves admissibility. An identity for the right multiple
   supplies an identity for the original divisor by multiplying its
   two right cofactors on the left by the chosen homogeneous element.
   For a face \(F\) induction gives \(1=d_F U_F+H_0 z d_F V_F\)
   with the same projected cofactor supports as before. Multiplication
   by \(z\) introduces no degree. The uniform estimates and all
   compactly protected highest parts therefore apply verbatim.
3. For the final negative degree \(kw\), choose a generic homogeneous
   unit commuting with the matrix units and multiply it on the right
   by a nonzero element of \(C\) to obtain \(y\) with all \(E_{ab}y\)
   integral. It is still invertible in \(S\). In (2) apply
   [matrix coefficient selection](lane-W62-M-matrix-coefficient-selection.md)
   to the anchors \(d_i\), offsets \(H z d_i\) and nonzero tails
   \(y z d_i\) in their generic subgroups. Its one matrix
   \(P=(c_{ab})\in M_m(C)\) gives the integral correction
   \(P y=\sum_{a,b} c_{ab}E_{ab}y\in R_{kw}\). Clearing a common
   right scalar denominator of the generic cofactors puts a nonzero
   coefficient in each corrected right ideal. At a least-height
   surviving prime the same monic contradiction holds: an integral
   term in degree \(g\) can only send support at \(P\) to
   \(\sigma_{-g}P\), by its commutation rule with \(C\). The identity
   term acts as one.

This proves (3). The [fixed-tail equivalence](lane-W38-T-fixed-tail.md)
with this rank-one \(z\) and the right-cofinal admissible divisors
proves (1), including the rank bounds.
