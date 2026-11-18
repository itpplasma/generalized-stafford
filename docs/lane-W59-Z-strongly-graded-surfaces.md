# Strong rank-two gradings over coefficient surfaces

Let \(A=\bigoplus_{g\in\mathbb Z^2}A_g\) be a nonzero simple unital
ring with a strong grading, so \(A_g A_h=A_{g+h}\), with products
denoting finite sums. Assume \(A_0\) is Morita equivalent to a
commutative Noetherian ring of Krull dimension at most two.
Then \(A\) is right Noetherian and for every finite list of two-sided
regular \(d_i\), nonzero \(t_i\) and arbitrary \(f_i\), one \(H\in A\)
and separate \(U_i,V_i\in A\) satisfy
\[
                          1=d_iU_i+(f_i+Ht_i)V_i.                       \tag{1}
\]
In particular all finitely generated Goldie-torsion right modules
are cyclic and every right ideal has at most two generators.
[Module consequences](proof-ledger-generators-2026-11-01.md)

*Proof.* Choose the three homogeneous elements in the
[surface proof](lane-W59-S-two-shifts-over-surfaces.md) to generate
their components locally at the primes where they are needed.

The [coefficient and full-corner reduction](lane-W58-Z-two-strong-gradings.md)
applies unchanged: Noetherianity, splitting the finitely many minimal
components, localization to a field crossed product, and Morita transfer
use no dimension bound. After the reduction, \(C=A_0\) is a commutative
Noetherian domain of dimension at most two, \(A\) is a domain, and the
components are invertible bimodules inducing coefficient automorphisms
\(\sigma_g\). The case of a kernel in the coefficient action is proved
there in every dimension. Assume the action faithful. The fixed-tail
equivalence reduces (1) to \(A=dA+HdA\) for every nonzero \(d\).

For \(0\ne b\in A_h\) define its integral coefficient ideal
\(J(b)=bA_{-h}\subseteq C\). This is nonzero by strong grading. For
\(0\ne a\in A_x\),
\[
                         J(ab)=J(a)\,\sigma_x(J(b)).                     \tag{2}
\]
Indeed \(A_{-h}A_{-x}=A_{-h-x}\) and \(a c=\sigma_x(c)a\) for
\(c\in C\). A nonzero homogeneous multiplier \(b\) transports the
support of a vector from \(Q\) to \(\sigma_{-h}Q\) without loss
whenever \(J(b)\not\subseteq Q\): multiply back by an element of
\(A_{-h}\) for which the product lies outside \(Q\). For any nonempty
finite list of primes one can choose a single \(a\in A_x\) with
\(J(a)\) contained in none of them. Localize the left coefficient
module at the complement of their union. The resulting commutative
ring is semilocal by finite prime avoidance, and the localized
component is a projective module of rank one, hence free. Clear the
denominator of a generator. The perfect pairing
\(A_x\otimes_C A_{-x}\simeq C\) then gives the assertion at each
prime. For an empty list choose any nonzero element.

Write \(d=\sum b_h\) with \(0\ne b_h\in A_h\). In the surface proof
use the ideals \(J_h=J(b_h)\) in place of its principal coefficient
ideals. Their height-one overprimes are finite because each \(J_h\)
contains a nonzero scalar. The finite-intersection and orbit arguments
of equations (2) and (3) there depend only on this fact and dimension
at most two.

At each of the first two exponents \(x_i\), \(i=0,1)\), choose
\(a_i\in A_{x_i}\) locally generating at every height-one prime over
any \(J_h\). Include
\[
                  \bigcup_h V(J_h+J(a_i))                               \tag{3}
\]
in the corresponding finite prime list of the surface proof, in
addition to the primes over \(J_h+\sigma_{x_i}J_h\). The sets (3)
are finite by dimension two. This enlargement precedes the choice
of the monic directions at \(x_0\), and the choice of the last ray
at \(x_1\), respectively. At the final exponent \(x_2\), the finitely
many kept orbits have only finitely many primes containing any
\(J_h\), by the orbit argument there. Choose \(a_2\in A_{x_2}\)
locally generating at all these primes. The last shift already
avoids all returns of the \(J_h\) on those orbits.

The integral monic and field-specialization constructions in the
[cited grading proof](lane-W58-Z-two-strong-gradings.md) place their
corrections strictly inside the same triangle. In the monic step
multiplication by a nonzero element of degree \(-Nw\) translates
the finite correction support by that degree. In the field step use
a nonzero element of the reserved component and a scalar from \(C\).
At a unique extreme, (2) says that any maximizing input prime
containing \(J_h\) must also contain \(J(a_i)\) or
\(\sigma_{x_i}J_h\). The enlarged lists and the choice of \(a_2\)
therefore give exactly the same exclusions. At the edge joining
\(x_0,x_1\), the first term has full support on the maximal layer
because neither factor of its ideal (2) is contained in any input
prime there. The two translated finite supports again force that
layer to be invariant under \(x_1-x_0\). This is the last case of the
surface proof and yields (1).
