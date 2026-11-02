# L4b: the anchor w - 1 in R_P is exactly 1-critical

1 November 2026. Task `L4b-RP-integral`, mode **FALSIFY**. Candidate based on
`8c9e15921c85b9fb0a9cd846a5369d51fd2cce67`. Written proof; separate independent proof-audits PASS for the coefficient
lemmas and module argument (frozen SHA256 `5cf45d7d...512ede0a`), and for
the fixed-field/PID replacement (`0bc3b672...fbfb32`). This proves a reusable structural lemma about
the audited class-N testbed. It does **not** prove or refute FS or S.

## 1. Statement and conventions

Use the audited ring of [lane L4, Section 2](lane-L4-rp-candidate.md#2-the-candidate-r_p-class-n).
Fix a prime p and a hyperbolic matrix P in GL_2(Z), with no eigenvalue a root
of unity. In particular the designated matrix is

    P = [[2,1],[1,1]].

Write

    K = F_p(mu1,mu2),
    C = K[u1^+/-1,u2^+/-1],
    theta(mu_i) = mu_i,       theta(u_i) = mu_i u_i,
    T = C[z^+/-1;theta],      z c = theta(c) z,
    alpha(mu^m) = mu^(Pm),    alpha(u^x) = u^(Px),
    alpha(z) = z,
    R = T[w^+/-1;alpha],      w t = alpha(t) w.

Here mu1, mu2 are algebraically independent, as are u1, u2 over K; P acts
on column exponents. The automorphisms alpha and theta commute on C. The
previous audit proves that T and R are simple, bilateral Noetherian domains.
The argument below uses the displayed presentations and right Noetherianity
of T; it does not infer a new ring presentation from simplicity.

Let X be the right R-module with underlying right T-module T_T and

    t . w = alpha^-1(t).

Thus X is the quotient R/(w-1)R, by the audited Laurent telescoping map.
Its R-submodules are exactly the right ideals J of T with alpha(J) = J.

**Theorem 1.** Every nonzero alpha-stable right ideal J of T has T/J of
finite length as a right T-module. Consequently X is a noetherian
1-critical right R-module, and

    Kdim_R(R/(w-1)R) = 1.

This includes ideals with J intersect C = 0. Neither that contraction nor
any leading-coefficient ideal is assumed theta-stable.

## 2. The two coefficient-ring facts

**Lemma 2.1 (no alpha-invariant divisor).** Every nonzero alpha-stable ideal
I of C has C/I finite-dimensional over K.

Proof. C is a two-dimensional Laurent polynomial UFD over K. Suppose I is
proper. Its finitely many minimal primes have positive height, and alpha
permutes them. If any have height one, let g be the product of irreducible
generators for all its height-one minimal primes, each taken once. Then
alpha(g) = e g for a unit e of C. A unit is a nonzero K-scalar times a
Laurent u-monomial. Accordingly the Newton polytope N of g in its u-exponents
satisfies

    P N = N + v

for some integer vector v. Hence the bounded difference polytope N-N is
P-invariant. Its finitely many vertices are permuted by P. A nonzero vertex
would therefore be a nonzero vector fixed by a positive power of P,
contrary to the eigenvalue hypothesis. Thus N-N = {0}, N is a point, and
g is a unit. This contradicts the existence of a height-one minimal prime.

All minimal primes of I therefore have height two. C/I is a zero-dimensional
finitely generated K-algebra, so it is Artinian with residue fields finite
over K, and is finite-dimensional over K. The case I=C gives the zero
quotient. QED.

The coefficient action on K does not affect Newton supports: alpha sends
each nonzero K-coefficient to a nonzero K-coefficient, and sends u-exponents
by the invertible matrix P.

**Lemma 2.2 (theta simplicity and infinite point orbits).** C has no nonzero
proper theta-stable ideal. Every maximal ideal of C has an infinite theta
orbit.

Proof. In a nonzero theta-stable ideal choose a nonzero Laurent polynomial
f with the least number of monomials. The distinct u-monomials u^x have
distinct theta eigenvalues mu^x in K. If f has at least two terms, subtract
mu^x0 f from theta(f), for an exponent x0 of f. This is nonzero and has
strictly fewer terms. Thus f is a monomial and is a unit.

For the second assertion, if theta^n(m)=m for a maximal ideal m and a
nonzero integer n, theta^n induces a K-automorphism of the finite extension
L=C/m. The group Aut_K(L) is finite, including when L/K is inseparable.
Some positive power r of this automorphism is the identity. The nonzero
image of u1 would then satisfy

    u1_bar = mu1^(nr) u1_bar,

which is impossible. QED.

## 3. Two finite-length lemmas for T

**Lemma 3.1.** If a right T-module V is finitely generated as a right
C-module, then V has finite T-length, at most dim_F(V tensor_C F), where
F is Frac(C).

Proof. The C-torsion submodule U of V is T-stable, since conjugation by
z is the automorphism theta of C. It is finite over C. If U is nonzero,
its C-annihilator is a nonzero proper ideal, and the invertible z-action
makes this ideal theta-stable. Lemma 2.2 excludes this. Thus V is
C-torsionfree. The same argument applies to every T-subquotient of V:
these remain finite over C, since C is Noetherian. Every nonzero such
subquotient therefore has positive F-rank. Ranks add in exact sequences,
so every strict submodule chain has length at most rank_F(V). QED.

**Lemma 3.2.** If L is a finite-length right C-module, then the induced
right T-module L tensor_C T has finite T-length.

Proof. T is free as a left C-module, so induction preserves a composition
series of L. It suffices to prove that

    (C/m) tensor_C T

is simple for each maximal ideal m of C. Its underlying right C-module
is the direct sum of the z-degree summands. Their annihilators are the
distinct maximal ideals theta^-i(m), i in Z, by Lemma 2.2. A nonzero vector
has finitely many nonzero z-components. The Chinese remainder theorem
supplies an element of C that retains one chosen component and kills the
others. A further element of C rescales that nonzero component to its
standard generator, since C/m is a field and C maps onto it. Right
multiplication by a power of z now obtains the degree-zero generator.
Hence the original nonzero vector generates the induced module. QED.

## 4. Fixed field and the localized ideal classification

For Sections 4--6 fix a nonzero alpha-stable right ideal J of T, put
M=T/J, and write e=1+J.

Let F=Frac(C)=F_p(mu1,mu2,u1,u2). Then F^alpha=F_p.

Indeed, put A0=F_p[mu1^+/-1,mu2^+/-1,u1^+/-1,u2^+/-1], a UFD. For a
nonzero fixed fraction f=P1/P2 in lowest terms, alpha(P1)P2=P1 alpha(P2)
forces alpha(P1)=e1 P1 and alpha(P2)=e2 P2, with e1,e2 units. This follows
by unique factorization: the divisor of the numerator and that of the
denominator are disjoint, and the fixed principal divisor preserves each
of its positive and negative parts. Thus the Newton polytope of each Pi
is carried to a translate of itself by P direct_sum P. Its difference
polytope is bounded and invariant; every vertex has a finite orbit.
No positive power of P direct_sum P has a nonzero fixed vector. Each
Newton polytope is therefore a point. Hence f is a scalar times a Laurent
monomial. Fixedness forces its exponent vector to be zero, so f is in
F_p. The zero fraction causes no exception.

### Integral contraction

The set C minus {0} is a two-sided Ore set of T, since theta permutes it.
Its localization is A=F[z^+/-1;theta]. Let J be a nonzero alpha-stable
right ideal of T. The extended right ideal J A is nonzero and
alpha-stable in A.

The skew-Laurent ring A over a field is a right PID by ordinary skew
division. Every nonzero right ideal has a unique generator

    g = z^m + c_(m-1) z^(m-1) + ... + c0,

with m>=0, all ci in F, and c0 nonzero. To obtain it, take a nonzero
element of least Laurent width, right-multiply by a z-power so the lowest
degree is zero, and normalize its leading coefficient to one by right
multiplication by a scalar of F. Division with remainder shows it
generates the ideal. Uniqueness follows because two generators differ by
right multiplication by a unit of A. Such a unit is a scalar times a
z-power; the two degree bounds force that power to be zero, and the monic
normalization then forces the scalar to be one.

Since alpha fixes z and preserves J A, alpha(g) is another normalized
generator. Therefore alpha(g)=g. By the fixed-field argument above, all its coefficients lie in F_p. We have proved

    J A = g A,     g in F_p[z],     g monic,     g(0) != 0.      (B.1)

This includes g=1.

Furthermore

    (g A) intersect T = g T.                                   (B.2)

The monic leading coefficient and nonzero scalar constant coefficient
of g allow ordinary positive and negative Laurent degree reduction over
C. Every t in T has a unique expression t=g q+r with q in T and
r in sum_(i=0)^(m-1) z^i C; uniqueness follows already over the skew-Laurent ring A. Thus if t lies in g A, its remainder is zero and it
lies in g T. For m=0, g=1 and the assertion is immediate.


## 5. The C-torsion part has finite T-length

Let N be the C-torsion submodule of M. It is T-stable by the theta relation
and alpha-stable because alpha is a ring automorphism preserving C.
Since T is right Noetherian, N has finitely many T-generators. Choose n
so large that their representatives lie in the bounded z-span

    M_n = sum_(i=-n)^n e z^i C.

This is a finite C-module and is alpha-stable, since alpha(e)=e and
alpha(z)=z. Hence

    L = N intersect M_n

is a finite C-module, is alpha-stable, and contains those T-generators.
It is C-torsion, so its C-annihilator I is nonzero. The invertible alpha
action on L gives alpha(I)=I. Lemma 2.1 shows C/I is finite-dimensional
over K. Thus L is a finite-dimensional K-space and has finite C-length.

The multiplication map L tensor_C T -> N is onto. Lemma 3.2 therefore
proves that N has finite T-length. Notice that N itself need not be finite
over C; the bounded alpha-stable span is used only for the generating
C-submodule L.

## 6. Saturation and the finite C-free quotient

The C-torsion submodule N of M is exactly

    N = ((J A) intersect T)/J = g T/J.

This is the usual kernel of the right C-Ore localization of M. It also
follows directly by clearing one right C-denominator in a representative
of J A. By Section 5, N has finite
T-length. That argument uses only right Noetherianity of T, bounded
alpha-stable z-spans, the cofinite alpha-ideal lemma, and induction of
finite-length C-modules along infinite theta-orbits.

By (B.2),

    M/N is isomorphic to T/g T.

The Laurent division in Section 4 exhibits this as a free right C-module
of rank m, with basis the classes of 1,z,...,z^(m-1). Hence it has finite
T-length by Lemma 3.1 of this note. The exact sequence with N proves
T/J has finite T-length. Section 7 of this note then proves that
R/(w-1)R is exactly 1-critical.

No theta-stability of J or of J intersect C is assumed. An alpha-stable J
can differ from its saturated closure g T by a nonzero finite-length
C-torsion quotient.

## 7. Exact critical dimension and the terminal gap

X is Noetherian, since it is T_T with an extra right action. Every nonzero
R-submodule J is an alpha-stable nonzero right ideal of T; Theorem 1
shows that X/J has finite T-length, hence finite R-length.

On the other hand the alpha-stable right ideals

    T > (z-1)T > (z-1)^2T > ...

give an infinite strict descending chain of R-submodules of X. Strictness
uses domain cancellation and the fact that z-1 is not a unit: nonzero
Laurent z-widths add in T, and z-1 has width one. Thus X is not Artinian.
A Noetherian non-Artinian module all of whose nonzero proper quotients
have finite length is 1-critical. This proves the asserted dimension.

For any phi in T with alpha^-1(phi)-phi != 0, its orbit right ideal

    J_phi = sum_(j in Z) alpha^j(alpha^-1(phi)-phi) T

is nonzero and alpha-stable. The theorem proves T/J_phi has finite
T-length. Together with the audited anchor reduction this puts every
nonzero residual at the anchor w-1 directly into a finite-length repair
problem.

This does not show J_phi=T. For prescribed a != 0 and b, one must still
construct h with

    sum_j alpha^j(alpha^-1(b+ha)-(b+ha)) T = T.

Finite length of the residual does not supply that h. In particular this
note makes no inference from T's infinite central field to an R-linear
central pencil, and does not use a localized identity as an integral
certificate. The designated R_P anchor is a genuine instance of packet
P-C1; FS at this anchor is proved by the separate
[generic difference-source theorem](lane-L4c-difference-generic-source.md).
That producer does not use the dimension or ideal-classification theorem here.

## 8. Bounded checks and cycle record

The defining ring identities already have the exact normal-form checks
`research/lane_L4/ring_rp.py:selftest` and the independent checker cited
in lane L4. No bounded computation proves the quantified theorem above.
The final structural proof uses the fixed-field/PID replacement; the older
height-one/dual-lattice argument is unnecessary.
For this candidate, a separate scratch check verifies P and P^-1,
commutation of the exponent formulas for alpha and theta on integer
samples, and the coefficient placement

    (sum_i p_i z^i) z^n = sum_i z^(i+n) theta^-(i+n)(p_i)

on monomials, using the original group-law implementation. These are
controls on the displayed order and automorphism signs only. The
fixed-field, localized-PID, C-torsion and finite-length arguments are written proofs.

```text
TASK / MODE / RESULT:
  L4b-RP-integral / FALSIFY / new structural theorem, independent component audits PASS.
CLAIM AND SCOPE:
  In the audited R_P, R/(w-1)R is exactly 1-critical; every nonzero
  alpha-stable right ideal J of T has T/J of finite T-length.
EVIDENCE:
  Complete Sections 2-7 proof; bounded normal-form/sign controls only.
FIRST GAP:
  The structural lemma alone does not repair a finite residual; the separate
  difference-source producer now supplies the repair at w-1.
SURVIVING CONDITIONAL SUFFIX:
  The separate finite-T affine theorem, with prescribed b+ha, proves S at
  d=w-1 via audited Lemma 3.1 and its integral certificate reconstruction.
NON-CLAIMS:
  No all-H obstruction, no FS or S producer, no result for arbitrary anchors,
  no universal inference from finite computations, no Lean or human verification.
LEDGER:
  Proposed new reusable lemma beneath FA-12/CF-28; controller owns updates.
NEXT DISTINCT ACTION:
  Use the independently proved generic difference-source producer for the
  affine repair; this structural theorem is not a dependency of that producer.
```
