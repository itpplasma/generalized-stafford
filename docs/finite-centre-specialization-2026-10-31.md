# Finite-centre specialization and the exact universal target

31 October 2026. Read baseline:
`itpplasma/generalized-stafford@41bf665dd3f88c75cf1a6c035d979e17403427e2`.
This note contains a written deduction from the existing direct-quotient
proof, and a self-contained finite-centre example. It does NOT settle the
unrestricted simple-Noetherian statement, arbitrary-prime torsion absorption,
or arbitrary-ordinal descent. There was no new Lean build, separate-agent
review, or human review in this execution. Historical priority is not claimed.

## 1. The statement that actually needs to be proved or refuted

The unrestricted simple-ring target is:

> For every nonzero simple right Noetherian ring R, every element d regular
> on both sides, every nonzero a, and every B, there exist H,U,V in R with
>
>     1 = dU + (B+Ha)dV.                                  (S)

The regular-anchor qualification is part of the target. A singular matrix
anchor is not a counterexample to (S). Nor is an example in a nonsimple ring,
a failure of a prescribed scalar pencil, or a failure of marked minimal-width
gluing. Those are genuinely different statements.

For prime right Noetherian rings the corresponding target replaces the
right ideal being R by its containing a nonzero two-sided ideal. Exact (S)
cannot hold for all prime rings: already in k[x], d=x, a=1, B=0 every
summand lies in xk[x]. This does not refute the prime torsion-absorption
target, since that very right ideal contains a nonzero two-sided ideal.

The existing [direct-quotient proof](direct-quotient-descent-2026-10-31.md)
proves (S) with an infinite central field and finite integer dimension of
the selected principal quotient. The question below is whether removing
the field hypothesis can be reduced to a valid descent theorem.

## 2. Every finite-dimensional anchor over a finite centre has geometric certificates

Let R be a nonzero simple right Noetherian ring with centre k=F_q. Fix a
regular nonunit d such that the right Gabriel--Rentschler dimension of
M=R/dR is a finite integer N. Fix also a!=0 and B in R. For a unit d,
(S) is already immediate over R, so it can be omitted here.

**Theorem.** There is a nonzero polynomial f(z) in k[z], depending on these
inputs and a chosen generic certificate, with the following properties.

1. The identity (S) holds with H,U,V in R tensor_k k[z,1/f].
2. For every finite field extension K/k and every alpha in K with
   f(alpha)!=0, specialization gives a certificate in R tensor_k K.
3. In particular, it holds for this fixed input in R tensor_k F_(q^m)
   for every m such that q^m>deg(f). Thus it holds over every sufficiently
   large extension degree, not merely over a subsequence.
4. For each such m there is a matrix certificate over the ORIGINAL ring:

       I_m = (d I_m) U_m
             + ((B I_m)+H_m(a I_m))(d I_m) V_m.           (1)

   The matrices lie in the image of R tensor_k F_(q^m) in M_m(R).
   No one-by-one certificate over R is inferred from (1).

The same conclusions hold for any finite list of fixed input triples by
multiplying their denominator polynomials. Each triple has its own H,U,V;
this is not a common-source assertion. The threshold is input-dependent.
It does not establish the all-input theorem over one fixed finite extension.

### Proof

Put T=R tensor_k k(z). This is the central localization of R[z] at the
nonzero elements of k[z], and is right Noetherian.

**Simplicity after scalar extension.** Regard R as a simple module over
R tensor_k R^op. Its endomorphism division ring is Z(R)=k. If a nonzero
element of R tensor_k L is written as sum_i r_i tensor lambda_i with
the r_i k-linearly independent, Jacobson density supplies a finite
sum of left-right multiplications sending r_1 to 1 and every other r_i
to zero. Applied to a two-sided ideal containing that element, it places
1 tensor lambda_1 in the ideal. This is a unit. Thus R tensor_k L is
simple for every field extension L/k. This proof uses density on finite
sets; it does not require R finite-dimensional over k. In particular T
is simple, with the infinite field k(z) acting centrally.

**Regularity and dimension.** Tensoring the two injective k-linear maps
r |-> dr and r |-> rd with k(z) preserves their injectivity; thus d
remains regular. Nonzero a remains nonzero. Moreover

    T/dT = (M tensor_k k[z]) tensor_(k[z]) k(z).

The classical polynomial-module dimension inequality gives
Kdim_(R[z]) M[z] <= N+1. Its right-module form, including Noetherianity,
is stated in Goodearl--Lenagan, *Krull dimension of skew-Laurent extensions*,
Pacific J. Math. 114 (1984), printed p.112, in the preliminaries for
A tensor_R S; take the automorphism to be the identity. Exact central
localization cannot increase module Krull dimension: submodule chains in
the localized module contract to chains upstairs, and extension recovers
them, including the interval subquotients. Consequently Kdim_T(T/dT)
is finite. Nonvanishing of T/dT also follows from faithful scalar extension.

The [direct-quotient theorem](direct-quotient-descent-2026-10-31.md) now
applies to T and supplies H,U,V in T. Choose a common nonzero scalar
polynomial denominator f and write H=H_0/f, U=U_0/f, V=V_0/f with
H_0,U_0,V_0 in R[z]. Clearing denominators gives the ordered identity

    f^2 = d U_0 f + B d V_0 f + H_0 a d V_0               (2)

in R[z]. There is no extra denominator or limiting operation: R[z]
embeds in T, since scalar polynomial denominators are regular. Equation
(2) establishes the certificate in R tensor_k k[z,1/f]. Evaluation z=alpha
is a ring map whenever f(alpha) is nonzero, giving assertion 2.

A nonzero polynomial of degree D has at most D roots in a field. If q^m>D,
an alpha with f(alpha)!=0 exists in F_(q^m), proving assertion 3. Alternatively,
any element of degree m>D over k is automatically suitable.

Finally use the left regular representation F_(q^m)->End_k(F_(q^m))=M_m(k).
Tensoring with R gives a unital ring embedding into M_m(R). Elements of R
map to scalar diagonal matrices and commute with that field representation.
Applying this map to the specialized identity gives exactly (1). QED.

## 3. What this proves, and what it does not prove

For the finite-centre, finite-principal-dimension case, the obstruction is
not existence of a certificate over an infinite central extension: that
existence is now supplied. The remaining implication is descent of the
certificate to R. Neither field extension nor matrix amplification can
be reversed without an additional argument.

A basic warning is the equation

    (z^q-z)v=1.

It has no solution over F_q, but has a solution over F_(q^m) for every
m>=2. Indeed its roots for z are exactly F_q, and a nonroot can be chosen
in every larger field. It is a bilinear-in-v polynomial equation with a
nonempty generic solution set, so generic solvability alone is insufficient.
This is NOT a counterexample to (S); it rejects only an unrestricted
polynomial-specialization inference.

Matrix corners do not repair that inference automatically. If e=E_11,
then

    e H A D V e = e H A D e V e + e H A D (1-e) V e,

where A=a I_m and D=d I_m. The second term need not vanish. Replacing an
m-by-m certificate by its (1,1) corner therefore does not retain the
single-product shape required by (S). For example in M_2(F_2), take
H=E_12, A=D=I_2, V=E_21: the full corner is e while the product of the
compressed factors is zero. This is an exact algebraic failure, not a
rank heuristic and not a counterexample to (S).

## 4. A genuine simple Noetherian finite-centre ring: central sources fail, noncentral sources succeed

Let K be an algebraic closure of F_2 and let sigma(c)=c^2. Form

    R = K[u,u^(-1);sigma],        u c = sigma(c) u.

This is a bilateral Noetherian domain: skew-polynomial division over a
field and localization at the powers of u give the standard skew-Laurent
principal-ideal structure. Its centre is exactly F_2. Indeed commuting
with every c in K excludes every nonzero Laurent exponent, since no
nonzero power of Frobenius is the identity on K; commuting with u then
requires c^2=c.

For completeness, simplicity has a short direct proof. In a nonzero
two-sided ideal choose an element with smallest Laurent support width,
shift its lowest exponent to zero and normalize its constant coefficient
to 1. If it has a positive exponent i, choose c with sigma^i(c)!=c.
Its commutator with c is nonzero, has no constant term and has smaller
support width, a contradiction. Thus the ideal contains 1.

Set d=u-1. It is regular and is not a unit: Laurent support widths add
for nonzero products, while d has width one. Choose omega in F_4 contained
in K with omega^2+omega+1=0. Then the exact ordered certificate is

    1 = (u-1) omega^2 + omega (u-1).                     (3)

It follows immediately from u omega^2=omega u and omega^2+omega=1.
Thus U=omega^2, H=omega, a=1, B=0, V=1 solve (S).

But no central H works: for H in Z(R)=F_2,

    dU+HdV = d(U+HV)

belongs to the proper right ideal dR. Consequently failure of every central
parameter can occur INSIDE the exact simple-Noetherian target class while
a noncentral coefficient solves the problem. It would be invalid to label
this phenomenon a counterexample to the unrestricted theorem.

This example is not advertised as new coverage beyond the existing
finite-length theorem. In fact R/dR has right K-dimension one: in reverse
coefficient normal form every u^i is congruent to 1 modulo dR, and no
nonzero scalar lies in dR. Hence R/dR is simple as a right R-module.
The role of the example is to disprove the inference from central-source
failure to failure of the unrestricted statement.

The finite calculation of (3) takes place in F_4[u,u^(-1);sigma]. That
finite-coefficient subring is not simple, because sigma has finite order
there. Simplicity is asserted only for the full ring over K and proved
above. No finite matrix representation is used to infer its simplicity.

## 5. Evidence and remaining task

`research/check_finite_centre_specialization.py` uses only the Python standard
library. It checks (2) on an exact skew-polynomial witness with a central
parameter, (3), an incorrect-order negative control, the matrix-corner
cross term, and companion-matrix realizations of the specialization warning
in extension degrees 2 through 8. It also verifies the irreducibility of
the polynomials used to construct those finite fields. These are finite
algebraic tests, not proofs of the generic theorem or of (S).

The written generic theorem depends on the existing direct-quotient theorem,
classical density, and the stated polynomial-module dimension bound. The
finite-centre example and the corner warning have independent elementary
proofs. The original universal target remains open in this dossier: no
certificate has been descended to R in general, and no ring satisfying
all its hypotheses has been exhibited where (S) fails. The arbitrary-ordinal
and arbitrary-prime targets are not settled by this finite-dimensional
base-extension result.

### Sources

- K. R. Goodearl and T. H. Lenagan, *Krull dimension of skew-Laurent
  extensions*, Pacific J. Math. 114 (1984), especially printed pp.110 and 112. https://msp.org/pjm/1984/114-1/pjm-v114-n1-p06-s.pdf
  The relevant right-module paragraph on p.112 was read in the primary
  text; p.110 was also inspected in the rendered PDF.
- The Jacobson density theorem is used in its finite-vector form. The
  existing source attribution is in `literature/SOURCES.md`, under
  'Tensor-content and singular-tail inputs'.
- This note imports only the exact stated endpoint of
  `docs/direct-quotient-descent-2026-10-31.md` at the pinned baseline.
  It does not reclassify that proof as independently reviewed or Lean-verified.
