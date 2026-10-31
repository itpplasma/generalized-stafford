# Noetherian field crossed products: amenability is automatic

31 October 2026. This is an unconditional corollary of the exact theorem in
[multiaffine crossed products](multiaffine-crossed-products-2026-10-31.md)
at commit `fa5f1a5f9a3fb23a46037e96820291a7407a419f` and an explicitly
checked classical strong-rank theorem. It is not a proof of the unrestricted
Generalized Stafford conjecture. The multiplication order below is fixed;
regular means regular on both sides. The proof is self-audited only.

**Theorem 1.** Let K be a field of any characteristic, G a group,
and R=K*_(sigma,c)G a right Noetherian crossed product with faithful
action sigma on K. Then R is simple, Z(R)=K^G, and for every regular d, nonzero a
and arbitrary B there exist H in K and U,V in R with

    1=dU+(B+Ha)dV.

One H can serve every triple in a finite list. Every finitely generated
Goldie-torsion right R-module has a generator with any prescribed affine
offset and nonzero right tail, and every right ideal is two-generated.

**Proof.** The right Noetherian module R_R has finite positive uniform
dimension r. An injection R^(n+1)->R^n would imply
(n+1)r<=nr, a contradiction. Thus R satisfies the right strong rank
condition. Kropholler--Lorensen, Theorem A, applies because this is a
strong G-grading and its identity component K is a domain. It forces
G to be amenable. Theorem A of the multiaffine crossed-product note now applies. QED.

**Theorem 2 (intrinsic grading formulation).** Let R be a nonzero
unital right Noetherian ring strongly graded by a group G. Suppose its
identity component K is a field and the centralizer C_R(K) is exactly K.
Then R is simple and every regular anchor d, nonzero a and offset B
satisfy the displayed affine identity, with H in K; a finite family can share H.

**Proof.** Each nonzero homogeneous x in R_g is a unit. Otherwise the
strong-grading relation R_(g^-1)R_g=K shows that xR_(g^-1) cannot be
zero: multiplying that zero group by R_g would give xK=0. Choose y
in R_(g^-1) with xy nonzero and rescale y on the right so xy=1. The
element yx is a nonzero idempotent in K, hence equals 1. For z in R_g,
x^(-1)z lies in K, so R_g=xK. Choose one such unit in every component.
Their products differ by nonzero K coefficients and conjugation gives
an action on K. If an element of G acts trivially, its chosen unit
lies in C_R(K)=K and hence in the identity component. The action is
therefore faithful. This realizes R as the field crossed product in
Theorem 1. QED.

## Finite uniform dimension is enough

The argument also proves the scalar theorem when R_R has finite positive
uniform dimension, without right Noetherianity: that condition alone
excludes R^(n+1) embedding in R^n, and hence forces G amenable. The exact
identity follows from the multiaffine theorem. The Noetherian torsion and
ideal-generation conclusions above retain their own stated hypotheses.

## Scope and provenance

The imported Kropholler--Lorensen theorem concerns the strong rank
condition and amenability only. Neither source selection nor a Stafford
identity is an imported hypothesis. The intrinsic grading statement is
still a structural subclass, not a representation theorem for arbitrary
simple Noetherian rings. The unrestricted critical-source assertion and
prime TA remain open. No independent model audit, human review or Lean
verification is asserted for this deduction.

### Primary source inspected

P. Kropholler and K. Lorensen, *Group-graded rings satisfying the strong
rank condition*, Journal of Algebra 539 (2019), 326--338,
DOI 10.1016/j.jalgebra.2019.08.014; arXiv:1901.10001v2,
https://arxiv.org/pdf/1901.10001. Theorem A on printed p.2 and its
implication SRC -> amenability on p.10 were visually inspected;
the continuation and Noetherian application on pp.11--12 were read.
The theorem explicitly covers strongly graded rings with domain identity
component, not merely untwisted group algebras. It supplies exactly the
amenability implication in Theorem 1. Faithfulness of the coefficient
action is not removed by this imported result.
