# Independent geometric audit and central-line cancellation

31 October 2026. Audited source baseline: `282566d12e83685b9791113a4a36c84242ad6c4e`.

This note independently checks the new elementary geometric branch and adds a
short cancellation theorem for one **central** stabilizing line. It also removes
unnecessary hypotheses from induced-line rigidity and records an exact
noncommutative-coefficient counterexample. It does not certify the unrestricted
Stafford producer, arbitrary-prime TA, the broader relative cancellation theorem,
or any Lean correspondence. A second mathematical reading by an agent is not
independent human review or a priority determination.

## 1. What was checked

The following arguments were reread with right modules and factor order fixed.

| Source | Independently checked implication | Scope retained |
| --- | --- | --- |
| [Primitive polynomial compression](primitive-polynomial-compression-2026-10-31.md) | The finite-support representation of `R/dR`, exponent-separated cyclic column, Dixmier descent, and coefficient packing | Commutative Q-algebra coefficients; primitive polynomials, not arbitrary operators |
| [Commutator completion](commutator-completion-2026-10-31.md) | `sum b_i u_i=1`, all three shears and inverses, and order at most four | Central rows with one free stabilizing line; arbitrary characteristic |
| [One-shot induced splitting](one-shot-induced-bundle-splitting-2026-10-31.md) | Both polynomial frame identities, Kronecker substitution, the free-target splitting, polynomial ideal anchor, and two-generator packing | Induced constant-rank projectives; arbitrary commutative Q-algebras |
| [Two Bott generators](two-bott-generators-2026-10-31.md) | `d B_0+p^2 d^3=0`, membership of `d^3`, common annihilator `d^7`, and stride-14 packing | Same Bott ideal; generator order at most 46, not minimality |
| [Classical-limit boundary](semiclassical-frame-boundary-2026-10-31.md) | Augmentation at h=0 and positive-metric leading-symbol obstruction | Finite differential matrices regular at h=0, respectively formal differential adjoints |

No unsupported implication was found in these displayed derivations. In
particular the field proof of polynomial compression really does use a
semisimple module: for a root alpha of multiplicity m, the m copies of the
simple polynomial module are identified by a confluent Vandermonde matrix with
constant nonzero determinant. This is not an assumption that arbitrary
holonomic modules are semisimple. The coefficient descent uses a simple quotient
of a finitely generated module, and the uncountable-field version of Dixmier's
lemma forces the central coefficient algebra to act by a character.

The one-shot frame identity `P Phi=d e` remains valid over nonreduced bases:
it is checked after locally writing the central idempotent as `e=u v`, `vu=1`.
No determinant of a noncommutative matrix is taken. In the ideal-packing step,
the annihilator is multiplied on the RIGHT and divisibility is by `d^L` on the
LEFT, exactly as required for a quotient by the right ideal `d^L R`.

The root execution subsequently installed the missing SymPy dependency and
reported successful replay of the existing geometric verifiers and the 1,052
full-Ore assertions. This independent reading checks the written arguments;
the root execution owns the symbolic-run record. Neither kind of check is a
substitute for a universal proof or independent human review.

## 2. A stronger independent theorem: cancel one central line

Let C be a nonzero commutative Q-algebra and let

    R=A_1(C)=C<t,p>/(pt-tp-1).

Let E be a finitely generated projective C-module of constant rank r>=2.
Write `E_R=E tensor_C R`. A vector `(a,c)` in `E direct_sum C` is unimodular
if there are `phi_0 in E*` and `b in C` with

    phi_0(a)+bc=1.                                          (2.1)

**Central correction theorem.** For every such `(a,c)` there are
`u' in E_R` and `ell:E_R -> R` such that

    ell(a+u' c)=1.                                          (2.2)

They are obtained by the finite polynomial-frame and differential formulas
below. In particular an automorphism of `E_R direct_sum R`, expressed as three
invertible module shears, sends `(a,c)` to `(0,1)`.

**Cancellation consequence.** If E and F are finite projective C-modules of
constant rank at least two and

    E direct_sum C ~= F direct_sum C

over C, then

    E_R ~= F_R.                                             (2.3)

This extends the separate order-four stably-free central-row result to arbitrary
induced E and F. The proof uses only primitive-polynomial compression and
commutative generic frames. It does not use general coefficient cancellation,
rank preservation, Ore localization at arbitrary operators, or the filtered
Stafford theorem. No order-four bound is claimed for (2.2)-(2.3).

### 2.1. A primitive polynomial frame containing a prescribed affine column

Represent `E=e C^N`, with central idempotent e, and choose a finite generating
list `e_1,...,e_s` of E. In a commutative polynomial ring over C introduce
independent variables `z_j` and set

    v=a+c sum_j e_j z_j.

Choose r-1 additional generic columns of E and denote the resulting N-by-r
matrix by

    P=[v,w,P_3,...,P_r].

Introduce a generic r-by-N matrix W, and set

    A=W P,       d=det(A),       Phi=adj(A) W e.              (2.4)

As in the one-shot splitting proof, commutative adjugate identities and a local
frame for E give

    Phi P=d I_r,       P Phi=d e.                            (2.5)

The polynomial d is primitive over C. Indeed, over any coefficient residue
field, if c vanishes then (2.1) makes a nonzero, and if c does not vanish then
the generic vector v is nonzero and can be assigned any desired value. In
either case one can choose the remaining columns and W so that P is a basis
and `W P=I_r`. Thus the specialization of d is not the zero polynomial at any
maximal coefficient ideal. Its coefficients therefore generate C.

Make a Kronecker substitution of all these variables into distinct sufficiently
separated powers of t. Choose the separation from the finitely many exponents
of d so that no two of its monomials coalesce. The coefficient ideal of d is
unchanged. We now have polynomial matrices over C[t], still satisfying (2.5),
with

    v=a+c u(t),       w in E tensor_C C[t],

and d(t) primitive. Let `D>=max(1,degree(d))` and let phi_1,phi_2 be the first
two rows of Phi restricted to E. In particular

    phi_1(v)=d,   phi_1(w)=0,
    phi_2(v)=0,   phi_2(w)=d.                               (2.6)

### 2.2. One opposite polynomial certificate finishes the correction

Primitive polynomial compression and the adjoint `t->t`, `p->-p` give U,V in R
with

    U d+V d p^D=1.                                         (2.7)

The sign `(-1)^D` from taking the adjoint is absorbed into V. Define

    v'=v+w p^D c=a+(u+w p^D)c,
    beta=U c phi_1+V phi_2.                                (2.8)

Here functionals are multiplied on the LEFT by operators, and vectors on the
RIGHT. Using (2.6), centrality of c, and then (2.7),

    beta(v')=U c d+V d p^D c=c.                             (2.9)

Put

    Z=-b+phi_0(u)+phi_0(w)p^D,
    ell=phi_0-Z beta.                                      (2.10)

Equation (2.1) gives `phi_0(v')=1+cZ`. Since c commutes with every operator,

    ell(v')=1+cZ-Zc=1.                                    (2.11)

This proves (2.2), with `u'=u+w p^D`. Every factor in this calculation has a
specified multiplication side. The use of a central c is substantive.

### 2.3. Actual inverse maps and cancellation

On `E_R direct_sum R` use the shears

    T_1(x,z)=(x+u'z,z),
    T_2(x,z)=(x,z+(1-c)ell(x)),
    T_3(x,z)=(x-v'z,z).                                    (2.12)

Their inverses change the displayed plus/minus sign. Successively they send

    (a,c) -> (v',c) -> (v',1) -> (0,1).

Given a central isomorphism `E+C -> F+C`, the image of the last coordinate
vector is a central unimodular `(a,c)` in `F+C`. Apply (2.12) on its target
and take the quotient by the last free line. The induced quotient map is the
isomorphism (2.3), with its inverse obtained from the inverse central
isomorphism and inverse shears.

The entire certificate survives every homomorphism of commutative coefficient
rings after its finite frame and scalar witnesses have been chosen. It is a
finite construction, with an effective certificate-search interpretation when
coefficient equality and the required finite polynomial computations are
effective. It is not a practical complexity theorem or a uniform small-order
algorithm.

**Iteration boundary.** From `E+C^m ~= F+C^m` this argument by itself cancels
one line. The resulting isomorphism is operator-valued, so its next column need
not lie in a central module. It cannot simply be fed into the same theorem.
Cancellation of arbitrary many lines at rank at least two still requires the
broader cancellation argument or another proof. This boundary prevents the
short proof from silently claiming that it independently establishes all stable
bundle equivalences.

The constant-rank restriction in this section is only notational. If the fibre
ranks of E and F are everywhere at least two, the finitely many rank loci of
these finite projectives are open and closed. Decompose C by their central
idempotents, apply the theorem on each factor, and combine the finitely many
certificates. Thus (2.3) also holds with varying fibre ranks at least two.

## 3. Induced line bundles are rigid over every commutative base

The integrality and characteristic-zero restrictions on the line-rigidity
statement in the one-shot note can be removed.

**Theorem.** Let C be any commutative unital ring, let `R=A_n(C)` for n>=1
be the usual algebra given by Weyl generators and relations, and let L,M be
invertible C-modules. Then

    L tensor_C R ~= M tensor_C R   iff   L ~= M.             (3.1)

The statement includes singular, nonreduced, disconnected and
positive-characteristic bases.

**Units lemma.** In PBW normal form, an element of `A_n(C)` is a unit exactly
when its constant coefficient is a unit of C and all its positive-degree
coefficients are nilpotent in C.

To prove necessity, reduce an inverse identity at every prime ideal of C and
then pass to the residue field. The Bernstein symbol algebra of the resulting
Weyl algebra is a polynomial domain, so degrees add and every unit is a
nonzero scalar. Thus all positive-degree coefficients lie in every prime of C,
and the constant coefficient lies in no maximal ideal. For sufficiency, the
finitely many nilpotent positive-degree coefficients generate a nilpotent
central ideal J. Write the operator as `a_0(1+q)` with `q in J A_n(C)`.
A finite geometric series is its inverse. No nilpotence bound on the whole
nilradical is needed.

Now trivialize L and M over a common finite principal cover of Spec C. An
operator isomorphism is locally multiplication on the left by a Weyl unit.
Its PBW constant coefficient is a unit by the lemma. These constant terms
obey the ordinary transition identities because all transition coefficients
are central and independent of the Weyl variables. They therefore glue to an
ordinary C-linear isomorphism L->M. Conversely an ordinary isomorphism extends
to R, proving (3.1).

Equivalently, one can take the PBW constant-coefficient part of the original
operator map globally; its localization at every point is invertible. This
coefficient projection is NOT a ring homomorphism on the Weyl algebra. The
proof only uses its compatibility with multiplication by central transition
functions. It does not evaluate both Weyl generators at zero.

This is a rank-one rigidity assertion for **induced ordinary lines**. It does
not classify arbitrary projective operator ideals and is consistent with both
the nonfree stably free ideal and the Bott rank-one operator ideal.

## 4. A finite-matrix consequence in positive characteristic

The central-row order-four theorem itself works over every commutative ring.
It therefore has the following exact commutative consequence, separate from
the characteristic-zero polynomial-compression theorem.

Suppose an integer m>=2 satisfies `m*1_C=0`, and P is a finite projective
C-module of constant rank r>=2 with

    P direct_sum C ~= C^(r+1).

Then

    P^(direct_sum m) ~= C^(rm).                             (4.1)

Indeed, on the free C-module `V=C[t]/(t^m)` let T be multiplication by t and
D be formal differentiation. Differentiation is well defined because m=0 in
C, and the product rule gives `DT-TD=I_m`. Hence there is an algebra map

    A_1(C) -> End_C(V)=M_m(C),       t->T, p->D.

Apply it entrywise to the universal central-row completion and its inverse.
The original unimodular row becomes a block row with entries `a_i I_m`; its
kernel is precisely the direct sum of m copies of P. The completed block
matrix gives the actual free basis and inverse in (4.1). The construction is
over C and requires no algebraic closure. When `char(C)=p` is prime, m=p is
available.

This is a finite-matrix shadow of the elementary central-row identity. It is
not stable range two for the whole positive-characteristic Weyl algebra and
does not cancel arbitrarily many initial stabilizing lines. Its historical
novelty has not been assessed.

## 5. Exact boundary for noncommutative coefficients

The primitive-polynomial cyclic-column theorem cannot be generalized by merely
requiring its coefficients to generate a right ideal in a noncommutative
coefficient ring.

Let `C=M_2(Q)`, let `R=A_1(C)=M_2(A_1(Q))`, and put

    d=e_11+t e_21.

The two coefficients generate C as a RIGHT ideal:

    e_11 C+e_21 C=C.

But `d e_22=0`, so d is not regular. More precisely the invertible matrix

    L=[[1,0],[-t,1]]

satisfies `L d=e_11`. Consequently

    R/dR ~= R/e_11 R ~= e_22 R.

Three copies of this quotient cannot be cyclic. If there were a surjection
`R -> (e_22 R)^3`, multiply the modules by the idempotent e_22 on the right.
The exact matrix-corner functor would give a surjection

    A_1(Q)^2 -> A_1(Q)^3,

impossible after tensoring with the Weyl quotient division ring. Thus the
cyclic-column conclusion fails already at r=3, despite right-unimodular
coefficient content.

Using two-sided content alone fails even for a constant polynomial:
`d=e_11` is full in `M_2(Q)`, but

    dR+p^D dR=dR != R,

because d commutes with p. No scalar certificate can exist there.

A valid limited extension is ordinary base change: a certificate over a
commutative Q-algebra B can be mapped into `A_1(C)` along any unital map
`B->C`, even if its image is not central in C. The particular coefficient
image remains commutative and commutes with the Weyl variables, so every
finite displayed identity survives. This does not provide certificates for
arbitrary noncommuting coefficient lists.

### 5.1. A valid constructive matrix and Azumaya extension

There is a useful exact substitute for the false content condition above.
Let B be an Azumaya algebra of constant degree s>=1 over a nonzero commutative Q-algebra C,
let `R=A_1(B)`, and let `b(t) in B[t]`. Set

    q(t)=Nrd(b(t)) in C[t].

The following conditions are equivalent:

1. q is primitive over C.
2. Every finite direct power of `R/bR` is a cyclic right R-module.
3. The single direct power `(R/bR)^(s+1)` is cyclic.

In the forward direction the generator is explicit: for every r>=1 and every
`D>=max(1,degree(q))`, use

    (1,p^D,...,p^((r-1)D))^T modulo bR^r.                  (5.1)

Moreover there are U,V in R with

    1=bU+p^D bV.                                           (5.2)

To prove this, the reduced adjugate h of b satisfies

    bh=hb=q.

For a matrix algebra this is the ordinary polynomial adjugate identity. In
the Azumaya case it follows from the reduced characteristic polynomial and
Cayley-Hamilton; equivalently the ordinary adjugates in splitting charts
descend, since the adjugate is conjugation-equivariant. Apply the scalar
primitive-polynomial theorem over C and extend its finite identities to R.
It gives (5.1) modulo qR; since `qR is contained in bR`, the same column
generates the quotient modulo bR. If its scalar certificate is
`1=qA+p^D qB`, then

    U=hA,       V=hB

prove (5.2) in the required order. No noncommutative determinant is substituted
for the ordinary reduced-norm construction.

Conversely, if q is not primitive, reduce at a maximal coefficient ideal
containing all its coefficients and extend the residue field to split the
Azumaya algebra. One obtains `M_s(K)` and a polynomial matrix b with zero
determinant. Over K(t), b has rank k<s. The same rank is k over the Weyl
quotient division ring Q: its row and column reductions over K(t) remain
invertible over Q. After localization to `M_s(Q)`, the quotient by b has
normalized module rank `(s-k)/s>0`. Its `(s+1)`-fold direct sum therefore has
rank greater than one and cannot be a quotient of the free rank-one
`M_s(Q)` module. A cyclic-module surjection would survive both base change
and localization, a contradiction. This proves the equivalence. The test
exponent s+1 is sharp as a universal assertion: in `B=M_s(Q)`, take the
constant polynomial `b=diag(1,...,1,0)`. Its norm is zero but `R/bR=e_ss R`,
whose s-fold direct sum is isomorphic to R and hence cyclic.

**Quantitative refinement.** Write `M=R/bR` and `M^r=M^(direct_sum r)`, and let
`mu_R` denote the least number of right-module generators, with `mu_R(0)=0`.
If some split coefficient
fibre of b has corank delta>=1 over its rational function field, then for
every r>=1,

    mu_R(M^r) >= ceil(r*delta/s).                           (5.3)

Indeed, an m-generator surjection `R^m -> M^r` remains surjective after that
coefficient base change and Weyl localization. The source has normalized rank
m and the target has normalized rank `r*delta/s`. Hence `ms>=r*delta`, which
is exactly (5.3). This rank obstruction is not claimed sufficient at the
capacity boundary; the localized rank does not detect every torsion obstruction.

It follows that q is primitive **if and only if** the sequence of generator
counts `mu_R(M^r)`, r>=1, is bounded. In the primitive case every count is at
most one. In the nonprimitive case a bad fibre has delta>=1, so the counts
grow at least as fast as `ceil(r/s)`; they are at most r because M is cyclic.
Thus the alternative is bounded generation versus linear growth, with no
Noetherianity or reducedness assumption on C.

For every prescribed integer m>=1 there is also the exact finite test

    q primitive  iff  mu_R(M^(ms+1)) <= m.                  (5.4)

The forward direction follows from cyclicity. If q is not primitive, (5.3)
at r=ms+1 gives a lower bound m+1, proving the reverse direction. The
threshold ms+1 is sharp uniformly: for the same constant diagonal example
above, the norm is zero while

    M^(ms) ~= R^m,        mu_R(M^(ms))=m.

The equality of generator counts follows after localization, or directly
from matrix-module length; fewer than m generators cannot generate R^m.

For `B=M_s(C)` and a matrix polynomial of degree at most d, one may take
`D=max(1,sd)`. This is a transparent bound on the SOURCE order, not an
optimality or cofactor-complexity assertion. It applies to noncommuting matrix
coefficients precisely through their commutative polynomial determinant.
For varying Azumaya degree, decompose C by its finitely many open-and-closed
degree loci and apply the theorem with that component's degree s_i and reduced
norm q_i. Generator counts over this finite product are the maximum of the
component counts. Consequently boundedness is equivalent to primitivity of
every q_i. The finite test (5.4) applies componentwise with exponent ms_i+1;
the common exponent `m*max_i(s_i)+1` is sufficient if one wants a single test
for the product. No single constant degree is silently assigned to a varying
Azumaya algebra. The theorem concerns polynomial anchors; it does not replace
the general Azumaya operator-localization producer.

## 6. Why this is the compact geometric branch

The independent chain is now

    polynomial-supported cyclicity
      -> primitive coefficient compression
      -> one-shot induced-bundle splitting and rank-one realization
      -> central unimodular-vector correction
      -> cancellation of one central line.

The three-shear central-row theorem is an even shorter separate branch, with
an absolute order-four bound and an integral universal formula. It supplies
the sphere frames and the positive-characteristic matrix specialization. The
line-rigidity theorem and classical-limit obstruction describe information
that these transformations cannot discard.

These statements give concrete geometric content without importing the
unrestricted local-TA frontier. They do not establish a new gauge-field
solution, full rank-one ideal classification, optimal order bounds, or an
8-10/10 significance claim. The two-generator Bott construction remains a
particularly useful finite certificate because it retains a nonzero higher
topological class after reducing operator rank.

The reduced-norm test adds an independent constructive Azumaya branch:
primitive norm is exactly what makes every finite direct power of the
polynomial principal quotient cyclic, and the derivative-power source is
explicit. Mere right or two-sided coefficient content does not have this
property.

## 7. Primary literature checked and attribution

Bellamy, *Module structure of Weyl algebras*, JLMS (2026),
https://doi.org/10.1112/jlms.70373, Sections 2-3, gives the classical
Stafford stable-range and cancellation lineage and the distinction between
simple Noetherian rings and Weyl algebras. The elementary field input here is
standard finite-support D-module/cyclic-vector mathematics, not a newly
discovered theorem about Weyl algebras.

Quadrat--Robertz, *Computation of bases of free modules over the Weyl
algebras*, J. Symbolic Computation 42 (2007), 1113-1141, author abstract:
https://who.rocq.inria.fr/Alban.Quadrat/OreModules/bases.html, explicitly treats
constructive bases of stably free modules over characteristic-zero-field Weyl
algebras and relates the result to stable range. This is direct prior art for
constructive row reduction. The author abstract does not establish priority
of our arbitrary-base central-line formulation, and its absence there is not
evidence of novelty.

Stafford, *Stably free, projective right ideals*, Compositio Math. 54 (1985),
63-78, https://www.numdam.org/item/CM_1985__54_1_63_0/, is a direct precedent
for the necessary rank-one boundary. General stable freeness and
nontrivial rank-one ideals are classical phenomena.

The matrix adjugate/Cayley-Hamilton input to Section 5.1 is classical over
arbitrary commutative rings; see Stacks Project, Lemma 10.16.1, Tag 00DX,
https://stacks.math.columbia.edu/tag/00DX. The Azumaya use is its ordinary
reduced-characteristic-polynomial descent through matrix splitting charts.

Every new implication in Sections 2-5 has a proof above. The literature
comparisons identify provenance and limits; they do not replace those proofs
or close the expert historical-review gate.

A separate core-audit agent reread the central-line correction, arbitrary-base
line rigidity and reduced-norm characterization, and confirmed their factor
orders and quantifiers, including nonreduced coefficients. This is recorded
as model cross-review, not independent human or formal verification.
