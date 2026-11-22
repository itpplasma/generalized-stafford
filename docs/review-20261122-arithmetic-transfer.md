# Independent audit of the bounded arithmetic Stafford transfer

AUDIT KIND: proof

VERDICT: PASS

REVIEWED SCOPE: Theorem 1, Corollary 2, Proposition 3, the characteristic-two
boundary, and the final transfer scope in
`docs/lane-20261122-arithmetic-transfer.md`, SHA-256
`7daed66a391785a0e07cdd96731170e5f2e6607cb2b2b8a93820aaee837631be`.
Review performed 22 November 2026 against the pinned proof-audit workflow.
The identical proof bytes are frozen in local review commit
`c52cb4e907f2d34d2ff1835333da2dbb9192768a`, path `proof.md`; the
content hash above identifies the canonical repository note.
The imported characteristic-zero Stafford theorem is treated as a named
upstream input; its exact bounded-menu interface was checked, not its whole
formal dependency graph.

FIRST BAD BRIDGE: none in the reviewed scope.

## Dependency reconstruction

1. The local copy of `docs/lane-W46-W-common-weyl-direction.md` was read in
   full. It gives the right-ideal identity with exponent `N >= 8nD`, one
   common coordinate for a finite list, and the exact menu bound
   `1+sN(N+1)^(2n-2)`. The new explicit completion has momentum axis `w_j`.
   Thus it really specializes that menu construction; it does not replace
   its existential direction by an unrelated integral one. The `n=1`
   endpoint has `w_j=(1,j)` and causes no empty-exponent error.
2. On each irreducible reduced closed subset of the admissible parameter
   scheme, the generic residue field has characteristic zero and the
   universal `d_i,t_i` remain nonzero. Every cofactor in that function
   field has finitely many PBW coefficients. Clearing their scalar
   denominators gives a solution on a nonempty relative open set.
   The proper closed complement has smaller dimension; finitely many
   irreducible components at each step give a finite cover by induction.
   This handles all scheme points and hence all field-valued inputs, not
   only complex closed points. Taking the largest cofactor degree is valid.
3. With fixed `E`, expansion in the PBW basis gives finite integer
   polynomial matrices. The row bound `s h_(N+D+E)` contains all products.
   Rank inconsistency is a finite Boolean combination of minor equations
   and inequations; distributing it and the nonzero-input conditions
   gives exactly the finite clause form used in the proof.
4. For the successful `E`, each clause has no algebraic-closure point.
   The Stacks Project, Theorem 10.34.1, Tag 00FV, was opened at its primary
   page on the review date. Its maximal-ideal assertion gives the required
   unit-ideal conclusion after adjoining `y` with `yg-1=0`.
   A polynomial unit identity over the algebraic closure has finite
   support; consistency of that finite rational coefficient system gives
   a rational identity. Clearing denominators gives a nonzero *integer*
   in each failure ideal, not merely an existential statement about
   finitely many primes.
5. Dovetailing over `(E,B)` checks finitely many rational linear systems
   at each step. The existential `E` from step 2 and finite degrees of its
   finitely many unit identities supply a successful pair. Thus the
   claimed algorithm halts without assuming a computable bound not yet
   proved. Integer identities exclude failure in every characteristic
   not dividing their product. Rank invariance under a field extension
   gives cofactors over the original field. Pivot minors then provide the
   claimed finite rational selection formulas for field-valued points.
6. The affine same-divisor corollary substitutes `f_i=B_i d_i` and
   `t_i=a_i d_i`, both in degree at most `2D`. PBW associated graded
   domains make the latter nonzero in every characteristic. The order
   `(B_i+ell^N a_i)d_i` is unchanged. The doubled exponent threshold is
   therefore exactly `16nD`.
7. For odd `p`, the printed normal-ordering coefficients of `(u+v)^p`
   with central `[v,u]=c` are correct. Every mixed coefficient is divisible
   by `p`, giving `ell^p=0` on the truncated polynomial representation.
   Applying a supposed identity `1=x_1U+ell^N x_1V` to this *left*
   representation puts its entire vector space in `x_1V`, a proper
   subspace. Faithfulness is neither used nor needed. This proves the
   obstruction for every linear coordinate and every `N >= p`.
8. The proof explicitly excludes `p=2` from that nilpotence argument.
   The separate `p | N` centrality argument is valid in characteristic
   two as well. Centrality of `x_1^p` and noninvertibility by Bernstein
   degree prove the unrestricted-multiplier obstruction independently.

## Mandatory audit scopes and exact evidence

- **Sidedness:** all generated ideals are right ideals, coefficients are
  right cofactors, and the polynomial representation is a left module.
  The left action of `x_1U` has image inside `x_1V`; the other summand acts
  as zero in Proposition 3. There is no illicit reversal of products.
- **Conventions:** `[partial_i,x_j]=delta_ij` matches the explicit
  symplectic completion and both inverse formulas. Filtration is
  Bernstein total degree, not differential order. PBW freeness is used
  over arbitrary characteristics, not a faithful polynomial action.
- **Indices:** `n,D,s >= 1`, `N >= 8nD`, `0 <= j <= L`, and padding by
  `(1,0,1)` all have the required endpoints. Rank zero uses the constant
  minor. Empty failure unions correctly allow `M=1`.
- **Independent exact checks:** reconstructed the integral symplectic
  completion for `n=2` with symbolic `u_2,v_1,v_2`, verified its full
  commutator matrix and momentum axis. Independently expanded left
  multiplication by `u+v` in the basis `u^a v^b c^r` through exponent 9;
  every coefficient agrees with the stated factorial formula. Also ran
  the author's checker: all integral-coordinate, truncated-module,
  odd-prime and characteristic-two controls passed.
- **Reader pass:** notation, hypotheses and algorithmic meaning are
  explicit. The statement distinguishes an effective search from a
  numerical or practically useful bound and preserves the field-valued
  scope of the rational formulas. No added theorem assumption is needed.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: the full arithmetic theorem is established
relative to the explicitly imported characteristic-zero bounded-input
Stafford theorem. No additional DC2 or JC2 hypothesis is used.

UNNECESSARY DEPENDENCIES: the separate W46 parameter-space note is useful
context but not a load-bearing input; the finite stratification is proved
again with the fixed menu. No simplicity of a positive-characteristic
Weyl algebra, faithful finite-dimensional representation, closed-form
Nullstellensatz bound, or arithmetic-support theorem is required.

NON-CLAIMS: this audit does not prove DC2/JC2, bound an arithmetic-support
invariant, bound the marked ambient inclusion, certify practicality of the
search, or establish historic novelty. The cofactor bound is independent
of input coefficients only after fixing `(n,D,s,N)`; it is not a bound for
families with degree or multiplier exponent growing with characteristic.
The audit is independent paper reconstruction plus exact checks, not Lean
verification of the new theorem or a re-audit of all Stafford38 sources.

REOPENING CONDITION: changes to the upstream finite-menu or exponent
interface, use over non-field coefficient bases, growth of the fixed
parameters with characteristic, or any claimed ambient-recovery consequence
requires a new audit of the affected step.
