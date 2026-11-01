# Prescribed affine generation with a bound on the actual torsion quotient

1 November 2026. Complete written proof with separate scoped model review. This
generalizes the fixed-principal-anchor argument to an arbitrary fixed right
ideal. It retains an infinite central field and a finite integer dimension
bound on the module being generated. It does not prove unrestricted S.

All rings are associative and unital; all modules are unital right modules.
Regular means regular on both sides. Dimension is Gabriel--Rentschler
dimension. The zero module has dimension -1 in the finite bounds below.

## 1. The fixed-right-ideal theorem

**Theorem 1.** Let R be a nonzero simple right Noetherian ring containing
an infinite central field k. Let I be a right ideal containing a regular
element, and suppose Kdim(R/I) is a finite integer. Then, for every
x in R and every nonzero t in R, there exists H in R such that

    R = I + (x+Ht)R.                                      (1)

There is no dimension bound on R or on any principal quotient R/dR with
d in I. In particular, the theorem cannot be inferred merely by applying
the existing fixed-anchor theorem to an arbitrary such d.

The proof can also preserve any finite list of the source tests recalled
below. When I=R, (1) is immediate and source selection supplies the tests.
We therefore take I proper and N=Kdim(R/I)>=0.

### Inputs already established at their exact scope

Let T be the Goldie-torsion category of R. For each finite e>=0, let
F_e:T->C_e be the exact quotient by modules locally of dimension less
than e, with section G_e:C_e->T. For a Noetherian X in T of dimension
at most e,

    F_e(X) has finite length, and F_e(X)=0 iff dim X<e.     (2)

The section-unit image of the generator of a cyclic X is an epic germ:
its cyclic image under F_e is all of F_e(X).

We use the finite-test source lemma from
[direct quotient descent](direct-quotient-descent-2026-10-31.md#1-the-categorical-input-and-the-elementary-source-argument).
A test (e,V,q,z,c) consists of a finite-length V in C_e, an epic germ
q in G_e(V), an arbitrary z in G_e(V), and a regular c in R. It asks
that z+qfc be epic. For nonzero t, arbitrary x, and finitely many tests,
some f=x+Ht satisfies all of them. Once they hold at f, replacing f by
f+lambda g preserves them for every lambda in k outside a finite set,
for any fixed g in R. The same ordinary-pencil statement holds for
an arbitrary already epic germ v and any germ u.

These statements do not assume a dimension bound on R. Their proof uses
the finite length of the tested objects, the faithful torsion escape
argument, and an infinite central pencil. We do not substitute a bound on
a principal quotient for the actual finite-length hypotheses.

Finally, R/I is Goldie-torsion because I contains a regular element and
the regular set is right Ore. Thus for every f in R, some regular b
satisfies fb in I. Also tb is nonzero whenever t is nonzero.

### The two-call induction on the same quotient

For h=0,...,N+1, prove uniformly in x, nonzero t, and any finite test
list that one can choose f=x+Ht satisfying those tests and

    dim R/[I+fR] <= N-h.                                 (3)

For h=0, source selection gives the tests, while (3) follows since the
displayed module is a quotient of R/I.

Suppose the assertion is proved at h and put e=N-h>=0. Use it to choose
f=x+Ht, and put J=I+fR. If dim(R/J)<e, the same f proves the next step.
Otherwise choose regular b with fb in I.

Apply the assertion at h a second time, keeping the SAME fixed ideal I,
with offset zero, the nonzero tail tb, and the sole test

    (e, F_e(R/J), q_J, 0, 1),

where q_J is the section-unit image of 1+J. This is a legitimate test:
R/J is torsion of dimension e, its F_e-image has finite length, and q_J
is epic. The output has the form

    f_2=H_2 t b = g b,       g=H_2 t,
    Q=I+gbR,                dim(R/Q)<=e,
    q_J gb is epic.                                     (4)

The last assertion and exactness give F_e(R/(J+Q))=0. Consequently the
germ v=q_Q f is epic in the finite-length object F_e(R/Q). Put u=q_Q g.
Choose lambda in k, nonzero and outside the finitely many exceptions
for v+lambda u and for every original test at f+lambda g.

Set J_lambda=I+(f+lambda g)R. The ordered identity

    lambda g b = (f+lambda g)b - fb

and fb in I show Q is contained in J_lambda. Centrality and the
invertibility of lambda are used here: gb=(lambda gb)lambda^(-1).
Therefore R/J_lambda is a quotient of R/Q and has dimension at most e.
Its F_e-image is zero because v+lambda u is epic. By (2) its dimension
is less than e. Also

    f+lambda g = x+(H+lambda H_2)t

has the required affine source. This proves h+1. At h=N+1 the
quotient is zero, proving (1).

This induction is finite. Its bound is the dimension of R/I itself.
The principal anchor used to prove torsion supplies no dimension bound.

## 2. The finite-dimensional module theorem

**Theorem 2.** Under the same ring and central-field hypotheses, let M
be a finitely generated Goldie-torsion module with finite integer
Kdim(M). For every x in M and every nonzero t in R, there exists h in M
such that

    M=(x+ht)R.                                           (5)

**Proof.** A Noetherian module has a finite filtration by cyclic critical
factors, as proved in
[the critical reduction](cyclic-critical-reduction-2026-10-31.md#2-a-finite-filtration-by-cyclic-critical-factors).
Every factor K=R/I is torsion and has dimension at most dim(M), by
exactness of dimension. Hence I contains a regular element and Theorem 1
applies to K, with every nonzero prescribed tail.

For completeness, the extension step retains that exact tail. Suppose
C has a submodule K of this kind and the quotient induction provides
c=x+yt with C=cR+K. Choose regular b with cb=0. Theorem 1 applied to K
with tail tb gives k in K with K=(ktb)R. Then

    z=c+kt=x+(y+k)t,       zb=ktb.

Thus K is contained in zR, and c=z-kt also belongs to zR. Hence C=zR.
Induction along the finite filtration proves (5). The zero module is
immediate. No bound on the dimensions of principal cyclic presentations
of these factors is used. QED.

## 3. Consequence for a minimal counterexample

The existing combined reduction starts from a hypothetical failure of S
and produces a countable simple right Noetherian R and a cyclic critical
torsion witness K=R/J with a nonzero t such that

    J+HtR is proper for every H in R.                     (6)

If Z(R) is infinite, Theorem 1 shows that dim(K) cannot be a finite integer.
Thus the critical witness ITSELF has nonfinite ordinal dimension. This is
stronger than saying that each chosen regular principal presentation of
the witness must have nonfinite dimension.

Infinitude of the centre can be retained in the countable reduction.
Starting with an infinite-centre scalar failure, include countably many
distinct central elements, together with the failed scalar inputs, in
the seed of [countable reflection](countable-counterexample-reflection-2026-10-31.md).
Its Theorem 1 and Corollary 2 give a countable simple right Noetherian
subring S with the same scalar failure and infinite centre
Z(S)=S intersect Z(R). Perform the hereditary/critical reduction INSIDE S.
The resulting critical witness K=S/J has nonfinite dimension by Theorem 1,
and countable dimension by the reflection note's Corollary 4. Therefore

    omega <= Kdim_S(K) < omega_1.                         (7)

This construction does not claim that dimension or criticality is preserved
when restricting the original module. Reflection comes first; the new
critical witness is then chosen in S. This composition received a separate
scoped model review.

If Z(R) is finite, this proof supplies no such exclusion. The existing
field-free finite-head theorem still excludes finite-length witnesses.
Neither statement removes a structural hypothesis from terminal S.

## 4. Scope and review boundary

The new algebraic change is replacing the principal anchor by the fixed
ideal I throughout BOTH recursive calls. The old identity fdT=dC and the
prime separator r are replaced by the actual torsion equation fb in I.
The valid inclusion Q subset J_lambda remains the decisive step.

This proof imports the finite-stratum categorical facts and finite-test
source lemma at their already written scopes. It neither reproves those
inputs nor extends the induction to a limit ordinal. An independent model reviewer checked the complete frozen proof, including
the second-call tail tb, the test q_J, the actual inclusion, the module
assembly, and the witness consequence. The controller checked the same
ordered bridge. The categorical inputs retain their earlier evidence.
No Lean verification, human review or external originality claim is made.
