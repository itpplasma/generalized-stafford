# Finite reduction to zero-offset cyclic-critical source tests

31 October 2026. Complete written equivalence with independent model audit.
This is an exact reduction, not a proof of the unrestricted scalar law.
The proof has no field, finite-dimensionality, domain, left-Noetherianity,
or transfinite-induction assumption.

All modules are unital right modules. A regular element is regular on both
sides. A nonzero module K of ordinal Gabriel--Rentschler dimension alpha is
critical if every quotient by a nonzero submodule has dimension less than
alpha. The zero quotient is allowed. A cyclic critical torsion module is
a module of the form R/I which is critical and killed elementwise by regular
elements.

## 1. Two exact reduction theorems

**Theorem S.** Let R be a nonzero simple unital right Noetherian ring. The
following conditions are equivalent.

1. For every regular d in R, every nonzero a in R, and every B in R there
   exist H,U,V in R such that `1=dU+(B+Ha)dV`.
2. For every finitely generated Goldie-torsion right R-module C, every
   x in C and every nonzero a in R, there is h in C with `C=(x+ha)R`.
3. For every cyclic critical Goldie-torsion right R-module K and every
   nonzero t in R, there is k in K with `K=(kt)R`.
4. For every proper right ideal I containing a regular element such that
   R/I is critical, and every nonzero t in R, there is H in R such that
   `R=I+HtR`.

**Theorem P.** Let R be a nonzero prime unital right Noetherian ring.
The following conditions are equivalent.

1. For every regular d, every nonzero a, and every B, some H makes
   `dR+(B+Ha)dR` contain a nonzero two-sided ideal.
2. For every finitely generated Goldie-torsion C, every x in C and every
   nonzero a,
   there are h in C and a nonzero two-sided ideal J such that
   `CJ` is contained in `(x+ha)R`.
3. For every cyclic critical Goldie-torsion K and every nonzero t, there
   are k in K and a nonzero two-sided ideal J with `KJ` contained in `(kt)R`.
4. For every proper right ideal I containing a regular element such that
   R/I is critical, and every nonzero t, some H makes `I+HtR` contain a
   nonzero two-sided ideal.

The two statements are different: in Theorem P the residual quotient may
be nonzero. In Theorem S simplicity forces every nonzero annihilating ideal
to equal R. Neither theorem asserts that condition 3 follows from the ring
hypotheses.

## 2. A finite filtration by cyclic critical factors

Every nonzero Noetherian module has ordinal Krull dimension and has a
critical submodule. Here is the elementary critical-submodule argument,
using the standard exactness and descending-chain definition of Krull
dimension. Among dimensions of nonzero submodules choose the least alpha,
and a submodule N with that dimension. Every nonzero submodule of N has
dimension alpha. If none is critical, one can recursively choose a strictly
descending chain `N=N_0>N_1>...` such that every `N_i/N_(i+1)` has dimension
alpha. This contradicts dimension alpha of N: its defining chain property
requires the successive factors eventually to have dimension less than
alpha. Thus some nonzero submodule K is alpha-critical.

Every nonzero submodule L of a critical module K is critical. First its
dimension equals that of K: the exact sequence with nonzero L has
`dim(K/L)<dim K`, forcing `dim L=dim K`. For any nonzero L' contained in L,
`L/L'` embeds in `K/L'`, which has smaller dimension. Consequently any
nonzero cyclic submodule of K is critical.

Now start with M_0=0 in a Noetherian module M. If M/M_i is nonzero, choose
a nonzero cyclic critical submodule of M/M_i and let M_(i+1) be its inverse
image. An infinite continuation would contradict ACC in M. Therefore

    0=M_0 < M_1 < ... < M_m=M

is a FINITE filtration with cyclic critical factors. No bound on their
ordinal dimensions is needed. If M is Goldie-torsion, so are all factors,
because Goldie torsion is hereditary and closed under quotients.

The factors need not be arranged by dimension. Their number is finite by
ACC, not because a limit ordinal has been approximated by a finite integer.

## 3. The extension calculation retaining the affine tail

We give one calculation that covers both theorems. Let C be a finitely generated
Goldie-torsion module, K a cyclic critical submodule, and fix x in C and
nonzero a in R. Assume condition 3 is available for K.
Suppose the quotient induction gives a lift

    c=x+ha,             C I contained in cR+K,             (E1)

where I is a nonzero two-sided ideal (take I=R in the exact simple case).
Because c is Goldie-torsion, choose regular b with cb=0. Since b is right
regular and a is nonzero, `ab` is nonzero. Apply the zero-offset source
condition in K, with this precise tail, to get k in K and nonzero ideal J
such that

    KJ contained in (kab)R.                               (E2)

Define

    z=c+ka=x+(h+k)a.

The ordered identity `zb=kab` gives `KJ` contained in `zR`. Also

    cRJ=(z-ka)RJ contained in zR+KJ contained in zR,

because J is a two-sided ideal and k belongs to K. Multiplying (E1) on the
right by J therefore gives

    C I J contained in zR.                               (E3)

Primality makes `IJ` nonzero. In the simple exact case I=J=R, so (E3)
is `C=zR`.

There are no reordered noncommuting factors: the new tail is `ab`, the
recovering relation is `zb=kab`, and the annihilator product is `IJ` in
that order. No endomorphism or quotient-section lift is involved: h is an
ordinary lift of an element of C/K and k is an element of the actual K.

## 4. Proofs of the equivalences

For completeness, the scalar-to-module equivalence is recalled here from
[scalar compression](scalar-compression.md), rather than assumed as a new
input. For a right ideal L, `Ann_R(R/L)` is the largest two-sided ideal in L.
A finite family of Goldie-torsion elements has a common regular right
annihilator, by the right Ore property.

Assume condition 1. For torsion elements c,u choose a common regular b
with cb=ub=0. Apply the B=0 case to obtain a nonzero ideal J contained in
`bR+HabR`, with J=R in the exact case, and set z=c+uHa. If
`j=bv+Habw` belongs to J, then `uj=uHabw=zbw` belongs to zR.
Since HaJ is contained in J, `cj=zj-uHaj` also belongs to zR. Replacing j
by rj proves `(cR+uR)J` is contained in zR. Successively merge a finite
list of generators of C, starting with x. If the previous stage has
`C_old I` contained in cR, the new one has

    (C_old+uR) I J contained in (cR+uR)J contained in zR.

Every new source is c+uHa and therefore remains in x+Ca. The ordered
product IJ is nonzero by primality. This proves condition 2; in the simple
exact case all these ideals equal R.

Conversely, apply condition 2 to C=R/dR, offset Bd+dR and nonzero tail ad.
The resulting h=H+dR gives precisely the residual
`R/[dR+(B+Ha)dR]`, proving condition 1. Condition 2 immediately implies
condition 3 by taking x=0.

For condition 3 implies condition 2, choose the finite cyclic-critical
filtration of C from Section 2 and induct on its length. The zero module
uses h=0 and ideal R. For a nonzero C, its first nonzero filtration term K
is cyclic critical. The quotient has a filtration one term shorter, so
the induction hypothesis supplies (E1). Condition 3 in K supplies (E2).
Section 3 completes the induction in one finite extension step. In the
simple case this reconstructs an exact generator; in the prime case it
reconstructs an explicit nonzero annihilator product.

To see conditions 3 and 4 of Theorem S are equivalent, choose a cyclic
generator of K and write K=R/I. Goldie torsion of K is equivalent to I
containing a regular element: one implication uses the annihilator of
1+I, the other right Ore. The equation `K=(kt)R`, with k=H+I, is exactly
`1` in `I+HtR`. In the prime case the residual is
`K/(Ht+I)R = R/(I+HtR)`, whose nonzero annihilator is equivalent to a
nonzero ideal contained in I+HtR. This proves condition 4 of Theorem P.

## 5. Turning a critical obstruction into an actual counterexample

Suppose a proper right ideal I contains a regular element and K=R/I is
critical. Let t be nonzero. If no `(Ht+I)R` equals K, choose ANY regular
d in I and put a=t, B=0. A scalar certificate

    1=dU+HtdV

would give `1+I=(Ht+I)dV`, making `(Ht+I)R=K`, a contradiction. Thus
failure of the cyclic-critical source test provides an actual counterexample
to the requested simple-ring law, with a regular anchor and zero offset.

There is an equally direct prime-ring statement. Suppose for every H the
quotient `K/(Ht+I)R` has zero ordinary two-sided annihilator. If a nonzero
ideal J were contained in `dR+HtdR`, then for each r in R and j in J,
the element rj belongs to J and has such an expression. Modulo I this gives

    (r+I)j in (Ht+I)R.

Hence `KJ` is contained in `(Ht+I)R`, contrary to the assumed zero
annihilator. Therefore the same triple (d,t,0) fails prime TA.

Conversely, either unrestricted law can fail only if the corresponding
cyclic-critical zero-offset test fails, by the proved finite reduction.
This is a reduction of a genuine counterexample problem, not a claim that
an exhibited failed pencil or failed lift is such a critical obstruction.

## 6. What has and has not been removed

The global assembly needs no independent arbitrary-ordinal descent or
finite-centre activation. A solution of every cyclic-critical source test
would close it by finitely many ordinary module extensions. This does not
solve those tests: cyclic critical modules may have arbitrary ordinal
dimension, and criticality only guarantees that a nonzero generated
submodule has a quotient of smaller dimension. It does not guarantee that
the generated submodule is the whole module. Replacing that proper quotient
by zero is exactly the remaining unsupported implication.

In particular, for simple R the sharply isolated open implication is:

    I contains a regular element, R/I is nonzero critical, t!=0
       ==> exists H: I+HtR=R.

For prime R replace equality by the requirement that the corresponding
residual cyclic quotient have a nonzero two-sided annihilator.

## 7. A critical endomorphism shortcut already fails in the first Weyl algebra

Let R=A_1(k), with characteristic-zero k and `px-xp=1`, and put
I=xR, t=p. PBW gives a filtration with associated graded k[x,p], proving
that R is a Noetherian domain. For a nonzero two-sided ideal, choose a
nonzero element of least Bernstein degree. Its commutators with x and p
have lower degree and therefore vanish. In PBW coefficients those
commutators are the two formal partial derivatives, so the element is a
nonzero scalar. The ideal is R; thus R is simple.
The module K=R/I is k[p], with right p acting by multiplication
and right x by differentiation. It is simple: differentiation takes a
nonzero polynomial to a nonzero constant, and multiplication by p generates
every polynomial. Hence K is cyclic critical and torsion. The regular
element x lies in I.

Its left idealizer is `E={u:uI subset I}=k+xR`. Indeed, uI is contained
in I exactly when ux belongs to I, and the latter says that the derivative
of the polynomial representing u+I is zero. Therefore `End_R(K)=E/I=k`.
Nevertheless,

    Rp intersect E subset I.

Modulo I every Hp is a polynomial in p with zero constant coefficient;
an idealizer class is constant, so satisfying both requirements forces zero.
Thus no nonzero prescribed-tail candidate can be obtained by applying an
endomorphism of K to its original generator. The critical source property
itself holds: `1=px-xp` belongs to pR+xR, so H=1 works. A successful new
generator may have a different annihilator. This refutes only restricting
critical source selection to integral idealizer endomorphisms.

## Sources and verification boundary

The critical-module inputs are classical. See G. Brookfield, *The length
of Noetherian modules*, Communications in Algebra 30 (2002), 3177--3204,
Section 4 and the discussion following Theorem 4.6,
https://www.calstatela.edu/sites/default/files/length.pdf.
For a current primary use with an explicit reference to the standard
critical-submodule lemma see K. A. Brown, P. A. A. B. Carvalho and
J. Matczuk, *Critical and injective modules over skew polynomial rings*,
J. Pure Appl. Algebra 227 (2023), 107441, introductory Section 1.2,
https://eprints.gla.ac.uk/299319/2/299319.pdf. It cites McConnell--Robson,
Lemma 6.2.10. These sources supply critical theory, not the source test.

The finite critical filtration, ordered extension calculation and both
counterexample transfers received an independent adversarial model audit.
The lead researcher also checked the complete assembled equivalences.
This note does not claim historical priority for its module-theoretic
ingredients. No Lean build or human review was performed, and the universal
problem is not resolved. In particular no formal theorem here assumes the
unproved critical source condition and labels the result an unconditional
proof of Stafford or TA.
