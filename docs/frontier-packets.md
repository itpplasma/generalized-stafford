# Frozen frontier packets

Moved verbatim from `PLAN.md` Section 4 on 12 December 2026. Task records link here for the packet definitions P-S, P-C1, P-Dω and P-G2.

**P-S (terminal).** TERMINAL CLAIM: G3. FIRST GAP C: for proper right I containing
a regular element with R/I critical and every t != 0, some H has I + HtR = R
(equivalent to G3, not a premise). FALSIFIER: R, I, t with I + HtR proper for
every H. FORBIDDEN INFERENCES: [ledger Part D](docs/idea-ledger.md#part-d-forbidden-inferences).
Equivalently, choose one rank-one element \(uv\in R\) and put \(A=vRu\) in
the quotient division ring of the coefficients. The open step is
\[
             \forall\,0\ne s\in A\quad \exists\,h\in A
                        \qquad A=sA+hsA .
\]
Simplicity gives \(AsA=A\) as a finite sum. The required two summands
prescribe the first left factor and the same right ideal \(sA\).
Alternatively fix any rank-one \(z\in R\), square-zero if the Goldie rank
exceeds one. On any right-cofinal set of regular \(v\), the exact test is
\[
                             1=vU+XzvV .
\]
A bad anchor stays bad at every regular right multiple. In a domain one
may take \(z=1\), and a bad anchor then fails for every original offset
and every nonzero tail. [Fixed-tail theorem](docs/lane-W38-T-fixed-tail.md)
For a simple right Goldie algebra with a double derivation sending one element to 1⊗1, differentiation twice gives a simultaneous certificate even at a square-zero tail. The simple three-term Ore counterexample has arbitrarily many ordinary commuting slices over its centre. A noncommutative right Goldie algebra with a double slice can never give such a counterexample. [Goldie theorem](docs/lane-W54-G-goldie-double-derivation.md) · [Ordinary slices](docs/lane-W54-F-ordinary-slices.md)

For simple right Noetherian orders the field-of-fractions criterion also works with noncentral denominators. If the algebra is finitely generated over its central field, a counterexample must lack a quotient-ring double derivation taking an integral polynomially regular coordinate to 1⊗1. Without finite generation, it must lack every such derivation whose tensor factors lie in fixed finite one-sided modules. The Weyl division ring shows that looking for this derivation alone cannot settle the universal claim. [Right Noetherian proof](docs/lane-W56-N-noetherian-denominators.md) · [Weyl obstruction](docs/lane-W56-F-reducible-fibres.md)

A relative derivative permits coefficients in a noncentral division ring. Its residual ideal at a divisor has finite-length quotient, and one can put the later corrections in that ideal without losing the first generator. Simplicity and the right Goldie conditions then suffice. A four-unit positive order admits no such coefficient choice even after passing to an arbitrary Morita equivalent ring. [Retention](docs/lane-W57-R-relative-coefficients.md) · [Obstruction](docs/lane-W57-M-division-subrings-in-corners.md)

In two Laurent directions, one coefficient can vanish at primes with every stabilizer line. In coefficient dimension at most two, two translates without a common height-one prime meet in finitely many primes. A tie between two extreme terms forces periodicity on a finite set of input primes. These facts suffice for an integral multiplier even with unbounded transverse returns. Above dimension two the same intersections can contain infinitely many primes. [Surface proof](docs/lane-W59-S-two-shifts-over-surfaces.md) · [Uniform witness lists](docs/lane-W59-K-compact-witnesses.md)

An element of quotient-matrix rank \(r\) requiring more than
\(\lfloor n/r\rfloor+1\) two-sided multiples to obtain \(1\) refutes G3,
where \(n\) is the Goldie rank of \(R\).
[Equivalence](docs/lane-W32-R-rank-one-domain.md) · [Rank bound](docs/lane-W32-F-fullness-rank.md)

One way to supply the missing generator is to construct an order A already satisfying G3 and rectangular matrices p,q with nonzero pAq contained in the target and qRp contained in the quotient of A. Opposite Laurent localizations give the identity directly for simple rank-one generalized Weyl algebras under PR-94. Taking A to be the full coefficient division ring in the transfer forces the target to be Artinian. No construction of such a positive order for every remaining target is known. [Rectangular products](docs/lane-W45-F-fractional-inputs.md)

Write \(w_d(j)\) for the fewest copies of \(d\) through which the identity
matrix of size \(j\) factors. Every ring in G3 satisfies
\(\lim_j w_d(j)/j=1\) for regular \(d\). A positive-characteristic Ore
domain has \(w_d(j)=j+2\) even though every nonzero scalar polynomial
in \(d\) is full. The domain has proper central ideals. A unital simple
right Noetherian subdomain containing \(d\) would refute G3,
and it would have to lack a finite presentation over the prime field.
Along prime matrix sizes, every unit in such a subdomain is a scalar.
[Limit and exact widths](docs/lane-W33-F-amplified-fullness.md) · [Subdomain criterion](docs/lane-W33-P-polynomial-fullness.md)

In the corank-one width-three ultraproduct, even all the powers of a single left multiplier fail at the distinguished element. A different Ore domain has a full three-term orbit and at most three prescribed columns at every matrix size, yet the scalar equation fails. Its anchor and multiplier generate a free algebra over the prime field, and every nonzero word polynomial there has amplified width at most the size plus a constant. This second domain has a proper central ideal and an infinite ascending chain of right ideals. [Orbit and column construction](docs/lane-W42-F-three-powers.md)

In the three-power example let A be the subring generated by d and the field of rational functions in h over the prime field k. The fraction division ring of any simple right Ore subdomain containing d intersects A exactly in k[d] (FA-29). In particular even hd is excluded. Every fixed complex over k[d] exact over k(d) has bounded middle homology at all sufficiently large stages. A subdomain containing d alone is still possible on these tests. [Intersection theorem](docs/lane-W43-O-ore-denominators.md) · [Comparison of the two systems](docs/lane-W43-E-kernel-lifting.md)

For the same example, allow arbitrary central rational functions and every element of the division algebra over the divisor-independent stage coordinates. In the algebra they generate with d, even ordinary fullness of d fails. The fraction ring of any simple right Ore subdomain T containing d meets the word algebra over the companion coordinates exactly in Z(T)[d], where Z(T) is its centre. Every unit of T is central. An eligible T must have fixed matrix witnesses whose coordinates recover all n² independent divisor coordinates (FA-31, FA-32). [Generic divisor](docs/lane-W44-C-generic-anchor-witnesses.md) · [Fraction intersection and units](docs/lane-W44-O-divisor-independent-fractions.md)

In both generic-divisor candidates, write C for the centralizer of d in a prospective fraction ring F, with centre Z. For every b outside C, the map from C⊗_Z C to F/C sending a⊗c to abc+C is injective. Along prime sizes d acts trivially on every commutative field that its conjugation preserves (FA-33). Moreover, in every integral fullness identity for d some coefficient has reduced norm transcendental over the joint field of the divisor and companion coordinates, even without degree bounds (FA-34). [Spectral obstruction](docs/lane-W46-C-generic-centralizer.md) · [Auxiliary norm](docs/lane-W46-H-auxiliary-coordinates.md)

The obstruction also applies to adjoining common multiples while keeping the fixed cyclic matrix and both projector families. On one fibre every common multiple has rank at most k+1 in size 2k+1, where k is the block size. A simple right Noetherian domain supplies a common multiple of rank greater than three quarters of the size in every representation containing its finite witnesses (FA-30). [Projector theorem](docs/lane-W43-G-projector-intersections.md)

A separate construction makes a width-three domain simple by forcing the translates of every nonzero coefficient to generate the unit ideal. Infinitely many independent coefficient variables give a strict ascending chain of right ideals. In the right Noetherian case, a scalar-twisted locally finite group of degrees with coefficients finite over a preserved commutative domain instead gives G3 for domains.
[Simple Ore construction](docs/lane-W37-D-simple-ore-domain.md) · [Locally finite degrees](docs/lane-W37-L-locally-finite-degrees.md)

A repair retaining a cofinal width-two obstruction detected by independent
projector blocks of uniformly bounded size still has a positive asymptotic
width gap, even if the displayed ascending
chain is removed. A detector of the displayed rank/Chern form in an admissible ring must have
rank defect divided by matrix size tending to zero and detecting degree
divided by rank defect tending to infinity (FA-27). For the locally finite
positive theorem, retaining its scalar multiplier algebra at singular tails
is false, even in a matrix ring where an explicit unrestricted multiplier
succeeds (DI-59). [Geometric restriction](docs/lane-W38-F-rank-concentration.md) · [Scalar-source obstruction](docs/lane-W38-S-singular-multipliers.md)

The scalar restriction is repaired under a different structural input by PR-88.
A finite central stage turns amplified fullness into local surjections in a
prescribed multiplier family; Baidya's theorem selects one global member.
This handles all nonzero tail ranks when the stage and support hypotheses
hold. The concurrent PR-86 constant-separation theorem retains its own
scope without those support assumptions. Neither is claimed to subsume
the other. In the circle grading, PR-88 applies below the minimum constant
rank, with support dimension zero. No such finite central stage can contain
both generators of the first rational Weyl algebra (DI-61).
[Finite central selection](docs/lane-W40-L-singular-selection.md)

The two restrictions on a candidate subdomain, central units and no
finite presentation, occur together in a simple right Noetherian
domain where G3 holds. In this example every unit is a prime-field
scalar, and the successful multipliers at \(d=s_0^2,\ a=1,\ B=0\)
must leave even the commutative degree zero ring.
[Example and certificates](docs/lane-W35-U-central-units.md)

If a simple right Noetherian subdomain contains the width-three
element \(d\), every noncentral member of its fraction-ring
centralizer passes both conjugation tests. In a commutative skew
Laurent fraction field this excludes even a noncentral conjugate of
a homogeneous element anywhere in that centralizer. A mixed Laurent
polynomial candidate must have a nonzero noncentral constant coefficient. Even with such a coefficient, a single additional nonzero shift term is excluded for every nonconstant prime-field rational function of the divisor, and for all conjugates. [Translated centralizer obstruction](docs/lane-W55-F-centralizer-translates.md)
[Division-ring tests (1)–(4)](docs/lane-W36-Q-division-specializations.md)

Taking a simple right Noetherian quotient of this ultraproduct cannot
give the counterexample. Every right Noetherian quotient of a
nonprincipal ultraproduct over the positive integers is semiperfect.
Consequently every simple right Noetherian quotient is simple
Artinian, where a regular element is invertible.
[Quotient theorem](docs/lane-W33-Q-simple-quotients.md)

For rings with a nontrivial idempotent and for two-sided matrix orders
of size at least two, each failure requires the common simple types of
R/I and R/tR to have infinite total smaller multiplicity (PR-75).
This may come from infinitely many distinct types or a type of infinite
multiplicity on both sides. The Frobenius covering domain cannot supply the
required simple right Noetherian subring at either proposed tail (BD-23).
For division-coefficient crossed products, PR-78–80 give one source
without counting simple quotients. A general critical quotient need not
come from any such presentation. In the Nagata quotient at \(x\), with
\(d=t=x,\ f=0,\ H=z_1^m\), the minimum \(x\)-order of a right factor
is \(m-1\) for every \(m\ge1\) (DI-56).
[Right factor theorem](docs/lane-W31-I-right-factor-windows.md)

**P-C1 (finite centre).** General first gap: G on 1-critical cyclic subquotients of
R/dR with zero socle and infinite heads (CF-26). The finite-centre test ring R_P satisfies the affine identity
for every operator, tail and offset (PR-71). The proof chooses one polynomial
in each of two commutative coefficient subrings, with a degree bound in the
first independent of the second. All R_P anchors are controls.
[All-operator theorem](docs/lane-W27-R-mixed-ends.md)
The shifted-block trace domain of centre F_p also satisfies the identity at
every operator, including the omega-critical quotient at z−1 (PR-77).
[All-operator proof](docs/lane-W30-F-trace-operators.md)
Tails of Goldie rank at least two are settled in the one-dimensional
finite-centre cell (UM-13). Equivalently, C(N, t) says that N is
cyclic over the idealizer P_t of tR, over which N is always 2-generated and
locally cyclic (EQ-13). The endomorphism-free regime is the one with
quotient-category endomorphism ring D_N = End_Q(N) finite (SJ-24, CF-55); there
the first gap is C at cyclic 1-critical twin-rigid modules (every Hom(xR, N) is
Z(R)), with calibration testbed FA-20, where C holds.

**P-Dω (transfinite, infinite centre).** First gap: colon transversality with the
corrected quantifier (DI-27): for gamma-critical R/I and every source with residual
e >= 0, a good second source whose induced top-stratum endomorphism has small
cokernel for infinitely many lambda. Dynamic cancellation alone does not
retain the old bilateral closure, even in a 2-critical module (DI-43,
[exact cycle](docs/lane-L2d-dynamic-merge.md)); a successful third correction
exists in the same fibre. In the Nagata ring T the prescribed identity now holds
at every nonzero operator, including all shifts x+gamma and all mixed
operators (PR-64). The quotient T/xT is omega-critical (FA-15), and a
positive-order operator in x alone with unit leading coefficient has
quotient dimension at least omega (FA-18). Derivatives of rational
polynomial multipliers reduce the degree in the second operator away from
finitely many blocks fixed by d. Their heights bound the residual uniformly
for both calls of the finite descent. The open step beyond T is to obtain
such a starting bound at an arbitrary critical quotient of limit dimension.
[Differential jets, §§3–5](docs/lane-W25-T-differential-jets.md)

There are also simple trace domains of dimension at least omega+1 in
characteristic zero and in characteristic p. A trace nonzero at 1 excludes
the Weyl, Euler and Fuchs window presentations. Prescribed generation
holds in both domains, for every operator (PR-76, PR-77).
[Construction and trace](docs/lane-W30-T-shifted-blocks.md)

Tails of Goldie rank >= k are settled below omega·k (UM-13). At a rank-one tail a failure of C at an
omega-critical module forces every nonzero submodule to have zero radical, and
the exact missing statement is a submodule fixed before the source (DI-52).

**P-G2 (unmarked).** G2 is equivalent to cyclicity of R/dR ⊕ R/J for
regular d and critical R/J with dR contained in J (UM-3). In this reduction one
may restrict to Kdim(R/J) >= 1, or >= omega when the centre is infinite. The
O1/O2 thresholds in UM-12 concern the weaker G2' assertion that torsion modules
are **two-generated**; they do not settle the lower-dimensional cyclicity gaps
of G2. Existing positive producers and the Goldie-rank bounds UM-13 keep their
stated hypotheses.

The universal [counterexample normal form](docs/lane-RC6-B-universal-cyclicity.md)
(UM-17) gives a distinct direct route. If G2 fails over a fixed R, there is a
noncyclic finite Goldie-torsion M of least counterexample dimension delta >= 1
such that M/L is cyclic for every nonzero submodule L, rad M = Soc M = 0, and
mu(M^r) = 2 for every positive integer r. This uses the ordinal cyclic
dimension-drop lemma, without a condition on the centre, finite dimension,
domain hypothesis or left Noetherianity. Independent proof and reader audit
RC6-RB passed at 6b9a270e7d54c0a496823e57b254fcd00e998d53. **First gap:** exclude
this normal form or extract an actual cyclic generator from it. Bounded
generator counts, asymptotic rank zero and unrelated epimorphisms R^2 -> M^r
do not supply that extraction.

The endomorphism-dimension shortcut is now excluded by the universal
[endomorphism theorem](docs/lane-RC6-D-endomorphism-dimension.md) (UM-18).
For every nonzero Goldie-torsion M over a simple right Goldie ring, no finitely
generated left End_R(M)-submodule is essential; in particular that left
uniform dimension is infinite. The injections End_R(M)^r -> M^2 from UM-17
cannot contradict a finite dimension on that side. Independent proof and
reader audit RC6-RD passed at ad9106d679f6a5f90769fcbe0429e612cdc1d8f9.
