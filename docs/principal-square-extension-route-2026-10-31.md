# A principal-square and cyclic-extension route

31 October 2026. Independent parallel lane, coordinated in issue #1.
Initial inspection: `4e846ed7a6e48602a55dfc5ff6f19989b3bfc5ee`;
concurrent crossed-product work at `fa5f1a5f9a3fb23a46037e96820291a7407a419f`
is preserved and is not an input.

**Status.** The reductions and extension criteria below have complete elementary
proofs. They do NOT prove the unrestricted Stafford identity or unrestricted
torsion cyclicity. No historical novelty, independent review, or Lean verification
is claimed. `PLAN.md` remains the sole live status authority. This route does not
use critical filtrations, ordinal length, scalar pencils, or quotient-category
endomorphism lifting. Its unknown is an integral rank-one matrix certificate.

All modules are unital right modules; matrix maps act on columns from the left.
A regular element is regular on both sides.

## 1. The entire ordinary cyclicity problem reduces to principal squares

Let R be a nonzero unital ring and S a multiplicative right Ore set of regular
elements. An S-torsion module is one in which every element is killed on the
right by some member of S. Put C_d=R/dR and P_d=C_d direct_sum C_d.

**Theorem 1.** The following are equivalent:

1. Every finitely generated S-torsion module is cyclic.
2. Every two-generated S-torsion module is cyclic.
3. P_d is cyclic for every d in S.
4. For every d in S there are a column c=(u,v)^T, a row r=(r_1,r_2),
   and W in M_2(R) such that

       I_2 = (d I_2) W + c r.                              (1)

No simplicity, Noetherianity, field, or dimension hypothesis is needed for this
equivalence. In the target simple right Noetherian setting, Goldie's theorem
supplies S consisting of all regular elements.

**Proof.** Right Ore makes C_d torsion. Thus 1 implies 2 implies 3.
For two torsion elements x,y, choose a common regular right annihilator d.
The map

    P_d -> xR+yR,    (r+dR,s+dR) |-> xr+ys

is onto. Condition 3 therefore makes every two-generated torsion submodule
cyclic. Merge a finite generating list pair by pair to obtain 1.
Finally c modulo (dI_2)R^2 generates P_d precisely when each of its two standard
basis vectors is a right multiple of c modulo (dI_2)R^2. Writing those two
multipliers as the row r gives exactly (1). QED.

**Consequence.** Any failure of ordinary finitely generated torsion cyclicity
already has a witness P_d with the free resolution

    0 -> R^2 --d I_2--> R^2 -> P_d -> 0.                    (2)

In particular a counterexample can be sought among two-generated, finitely
presented modules of projective dimension at most one. There is no need to
construct an arbitrary high-projective-dimension torsion module. This says
nothing about its ordinal Krull dimension.

If P_d is cyclic and J is the annihilator of a chosen cyclic generator, then

    J direct_sum R^2 is isomorphic to R^3.                 (3)

Indeed (1) makes A=[dI_2,c]:R^3->R^2 a split epimorphism. Its kernel maps
isomorphically to J by the last coordinate: for r in J the equation
(dI_2)s=-cr has a unique s, since dI_2 is injective. Splitting A proves (3).
Thus a successful cyclic presentation has a stably free kernel. It is NOT
legitimate to replace that kernel by a free rank-one ideal without a theorem.

## 2. Why the original scalar target is a marked, not ordinary, square

Fix d, let q=1+dR, and choose F in R. The following equivalence is elementary:

    P_d=(q,qF)R  <==>  C_d=(qFd)R
                  <==> R=dR+FdR.                         (4)

**Proof.** The projection of (q,qF)R to its first factor is C_d. Its intersection
with the second factor is exactly 0 direct_sum (qFd)R, because qr=0 precisely
when r belongs to dR. This proves (4). QED.

Consequently the full target, including singular nonzero a and prescribed B,
is exactly the following constrained-generator assertion:

    For every regular d, nonzero a, and B, some H satisfies
    P_d = (q, q(B+Ha))R.                                  (5)

This is stronger in formulation than Theorem 1's unmarked square: the first
coordinate must be q, and the second representative must belong to B+Ra.
We have NOT proved that an arbitrary cyclic generator of P_d can be normalized
to satisfy these constraints. The distinction is consistent with Bellamy's
separation of torsion cyclicity from Stafford's stronger original formulation.

For fixed d, ordinary cyclicity asks for the finite certificate (1). The full
identity asks for the same certificate with c=(1,B+Ha)^T. This is a precise
matrix-completion target, not a claim that finite matrix size makes it easy.
Localizing at S destroys the question: d becomes invertible and (1) is then
vacuous, even with c=0. An argument over the Goldie quotient must therefore
supply an additional integral descent theorem.

## 3. Exact cyclic lifting in an actual extension

Consider any extension

    0 -> K -> E --pi--> R/I -> 0

and choose e in E with pi(e)=1+I. For every k in K,

    E/(e+k)R is isomorphic to K/(e+k)I.                   (6)

Indeed E=(e+k)R+K and (e+k)R intersect K=(e+k)I. Therefore:

**Theorem 2.** A lift e+k of the prescribed quotient generator generates E
if and only if the R-linear map

    I -> K,    i |-> ei+ki

is onto. This is a statement about changing a generator, NOT lifting an
endomorphism of E or fixing its annihilator.

For I=dR with d regular, put w=ed in K. Then (6) becomes

    E=(e+k)R  <==>  K=(w+kd)R.                            (7)

The extension class is the class of w in the ADDITIVE quotient

    Ext^1_R(R/dR,K) = K/Kd.                               (8)

Here Kd need not be a right R-submodule. To verify the class and sign directly,
for any w in K form

    E_w=(K direct_sum R)/{(-wr,dr):r in R}.

Regularity of d makes K inject, the quotient is R/dR, and e=[0,1] satisfies
ed=[w,0]. Replacing e by e+k changes w to w+kd. The usual two-term free
resolution gives precisely (8).

Thus the relevant condition is that **an Ext class contain a cyclic generator
of K**, not that the Ext class vanish. For fixed regular d, the regular-tail
affine property K=(w+kd)R for every w is equivalent to generator lifting for
all these extensions by K. If K is finitely generated S-torsion, E_w is too.
This is a homological interpretation of the remaining affine problem, not a
proof that those representatives exist.

The same-divisor case in Section 2 is already a SPLIT extension: take
E=C_d direct_sum C_d, K its second factor, and e=(q,0). The desired generating
representative lies in the zero class Kd of (8), with the extra constraint
on its preimage F=B+Ha. Splitting the extension does not solve this problem.

## 4. Three exact controls against false shortcuts

### 4.1 Vanishing of Ext is not the right success criterion

Over R=k[t], take K=k with t acting as zero, and d=t. Then (8) is k.
The zero class gives k direct_sum k, which is not cyclic. Any nonzero class
w gives the length-two Jordan module, with relations kt=0 and et=wk;
e generates it. This is a nonsimple-ring control of the proposed homological
argument, not a counterexample to the target theorem.

### 4.2 A cyclic middle module need not lift a prescribed quotient generator

Let R=k[x,y], E=R/(x)=k[y], and K=y^2 E. All of E, K, and E/K are cyclic
finitely generated torsion modules. In E/K, the element 1+y is a generator,
since (1+y)(1-y)=1 modulo y^2. But its lifts to E are exactly

    1+y+y^2 f(y),   f(y) in k[y].

Every lift has coefficient 1 at y, so none is a nonzero constant; none is a
unit of k[y], and none generates E. This disproves a general implication
from cyclic middle term to prescribed-generator lifting, even for a
commutative Noetherian domain. It does NOT disprove an implication under the
additional simple-ring/global-cyclicity hypotheses; that implication remains
unproved in this lane.

### 4.3 Successful generator changes may change a principal annihilator

In R=A_1(k), characteristic zero, write px-xp=1. The right module
C=R/xR is k[p], with right x differentiating and right p multiplying.
Both 1 and p generate C, but

    ann(1)=xR,
    ann(p)=x^2R+(xp-1)R.                                  (9)

For completeness write r=sum_i x^i f_i(p). Then p*r=p f_0(p)+f_1(p), so
annihilation is equivalent to f_1=-p f_0. This gives exactly (9).
The second ideal is nonprincipal, as proved in the existing
[rank-one boundary note](sharp-rank-one-boundary-2026-10-31.md).
Indeed a hypothetical principal generator has leading symbol dividing both
x^2 and xp, hence is x+c up to scalar; factoring xp-1 would require
(x+c)(p+b)=xp-1, which is impossible by coefficient comparison.

Thus even changing generators of the SAME simple module can replace a
principal annihilator by a nonprincipal stably free one. An automorphism of
C preserves the annihilator of each element and cannot effect this particular
change. Fixed-annihilator normalization and rank-one cancellation are therefore
not acceptable black boxes. This reuses an existing classical-type boundary
example; it is not a new counterexample to Stafford.

Nevertheless the marked square is cyclic here: g=(1,p) satisfies

    gx=(0,1),       g(1-xp)=(1,0).

Its exact integral matrix certificate is

    I_2 = x [[p,-1],[p^2,-p]] + (1,p)^T (1-xp,x).          (10)

This is a useful positive control: a single noncentral generator change,
not division by x or a central scalar perturbation, gives the answer.

## 5. What this independent approach contributes and where it stops

The short universal reduction is Theorem 1. It removes arbitrary presentations
and homological complexity from the ORDINARY cyclicity search: one fixed-shaped
principal square suffices. The stronger original target is retained exactly
as (5), rather than silently replaced by ordinary cyclicity. Theorem 2 identifies
its generator-lifting mechanism in ordinary Ext groups, without categorical
head projections or ordinal descent.

The first unsupported implication for the full problem is:

    R simple right Noetherian, d regular, a!=0
    ==> an integral solution of (1) with c=(1,B+Ha)^T.

No proof of even unrestricted unmarked (1) is supplied here. Simplicity makes
d full, but expressing 1 as a finite sum of left-right multiples of d does
not compress those summands into the required single outer product. Goldie
localization, Ext-class vanishing, and stable freeness each lose a different
part of this integral generator requirement. The controls above prevent those
losses from being presented as a proof.

## Verification and attribution

Run `python3 research/verify_principal_square_extensions.py`.
An execution on 31 October 2026 passed 22,467 extension instances, each checking
both the recovery identity and cyclicity equivalence. These are modules over
F_p[t], p=2,3,5, kernels of dimension at most three, and principal quotients
of length one to three. Size-three action matrices are sampled, not exhausted.
The script also passes 86 parametrized Weyl checks, the matrix certificate
(10), and negative controls for a wrong extension sign, commuted Weyl factors,
and central-only sources. These are exact finite algebraic checks, NOT a
machine proof of the universal ring statements. The universal deductions
above rest on their displayed proofs. No Lean build or independent review
was performed.

The two-term Ext computation and elementary presentation arguments are
standard homological algebra; no historical priority is asserted. Context:
G. Bellamy, *Module structure of Weyl algebras*, JLMS 113 (2026), e70373,
https://doi.org/10.1112/jlms.70373 . It explicitly distinguishes ordinary torsion
cyclicity from the stronger original Conjecture 3.8. The existing
[projection-lifting note](projection-lifting-descent.md) studies a DIFFERENT
question, lifting endomorphisms; the existing
[critical-source reduction](cyclic-critical-reduction-2026-10-31.md) assembles
critical factors. Neither is used to prove Theorems 1 or 2 here.
