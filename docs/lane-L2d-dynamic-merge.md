# Dynamic bilateral closure can rotate in a critical module

1 November 2026. Task **L2d-dynamic-merge / DISCOVER**. Independent proof-audit PASS at frozen SHA256
`4eb1e3f1b189e5f19700263aef221eb3a29aa95ec320408c968f1c1899ce6041`;
checker SHA256 `c299ff4bd0c9622b5d146b40e0ef549370bd96e9355d0ac676b5562b30239178`. The mechanism tested is repeated replacement
`g -> g + fHt`, preserving goodness and cancelling the induced endomorphism
modulo the current bilateral closure. No status file is changed.

The new result is an exact two-cycle of incomparable bilateral closures in a
critical module. Each update cancels the old induced endomorphism. The cycle
does not obstruct every choice of correction: an explicit third correction in
the same fibre gives closure R. Thus the defeated inference is that cancellation
retains, or enlarges, the old bilateral closure. Maximization over a more
carefully controlled family remains open.

## 1. Ring, module and dimensions

Let T be any simple right Noetherian domain containing Q centrally. All six Weyl
variables below commute with T. Put

    S = A_2(T),                 R = A_1(S) = A_3(T),
    [alpha,a] = [beta,b] = [y,x] = 1,
    I = xR,                   M = R/I = S[y].

Distinct pairs commute. In M, right multiplication by x is differentiation in
y, while right multiplication by y is multiplication by y. Let

    theta = Kdim T,            D = Kdim A_1(T),
    gamma = Kdim S.

Then R is simple, right Noetherian and a domain, I contains the regular element
x, M is gamma-critical, and

    theta < D < gamma.                                      (1.1)

Here are the details needed for the scope of this example. Iterated Weyl
extensions preserve right Noetherianity and the domain property, by the Ore
extension theorem and PBW. A nonzero ideal of a Weyl extension of a simple
Q-algebra meets the coefficient algebra: choose an element of least total
Weyl degree, and use commutators with the Weyl generators, which differentiate
its PBW polynomial. In characteristic zero a positive-degree polynomial has
a nonzero such derivative of smaller degree. Simplicity of T then gives 1.

Every submodule of S[y] is L[y] for a right ideal L of S. Indeed, repeated
differentiation extracts the highest coefficient of any polynomial in the
submodule; multiplication by y and subtraction then extract every coefficient.
The same argument works in every interval of the submodule lattice. Therefore
`dim M = Kdim S` and `dim M/L[y] = dim S/L`.

For a nonzero right ideal L of the domain S, choose 0 != d in L. Then
`dim S/L <= dim S/dS < Kdim S`. For the strict inequality, the intervals in
the descending chain `S > dS > d^2S > ...` are all isomorphic to S/dS; the
definition of Krull dimension forces their dimension to be strictly below
Kdim S. Consequently M is gamma-critical. The quotients

    S/(1+b)S,     S/(1+a)S,     S/(aS+bS)

have submodule lattices respectively those of A_1(T), A_1(T), and T. This is
the same coefficient-extraction argument in beta, alpha, or both. Applying
the strict principal-quotient inequality first in S and then in A_1(T) proves
(1.1).

The concrete example T = Q has gamma = 2, D = 1, theta = 0. The construction
is conditional at gamma >= omega: **if** T as above has infinite Krull
dimension, it gives exactly the same cycle with infinite gamma. No particular
infinite-dimensional simple T, or new infinite-dimensional example, is asserted
here. The proof of the cycle itself is uniform in T.

## 2. Two good sources in one correction fibre

Take the permitted tail t = 1 and offset f itself, and write

    f = a + yb,               h = 1+a,                v = 1+b,
    g_h = hf + (1/2)hv y^2,   g_v = vf + (1/2)hv y^2.

All displayed factors in these four expressions commute. Put A_f = (I:f) and
J = I+fR. Equality modulo I is denoted by `==`. The identities

    f x == b,                f(1-xy) == a,           f x^2 == 0

show that `fR` in M is `(aS+bS)[y]`, so

    dim R/J = theta =: e.                                  (2.1)

In particular x^2 belongs to A_f. For either g = g_h or g_v,

    g x^2 == hv,
    1 = hv - av - b == g x^2 - f(1-xy)v - fx.               (2.2)

Thus `J + gA_f = R`: both second sources are good. Their difference is the
allowed correction

    g_v - g_h = f(v-h) in fRt.                              (2.3)

Goodness is preserved by every addition fHt, because the added term times
A_f still lies in fR. This example therefore remains in a single good fibre.

## 3. Exact bilateral closures

Write Q(f,g) for Q_inf of bilateral-merge-2026-11-01.md. Then

    Q(f,g_h) = xR + vR =: Q_v,
    Q(f,g_v) = xR + hR =: Q_h.                              (3.1)

The proof gives explicit lower-closure certificates; it does not infer
membership from a dimension count.

First `P = xR + hvR` is contained in the first bilateral stage for either pair,
by x^2 in A_f and (2.2). Define

    u = -(1-xy)v - x.

Then `fu == 1-hv`, so `fu-1 in P`. For the pair (f,g_h),

    g_h u v in P,           f u v - v in P.                 (3.2)

Indeed g_h == hf modulo P, h commutes with u and v, and
`h(1-hv)v` is a multiple of hv. Hence `uv in (P:g_h)`, so the next bilateral
stage contains fuv and therefore v. Thus Q_v is contained in Q(f,g_h).
The symmetric calculation

    g_v u h in P,           f u h - h in P                  (3.3)

gives Q_h contained in Q(f,g_v).

For the opposite inclusions, work first modulo Q_v. The image of f generates:
`fx == b == -1`. The image of g_h is hf. Left multiplication by h is a
well-defined injective R-endomorphism of

    R/Q_v = (S/vS)[y].

It is well defined because h commutes with v and x. It is injective by PBW:
S/vS is free in beta over A_1(T) in the (a,alpha) pair, and multiplication by
the nonzero h in that domain is injective. Therefore f and g_h have equal
annihilators modulo Q_v. Minimality of the bilateral closure gives
`Q(f,g_h) <= Q_v`. Modulo Q_h the same proof uses `f(1-xy) == a == -1` and
injective left multiplication by v. This proves (3.1).

The ideals Q_v and Q_h are proper and incomparable: PBW gives

    h notin xR+vR,            v notin xR+hR.                 (3.4)

Each source belongs to the other source's closure:

    g_v in Q_v,              g_h in Q_h.                    (3.5)

Consequently (2.3), followed by its negative, is a genuine two-cycle of
incomparable closures. Each step makes the next source zero modulo the old
closure: it cancels precisely the old induced endomorphism.

## 4. The top-stratum obstruction also persists

For g_h the one-merge pair is

    X_h = R/Q_v,             phi_h = left multiplication by h;

for g_v it is

    X_v = R/Q_h,             phi_v = left multiplication by v.

This states the endomorphisms under the isomorphisms with R/Q_v and R/Q_h;
it follows directly from `g_h == hf` and `g_v == vf`. Each X has dimension D
and is D-critical, by the submodule-lattice description and the domain
A_1(T). Since e = theta < D, `X^{>e} = X`. Both endomorphisms are
transcendental over Q (and over any central coefficient field used in place
of Q), by PBW in the remaining coordinate a or b.

For every central nonzero lambda in Q, the exact residual ideals are

    I+(f+lambda g_h)R = xR+vR+(1+lambda h)R,
    I+(f+lambda g_v)R = xR+hR+(1+lambda v)R.                 (4.1)

To see this, the bilateral inclusion supplies Q_v or Q_h. In that quotient f
generates, and the pencil is the image of the endomorphism `1+lambda phi`.
Both endomorphisms act coefficientwise; their cokernels are the modules with
all three coordinate directions fixed. Their submodule lattices are those
of T. Thus

    dim R/(I+(f+lambda g_h)R)
      = dim R/(I+(f+lambda g_v)R) = theta = e              (4.2)

for every lambda != 0, and (2.1) gives the same at lambda = 0. In the concrete
Q example this is total failure of both good pencils at e = 0 in a 2-critical
module. It is not an assertion of failure for every good source.

## 5. A terminal third correction in the same fibre

Set

    c_* = -h - (1/2)(1-xy)v y^2 - (1/2)x y^2,
    g_* = g_h + f c_*.

The coefficient-extraction identities and `1-hv=-av-b` give

    g_* == (1/2)y^2,          g_* x^2 == 1.                 (5.1)

Since x^2 belongs to A_f, `I+g_*A_f=R`, and therefore

    Q(f,g_*) = R.                                          (5.2)

This is an allowed correction in exactly the same fibre `g_h+fRt` and it is
good. In particular a maximal bilateral closure in this entire fibre is R
for this example. The two-cycle refutes a proposed local update rule, not
the existence of a successful maximizing strategy.

## 6. What a cancellation-maximization proof still needs

There is a general exact cancellation construction. Suppose g = Ht is good,
Q = Q(f,g), and `Q+fR=R`. Choose s with `H-fs in Q`, and put

    g' = g-fst = (H-fs)t in Q intersect Rt.                 (6.1)

It is still good and belongs to `g+fRt`. If Q' = Q(f,g'), then

    Q <= Q'        iff        Q' = R.                      (6.2)

For the forward direction, g' in Q' makes `(Q':g')=R`; balancedness gives
`(Q':f)=R`, hence f in Q'. Together with Q+fR=R this gives Q'=R. The reverse
direction is immediate. Thus retaining the old closure after this particular
cancellation is already a terminal statement. A maximality argument is useful
only after it proves that retention by a new structural mechanism.

The cycle supplies exact cancelled sources of the form (6.1) whose closures
fail retention in both directions. Noetherianity supplies no ascending chain
for these updates. Fix(<gamma) also has no new input here: it holds throughout
the concrete finite-dimensional control, but does not turn these specific
updates into inclusions. Nothing in the example rules out its use with a
different retention construction in the infinite-dimensional packet.

Checker: `python3 -I research/lane_L2d_dynamic_merge.py`. It checks exact
noncommutative PBW products, the lower-closure certificates, the good-source
identities, the two correction identities, the terminal control, and the
symbolic-lambda pencil decompositions/properness functionals. Criticality,
dimension and injectivity are proved above, not inferred from computation.

## 7. Cycle record

```text
TASK / MODE / RESULT: L2d-dynamic-merge / DISCOVER / dynamic obstruction and terminal control
CLAIM AND SCOPE: In A_3(Q), a 2-critical cyclic module has two good second sources
  in one fRt fibre whose incomparable bilateral closures form a cancellation
  two-cycle. Uniform extension to A_3(T) for simple right Noetherian Q-domains T;
  infinite gamma only conditional on an infinite-dimensional such T.
EVIDENCE: Exact two-stage bilateral membership certificates; PBW balanced upper
  bounds; residual formula for every nonzero central parameter; exact terminal
  source in the same fibre; independent exact-arithmetic checker.
FIRST GAP: To use maximal Q_inf after cancelling its induced endomorphism, prove
  Q_inf(f,g) <= Q_inf(f,g-fst). This is equivalent to terminality for that update
  and is false for the explicit alternating updates.
SURVIVING CONDITIONAL SUFFIX: Any independently proved retention inclusion for
  a cancelled good source immediately yields Q_inf=R, hence the terminal merge.
NON-CLAIMS: No counterexample to the fixed-I theorem, no obstruction to all
  dynamic choices or maximizing strategies, no new actual infinite-dimensional
  simple ring, no Lean or human verification.
LEDGER: Proposed new dynamic-retention obstruction; controller assigns row id.
NEXT DISTINCT ACTION: Find a structural retention family beyond cancellation,
  or change the state or allowed updates so that the explicit rotation is
  excluded before asserting strict monotonicity.
```
