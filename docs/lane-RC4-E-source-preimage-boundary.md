# An Euler quotient without annihilating source preimages

The source-preimage hypothesis of
[RC4-L, Theorem 3](lane-RC4-L-divisible-nilpotent-source.md#2-preimages-inside-an-additive-source)
does not hold universally, even at a cyclic 1-critical Goldie-torsion
module over the second Weyl algebra. This obstruction allows arbitrary
annihilators, rather than powers of a locally nilpotent element. It is
stronger than the coordinate-parent obstruction in
[coordinate compression boundaries, Section 2](coordinate-compression-boundaries.md).
The affine generation conclusion remains true in this example by G0.

All modules over the rings in the statement are right modules. Vector
spaces over a division ring below are explicitly **left** vector spaces.
For an additive subgroup A of a module, Ab is its actual additive image
under right multiplication by b; it need not be a right submodule.

## 1. Statement

Let

    S = A_1(Q) = Q<y,delta>/(delta y-y delta-1),
    R = A_1(S) = S<x,partial>/(partial x-x partial-1),

where x and partial commute with S. Thus R=A_2(Q). Fix
alpha in Q\Z and put

    d = x partial-alpha,          M = R/dR.

**Theorem 1.** The ring R is a simple bilateral Noetherian domain, d is
regular, and M is cyclic, Goldie-torsion and 1-critical. For every
nonzero t in R, every nonzero f in Mt, and every b in R,

    fb=0       implies       Mt is not contained in (Mt)b.       (1)

Consequently no family B of elements of R can satisfy both

    for every m in M, some b in B kills m;
    Mt is contained in (Mt)b for every b in B.                   (2)

This already fails for t=1. More strongly, (1) excludes choosing a
different b for each nonzero f in the source. It does not exclude taking
a preimage of just one selected vector instead of preimages of the
whole source.

## 2. An index calculation for finite-band operators

Let D be a division ring and let

    V = direct_sum_(n in Z) e_n D

have left D-action lambda(e_n q)=e_n(lambda q). Suppose a left D-linear
map T has the form

    T(e_n q) = sum_(k=l)^u e_(n+k) q P_k(n),                  (3)

where l<=u, and P_l(n), P_u(n) are nonzero for all but finitely many
integers n. The coefficient functions in this lemma need not be
polynomials. Its width is w=u-l. Kernel, cokernel and codimension in
this section refer to left D-vector spaces.

**Lemma 2.** Both the kernel and cokernel of T are finite-dimensional,
and

    dim coker(T) - dim ker(T) = w.                            (4)

If A is a left D-subspace of finite codimension, then

    codim T(A) = codim A + w + dim(A intersect ker T).         (5)

In particular A contained in T(A) forces w=0 and
A intersect ker T=0. Taking A=V shows that a surjective T is injective.

*Proof.* Capture both the kernel and the cokernel in one finite window.
Choose integers a<=c containing all integer zeros of the two extreme
coefficient functions, and set

    U = span_D{e_n : a<=n<=c},
    W = span_D{e_n : a+l<=n<=c+u}.

Certainly T(U) is contained in W. If a vector has least occupied input
index n<a, its image has nonzero coefficient q_n P_l(n) at n+l<a+l;
no other input or shift contributes at that index. Similarly an input
with greatest index n>c has a nonzero coefficient at n+u>c+u. Hence

    T^(-1)(W)=U,
    ker T=ker(T|_U),        T(V) intersect W=T(U).              (6)

Every vector is congruent modulo T(V) to one in W. To see this, eliminate
its terms at indices N>c+u, starting at the largest index. At such an N,
put n=N-u>c. Subtracting

    T(e_n q_N P_u(n)^(-1))

kills the coefficient q_N at N. The new terms have indices between
N-(u-l) and N. They create no term below a+l, since
N-(u-l)>=c+l+1>=a+l. Each step strictly decreases the greatest
occupied index outside W, so finitely many steps remove the upper tail.

Next eliminate terms at indices N<a+l, starting at the least index.
Use n=N-l<a and the inverse of P_l(n). These corrections have indices
between N and N+(u-l), and

    N+(u-l)<=a+u-1<=c+u.

Thus they do not recreate an upper tail and terminate as well. This
proves that W maps onto the cokernel. Together with (6), it gives

    coker T = W/T(U).

Rank-nullity on U and W now yields (4), since
dim W-dim U=u-l. All inverses were placed on the right of the coefficient
being eliminated, as required for a left D-linear map of the form (3).

For (5), write K=ker T. The exact quotient identifications

    T(V)/T(A) = V/(A+K),
    (A+K)/A = K/(A intersect K)

give

    codim T(A)
      = dim coker T + codim A - dim K + dim(A intersect K).

Substitute (4). If A is contained in T(A), its codimension is at least
that of T(A); (5) is then a sum of nonnegative integers, proving the
last assertions. ∎

## 3. The Euler module and its coefficient extension

The model already established in coordinate compression boundaries is

    M = direct_sum_(n in Z) e_n S,
    (e_n s)x = e_(n+1)s,
    (e_n s)partial = (alpha+1-n)e_(n-1)s.                     (7)

For completeness, these actions satisfy partial x-x partial=1 and
e_0d=0. Positive powers of x and negative-direction powers of partial
reach every e_n, since alpha is not an integer. The identity

    d x^(i-1) partial^(j-1)
      = x^i partial^j + (i-1-alpha)x^(i-1)partial^(j-1)

reduces every mixed PBW monomial modulo dR to pure powers. Their images
in (7) occupy distinct indices with nonzero rational coefficients.
Thus the annihilator of e_0 is exactly dR, proving the asserted model.

Left multiplication on S-coefficients makes M a left S-right R
bimodule. Let D be the Ore division ring of fractions of the Noetherian
domain S. Embed M into

    V = direct_sum_(n in Z) e_n D

coefficientwise. Formula (7), together with right multiplication by S,
extends the right R-action to V and commutes with left multiplication
by D. No right R-linearity of the map v maps to vb is being asserted.
The map is left D-linear.

Write a nonzero b in its PBW form

    b = sum_(i,j>=0) x^i partial^j a_(ij),       a_(ij) in S.

Then its right action is

    (e_n q)b = sum_k e_(n+k) q P_k(n),

    P_k(z) = sum_(i-j=k)
       [product_(h=0)^(j-1)(alpha+1-z-i+h)] a_(ij).           (8)

The indeterminate z and the rational factors in (8) are central.
For each occupied shift k, the greatest occurring j contributes a
unique highest-degree term to P_k, with nonzero leading coefficient
(-1)^j a_(ij). Therefore every occupied P_k is nonzero.

A nonzero polynomial with coefficients in S has only finitely many
integer zeros: at degree at most h, evaluations at h+1 distinct
integers give an invertible rational Vandermonde matrix, which would
force every S-coefficient to vanish. Thus the two extreme coefficient
functions in (8) meet the hypotheses of Lemma 2. In particular every
nonzero b has finite-dimensional kernel and cokernel on V, with
index given by its extreme shift width.

## 4. Obstruction for every nonzero tail

*Proof of (1).* Pass to the left D-span of the actual source, without
enlarging the preimage hypothesis. Put A=Mt and let A_D denote its
left D-span inside V. Because M spans V over D and right multiplication
by t is left D-linear,

    A_D=Vt.

For t nonzero, Lemma 2 makes A_D a finite-codimensional subspace of V.
The source A is nonzero: at least one nonzero coefficient polynomial
of t has a nonzero value at an integer, so some e_n t is nonzero.

Suppose A is contained in Ab. The case b=0 is impossible because
A is nonzero. For b nonzero, taking left D-spans gives

    A_D is contained in A_D b.

Lemma 2 applied to right multiplication by b now implies

    A_D intersect ker(b:V->V)=0.

But a nonzero f in A remains nonzero in the coefficientwise embedding
M into V. Hence fb=0 is impossible. This proves (1). To refute (2),
choose any nonzero f in A and apply its first condition to f. ∎

For a proper source, the exact conclusion is injectivity **on that
source**, not on all of M. For example, in the scalar coefficient
version S=Q, d acts by e_n d=-n e_n. Thus A=Md is the span of e_n for
n!=0 and A=Ad, although e_0d=0 outside A. This illustrates why the
intersection in (5) is necessary.

## 5. The example has critical dimension one

The ring assertions are elementary Weyl-algebra facts. The PBW
filtration has associated graded ring Q[y,delta,x,partial], so R and
S are domains and are Noetherian on both sides. In a nonzero two-sided
ideal, commutators with the Weyl generators reduce the degree of any
nonconstant element. Choosing a nonzero element of least degree forces
it to be a nonzero rational scalar. Hence both rings are simple. In
particular d is regular, and M is Noetherian because it is cyclic.

Here is a direct verification of the needed finite-length property of
S, avoiding an additional holonomicity assumption. Let F_n S be the
span of y^i delta^j with i+j<=n, and give quotients the image filtration.
If 0!=q in S has positive degree h for this filtration, then

    dim_Q F_n(S/qS)
      = binom(n+2,2)-binom(n-h+2,2) = hn+O(1).              (9)

Indeed, degree(qr)=h+degree(r), so multiplication by q identifies
qS intersect F_n S with q F_(n-h) S. If q has degree zero the quotient
is zero.

Every nonzero cyclic right S-module is infinite-dimensional: a
nonzero finite-dimensional module would contradict the trace of
the Weyl relation. Its word spans of successive degrees are strictly
increasing, since equality at one step would make that span stable
under y and delta and force stabilization. Thus its degree-n word
span has dimension at least n+1.

Consider any finite strict chain with m nonzero factors in S/qS.
Choose one nonzero cyclic vector in each factor, and lift these
vectors at finite filtration degrees. The preceding growth bound
and the induced filtrations imply

    dim_Q F_n(S/qS) >= mn-O(1).

Comparison with (9) gives m<=h. Thus S/qS has finite length. Every
nonzero right ideal J contains such a qS, so S/J has finite length.
The descending chain y^n S is strict, by degree and domain
cancellation. Therefore S_S is 1-critical.

Put E=x partial. In (7), E acts diagonally:

    (e_n s)E=(alpha-n)e_n s.

Polynomial interpolation in the distinct rational numbers alpha-n
isolates every component of a vector with finite support. Powers of
x or partial, followed by nonzero rational rescaling, carry that
component to e_0 and back to any e_n. Consequently the full submodule
lattice is

    right ideals J of S  <-->  direct_sum_n e_n J in M.       (10)

The correspondence preserves every interval, so the just-proved
1-criticality of S_S transfers to M_R.

Finally, an element supported on a finite set F of indices is killed
by the nonzero polynomial

    product_(n in F)(E-(alpha-n)) in R.

It is regular because R is a domain. This proves Goldie torsion
directly and completes Theorem 1. ∎

## 6. Scope and checks

This defeats a universal supply of annihilators satisfying the
whole-source preimage condition A contained in Ab. It does not defeat
the conditional theorem RC4-L, a choice of a preimage for only one
selected vector, or any actual affine-generation conclusion.
Indeed M has critical dimension one and R contains the infinite
central field Q, so the established
[G0 theorem](direct-quotient-descent-2026-10-31.md) gives the prescribed
identity at this same regular d for every nonzero tail and every
offset. The obstruction is to a proposed supplier for a sufficient
hypothesis, not to G3.

The exact checker `research/lane_RC4_E_index.py` uses rational
coefficients. At each of alpha=1/2, -3/2 and 7/3 it checks 15 operators
and eight source pairs, passing 1063 exact checks. It checks the
Weyl-action signs, stable kernel and
cokernel dimensions on enlarged windows, the index and source
codimension formulas, and controls for a missed root and reversed
operator order. Its noncommutative coefficient checks retain the
second Weyl algebra's multiplication order. Finite computations do
not establish the quantified index theorem; Lemma 2 supplies that proof.

## Cycle record

TASK / MODE / RESULT: RC4-E / FALSIFY / a complete obstruction to
annihilating whole-source preimages at a cyclic 1-critical Euler
quotient of A_2(Q), even with arbitrary annihilators depending on f.

CLAIM AND SCOPE: For every nonzero tail t and nonzero f in Mt,
fb=0 implies Mt is not contained in (Mt)b. No local-nilpotence,
common-power, or fixed-family hypothesis is used in the obstruction.

EVIDENCE: the two-tail finite-window calculation (4)--(6), the exact
source codimension formula (5), the left D-linear action (8), and
the full right-submodule lattice (10). Independent audit pending.

FIRST GAP: none for Theorem 1. A universal application of RC4-L would
need another supplier, or a weaker selected-vector preimage condition;
the whole-source condition is false in this already-positive example.

SURVIVING CONDITIONAL SUFFIX: RC4-L Theorem 3 and its applications
retain their stated hypotheses and conclusions. G0 supplies G3 at
this Euler anchor independently.

NON-CLAIMS: no counterexample to G1--G3, no failure of a single
selected-vector preimage, no terminal hard stop, no formalization,
and no authoritative state edits.

LEDGER: candidate obstruction to universal coverage by the new
RC4-L source-preimage hypothesis; strengthens the earlier Euler
coordinate-parent boundary. Controller owns ledger updates.

NEXT DISTINCT ACTION: independent audit of the two-tail window,
left-versus-right division order, source codimension formula and
criticality argument; then seek a supplier requiring preimages only
for the selected vector rather than for the entire source.
