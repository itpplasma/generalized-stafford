# Additive source selection without a central-field hypothesis

31 October 2026. Completion attempt in the principal-square lane, coordinated
in issue #1. Inspected concurrent work through
`d50a96e66a109228dc0404ad4e0ac2c17e39d0c5`, including issue #2's direct
right-ideal exchange. Those sources and PLAN.md are unchanged.

**Status.** The finite-source theorem and semilocal-quotient corollary below
have complete written proofs. They do NOT establish unrestricted Stafford,
nor remove the central-field assumption from the entire direct-quotient
induction. The linear-algebra input is a form of classical Amitsur theory,
not a new theorem claimed here. The application separates source selection
from containment-preserving activation. No independent review or new Lean
verification is claimed. PLAN.md remains the live programme authority.

## 1. The additive rank lemma

Let D be a division ring, V a finite-dimensional left D-space, W any left
D-space, and L an ADDITIVE subgroup of Hom_D(V,W). Suppose that for every
nonzero v in V the D-span of {T(v): T in L} is infinite-dimensional.

**Lemma 1.** For every finite-dimensional U_0 in W, some T in L induces an
injection V -> W/U_0. Consequently, for every A in Hom_D(V,W), some A+T is
injective modulo U_0.

**Proof.** For finite-dimensional U containing U_0 let r(U) be the maximum
rank of a member of L modulo U. Choose U minimizing this nonnegative integer,
and write r=r(U). Choose A_0 in L of rank r modulo U.

For any C in L, minimality permits B in L of rank r modulo
U+im(A_0)+im(C). Modulo U, im(B) is therefore disjoint from
im(A_0)+im(C), and B still has rank r. Since A_0+B belongs to L and has rank
at most r, its kernel is the intersection of two kernels of codimension r;
hence ker(A_0 mod U)=ker(B mod U). Likewise rank(B+C)<=r, together with the
disjoint images, gives ker(B mod U) contained in ker(C mod U).

Thus every C in L sends ker(A_0 mod U) into U. If r<dim_D V, any nonzero
vector in this kernel contradicts the infinite-span hypothesis. Hence r is
full, proving the first assertion. For the affine assertion first enlarge
U_0 by im(A), and apply the first assertion. QED.

Only addition of maps is used. L need not be closed under multiplication
by any scalars, central or otherwise. This is the evaluation-dual form of
Amitsur's lemma for additive maps from an abelian group to a division-ring
vector space; see the attribution in Section 6.

**Finite simultaneous version.** The same conclusion holds for a finite
list of spaces over possibly different division rings, with one common
additive parameter. Regard the domain and target as modules over the finite
product of the division rings. Replace dimension by composition length in
the proof. All finite-length submodules split. A nonzero common kernel has
a nonzero vector in some factor, where the infinite-span hypothesis gives
the same contradiction. The subgroup of parameterized block-diagonal maps
need only be additive; its parameters need not be independently adjustable.

**Quantitative contrapositive for finite tests.** If every T in L has rank
at most r<dim_D V, there is nonzero v with dim_D span(Lv)<=r(r+1).
More generally, a starting protected space U_0 adds dim_D U_0 to the bound
when r bounds ranks modulo U_0. To see this, choose a maximum-rank A modulo
U. If its kernel is not sent into U by all C, select a witnessing C and
replace U by U+im(A)+im(C). The argument above shows that the maximum rank
must strictly decrease. This step adds at most 2r to dim U; summing over
strictly decreasing positive ranks proves the bound. This nonoptimal bound
is used only for finite regression controls, not as a novelty claim.

## 2. Escape in torsion section modules

Let R be nonzero simple unital and let S be a multiplicative right Ore set
of elements regular on both sides. Let W be an S-torsion right R-module
with a commuting left action of a division ring D. For g!=0 in W and t!=0
in R,

    span_D(g R t) is infinite-dimensional.                    (2.1)

Indeed, if the span were finite-dimensional, a finite D-basis would have
a common right annihilator s in S. Commutation of the D-action with R
would give g R t s=0. The nonzero right submodule gR is faithful, since its
annihilator is a proper two-sided ideal of simple R. Thus ts=0, contrary
to regularity of s and t!=0. No central field is used.

## 3. Simultaneous affine sources in finite-length quotient objects

Let T be the category of S-torsion right R-modules. For finitely many indices
i, let F_i:T -> C_i be exact Gabriel quotient functors with fully faithful
right adjoints G_i taking values in T. Let V_i have finite composition length
in C_i. For q in G_i(V_i), call q epic when F_i(qR) -> V_i is onto.

**Theorem 2.** Given epic q_i in G_i(V_i), arbitrary z_i in G_i(V_i), and
nonzero t_i in R, there is ONE H in R such that every

    z_i + q_i H t_i                                       (3.1)

is epic. This has no centre, characteristic, Noetherianity, or finite Krull
dimension assumption beyond the explicitly stated ring, Ore and finite-length
quotient-object hypotheses.

**Proof.** For each simple composition type Q of V_i put D=End(Q) and
E=Hom(V_i,Q), a finite-dimensional left D-space. The evaluation map

    E -> G_i(Q),   h |-> G_i(h)(q_i)

is injective. More generally a germ y is epic exactly when all these
simple-target evaluation maps at y are injective: a proper image has a
simple quotient; conversely an epimorphism cannot be killed by a nonzero
map to a simple object. The quotient-section adjunction identifies zero
of the image map with zero of the evaluated germ.

For H in R define the D-linear map

    L_H(h)=G_i(h)(q_i) H t_i.

These maps form an additive family. For nonzero h its evaluated vector
G_i(h)(q_i) is nonzero, so Section 2 gives infinite-dimensional span of
{L_H(h):H in R}. The fixed offset h |-> G_i(h)(z_i) has finite-dimensional
image. Apply the simultaneous version of Lemma 1, protecting all these
offset images. Every evaluation at (3.1) is then injective, proving the
claim. All source coefficients H remain in R. QED.

In the finite-integer strata of direct-quotient-descent-2026-10-31.md this
replaces the scalar-pencil SOURCE-SELECTION argument: q_i f b_i with
f=B+Ha is (3.1) with z_i=q_i B b_i and t_i=a b_i. A regular b_i and nonzero
a make t_i nonzero. It does not supply a replacement for the final
containment-preserving scalar pencil in that proof.

The same proof applies to the intrinsic prime setting whenever all nonzero
cyclic submodules of the chosen torsion sections are ordinarily faithful.
This conditional section property, rather than bare primality, is what is
used in (2.1).

## 4. Actual affine certificates for semilocal principal quotients

Here a finitely generated right module C is called semilocal when
C/rad(C) is semisimple of finite length; rad(C) is the intersection of all
maximal submodules. This condition is on the MODULE, not on R.

**Corollary 3.** Let R and S be as above. Suppose right ideals I_1,...,I_m
each contain an element of S, and each R/I_i is semilocal. For any x_i in R
and t_i!=0, there is one H in R such that

    I_i + (x_i+H t_i)R = R      for all i.                (4.1)

**Proof.** The quotients R/I_i are S-torsion by right Ore. Apply Theorem 2
with the identity quotient functor to their finite-length heads, using
the images of 1 and x_i as q_i and z_i. The resulting vector generates
each head. The radical of a finitely generated module is superfluous:
if a proper submodule plus the radical were the whole module, a maximal
submodule containing that proper submodule would give a contradiction.
Thus the vector generates R/I_i itself. QED.

In particular, for a finite list of anchors d_i in S with semilocal R/d_iR,
nonzero a_i and arbitrary B_i, take x_i=B_i d_i and t_i=a_i d_i. Then a
common H and individual U_i,V_i satisfy

    1=d_i U_i+(B_i+H a_i)d_i V_i.                       (4.2)

Zero quotients and unit anchors are harmless. Finite-length principal
quotients satisfy the hypothesis. No bound on the length of R/d_iR itself
is required if its radical quotient has finite length.

This improves the finite-maximal-overideal sufficient criterion of issue #2
as an interface: finitely many maximal submodules imply a finite semisimple
head, but a finite head can have infinitely many maximal submodules. For
example, over A_1(Q), put S_0=R/xR and q=1+x^2R. The two vectors
q(1-xp) and qx are killed by x and identify R/x^2R with S_0 direct_sum S_0:
in PBW coordinates the map is

    (f(p),g(p)) |-> f(p)+x(g(p)-p f(p)) mod x^2R,

with inverse (a(p),b(p)) |-> (a(p),b(p)+p a(p)). Thus this principal quotient
has finite semisimple head but a projective line of maximal submodules,
since End_R(S_0)=Q. Its finite head is covered here, but the finite-maximal-
overideal criterion does not apply. The scope should not be advertised as
historically new without a separate audit.

## 5. The exact boundary: selection is not global containment

Noetherianity does not imply a finite-length head for R/dR. In
R=A_2(Q), d=x_1, the pairwise distinct maximal right ideals

    x_1 R+(x_2-c)R,     c in Q,

give infinitely many pairwise nonisomorphic simple quotients. The quotient
at c is Q[p_1,p_2], with x_1 acting by differentiation in p_1 and x_2 by
c+d/dp_2. The x_2-c action is locally nilpotent on that quotient but
invertible on each finite-degree polynomial subspace for a different
parameter. Consequently these simples are nonisomorphic; a finite-length
head cannot have all of them as quotients. This anchor is not covered by
Corollary 3, although other existing Stafford proofs cover it.

There is also an exact obstruction to substituting arbitrary H for the
central scalar lambda in the direct-quotient proof. In A_1(Q), px-xp=1, take

    d=x, f=0, g=p, L=1.

Then fdL belongs to dR and

    Q=dR+gdLR=xR+pxR=R.

All finite tests on R/Q are vacuous. But with the regular NONCENTRAL
coefficient H=x,

    dR+(f+Hg)dR = xR+xpxR = xR != R.                    (5.1)

Thus the dimension bound supplied by R/Q does not transfer to the new
quotient under an arbitrary additive-source choice. By contrast a nonzero
central scalar lambda gives
lambda*gdL=(f+lambda*g)dL-fdL and hence the needed inclusion. This is a
counterexample to a proposed proof replacement, NOT to Stafford's target;
many other choices of H work in this example.

The other agents' offset normalization and finite critical-source reduction
remain valid. The unrestricted condition still not established is

    I contains a regular element, t!=0
       ==> exists H: I+HtR=R,

or equivalently the constrained principal-square certificate from issue #1.
Lemma 1 does not apply to infinite-dimensional simple-target test spaces,
and Noetherianity does not silently make those spaces finite. Neither a
full-ordinal-length submodule nor success in a finite Gabriel stratum can
be substituted for equality of the actual module. This note therefore
closes the finite-source-selection subproblem, not the unrestricted proof.

## 6. Attribution and verification

The additive rank lemma is classical Amitsur theory. The precise abelian-group
version is recorded as Theorem 4.2.7 in K. I. Beidar, W. S. Martindale III and
A. V. Mikhalev, *Rings with Generalized Identities*, Marcel Dekker, 1996,
pp. 136-138. It states the corresponding evaluation result modulo an
arbitrary finite-dimensional subspace. The elementary maximum-rank proof
above is included to expose every hypothesis and the finite simultaneous
extension, not to claim a new independence theorem.

The primary lineage is S. A. Amitsur, *Generalized polynomial identities and
pivotal monomials*, Transactions of the AMS 114 (1965), 210-226,
DOI 10.2307/1993998. R. Meshulam and P. Semrl, *Locally linearly dependent
operators*, Pacific Journal of Mathematics 203 (2002), 441-459, discusses
and improves finite-rank versions, including finite fields:
https://msp.org/pjm/2002/203-2/pjm-v203-n2-p10-s.pdf .

Companion finite controls: research/check_additive_rank_sources.py.
These check finite additive families, affine offsets, protected images,
the rank-drop implication, finite-field scalar failures and ordered Weyl
identities. They do not verify infinite-dimensional escape, Gabriel
localization or the universal theorem by exhaustive computation. No
independent reviewer or Lean verifier has checked this note.
