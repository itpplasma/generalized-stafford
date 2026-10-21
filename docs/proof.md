# Written proof dossier

This is the entry point for the complete written proof to be developed.
**Current content is a candidate outline only.** Research status is owned by
[PLAN.md](../PLAN.md); dependencies are in [proof-graph.yaml](proof-graph.yaml).

## Candidate target

Let k be an infinite field and U a simple unital k-algebra. Let F be an
increasing exhaustive nonnegative multiplicative filtration by k-subspaces,
with 1 in F_0. Suppose the actual associated graded algebra is a commutative
Noetherian domain of finite Krull dimension. For nonzero d,a in U and B in U,
the candidate conclusion is the existence of H,R,S in U such that

```text
1 = d R + (B + H a) d S.
```

No connectedness or finite-dimensional-piece hypothesis is intended. The
formal data interface must be checked against this informal statement.

## Argument to complete

The [initial outline](general-filtered-theorem.md) identifies a proposed route:

1. Establish leading-symbol lifting, good filtrations and Artin–Rees without
   finite-dimensional pieces.
2. Construct actual symbol-denominator Ore localizations, prove survival and
   finite length at the support primes used by the induction, and handle all
   degree-zero cases explicitly.
3. Prove finite exceptional-scalar source selection in B+Ua, checking density
   and the nondivision hypothesis exactly where invoked.
4. Write the strengthened two-call support-dimension induction with its full
   quantifier order and carried tests.
5. Extract 1 in the terminal ideal by injectivity of the degree-zero symbol
   map, without assuming a degree-zero element is a scalar or a unit.
6. Derive the opposite identity and state each module consequence with its
   exact additional hypotheses.

Each step requires a full written proof and dependency audit. Imported Lean
proofs are supporting evidence; they are not the missing written argument.

## Applications to establish separately

Check the Weyl and original Symplectic structural instances; then write the
smooth-affine differential-operator adapter from exact PBW and simplicity
inputs. Audit the Laurent–Euler example and its separation from the older
classes. The stronger Weyl fixed-source/degree theorem is additional content.

## Correspondence boundary

The formal repository contains a [candidate declaration map](https://github.com/itpplasma/generalized-stafford-formal/blob/main/docs/proof-map.md).
It is not an approved claim of whole-proof correspondence. Such a claim needs
completed written proofs, reviewed statement matching and pinned revisions.
