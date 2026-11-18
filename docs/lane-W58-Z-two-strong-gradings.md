# Two strong gradings over a commutative curve

Let \(A=\bigoplus_{g\in\mathbb Z^2} A_g\) be a nonzero simple unital
ring. The grading is strong if \(A_g A_h=A_{g+h}\), with products
denoting finite sums. Assume the grading is strong and \(C=A_0\) is commutative Noetherian of
Krull dimension at most one. A regular element is a non-zero-divisor
on both sides.

**Theorem.** The ring \(A\) is right Noetherian. For every finite list
of regular \(d_i\), nonzero \(t_i\) and arbitrary \(f_i\), one \(H\in A\)
satisfies
\[
                      1=d_iU_i+(f_i+Ht_i)V_i\qquad\text{for every }i.  \tag{1}
\]
Thus every finitely generated Goldie-torsion right module is cyclic,
and each right ideal has at most two generators. These conclusions also
hold when \(A_0\) is Morita equivalent to such a commutative ring.
[Module consequences](proof-ledger-generators-2026-11-01.md)

*Proof.* Reduce the coefficients to a domain by a full corner, then
use homogeneous elements and their opposite components in the
[two-shift proof](lane-W58-D-two-shifts.md).

**Coefficient components.** Multiplication identifies
\(A_g\otimes_C A_h\) with \(A_{g+h}\), with inverse obtained by
inserting a finite expression for one in \(A_g A_{-g}\).
Each component is an invertible bimodule, finitely generated projective
on both sides. Right multiplication by \(c\in C\) on \(A_g\) equals
left multiplication by a unique \(\sigma_g(c)\in C\): tensor with
\(A_{-g}\) on the right and use the bimodule endomorphisms of \(C\).
Thus \(\sigma\) is a group action and \(A_g J A_{-g}=\sigma_g(J)\)
for coefficient ideals \(J\). A proper nonzero invariant ideal extends
to a proper nonzero ideal of \(A\). In particular \(C\) is reduced.
The positive-degree leading-term proof for a strong integer grading over
a right Noetherian ring applies successively to a basis subgroup and
to the quotient grading. It uses finite homogeneous generation and the
ascending chain condition over the coefficient ring and proves right
Noetherianity of \(A\). [Leading-term proof](lane-W35-U-central-units.md)

If \(P_1,\ldots,P_s\) are the minimal primes, put
\(J_i=\bigcap_{j\ne i}P_j\), taking the empty intersection to be \(C\).
Each \(J_i\not\subseteq P_i\) by incomparability and primality.
Their sum is nonzero and invariant, hence equals \(C\), and distinct
\(J_i\) have zero product. Splitting one among these ideals gives
orthogonal idempotents \(e_i\) with \(J_i=e_i C\cong C/P_i\).
The group permutes them transitively. For \(e=e_1\), the simple full
corner \(eAe\) is strongly graded by the finite-index stabilizer
\(G_e\cong\mathbb Z^2\), since \(b e=\sigma_g(e)b\) for \(b\in A_g\).
Its degree zero ring is the domain \(eC\). The
[Morita transfer theorem, part 4](corner-transfer-torsion-absorption-2026-10-31.md)
and [finite-list reduction](lane-W34-S-simultaneous-inputs.md) transfer
(1) from this corner. We may therefore take \(C\) to be a domain.

**Fractional coefficients.** Localize at \(C\setminus\{0\}\). These
elements are regular by projectivity, and the common denominator
exists by \(b c=\sigma_g(c)b\) on each of finitely many degrees.
The localized degree-zero ring is \(K=\operatorname{Frac} C\).
Each localized component is an invertible bimodule over the field
\(K\), hence has dimension one and contains a unit. The localization
is a crossed product \(K*\mathbb Z^2\), a domain by the group order.
In particular \(A\) is a domain.

For a faithful coefficient action apply the
[several-direction construction](lane-W58-G-prime-stabilizers.md) with
the following integral choices.

1. In its equation (2) replace the unit \(u_{-Nw}\) by all elements
   \(x\in A_{-Nw}\). If every \((xp_b)a\) belongs to the proper graded
   right ideal \(J\), then every \(x\) belongs to \(J\), impossible since
   \(A_{-Nw} A_{Nw}=C\). Some \(xp_b\) is the required low correction.
2. In the field calculation take \(e=xt\) with any \(0\ne x\in A_{-Nw}\).
   Specialization still gives a multiplier \(b x\) with \(b\in C\).
   Clearing a common right denominator puts a nonzero coefficient in
   the ideal.
3. For a nonzero homogeneous term \(a_h\) of \(d\), list the primes
   containing \(a_h A_{-h}\). This is a nonzero ideal of \(C\), by
   \(A_{-h}A_h=C\), so only finitely many primes occur. At a prime \(Q\)
   outside this list choose \(a'\in A_{-h}\) with \(a_h a'\notin Q\).
   If a vector \(v\) survives at \(Q\), then \(v a_h\) survives at
   \(\sigma_{-h}(Q)\): multiplication by \(a'\) would otherwise give
   zero at \(Q\), whereas \(v a_h a'\) survives. All homogeneous
   multipliers transport support in the stated direction by the scalar
   commutation rule. This proves the unique extreme term test (2)
   of the two-shift proof without an integral homogeneous unit.

Every nonzero prime stabilizer still has rank at most one, since a finite
orbit gives a nonzero proper invariant product of prime ideals.
The divisor-dependent character list and the single-input proof now
give (1). For a nonfaithful action choose a primitive \(w\) with
\(\sigma_w=\theta\) of finite order and set \(B=\sum_j A_{jw}\).
For any nonzero \(c\in C\) its orbit product under \(\theta\) is an
invariant multiple of \(c\), central in \(B\). Thus localizing \(B\)
at nonzero invariant coefficients gives \(K[Y^{\pm1};\theta]\), with
\(Y\) a homogeneous unit in the localization. The finite-action
argument of the two-shift proof gives for every \(b\ne0\) in \(B\)
a nonzero central element in \(bK[Y^{\pm1};\theta]\). Clear a
further invariant coefficient denominator on the right cofactor.
Then \(bB\) contains a nonzero central element. Apply the
[strong integer-grading theorem](lane-W35-Z-strong-grading.md)
to the complementary grading over \(B\).

Finally, if \(C\) is Morita equivalent to a commutative ring of the
stated kind, choose a full idempotent \(e\in M_n(C)\) with that ring
as corner. The ring \(eM_n(A)e\) is still strongly graded:
insert \(M_n(C)eM_n(C)=M_n(C)\) between any two components. Apply
the result to the corner and transfer back by Morita equivalence.

**A rank-two example with only four units.** In the
[equivariant principal ideal domain construction](lane-W58-D-two-shifts.md)
over \(k=\mathbb F_5\), include further independent variable pairs
\(s_g,t_g\) for \(g\in G=\mathbb Z^2\), translated by \(G\).
Allow independent simultaneous sign changes of each pair, fixing the
other variables. The group of sign changes acts by permuting the
ordered pairs in every subsequent round. For the resulting principal
ideal domain \(B\) let \(C\) be the invariant ring of these signs.
The [invariant-ring proof](lane-W35-U-central-units.md) applies:
every element has finite sign orbit, the restricted prime valuations
give a Dedekind domain with units \(k^\times\), and for
\(J_g=s_g B\cap C\) one has \(J_g B=s_g B\). The finite-index
fixed-field proof still holds after adding the freely translated pairs.
There is no finite orbit of a nonzero prime of \(C\): its positive
multiple is the divisor of a sign-orbit norm in \(C\), and a finite
orbit would give that element finite orbit since the units are finite.

In the untwisted crossed product of \(\operatorname{Frac} C\) set
\[
                A=\bigoplus_{g\in G} (J_0 J_g^{-1})u_g .               \tag{2}
\]
The fractional ideals telescope in products, so this grading is strong.
A minimum-support commutator puts every nonzero two-sided ideal in
nonzero intersection with \(C\), by faithfulness, and this intersection
is invariant. Finite prime support in the Dedekind domain thus gives
simplicity. A unit is homogeneous by the ordered extreme terms. A unit
of degree \(g\ne0\) would make \(J_0 J_g^{-1}\) principal, with
generator a scalar multiple of \(s_0/s_g\) after extension to \(B\).
Changing the sign at zero negates this element. Hence the only units
are the four nonzero scalars. The original prime variables for \(G/L\)
are fixed by signs and their contractions retain exactly their stabilizer
\(L\). All primitive stabilizer lines occur, and (1) holds.
