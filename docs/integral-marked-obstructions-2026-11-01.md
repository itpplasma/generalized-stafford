# Integral principal squares: additive invariants and the surviving mark

1 November 2026. Falsifier-lane deductions checked by the controller against
the complete arguments and the cited primary-author normal-form statement.
No counterexample to unrestricted S is obtained. The point is to identify
which integral information an obstruction must retain.

## 1. Additive torsion invariants cannot obstruct an unmarked square

Let R be any ring and d an element for which left multiplication by d is
injective. Put C_n=R/d^nR for n>=1. There is an exact sequence of actual
right R-modules

    0 -> C_1 --i_n--> C_(n+1) --pi_n--> C_n -> 0,

where

    i_n(r+dR)=d^n r+d^(n+1)R,
    pi_n(r+d^(n+1)R)=r+d^nR.

Both maps are well-defined and right linear. If d^n r=d^(n+1)s,
injectivity of left multiplication by d^n gives r=ds, proving injectivity
of i_n. Its image d^nR/d^(n+1)R is exactly the kernel of pi_n.

For n=1 this sequence and the split direct-sum sequence give

    [(R/dR) direct_sum (R/dR)] = 2[R/dR] = [R/d^2R].      (1)

The equality holds in the Grothendieck group of finitely generated modules,
or in any exact subcategory containing the displayed sequences. In the
simple right Noetherian setting with d regular, all these modules are
finitely generated Goldie-torsion. Thus (1) already holds in the
Grothendieck group of the ACTUAL torsion exact category. It does not result
from making d invertible.

More generally, any isomorphism invariant valued in a commutative monoid
and additive on short exact sequences gives the principal square the same
value as the cyclic module R/d^2R. Such an invariant cannot prove that
the square is noncyclic by excluding its value from values of cyclic
modules. This rules out that use of additive torsion K_0, additive divisor
classes, Euler characteristics and additive rank vectors.

The assertion does not exclude non-additive invariants or invariants that
genuinely retain a distinguished source, map or extension. Forgetting those
data is exactly the limitation being proved.

## 2. A one-sided principal class has cyclic unmarked squares

### The imported normal form

Cohn's *Free Ideal Rings and Localization in General Rings* (2006),
printed p.106, extends Theorem 1.4.7 to right principal Bezout domains.
Consecutive nonzero diagonal entries satisfy
e_iR contains cR contains e_(i+1)R for a right invariant c
(Rc contained in cR). The book attributes this extension to Cohn,
*Right Principal Bezout Domains*, JLMS 35 (1987), 251--262.
It also gives the scope of right principal domains that are Ore on both
sides. Right Noetherianity alone is not being used to infer left Ore.

Primary-author source:
[book, pp.80--82 and 106](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/cohnfr.pdf);
[1987 paper metadata](https://doi.org/10.1112/jlms/s2-35.2.251).
The author's book statement was checked directly. The original 1987 proof
was not available in full and is not independently reproved here.

### The integral deduction

Let R be a simple right principal Bezout domain, and d!=0. Applying the
normal form to dI_2 gives invertible matrices P,Q over R such that

    P(dI_2)Q=diag(e_1,e_2),
    e_1R contains cR contains e_2R,

with e_1,e_2 nonzero and c right invariant. Nonzeroness of the diagonal
entries follows from the rank over the division ring of right fractions;
this rank check is the only localization in the argument.

Since cR is a nonzero two-sided ideal, simplicity forces cR=R. Hence
e_1R=R and e_1 is a unit, since R is a domain. Taking cokernels of the
actual matrices OVER R yields

    (R/dR)^2 is isomorphic to R/e_2R.                     (2)

The existing [principal-square reduction](principal-square-extension-route-2026-10-31.md)
then gives cyclicity of every finitely generated Goldie-torsion module
in this class. No atomicity, finite length, finite integer dimension,
infinite centre or left Noetherianity is added to the deduction.

Thus a simple right principal Bezout domain cannot refute S by having
a noncyclic unmarked principal square. This does not establish the
prescribed affine mark and does not exclude such a ring as a marked
counterexample.

### Why the one-sided non-atomic class matters

Cohn's separate finite-length argument in Proposition 1.4.12, printed p.85,
assumes atomicity. It cannot be used by simply dropping that assumption.
The broader matrix theorem is the input used in (2).

Cohn's own 1986 Oberwolfach abstract describes a simple semifir obtained
from a tensor ring by universal matrix localization. Appropriate
Jategaonkar starting rings yield right principal Bezout domains of
arbitrary Krull dimension. This gives a concrete candidate family beyond
finite-length quotient arguments; it does not prove any marked obstruction.

Primary construction description:
[Oberwolfach 18/1986, printed p.4](https://oda.mfo.de/bitstream/handle/mfo/876/full-text.pdf?isAllowed=y&sequence=1).
Full construction bibliographic source:
[Cohn, The Rational Hull of a Semifir, JLMS 35 (1987), 263--275](https://doi.org/10.1112/jlms/s2-35.2.263).
No fresh proof of the construction or its inert-embedding theorem is claimed.

## 3. The prescribed mark is an exact restriction on the left multiplier

For nonzero d,a in a domain and arbitrary B, form the integral matrix

    T = [[d, Bd], [0, ad]].

In the simple right principal Bezout class, normal form supplies a first
left row (p,q) and right cofactors u,v with

    1 = p d u + (p B + q a) d v.                         (3)

The row (p,q) is unimodular. Normal form does not say that p is a unit.

If p can be chosen to be a unit, multiply (3) on the left by p^(-1)
and on the right by p. The ordered result is

    1 = d(up) + (B+p^(-1)q a)d(vp),

which is S, with H=p^(-1)q, U=up and V=vp.

Conversely, S says exactly that the first row of

    [[1,H],[0,1]] T

is unimodular. Right Hermite completion puts this row into (1,0);
clearing the lower-left entry completes the diagonalization without
changing the first row of the left multiplier. The required completion
is available in the stated Bezout class.

Therefore the surviving question for this candidate family is whether
one can obtain a diagonal reduction whose first left-row coefficient
is a unit. This is an exact form of the prescribed constraint, not a
new producer or a weaker proved assumption.

A nonunit p in one chosen normal form does not prove that every permitted
reduction fails. No invariant retaining this restriction, and no verified
input with universal failure, is supplied here.

## 4. A fullness-length falsifier and its finite-matrix limitation

For nonzero c in a simple unital ring, let ell_R(c) be the least number
of two-sided multiples of c whose sum is 1. S at d=c, a=1 and B=0 gives

    1=cU+HcV,       hence ell_R(c)<=2 for every regular c. (4)

Thus a verified simple right Noetherian ring with a REGULAR c satisfying
ell_R(c)>=3 would refute S. No converse is claimed: a two-term fullness
identity need not have first left coefficient 1 or retain the affine tail.

The one-sided principal Bezout class in Section 2 cannot supply this
falsifier. The first unit entry in a normal form of cI_2 is already a sum
of two two-sided multiples of c.

There is also a general representation screen.

**Proposition.** If R is a nonzero simple right Goldie ring and
phi:R->M_n(D) is a unital homomorphism, with D a division ring, then
phi(c) is invertible for every regular c in R.

**Proof.** Give W=D^(1 by n) its left D-action and right R-action through
phi. Its right Ore torsion submodule

    T={w in W: ws=0 for some regular s in R}

is also a left D-subspace, since the actions commute. A finite left
D-basis of T has a common regular right annihilator s, by right Ore.
Thus Ts=0. If T were nonzero, Ann_R(T) would be a nonzero proper
two-sided ideal: it contains s and excludes 1. Simplicity forces T=0.
For regular c, right multiplication by phi(c) is therefore an injective
left D-linear map on finite-dimensional W. It is bijective, so phi(c)
is invertible. QED.

In M_n(D) the matrix e_11 needs n fullness terms by rank, but is singular
when n>1. The proposition shows that embedding a simple right Noetherian
domain into a finite matrix division ring cannot repair this example
while leaving the proposed regular anchor rank deficient. It does not
make the matrix inverse an element of the original ring.

For \(R\) of Goldie rank \(n\), a rank-\(r\) element \(a\) with
\(\ell_R(a)>\lfloor n/r\rfloor+1\) also refutes S. At \(r=n\) this
recovers (4)'s obstruction. In the first Weyl algebra every nonzero
nonunit has length two, answering Cohn's remark about this example.
[Rank bound and Weyl proof](lane-W32-F-fullness-rank.md) · [Cohn, §2, p. 303](https://link.springer.com/content/pdf/10.1007/s00012-005-1908-2.pdf#page=3)

## 5. Evidence and the next falsifier requirement

The additive obstruction in Section 1 is proved without a literature
premise. Section 2 imports only the stated one-sided normal form and
deduces (2) integrally; the controller separately checked both the
primary statement and the deduction. Section 3 was checked with the
displayed order of d, a and the right cofactors.
The regular-anchor fullness implication and representation screen in
Section 4 were checked directly by the controller; their only ring-theory
input is the regular right Ore property.

A future obstruction must retain non-additive or marked information.
Ordinary torsion cyclicity, an additive class, and one unsuccessful
normal-form run are insufficient. The candidate ring must still be
verified simple and right Noetherian and the anchor regular before
universal failure is asserted.

There is no new Lean build, human review, terminal counterexample or
external priority claim.
