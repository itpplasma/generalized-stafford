# Two-sided dimension: precise candidate and known obstructions

This records the unrestricted claim, its proved finite-dimensional branch
and its source boundary. [PLAN.md](../PLAN.md) gives the current status.

## 1. Fixing the local count

For a right Noetherian ring R and finite right module M, at a two-sided
prime P put

    Q_P=Q(R/P)=M_(s_P)(D_P),
    V_P=(M/MP) tensor_(R/P) Q_P,
    t_P=composition length of V_P over Q_P,
    rho_P=t_P/s_P.

The exact number of Q_P-generators is ceil(rho_P). A precise strict-count
candidate is g_P=floor(rho_P)+1. The proposed inequality becomes

    mu_R(M) <= sup_P [floor(rho_P(M))+1+clKdim(R/P)],

where clKdim counts chains of two-sided primes. The strict count equals one
at zero rank, including the zero fiber; mu(0)=0 can be treated separately.
These local ranks are classical. Fixing their notation is no new theorem.

The strict formula loses one unit relative to sharp commutative
Forster–Swan at integral local rank; it also need not give the exact
semisimple count. It is a proposed uniform upper bound, not a simultaneous
sharp recovery of those classical formulas.

## 2. Goldie localization alone cannot supply the proof

For R=A_1(k), char(k)=0, the nonzero module M=R/xR has V_0=0. Thus using
ceil(rho_0) alone falsely predicts mu(M)<=0. The strict count gives one
and survives this test. The issue is that Goldie localization annihilates
all torsion, while the existing Gabriel-quotient proof retains the highest
surviving torsion strata. No torsion-absorption theorem follows just by
replacing those quotient categories with Goldie fractions.

Nor can generic rank drop be promoted to unimodularity: x in the free
module A_1(k) lowers localized rank but is a nonunit. Coutinho's basic-element
theory explicitly replaces this invalid implication by a stronger condition.

Ordinary module generator number is also different from anchored fullness
width. For example E_11 M_3(k) is cyclic but E_11 has anchored width three.
The [anchoring counterexample](anchoring-obstruction.md) further shows that
unmarked comparison omits a genuine projective-complement obstruction.

## 3. The two-sided dimension idea has substantial prior art

Goodearl, [*Patch-continuity of normalized ranks of modules over one-sided
Noetherian rings*](https://msp.org/pjm/1986/122-1/pjm-v122-n1-p07-p.pdf),
Section 3(a), pp.92–93, states Warfield's generator bound for right fully
bounded right Noetherian rings: the ceiling local count plus Jdim(R/P),
with the local term set to zero at zero count. Here Jdim counts chains of
two-sided J-primes. This already implies the weaker strict-count inequality
above on that branch, since Jdim<=clKdim. Section 3(b) has alternative
Artinian-primitive-factor and generic-regularity hypotheses; these must not
be dropped. Fully bounded simple Noetherian rings are Artinian, so this
does not settle the desired simple non-Artinian branch.

Warfield, [*Cancellation of modules and groups and stable range of
endomorphism rings*](https://msp.org/pjm/1980/91-2/pjm-v91-n2-p20-s.pdf),
p.472 and Theorem 3.10, gives a related J-dimension stable-range theorem.
That theorem is distinct from the module-generator bound quoted by Goodearl.

Stafford's 1981 generator theorem retains right Gabriel–Rentschler dimension;
Coutinho's [1991 refinement](https://ic.ufrj.br/~collier/artigos/GMEfficiently.pdf),
Theorem 5.4 and Corollary 5.5, retains right dimension or basic dimension.
Stafford's Kmax refinement is deviation of an appropriate right-ideal
semilattice, not classical two-sided prime-chain dimension. These invariants
cannot be renamed clKdim. Stable generator number also cannot be silently
identified with the minimum number of some generating list.

## 4. Proved branch and remaining generality

[Stratified generation](stratified-generation.md) proves the displayed
strict-count bound when R is right Noetherian with an infinite
central field, finite classical dimension and finite integer right
Gabriel--Rentschler dimension for every nonzero regular principal quotient
of every non-FBN prime factor. Here FBN means right fully bounded
Noetherian. Finite integer right module dimension of R is
sufficient. The stronger theorem restricts to faithful fibres and uses
the ceiling count at right FBN factors or factors whose finite module
dimension equals classical dimension. This includes the historical
numerical-equality branch without assuming FBN. It recovers
commutative Forster--Swan and the strict simple non-Artinian count.

The proof combines [prime affine generation](prime-affine-generation.md)
in full module cosets, finite-prime fusion and the classical patch-cover
argument. Continuity supplies a strict-count margin; the ceiling branch
uses local constancy over a fully bounded factor or finite top-rank support
at a dimension-equality factor. Generic regularity
of the full spectrum is unnecessary, so the
[enveloping-algebra obstruction](noncentral-localization-boundary.md)
does not prevent this proof.

More generally, any patch-closed prime subset containing all right primitive
ideals and having finite chain height can be used, with principal-quotient
hypotheses only at its non-FBN factors. The right Jacobson spectrum is the
patch closure of right primitive ideals. Its chain dimension gives a bound
at least as strong as the all-prime bound, with the equality test using
that same remaining chain height.

The unrestricted right-Noetherian claim remains open beyond the field
and dimension hypotheses. Neither fixed-last-source deletion at positive rank nor
a marked projective comparison follows from the theorem. The complete
Robson chapter and original Warfield generator theorem have now been
inspected at the scopes recorded in [the source ledger](../literature/SOURCES.md);
those comparisons establish neither originality nor formal verification.
