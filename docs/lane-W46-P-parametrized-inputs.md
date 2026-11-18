# A counterexample criterion from bounded inputs

Let \(R\ne0\) be a simple right Noetherian ring with centre \(k\).
For a field extension \(L/k\) write \(R_L=R\otimes_k L\).
An admissible triple in a ring consists of a two-sided regular
element \(d\), a nonzero \(a\) and any \(B\). A certificate is a
triple \((H,U,V)\) satisfying
\[
                     1=dU+(B+Ha)dV.                                       \tag{1}
\]
Fix a finite-dimensional \(k\)-subspace \(V_0\subset R\).

**Theorem.** If no finite-dimensional \(k\)-subspace \(W\subset R\)
contains all three entries of some certificate for *each* admissible
triple in \(V_0^3\), there is a finitely generated field extension
\(L/k\) and an admissible triple in \((V_0\otimes_k L)^3\) with no
certificate in \(R_L\). The ring \(R_L\) is simple and right
Noetherian. One can take \(L\) to be the function field of a closed
irreducible subvariety of \(V_0^3\) with dense admissible \(k\)-points.

*Proof.* Look for a solution at the generic point of each closed
subvariety. A successful generic solution gives coefficient formulas
on a nonempty open set. Noetherian induction then either covers
the admissible triples or produces the stated counterexample.

First, every \(R_L\) is simple. In a nonzero ideal take a nonzero
sum \(\sum_{i=1}^m r_i\otimes c_i\) of minimal length, with the
\(c_i\) independent over \(k\). Using a finite expression for 1 in
\(Rr_1R\), sum left and right multiples to make the first coefficient
1. The result remains nonzero by independence. Its commutator with
any element of \(R\) has length less than \(m\), hence vanishes.
Therefore all its coefficients belong to \(k\), and the ideal contains
a nonzero scalar in \(L\). For finitely generated \(L/k\), choose a
finite transcendence basis. Tensoring with its rational function field
localizes a polynomial ring over \(R\) at central polynomials, hence
preserves right Noetherianity. The remaining finite field extension
makes \(R_L\) a finite free right module over this Noetherian ring,
which gives the ascending chain condition on right ideals of \(R_L\).

View \(V_0^3\) as an affine space over \(k\) and write \(G\) for its
admissible \(k\)-points. Let \(Y\) be a reduced closed irreducible
subvariety on which \(Y(k)\cap G\) is dense. Read the three universal
inputs at its generic point, with \(L=k(Y)\). The value of \(a\) is
nonzero there because it is nonzero at an admissible point. If \(d\) had a
nonzero left or right annihilator in \(R_L\), clear central
denominators and write that annihilator in a finite \(k\)-basis of
its coefficient span in \(R\). Some coefficient function is nonzero.
Specializing at an admissible point where it stays nonzero would
give a nonzero annihilator of the regular value on that side.
Thus the generic triple is admissible.

If it has a certificate in \(R_L\), expand the three witnesses in
finite \(k\)-linearly independent coefficient sets of \(R\) and
invert a common nonzero denominator in \(k[Y]\). Equation (1) holds
over that open subset: \(R\otimes_k k[Y]\) injects into \(R_L\).
Every point there has the specialized certificate, lying at each
\(k\)-point in the same finite-dimensional \(k\)-subspace of \(R\).

Start with the closure of \(G\) and use its finitely many irreducible
components. On each component the admissible points are dense,
since its complement of the other components is open in the closure.
After removing a successful open subset, take the closure of the
remaining admissible points in that component and repeat.
Noetherian induction gives finitely many such open pieces if every
generic triple encountered is soluble. Their finitely many
coefficient spans sum to the required \(W\), proving the theorem.

**Uniform certificates in the three geometric classes.** For each
of the following \(k\)-algebras \(A\), every fixed finite-dimensional
input space admits a finite-dimensional witness space. More precisely
the admissible triples are covered by finitely many locally closed
pieces carrying rational coefficient formulas for (1), regular on
their respective pieces. This statement also holds for lists of any
fixed finite length with one common multiplier.

1. The Weyl algebra \(A_n(k)\), for \(k\) of characteristic zero.
2. The ring of \(k\)-linear differential operators on a smooth
   integral affine variety over such a field.
3. A simple infinite-dimensional \(k\)-algebra in characteristic zero with
   an exhaustive multiplicative filtration \(F_0=k\subseteq F_1\subseteq\cdots\)
   by finite-dimensional subspaces, whose associated graded ring is a
   commutative affine domain of finite Krull dimension.

Indeed the preceding specialization and induction only require
solubility at the function fields encountered. When \(Y(k)\) is dense,
every \(k\)-algebra \(C\) that is a domain remains one after tensoring
with \(k(Y)\). Otherwise specialize two nonzero
factors of a zero product at a common point where each has a
nonvanishing coefficient, contradicting the domain property of \(C\).

For Weyl algebras the defining relations and the monomial basis
commute with scalar extension. For a smooth affine coordinate
ring \(C\), smoothness persists over \(L=k(Y)\), and the preceding
argument gives integrality. Differential operators commute with this
scalar extension: the operators of order at most \(j\) are
\(\operatorname{Hom}_C((C\otimes_k C)/I^{j+1},C)\), where \(I\)
is the kernel of multiplication. The first module is finitely
presented over \(C\) since \(C\) is affine Noetherian and differences
of a finite set of algebra generators generate \(I\). A finite
presentation and flatness of the field extension commute this Hom
with base change. Taking the union gives the full operator ring
over \(L\).

In the filtered case degrees of nonzero products add, so every
unit has degree zero. A nonzero central element is a unit by
simplicity, hence the centre is \(k\). The simplicity argument
above now applies to \(A_L\). Its associated graded ring is the
scalar extension of the original one by flatness, and stays an
affine domain by density. The remaining filtration hypotheses
and infinite dimension persist.

At each \(0\ne e\in A_L\), Stafford38 or Global Stafford supplies
\(1=eu+Hev\) in its class. In the filtered class take \(B=0,a=1\)
in Symplectic Target A over \(L\). The
[right denominator construction](lane-W46-W-common-weyl-direction.md)
gives one common multiplier for each finite list over the resulting
right Ore domain. For lists use the product parameter space in the
same induction. This argument supplies no numerical bound on
cofactor degrees. [Stafford38, Theorem 1.1](https://github.com/itpplasma/stafford38-formal/blob/4c982e2e1d8dafa0269d0ad31879340c4239bb60/Challenge.lean#L313-L330) · [Global Stafford, compared statement](https://github.com/itpplasma/global-stafford-formal/blob/b9fe86341ddf72b90f520c2e0aa11e8213fc4110/Challenge.lean#L70-L78) · [Symplectic Stafford, Target A](https://github.com/itpplasma/symplectic-stafford-formal/blob/0e55a8059cc923ef39d6ddb66c5b6f6a2682b46b/SymplecticStafford/Paper/Induction.lean#L443-L447)

For a counterexample using the theorem, the inputs must stay in one
finite-dimensional space and every possible choice of the three
witnesses must escape a proposed bound at some input. Growth of
cofactors for a preassigned multiplier alone leaves this criterion
open. Over a finite centre the slice itself is finite, so individual
solubility there already gives a common witness space.
