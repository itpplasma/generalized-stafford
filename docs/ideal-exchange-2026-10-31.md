# Direct right-ideal exchange and field-free finite avoidance

31 October 2026. Independent research lane coordinated in issue #2, distinct
from issue #1's cyclic-extension/principal-presentation lane. Starting source:
`4e846ed7a6e48602a55dfc5ff6f19989b3bfc5ee`.

**Status.** This note proves a ring-only normalization of the unrestricted
target, an elementary field-free finite affine avoidance theorem, a
finite-maximal-overideal sufficient criterion, and exact exchange identities
with sharp negative controls. It does **not** prove the unrestricted Stafford
identity. It uses no Gabriel categories, Krull dimension, critical modules,
characteristic supports, or module-extension induction. Its finite avoidance
argument is a specialization of classical additive coset avoidance, not a
claim of historical novelty. No new Lean proof or independent review is
claimed. `PLAN.md` remains the sole programme status authority.

All rings are nonzero, associative and unital. All ideals below are right
ideals unless explicitly stated otherwise. Regular means regular on both
sides. Every noncommutative product has its displayed order.

## 1. Remove the affine offset and repeated divisor by one Ore equation

Assume the regular elements of R form a right Ore set, and fix a regular d.
This includes every nonzero simple right Noetherian ring by Goldie's theorem.
Consider the following two statements, with this SAME fixed d:

    A(d): for every a!=0 and every B, some H,U,V satisfy
          1=dU+(B+Ha)dV;

    Z(d): for every t!=0, some H,u,v satisfy
          1=du+Htv.

**Proposition 1. A(d) and Z(d) are equivalent.**

A(d) implies Z(d): set a=t and B=0, then use v=dV.

Conversely, given a!=0 and B, right Ore gives regular b and c with

    Bd b=d c.

The tail t=a d b is nonzero because d and b are regular. Z(d) gives
`1=du+H(a d b)v`. Direct ordered substitution yields

    1=d(u-cv)+(B+Ha)d(bv).                              (1.1)

Thus U=u-cv and V=bv work. This proves the converse without a dimension
argument or a module construction. QED.

The zero-offset repeated-divisor assertion
`for all a!=0, 1=dU+HadV is solvable` is equivalent as well: one direction
specializes A(d), and it implies Z(d) by taking a=t. These are statements
UNIFORM IN EVERY NONZERO TAIL. The existence of one ordinary Stafford
certificate at a=1 for this d alone is not being promoted to Z(d).

**Corollary 2 (all-right-ideal formulation).** The universal affine scalar
law, for every regular anchor, is equivalent to

    I contains a regular element, t!=0
       ==> there exist H,v with 1-Htv in I.             (1.2)

Indeed (1.2) at I=dR gives Z(d). Conversely choose regular d in I and use
Z(d), obtaining `1-Htv=du in I`. The case I=R is harmless.

This replaces the module-theoretic passage between the scalar theorem and
the ALL-right-ideal formulation. It does not replace the existing useful
reduction from all right ideals to cyclic-critical quotients.

More generally, for a fixed right ideal I for which every x has a regular
b with xb in I, the zero-offset assertion `I+HtR=R` for every t!=0 implies

    I+(x+Ht)R=R       for every x and t!=0.              (1.3)

Choose such b, apply the zero-offset assertion to tb, and replace
`1=i+Htbv` by `1=(i-xbv)+(x+Ht)bv`. If I contains a regular element,
right Ore supplies the required b. Formula (1.1) is the original scalar
certificate, not only a quotient-level conclusion.

## 2. An elementary additive counting lemma

**Lemma 3 (finite affine coset avoidance).** Let G be an abelian group,
and let C_1,...,C_m be subgroups, each of index at least m+1. A union of
m cosets, one of each C_i, cannot equal G.

**Proof.** For each i choose q=m+1 elements a_(i,1),...,a_(i,q) in distinct
cosets modulo C_i. Consider the q^m indexed sums

    h=a_(1,j_1)+...+a_(m,j_m).

For each i and each fixed choice of all j_k with k!=i, at most one j_i
puts h in the specified coset of C_i. Thus at most q^(m-1) tuples are bad
for that i. At most m q^(m-1) tuples are bad in total, strictly fewer than
q^m. In fact at least q^(m-1) tuples work. Distinct tuples may have the
same sum; the argument counts tuples and does not assume distinct sums.
An empty bad set can simply be ignored. QED.

This is the abelian finite-coset-avoidance principle of B. H. Neumann;
the elementary counting proof is included so no group-covering theorem is
an opaque dependency. It works in additive characteristic two as well as
zero. The q representatives are ring elements, not scalar parameters.

## 3. Field-free finite affine avoidance in simple rings

For a proper right ideal P and t!=0, write

    C(P,t)={H in R:Ht in P}.

This is an ADDITIVE subgroup; it is generally not a right ideal.

**Lemma 4.** If R is infinite and simple, C(P,t) has infinite additive index.

**Proof.** Suppose its index is finite. Equivalently, the set of additive
cosets `Ht+P`, H in R, is finite. Simplicity gives a finite fullness identity

    1=sum_j u_j t v_j.

For any r, the coset r+P is the sum of the finitely many cosets
`(r u_j t+P)v_j`. Each term ranges over a finite set, so the entire additive
quotient R/P is finite. Right multiplication defines a faithful action of
R on this finite additive group: its kernel is

    {s:Rs is contained in P},

which is a two-sided ideal contained in the proper right ideal P and hence
zero by simplicity. More explicitly the action is an injective homomorphism
from R^op into the finite endomorphism ring of the additive group R/P.
This forces R finite, a contradiction. QED.

**Theorem 5 (simultaneous finite affine avoidance).** Let R be any infinite
simple unital ring. For finitely many proper right ideals P_i, nonzero
right tails t_i and arbitrary offsets x_i, there exists ONE H in R with

    x_i+H t_i notin P_i       for every i.              (3.1)

**Proof.** Each bad-source set `{H:x_i+Ht_i in P_i}` is empty or an additive
coset of C(P_i,t_i). Lemma 4 and Lemma 3 apply. QED.

No Noetherianity, Ore condition, characteristic restriction, embedded field,
or dimension bound is used. The P_i need not be maximal or distinct; the
tails and offsets may differ. The proof gives a finite search among at most
(m+1)^m indexed sums once m+1 representatives modulo each bad subgroup are
supplied. This is not a degree/complexity bound for finding representatives
in an arbitrary presented ring.

In particular, a finite centre is NOT an obstruction to avoiding any finite
list of actual proper right ideals with a common affine source. This does
not establish finite-length cyclicity, epicity in Gabriel quotient strata,
or preservation of the old right ideal during an exchange. Those are
stronger requirements than finitely many nonmembership tests.

## 4. A complete fixed-anchor theorem under finite maximal-overideal tests

**Theorem 6.** Let R be infinite simple and I a proper right ideal with
only finitely many maximal right overideals. For every x in R and t!=0,
there exists H with

    I+(x+Ht)R=R.                                       (4.1)

**Proof.** Apply Theorem 5 to all the maximal right ideals containing I,
with the same x and t in each test. A proper ideal `I+(x+Ht)R` would lie
in one of those maximal right ideals, contradicting (3.1). QED.

**Corollary 7.** Let R be simple unital and d regular. If dR has only
finitely many maximal right overideals, then for every a!=0 and B,

    1=dU+(B+Ha)dV

for some H,U,V. This conclusion needs neither Noetherianity nor Ore.

For a unit d it is immediate. Otherwise R must be infinite: in a finite
ring a regular element is a unit. Apply Theorem 6 with I=dR, x=Bd,
t=ad!=0, and extract the right-ideal membership cofactors. QED.

This is a sufficient criterion, not a claim of new historical scope. It
must not be conflated with finite composition length, or asserted to follow
from right Noetherianity.

For example, in R=A_2(Q) the regular principal ideal x_1 R is contained
in the infinitely many distinct maximal right ideals

    P_c=x_1R+(x_2-c)R,       c in Q.

The quotient is Q[p_1,p_2], with p_i acting by multiplication, x_1 by
partial/partial p_1, and x_2 by c+partial/partial p_2. A suitable derivative
of a highest-total-degree monomial of a nonzero polynomial gives a nonzero
constant, and multiplication then generates all polynomials. Thus the
quotient is simple. The P_c are distinct because two different scalar
values generate 1 together. This familiar supported ring therefore already
lies outside the finite-maximal-overideal criterion at this anchor.

**Necessary shape of a counterexample.** If (1.2) fails at I,t in an
infinite simple ring, then

    R = union_{P maximal, I subset P} C(P,t),            (4.2)

where every subgroup has infinite index and no finite subfamily covers R.
In particular the family of maximal overideals is infinite. If the affine
scalar target fails at d,a,B in a right Ore setting, every choice of the
Ore equation in Section 1 supplies such a zero-offset obstruction with
I=dR and t=adb.

Finite avoidance cannot itself rule out (4.2). In A_1(Q), take I=0 and
t=x. Every product Hxv is different from 1: a nonzero such product has
Bernstein degree deg(H)+1+deg(v)>0. Each HxR is therefore contained in a
maximal right ideal, giving an infinite cover (4.2), although Theorem 5
avoids every finite subfamily. This is NOT a counterexample to Stafford:
I=0 contains no regular element. It proves that the regular-containing
hypothesis must enter a global argument, and that finite satisfiability
cannot simply be promoted to one source for all tests.

## 5. The exact right-ideal exchange obligation

Fix I,t and put J_H=I+HtR. Direct right-ideal arithmetic gives

    J_H strictly contained in J_(H+K)
       iff
    exists v: (H+K)t v-Ht in I,     and Kt notin J_H.    (5.1)

Indeed the first condition is precisely membership of the old generator
in the new ideal. Subject to that inclusion, equality holds exactly when
the new generator `(H+K)t` already belongs to J_H, equivalently Kt in J_H.

Right Noetherianity ensures that the family {J_H} has maximal members.
To conclude that each is R one still has to produce both conditions in
(5.1) whenever J_H is proper. This exchange assertion is equivalent to
(1.2) in the Noetherian setting, not a consequence of ACC proved here.

Merely choosing a correction outside the old ideal does not work. In
A_2(Q), with I=x_1R, t=1, H=x_2 and K=1, both

    J_H=x_1R+x_2R,    J_(H+K)=x_1R+(x_2+1)R

are proper maximal right ideals, they are incomparable, and their sum is R.
Thus even a correction which eliminates the old maximal obstruction can
introduce a different one rather than yield a strict ideal enlargement.

Nor can ACC be applied to the bad-source subgroups C(P,t). Already in
A_1(k), char(k)=0,

    C(xR,x)=k+xR.

To check this, reduce a PBW expression modulo xR to f(p); right
multiplication by x reduces to f'(p). The bad set contains 1 but not p,
because px=xp+1. It is not a right ideal. Its appearance as an additive
subgroup is essential, not a notational choice.

## 6. A successful exchange need not recover its correction separately

There is a short universal ring certificate behind one concrete exchange.
Suppose d,t,s in any ring satisfy

    [d,t]=0,       [s,d]=1,       [s,t]=1,

and set F=st. Then `[F,d]=t` and `F-ts=1`, hence

    1=d(Fs)+F(1-ds).                                   (6.1)

This is a purely ring-theoretic sufficient certificate for `dR+stR=R`;
it is not a claim that suitable s exists for arbitrary inputs.

For R=A_2(Q), take d=x_1, t=x_2, s=p_1+p_2. Starting at H=1, choose
K=s-1, so the new source is F=(H+K)t=st. Then

    F x_1-x_2=x_1 F,       Kt notin x_1R+x_2R.

Thus (5.1) holds with v=x_1, and (6.1) gives an exact final certificate.

This example also tests an unnecessarily restrictive exchange rule. Let
y=x_2 and z=Kt. A sufficient way to retain y is to find b with yb in I
and z in I+zbR. It then follows that `(y+z)b=zb mod I`, so the new source
recovers z and consequently y. But this particular successful correction
cannot obey that rule for ANY such b:

    {b:yb in I}=x_1R,
    z x_1=x_1 z+x_2,
    z(x_1R) subset I+x_2R,       z notin I+x_2R.

The annihilator equality follows directly from PBW: multiplying on the
left by x_2 cannot cancel the x_1-degree-zero part. The last nonmembership
follows from `z=(p_1+p_2-1)x_2=1+x_2(p_1+p_2-1)` modulo x_1R.
Thus z does not belong even to `I+z{x_1R}`, while the mixed exchange itself
works. This refutes necessity of separate correction recovery for a GIVEN
successful exchange, not the existence of some different correction with
that stronger property. It is not a counterexample to the universal target.

## 7. What is still required

The original unrestricted target can now be stated without module machinery
as (1.2), or as the exact strict exchange (5.1). Finite actual right-ideal
tests are solved field-free by Section 3. The unresolved step is obtaining
one source for the infinite family (4.2), using the regular element in I,
or proving a containment-preserving exchange (5.1) without assuming its
conclusion in a disguised lifting/absorption condition.

Noetherianity alone does not make the maximal-overideal family finite,
does not make the bad sets right ideals, and does not make an arbitrary
source replacement monotone. The elementary certificate (6.1) is one
positive mechanism; no universal construction of it is supplied.

The other agent's critical-source and cyclic-extension routes remain
unchanged. This note is an additional ring-theoretic tool and obstruction
analysis, not a competing live status file or a proof promotion.

## Sources and exact-check scope

* Goldie's right Ore theorem is the classical input connecting simple right
  Noetherian rings to Proposition 1. The existing repository's
  `docs/cyclic-critical-reduction-2026-10-31.md` records the module/critical
  reductions; none of their critical-filtration inputs is used here.
* B. H. Neumann, *Groups covered by finitely many cosets*, Publicationes
  Mathematicae Debrecen 3 (1954), 227-242,
  DOI `10.5486/PMD.1954.3.3-4.07`.
  Publisher record: https://publi.math.unideb.hu/paper/2620 .
  Related classical reference: *Groups Covered By Permutable Subsets*,
  J. London Math. Soc. s1-29 (1954), 236-248,
  DOI `10.1112/jlms/s1-29.2.236`. Section 2 supplies the exact abelian
  counting argument needed here, without using a quoted general theorem.
* Existing `docs/anchor-idealizer-boundary.md` and the critical-source note
  contain different warnings about restricting correction operators to
  idealizers. Section 5 instead concerns the source-parameter bad sets;
  Section 6 checks mixed recovery against a separate-recovery restriction.

Run `python3 research/check_ideal_exchange.py`. The standard-library checker
passes 506 exact assertions: a free-associative offset identity and a
wrong-order negative control; 36 explicit Weyl Ore/zero-offset/affine
certificates; exact PBW controls; additive coset counts including
characteristic two and colliding sums; simultaneous affine avoidance in
A_1; and the A_2 incomparability, successful exchange and recovery controls.

Products are never truncated and all coefficients are rational. Finite
searches inside these explicit examples are only regression tests. The
universal statements in Sections 1-6 rest on their written proofs, not on
the number of successful tests. No human review, independent model audit,
Lean build, or novelty determination was performed for this note.
