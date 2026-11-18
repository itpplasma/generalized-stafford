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
