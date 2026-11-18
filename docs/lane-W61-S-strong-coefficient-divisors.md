# Coefficient divisors in simple strongly lattice-graded rings

Let \(R=\bigoplus_{g\in G}R_g\) be a simple unital ring strongly
graded by \(G=\mathbb Z^r\), \(r\ge1\): \(R_gR_h=R_{g+h}\), with
products denoting finite sums of products. Suppose \(C=R_0\) is a
commutative Noetherian domain of finite Krull dimension \(n\). For each
\(0\ne b\in C, f\in R, 0\ne t\in R\) there is \(H\in R\) with
\[
                             R=bR+(f+Ht)R.                               \tag{1}
\]
It may be supported in any prescribed translate of an open cone of
positive angle. Every finite right \(R\)-module with elementwise
nonzero coefficient annihilators has a generator in \(y+Mt\) for every
offset \(y\) and nonzero \(t\). Here finite means finitely generated.
The coefficient action may have a kernel, and homogeneous components
need not contain units.

*Proof.* Resolve one as a sum of two-sided multiples of the prescribed
tail. At each chosen degree strong grading transports this sum to another
expression for one. Select one term per degree until the chosen terms
span one over the coefficient field. Several groups of such terms cover
all coefficient primes.

Each \(R_g\) has rank one on either side over \(C\) and induces the
automorphism \(\sigma_g\) defined by \(pc=\sigma_g(c)p\) for
\(p\in R_g,c\in C\). These automorphisms act on \(C\) as a group and
leave no proper nonzero ideal invariant, by simplicity. Extending
coefficients to \(K=\operatorname{Frac} C\) makes the components
one-dimensional with invertible basis elements; in particular \(R\)
is a domain by its ordered grading. It is right Noetherian by the
strongly graded Hilbert basis argument.
[Component and Noetherianity facts](lane-W58-Z-two-strong-gradings.md)

As in the [coefficient-divisor proof](lane-W61-B-coefficient-divisors.md),
choose \(0\ne c\in C\) with \(fc\in bR\) by taking the product of
\(\sigma_{-h}(b)\) over the degrees of \(f\). It suffices to treat
zero offset and tail \(tc\ne0\); denote that tail by \(t\). Write
\(1=\sum_{a=1}^k A_a t B_a\), and let \(F\) contain zero and all degrees
in every \(A_a t B_b\) for \(1\le a,b\le k\). Put \(p=|F|, q=3^n\)
and use \(2q+n+1\) groups of \(p\) slots each.

Use the finite-intersection bound (2) of the cited proof to choose
internal positions \(v_i\), exactly as in its test (3), using this
\(F\). That bound uses only the absence of proper nonempty invariant
closed subsets in the coefficient spectrum and the dimension bound;
it allows an action with a kernel. At each prime at most \(q\) groups
fail the internal test.

**Spanning one.** For a slot of degree \(v\), consider all vectors
\[
               P A_a t B_a Q,\qquad P\in R_v,\ Q\in R_{-v}.              \tag{2}
\]
They belong to the fixed right coefficient space
\(\bigoplus_{h\in F}R_h\otimes_C K\), of dimension \(p\). Their span
contains one since \(1=\sum_j P_jQ_j\) and
\(1=\sum_{j,a}P_jA_a t B_aQ_j\). In each group choose one vector
from each successive slot outside the current span until that span
contains one. This takes at most \(p\) slots. Disregard unused slots.
Clearing right coefficient denominators gives \(0\ne\delta_l\in C\)
for group \(l\) and coefficients \(c_i\in C\) such that
\[
             \sum_{i\text{ in }l} P_i A_{a_i} t B_{a_i} Q_i c_i
                               =\delta_l .                               \tag{3}
\]

Choose the external positions \(w_l\) by the external test (6)
and the \(\sigma_{w_l}(\delta_l)\) test of the cited proof. These
discard at most \(q\) groups at each prime. Choose them sufficiently
far inside the specified cone to contain all resulting multiplier
degrees, including the finite supports of all \(A_a\).

**Local generators of the external components.** Choose
\(E_l\in R_{w_l},D_l\in R_{-w_l}\) so at most \(n\) of the products
\(e_l=E_l D_l\in C\) vanish at any given prime. Choose them successively.
For the next pair list the generic points of every irreducible
component of every intersection of earlier \(V(e_j)\), including the
whole spectrum for the empty family. Choose \(E_l\) that generates
its left coefficient line at all the listed primes by semilocal
triviality of a rank-one projective module. Its product ideal
\(E_lR_{-w_l}\) lies in none of the listed primes by the invertible
component pairing. By finite prime avoidance choose one product
\(E_l D_l\) outside their union. Each further vanishing condition
strictly lowers the dimension of any nonempty intersection, proving
the bound. [Local generators and pairing](lane-W59-Z-strongly-graded-surfaces.md)

Set \(H=\sum_l\sum_{i\text{ in }l} E_l P_i A_{a_i}\).
At a given prime \(p_0\), choose a group \(l\) surviving all three
tests. Multiply \(Ht\) on the right for each of its slots \(i\) by
\(B_{a_i}Q_ic_iD_l\) and add. The matched summands give
\[
                     E_l\delta_l D_l=\sigma_{w_l}(\delta_l)e_l,          \tag{4}
\]
a coefficient unit at \(p_0\). For a term from another slot \(j\) in
group \(l'\) its degrees are among \(s=w_{l'}-w_l+v_j-v_i+h\)
with \(h\in F\). If \(l'=l\) the internal test makes
\(\sigma_{-s}(b)\) a unit at \(p_0\); if \(l'\ne l\) the external
test gives the same conclusion. In either case its degree-\(s\)
component belongs locally to \(bR_s=R_s\sigma_{-s}(b)\) as a
right coefficient module. Thus the localized right ideal contains
(4), and hence one. Checking the class of one at all coefficient
primes proves (1). The module assertion follows by a finite filtration
with cyclic quotients and the
[prescribed extension calculation](cyclic-critical-reduction-2026-10-31.md).

**Finite generic rank.** If \(C\) is normal, (1) extends in module
form to every finite right module \(M\) with
\(\dim_K(M\otimes_C K)<\infty\). We give the changes to the
[height-one lattice proof](lane-W61-L-finite-generic-rank.md).

For a finite-dimensional generic representation and a lattice \(L\)
at a height-one prime \(p\), transport in degree \(g\) sends it to
\(L R_g\), taking finite sums, at \(\sigma_{-g}p\). This is a
lattice: the localized component is an invertible line, and a local
generator acts invertibly between the two generic vector spaces.
The coefficient commutation rule makes it a module over the target
local ring. The identities \(R_gR_h=R_{g+h}\) give the group action
exactly on lattices. For each signed lattice generator \(g\), choose
finite coefficient generating lists of \(R_g,R_{-g}\). Outside the
finitely many height-one primes occurring in the denominators of their
action matrices or the corresponding shifted primes, all maps carry
standard lattice to standard lattice by inclusion in each direction
and \(R_gR_{-g}=C\). Thus the same finite repair on one-ended orbits,
the discarded two-ended orbits and the support conclusion (4) of the
lattice proof apply. Invariance of the support of an \(R\)-module
follows from \(R_gR_{-g}=C\) and coefficient commutation: localization
at \(p\) is zero exactly when localization at \(\sigma_{-g}p\) is zero.

In the rank induction the zero-rank case is the module theorem above.
A vector has a nonzero annihilator in \(R\): in its generic module
use one nonzero homogeneous vector of each of more than
\(\dim_K(M\otimes_C K)\) distinct degrees as right multipliers.
Clear the resulting dependence and any remaining coefficient torsion.
On an integral lattice \(W\) in a simple generic submodule, take
\(0\ne m\in W\cap M\) exactly as in the cited proof. To retain a monic
for each of the finitely many discarded stabilizer directions, use
step 1 of the [strongly graded construction](lane-W58-Z-two-strong-gradings.md):
if every sufficiently low correction of the form there fails to
enlarge the current leading ideal, the entire selected component
\(R_{-Nw}\) would lie in that ideal, forcing it to be the whole ring.
This step uses simplicity and strong grading in any lattice rank.
For the final nonvanishing correction choose \(x\in R_{-Nw}\) with
\(mx\ne0\) using \(R_{-Nw}R_{Nw}=C\). Some \(m x A_a t\ne0\) by
fullness. Taking \(N\) large first preserves every monic. A monic
has highest term one. Every lower homogeneous term shifts support
by its degree whenever it survives, by the coefficient commutation
rule. The same maximum on the finite prime orbit support of the
class of \(m\) proves generation. Neither step needs generic
specialization by a coefficient automorphism.

**Matrix rings and full corners.** More generally let the neutral
ring be Morita equivalent to a commutative Noetherian domain \(C\) of
finite dimension, identified with its centre. The prescribed module
conclusion holds for every finite right module with zero generic
coefficient rank, and for every finite generic coefficient rank if
\(C\) is normal. The tail may now be singular.

Indeed choose a full coefficient idempotent \(e\) in a matrix ring
over the neutral ring with corner \(C\). Then \(S=M_k(R)\) is strongly
graded and \(eSe\) is strongly graded over \(C\), by inserting matrix
coefficient multiples of \(e\) between components. For a given
\(R\)-module \(M\) consider the row module \(P=M^k\) over \(S\).
Its direct summand \(Pe\) as a coefficient module still has the
required generic rank, and is finite over \(eSe\) by fullness. It
has the prescribed generators by the preceding results. In particular
\(Pe\) is Goldie-torsion over the domain \(eSe\), as shown above.
Goldie torsion passes through full Morita equivalences: essential
submodules correspond under the equivalence, and it carries finitely
generated projectives to finitely generated projectives. More explicitly,
the singular modules are precisely the quotients of projectives by
essential submodules, and in a prime right Noetherian ring elementwise
singularity is equivalent to having regular right annihilators.
For the projective characterization, in a free presentation
\(F\to X\) of a singular module, a nonzero vector in \(F\) has a
nonzero multiple in the kernel: choose a regular annihilator of its
image. Conversely if a projective presentation has essential kernel,
the annihilator of each image is essential, by testing every nonzero
right ideal on a lift of the image. Thus \(P\) is Goldie-torsion.

Given \(y\in P\) and \(0\ne t\in S\), take a regular \(b\) with
\(yb=0\). Fullness gives \(p\in eS,q\in Se\) with \(s=ptbq\ne0\).
Choose \(h\in Pe\) with \(Pe=(hs)eSe\). Then
\[
                    z=y+hpt,\qquad zbq=hs,\qquad zS\supseteq PeS=P.
\]
Finally for a prescribed offset and nonzero tail in \(R\), put the
offset in the first entry of \(P\) and the tail in the first diagonal
entry of \(S\), setting the other entries to zero. The resulting
generator is supported in the first entry. Its orbit under the first
matrix corner generates \(M\) in the prescribed class.

**One multiplier for several divisors.** In the same Morita setting,
take a finite nonempty list of regular elements \(d_i\) for which
\(R/d_iR\) has zero generic coefficient rank, or finite such rank
when \(C\) is normal. For arbitrary \(f_i\) and nonzero \(t_i\) there
are a common \(H\) and separate \(U_i,V_i\) satisfying
\[
                       1=d_iU_i+(f_i+Ht_i)V_i\quad\text{for all }i.     \tag{5}
\]
The multiplier \(H\) and the \(V_i\) can have matrix rank at most one
in the classical quotient ring of \(R\). In particular every regular
homogeneous divisor qualifies, in all these gradings.

Put \(I=\bigcap_i d_iR\). The injection of \(R/I\) into
\(\bigoplus_i R/d_iR\) preserves the generic rank bound by flatness of
coefficient localization. If the quotient division ring in the Goldie
matrix representation is finite, then \(R\) is finite and its regular
elements are units. Otherwise the
[finite-list reduction, equation (1)](lane-W34-S-simultaneous-inputs.md)
gives rank-one \(c,a_*,w_i\) and \(e_i\) with
\(f_iw_i=d_ie_i\) and \(ct_iw_i=a_*\) for every \(i\).
Apply the module theorem to \(R/I\) at offset zero and tail \(a_*\)
to get \(1-Xa_*V\in I\). Writing the latter as \(d_i r_i\) gives
(5) with \(H=Xc,\ V_i=w_iV,\ U_i=r_i-e_iV\).

To check the homogeneous assertion, invert the nonzero elements of
the coefficient centre \(C\). They are regular and admit common
denominators on each finite support, since the strong grading acts on
the centre by automorphisms. Regularity follows also from finite
projectivity of the components over the neutral ring, which is finite
projective over \(C\) by the Morita equivalence. The generic neutral
ring is a matrix ring over \(K\). Every invertible bimodule over that
ring contains, as a homogeneous component in the generic grading, a
unit: as a one-sided module its multiplicity of the unique simple
module equals that of the regular module, since its endomorphism ring
is again the same matrix ring. A right generator then acts bijectively
from the neutral ring to that component; the inverse component and
strong grading give its inverse. More explicitly, if \(P=wA_0\) is
the generic component, \(A_0=P P^{-1}\) gives a right inverse for
\(w\), and the faithful left action on \(P\) identifies \(A_0\) with
its endomorphism ring, so \(A_0 w=wA_0\) and \(P^{-1}P=A_0\) gives
a left inverse. Here \(A_0\) denotes the generic neutral ring.
Consequently a regular homogeneous \(d\) is generically a homogeneous
unit times a regular matrix. That matrix is invertible, so the
localized quotient \(R/dR\) is zero.
