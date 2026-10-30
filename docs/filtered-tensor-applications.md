# Global generation from geometrically integral filtered symbols

Finite-type geometrically integral commutative symbols supply the structural
hypotheses of the [tensor-content generation theorem](tensor-content-generation.md).
Consequently maximum closed-fibre rank plus one bounds generators globally
for scalar extensions of smooth affine differential-operator rings and
suitable simple filtered quantizations, without a central-dimension term.
The coefficient ring may be singular or nonreduced. Simplicity and the centre
of the original algebra remain explicit inputs.

## 1. The filtered scalar-extension theorem

Let k be an infinite field and A a nonzero simple unital k-algebra with
centre Z(A)=k. Suppose A has an exhaustive increasing filtration F_i A by
k-subspaces, indexed by nonnegative integers, with F_(-1) A=0,
1 in F_0 A and F_i A F_j A contained in F_(i+j) A. Assume

    G=gr_F A

is a commutative finitely generated geometrically integral k-algebra.
Here geometric integrality means that G tensor_k K is a domain for every
field extension K/k. There is no assumption that F_0 A=k or that the
filtration pieces have finite dimension over k.

Let C be a nonzero commutative Noetherian k-algebra and set R=A tensor_k C.
For every such C, R is left and right Noetherian and every residue algebra
A tensor_k (C/m), for m maximal in C, is a domain. If A is different from k,
A also contains an element transcendental over k. For this case R therefore
satisfies all localization hypotheses of the tensor-content theorem.

If dim C is finite, every principal right quotient of R has finite integer
right Gabriel--Rentschler Krull dimension. The generation conclusions of
the tensor-content theorem therefore apply, using the
[relative full-Ore generation theorem](relative-full-ore-2026-10-30.md).
These conclusions are derived from those two theorems; the structural
verification below does not use a Stafford identity.

For clarity, write mu_B(N) for the minimum number of generators of a
finitely generated right module N over B. For m maximal in C put

    D_m=Frac(A tensor_k (C/m)),
    z_m(M)=dim_(D_m)(M tensor_R D_m),
    q(M)=max_m z_m(M),
    j=dim MaxSpec(C).

The division ring D_m is the classical quotient of the Noetherian residue
domain, and MaxSpec(C) has the induced Zariski topology. If A is different
from k and dim C is finite, every finitely generated right R-module M obeys

    q(M) <= mu_R(M) <= q(M)+1.

This is the global bound, with no semilocality assumption or cost depending
on central dimension. The maximum exists because the fibre ranks are
nonnegative integers bounded by a finite generating tuple. When A differs
from k, the primitive localization T of the tensor theorem satisfies

    mu_T(N)=max_m dim_(D_m)(N tensor_T D_m)

for every finitely generated T-module N and every Noetherian C, even
without finite dim C. The tensor matrix pivot proves
this equality; finite dim C supplies the principal-quotient condition
needed to reconstruct M over R.

The weaker classical comparison is

    sup_m z_m(M) <= mu_R(M) <= sup_m z_m(M)+j+1.

If every z_m(M) vanishes, M is cyclic. For semilocal C the classical
comparison agrees with q(M)+1. The classical positive-support estimate
remains the one in Section 5 of the tensor-content theorem.

The strict two-sided-spectrum bound also follows. Let Spec_2(R) be the set
of two-sided prime ideals of R. For P in this set, write Q_P for the
classical Goldie quotient of R/P and define normalized Goldie rank by

    rho_P(M)=length_(Q_P)(M tensor_R Q_P)/length_(Q_P)(Q_P).

Here length means composition length. Let clKdim(R/P) be the supremum of
lengths of chains of two-sided prime
ideals in R/P. Then

    mu_R(M) <= sup_(P in Spec_2(R))
                  [floor(rho_P(M))+1+clKdim(R/P)].

This is the strict formula proved in Section 6 of the tensor-content
theorem. The sharper ceiling formula in the dimension-equality case is
specified separately in the [two-sided-dimension frontier](two-sided-dimension-frontier.md).
If A=k, R=C instead belongs to the
classical commutative Forster--Swan theorem, without the additional
Stafford generator. This case is separated in the proof below.

## 2. Verification of the structural hypotheses

Give R the filtration F_i R=(F_i A) tensor_k C. Tensoring vector spaces
over k is exact, so the induced graded identification is multiplicative:

    gr R=G tensor_k C.

Choose h generators of G as a k-algebra. The induced surjection
C[y_1,...,y_h] -> G tensor_k C proves that gr R is Noetherian. Leading-symbol
lifting therefore proves that R is right Noetherian: for a right ideal I,
choose finitely many homogeneous generators of gr I and lift them to I.
Subtracting their lifted combinations lowers the filtration degree of any
element of I, and the nonnegative degrees make this reduction terminate.
The same argument for left ideals proves left Noetherianity. It does not
require gr R to be a domain, so nilpotents in C cause no difficulty.
The precise lifting argument is also given in
[the filtered proof, Section 2](proof-filtered.md).

For every field extension K/k, the corresponding filtration has
gr(A tensor_k K)=G tensor_k K. This is a domain by geometric integrality.
The leading symbols of two nonzero elements therefore have nonzero
product, proving that A tensor_k K is a domain. Taking K=C/m verifies all
maximal residue hypotheses, and taking K=k proves that A is a domain.

If G has a nonzero homogeneous element g of positive degree d, choose a
lift t in F_d A outside F_(d-1) A. Since G is a domain, t^r has nonzero
leading symbol g^r of degree rd for every r. A nonzero polynomial in t has
a unique highest filtration degree and cannot vanish. Thus t is
transcendental over k. If G has no positive-degree elements, exhaustivity
gives A=F_0 A=G. Then A is commutative and Z(A)=k forces A=k.

Finally suppose dim C is finite. The polynomial presentation gives

    dim(gr R) <= dim C+h < infinity.

The direct finite-dimensional filtered comparison in
[the intrinsic proof, Section 5](intrinsic-finite-krull.md) gives

    Kdim_R R <= Kdim_(gr R)(gr R)=dim(gr R).

Here Kdim is the right module Krull dimension defined by deviation of the
submodule lattice. That comparison uses induced good filtrations and
descending-chain induction; it imposes no extra completeness or
finite-dimensional-piece assumption. Quotients R/sR have no greater
dimension, proving the required principal-quotient condition. No flatness
assumption on M as a C-module was used anywhere.

For a primary-source comparison, Ardakov's thesis, Theorem 2.2.8(i), states
K(R)<=K(gr R) for Zariski rings and cites Li--Van Oystaeyen, Chapter II,
Corollary 3.1.3. The preceding positive-filtration argument uses the direct
comparison already supplied here, with its exact hypotheses.
[Ardakov, *Krull dimension of Iwasawa algebras and some related topics*](https://people.maths.ox.ac.uk/ardakov/thesis.pdf).

## 3. Smooth affine differential operators

Let k have characteristic zero, let X be a smooth geometrically integral
affine k-variety of positive dimension n. Let B=O(X) be its ring of regular
functions and A=D_k(B) its ring of k-linear algebraic differential operators.
The differential-order filtration satisfies all the hypotheses above.

Indeed, the differential-operator Poincare--Birkhoff--Witt identification is

    gr A=Sym_B(Der_k B)=O(T*X).

The tangent module Der_k B is finite projective of rank n, so this graded
algebra is finitely generated over k. For every field extension K/k,
B_K=B tensor_k K is a domain. Smoothness identifies the base-changed tangent
module L_K=(Der_k B) tensor_k K with Der_K(B_K), which is finite projective.
Its symmetric powers are torsion-free over B_K.
Consequently Sym_(B_K)(L_K) embeds into its localization over Frac(B_K),
a polynomial domain. This proves geometric integrality of gr A.

The independent PBW and simplicity arguments are in
[the differential-operator application](applications.md). Bavula's Theorems
3.4 and 3.7 supply primary comparisons for coordinate normal forms and
simplicity over characteristic-zero fields, not necessarily algebraically
closed. The zero-dimensional case, excluded by his standing nonmaximal-prime
convention, is handled separately below.
[Bavula, *Generators and defining relations for the ring of differential operators on a smooth affine algebraic variety*](https://arxiv.org/html/math/0504475v2#S3).

The centre is exactly k. A central differential operator P commutes with
every multiplication by b in B, so acts B-linearly on B and hence is
multiplication by P(1). Commuting with all k-derivations gives
delta(P(1))=0 for every delta in Der_k B. After passage to the fraction
field, smoothness identifies these derivations with the dual of the module
of differentials. Thus d(P(1))=0 in Omega_(Frac(B)/k). In characteristic
zero this makes P(1) algebraic over k. Geometric integrality makes k
algebraically closed in Frac(B), so P(1) lies in k.

Thus D_k(O(X)) tensor_k C has the asserted global q(M)+1 bound for every nonzero
commutative Noetherian k-algebra C of finite dimension, including singular
and nonreduced C. If dim X=0, smooth geometric integrality gives B=k and
D_k(B)=k, the classical endpoint. Geometric integrality is needed for this
uniform scalar-extension statement; the earlier base-ring result requires
only integrality of X.

## 4. Symplectic, Weyl and broader symbol classes

Over an algebraically closed infinite field k, a finitely generated
commutative domain is geometrically integral. Therefore any simple filtered
quantization A with Z(A)=k and actual affine commutative-domain symbols
satisfies the common theorem. This includes the commutative-symbol
Symplectic Stafford setting once simplicity and the centre are supplied.
The adapter proves no new quantization-simplicity result. Simplicity alone
does not identify the centre with the chosen base field.

For A_n(k), characteristic zero and n>=1, the Bernstein symbols are a
polynomial ring, so all these conclusions apply. At C=k they give cyclicity
of finitely generated Goldie-torsion modules and generation by at most one
more element than the quotient-division-ring rank. The independent Stafford 3.8 refinement
prescribing a power of a linear source is stronger and is not recovered.

The [earlier filtered theorem](proof.md) allows commutative Noetherian finite-dimensional
symbols without finite generation over k. Those hypotheses alone do not
verify Noetherianity after tensoring with arbitrary Noetherian C, and a
domain need not be geometrically integral. Noncommutative domain symbols
finite over a commutative central algebra also need separate fibre checks:
a division algebra can split after a field extension. These broader classes
may satisfy the tensor-content hypotheses by other arguments, but their
symbol descriptions do not automatically prove them. At C=k their earlier
Stafford conclusions remain accepted inputs; no such result is withdrawn
or promoted by this scalar-extension application.
