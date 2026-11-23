# Scoped model audits of the spectral quotient theorem

Research proof review, 23 November 2026. This record summarizes two
independent reviews of distinct mathematical scopes. It is not human
review, formal verification, or an originality certificate.

## Immutable inputs

The [proof note](lane-20261123-spectral-quotient-obstruction.md) was
reviewed at local freeze
`6c45a5e56e284ef5b89487ae363f8c66a6e8e6e0`, then given a reader-only
clarification defining the difference action, operator width, and `D[b]`.
Both scopes were checked against the final freeze
`207157244bff8c762f31861325a97d8cba57d511`.

Final proof SHA256:
`bc021f2ec9a3491c0756a6ee538898334ccbd48a1b77d9f3a93d3d7630594ce3`.

Final proof Git blob:
`3f31091dc494a5e15fee95370d212c22824c709e`.

The [coordinate checker](../research/check_spectral_quotient_obstruction.py)
has SHA256
`c81c61b5132aa3afc52a874117ee77ae7a797108471b214e11cfea26d67ef31a`.
Its bytes did not change during review.

## Scope A: quotient theorem and exact sharpness

AUDIT KIND: proof.

VERDICT: PASS.

REVIEWED SCOPE: Proposition 1 for arbitrary modules and finite central
parameter sets, both retained-source forms, Proposition 3, and their
stated boundaries. Theorem 2 and its fixed cyclic example belong to
Scope B.

FIRST BAD BRIDGE: none in the reviewed assertions.

EVIDENCE: Evaluation at the cyclic generator makes the map on
`Hom(F,S)^r` injective. The entire joint eigenspaces, not merely selected
vectors, have direct sum. The diagonal cokernel is finitely generated
because `F^r` cyclic implies `F` cyclic; a nonzero cokernel therefore has
a simple quotient. This verifies surjectivity without finite-dimensional
Hom spaces. The finite-length and head inequalities follow. The ordered
identities `z_lambda b=yb` and `z_lambda J=yJ` verify both retained forms.
Finite-length absorption, a common regular right annihilator, and
faithfulness provide the sharp example with nonzero retained source and
nonzero first residual. Each parameter misses exactly its own simple
summand, and `yJ=C`.

SIDEDNESS / CONVENTIONS / INDICES: Right modules and right annihilators;
left Schur-division-ring Hom spaces; scalar movement only through central
coefficients. The proof handles `F=0`, an empty finite parameter set,
`r>=1`, and every prime-power `q>=2`.

EXACT CHECKS: All seven checker cases passed:
`(q,r)=(2,1),(2,2),(2,3),(3,1),(3,2),(4,1),(4,2)`.
An independent control over `R=M_4(F_3)`, `F=S^2`, used
`v_1=(e_1,e_2)`, `v_2=(e_3,e_4)`, and `v_0=(-e_1,-e_4)`.
The only nonzero simple-target kernels occur at `(1,0)` and `(0,1)`;
they are the two independent coordinate lines. These finite checks
verify ranks, signs, and projector identities, not infinite-ring
regularity or the universal theorem.

REPLACEMENT ARGUMENT: none required.

UNNECESSARY DEPENDENCIES: Proposition 1 needs no simplicity,
Noetherianity, Goldie property, torsion, or dimension hypothesis. The
retained forms do not need regularity of `b`. Proposition 3 does not
use Theorem 2 or the critical example.

## Scope B: synchronized menus and complete fibres

AUDIT KIND: proof.

VERDICT: PASS.

REVIEWED SCOPE: Theorem 2, repetitions and unbounded full-annihilator
heads, the eligible cyclic example, the width-r annihilator construction,
and failure of coordinate-projector lifting.

FIRST BAD BRIDGE: none in the reviewed assertions.

EVIDENCE: The kernel of the finite coordinate residual has infinite
length. Radical zero supplies independent simple quotient coordinates
there, including when menu entries repeat. The joint map to that
semisimple quotient and the finite residual is onto. Relative dimension
drop inside their common kernel preserves every imposed test while
making `yb` have finite colength. Projecting the retained coordinate
image gives the required equality `F^r=bar uR`. For grid menus, each
test also kills `y ann(u)`, so the stronger heads are unbounded.

The cited W23-C example has radical zero and supplies all stated ring,
module, endomorphism, and fixed-division-ring properties. Finite-length
`U` forces the coordinates of `u` to be independent over `F_p`.
The `r` homogeneous equations in `r+1` right-division-ring unknowns
have a nonzero solution. Clearing a common denominator on the right
preserves their zero values. The kernel-width bound forces width
exactly `r` and `K[b]=span_Fp(u_1,...,u_r)`. The resulting bad grid
therefore exhausts the actual retained fibre. The scalar endomorphism
ring excludes a lift of a nontrivial coordinate projector while all
quotient coordinates are retained.

SIDEDNESS / CONVENTIONS / INDICES: Right-linear source and quotient
maps; genuine submodules for relative corrections. Neither `Mt` nor
`M[b]` is treated as an R-submodule. Coefficient equations have unknowns
on the right; solution-space dimension is on the left over the fixed
division ring. Exponents `0,...,r` give `r+1` unknowns and width at most
`r`. The edge `r=1`, empty menu, and zero finite residual are valid.

EXACT ORDER CHECK: In rational quaternions, let
`sigma(h)=i h (-i)`, `u=1+j`, `c_0=-k/2`, `c_1=i/2`, and
`d=2(1+i)`. The source equation and its right-denominator-cleared
equation both equal zero. Reversing the denominator order instead gives
`-2+2j`, which is nonzero. An indexed check with `r=2`, sources `1,j`,
and operator `(w^2-1)(i+j)` annihilates both sources and has support
exactly `{0,2}`. These are order controls, not models of the eligible
finite-centre ring.

REPLACEMENT ARGUMENT: none required. The final reader clarification
defines existing conventions without changing a statement or proof.

UNNECESSARY DEPENDENCIES: The general menu theorem needs neither
criticality, a central field, nor right Noetherianity of the ring.
It does not require pairwise nonisomorphic simple targets. The positive
affine-generation result for the special example is not used.

## Checked source premises

The source files were compared with the Git blobs at repository main
`093da08bc673111a5325e36b6383adfb16ecb84b`.

| Source | Checked premise | Git blob |
| --- | --- | --- |
| [RC8, Lemma 1](lane-RC8-G2-compatible-presentations.md) | Relative dimension drop and finite-length absorption | `a9cb82461c5bbb38c17aeec51bf4d69e937cf08c` |
| [RC1-M, Lemma 2](lane-RC1-M-finite-recovery-menus.md) | Independent simple quotients outside a finite residual | `44ecbd50499bbdb8fc660894b914c9da23aa8de9` |
| [W23-C, Lemma 3.2 and Theorem 3(a)-(d)](lane-W23-C-function-field-dichotomy.md) | Eligible cyclic module, fixed division ring, and scalar endomorphisms | `daad7b3a5c696f23d3363bd1ba4e850a435e7dfa` |
| [RC2-A, Lemma 4](lane-RC2-A-adaptive-recovery.md) | Difference-operator kernel-width bound | `90528885e2b592ff2592332d597a09822c03b6a7` |

## Shared boundary and integration verdict

CONDITIONAL SUFFIX THAT SURVIVES: A jointly selected datum with
`h(M/y ann(u))<q^r` gives a generating candidate. The new direct-sum
quotient also bounds the total composition lengths of all candidate
cokernels. Both are proved consumers of their stated hypotheses.

NON-CLAIMS: Bad offsets with arbitrarily large heads do not bound the
minimum over all joint choices. The cyclic examples do not refute
universal cyclicity. No universal G1--G3 endpoint, infinite compatible
fibre, ascending-chain descent, human certification, formalization, or
historical novelty is established.

REOPENING CONDITION: A construction must control the minimum residual
while changing the annihilator or retained source, or use additional
noncyclic-extension hypotheses to produce a useful lift. Keeping the
annihilator fixed gives `z_lambda ann(u)=y ann(u)` exactly, so the new
length bound alone cannot iterate to a decreasing residual. No such
replacement construction is supplied by the reviewed results.

INTEGRATION VERDICT: The scoped PASS results compose for the final
frozen note. They establish the displayed theorem, obstructions, and
sharp control while leaving the universal endpoint open.
