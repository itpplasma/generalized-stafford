# A fixed localization gives finite-dimensional anchor quotients

In the Nagata differential ring T, every anchor
`d=x+sum_{i=0}^m a_i b^i`, with arbitrary coefficients a_i in C,
nonzero a_m and m>=2, has finite integer right Krull dimension in T/dT.
Consequently the full prescribed affine identity holds at these anchors
for every nonzero tail and every offset. The coefficients may involve
any finite set of the coefficient variables.

2 November 2026. Task W17-T-fixed-localization, mode DISCOVER.
Independent proof-audit PASS, including the simplified annihilator argument
in Lemma 2. No all-anchor or universal theorem,
formalization, or novelty claim.

## 1. Definitions and statement

All modules are right modules; dimension means Gabriel--Rentschler Krull
dimension, with dimension -1 for zero. Use C, eta, epsilon, b, A and T
from [W15-T, Section 1](lane-W15-T-invariant-ideals.md):

```
C=E^{-1}Q[z_1,z_2,...],      A=C[b;eta],      T=A[x;epsilon],
eta(z_1)=0,   eta(z_i)=1+z_{i+1} (i>=2),     epsilon=partial_1,
[x,b]=0.
```

The ring C is a commutative Noetherian domain; every C/uC for nonzero u
has finite integer dimension. Its coordinate derivations extend through
E, and `C[z_1^{-1}]` is eta-simple, meaning it has no nonzero proper
eta-stable ideal ([W15-Q, Lemma 2](lane-W15-Q-quadratic-residue.md)).
T is a simple Noetherian domain with central field Q.

Fix `beta=sum_{i=0}^m a_i b^i` with a_i in C, a_m nonzero and m>=2.
Put

```
d=x+beta,    c=z_1 a_m,    h=Kdim_C(C/cC),    M=T/dT.
```

The coefficient c is nonzero and is not a unit, since z_1 lies in the
first block maximal ideal. Thus h is a nonnegative integer.

**Theorem.** `Kdim_T M <= h+4`. For every nonzero a and every B in T
there are H,U,V in T with `1=dU+(B+Ha)dV`.

## 2. Submodules after one fixed localization

The powers of c form a two-sided Ore set in T. Indeed the commutator
with c lowers total degree in b,x, so iterated commutators eventually
vanish; the binomial commutator identity clears powers of c on either
side. This is the argument of
[W4-C, Theorem 2, Step 0](lane-W4-C-transfinite-testbed.md), with two
commuting operator variables. The localized rings are

```
C_c=C[c^{-1}],    A_c=C_c[b;eta],    T_c=A_c[x;epsilon].
```

The derivations extend by the quotient rule. In C_c both z_1 and a_m
are invertible, so C_c is a further localization of the eta-simple
ring `C[z_1^{-1}]`. It is therefore eta-simple: contraction of any
nonzero stable ideal is nonzero, after clearing a denominator.

Normal form in d identifies `M_c=T_c/dT_c` with A_c as a right A_c-module.
Its T_c-submodules are exactly the right ideals J of A_c stable under
the derivation `D=epsilon+ad_beta`. This holds even though D(C_c) need
not be contained in C_c. Right multiplication by d is `u -> -D(u)`.

**Lemma 1.** Every nonzero D-stable right ideal J of A_c contains a
polynomial monic in b.

*Proof.* Eta-simplicity makes the union of leading-coefficient ideals
equal the whole coefficient ring.

For each q>=0 let Lambda_q be the b^q coefficients of elements of J of
degree at most q. These are ideals of C_c, and right multiplication by
b gives `Lambda_q subset Lambda_{q+1}`. Let Lambda be their union.
For a leading term `u b^q`, the coefficient of degree q+m-1 in its
D-image is

```
m a_m eta(u) - q u eta(a_m).                         (1)
```

All other terms have smaller degree: epsilon does not raise degree and
m>=2. The expression (1) belongs to Lambda. Since Lambda is an ideal,
`q u eta(a_m)` belongs to it as well. Invertibility of m a_m gives
`eta(u) in Lambda`. Thus Lambda is a nonzero eta-stable ideal and equals
C_c. Some Lambda_q contains 1, which is the asserted monic element. QED.

**Lemma 2.** Every quotient of M_c by a nonzero submodule has finite
T_c-length. In particular `Kdim_{T_c} M_c<=1`.

*Proof.* Let J be the corresponding nonzero invariant ideal. A monic
element of degree v in J makes A_c/J finite over C_c, with at most v
generators `1,b,...,b^{v-1}`. Every T_c-subquotient remains finite over
the Noetherian ring C_c and carries the eta-connection given by right
multiplication with b: `nabla(u f)=nabla(u)f-u eta(f)`.
For any finite C_c-module P with this connection, its annihilator is
eta-stable: differentiating `u f=0` shows `u eta(f)=0`.
If P has rank zero over the domain C_c, finite generation gives a
common nonzero annihilator. Eta-simplicity then forces P=0. Every
nonzero subquotient therefore has positive C_c-rank. Rank additivity
bounds T_c-length by v. The description of
descending chains in the definition of Krull dimension now gives the
last assertion. QED.

## 3. Passing a finite bound back to T

**Lemma 3 (uniform torsion bound).** Every finite T-module annihilated
after inverting c has dimension at most h+2. Here finite means finitely
generated, and annihilation after localization means each element is
killed on the right by some power of c.

*Proof.* A finite generating set has annihilators c^{e_i}, so the module
is a quotient of a finite direct sum of T/c^{e_i}T. The total-order
filtration has

```
gr T=C[xi_x,xi_b],
gr(T/c^e T)=(C/c^e C)[xi_x,xi_b].
```

Here xi_x and xi_b are the symbols of x and b. Induced filtrations
preserve strict inclusions of submodules, giving
`Kdim_T(T/c^e T)<=Kdim((C/c^e C)[xi_x,xi_b])=h+2`.
The last equality uses finite commutative dimension and the equality
of the radicals of c^e C and cC. Finite direct sums and quotients preserve
the bound. QED.

**Lemma 4 (finite length after localization).** Let N be a finite right
T-module. If N_c has finite T_c-length, then `Kdim_T N<=h+3`.

*Proof.* In any descending chain of T-submodules, the localized chain
stabilizes, because N_c has finite length. Every subsequent factor
vanishes after localization. It is finite since T is right Noetherian,
so Lemma 3 bounds its dimension by h+2. The definition of Krull dimension
gives `Kdim_T N<=h+3`. QED.

*Proof of the theorem.* In a descending chain of submodules of M, every
factor after the first finitely many has localization of finite length:
this follows from `Kdim M_c<=1` and Lemma 2. Lemma 4 bounds each such
factor by h+3; hence `Kdim_T M<=h+4`.

Finally d is nonzero and regular in the domain T, and Q is an infinite
central field. The fixed-ideal theorem applies to dT with offset Bd and
tail ad, and gives exactly `1=dU+(B+Ha)dV`. QED.

## 4. Scope

The integer bound is uniform at the fixed anchor: its denominator
`c=z_1 a_m` depends only on the leading coefficient of beta. It does not
depend on a later chosen invariant ideal or affine source. This fixed
choice is what permits the dimension estimate in Section 3.

This proves finite quotient dimension for all residues of b-degree at
least two with arbitrary coefficients in C. It does not assert dimension
one before localization, classify all integral submodules, or address
all anchors of T. Residues linear in b with tail-dependent coefficients
are covered separately by [the coefficient-ideal argument](lane-W17-T-linear-coefficients.md).
They are outside this fixed-localization proof: epsilon then contributes
at the same degree as (1), so eta-simplicity no longer gives Lemma 1.

```text
TASK / MODE / RESULT: W17-T-fixed-localization / DISCOVER / audited theorem
CLAIM AND SCOPE: beta in C[b;eta], degree>=2; Kdim(T/(x+beta)T)<=Kdim(C/cC)+4
EVIDENCE: leading ideal after one fixed localization; uniform c-torsion bound
FIRST GAP: none within the stated scope
SURVIVING CONDITIONAL SUFFIX: fixed-ideal theorem supplies every affine witness
NON-CLAIMS: no exact integral lattice, all-anchor or universal theorem
LEDGER: proposed extension of the polynomial-residue producer
NEXT DISTINCT ACTION: combine with the linear coefficient-ideal bound
```
