# Invariant ideals at noncentral linear anchors

For every `d=x+r(z_1)theta'+s(z_1)`, with r nonzero and both rational
functions regular at zero, the quotient T/dT has Krull dimension **one**.
This includes the previously open anchor `x+theta'/(z_1-1)`, whose dimension
was incorrectly described as omega. The proof below classifies all submodules.
Consequently the prescribed affine identity holds at these anchors for every
nonzero tail and every offset.
This does not settle the identity at all anchors of the ring or the universal
conjecture.

2 November 2026. Task W15-T-invariant-ideals, mode DISCOVER.
Independent proof-audit PASS for Lemmas 1--2, Theorem 3, Corollary 4,
the sufficient criterion in Proposition 5, and Lemma 6. Proposition 5's
monic-element hypothesis remains open for quadratic residues.
No formalization or novelty claim.

## 1. Coefficient ring and conventions

All modules are right modules, and dimension means Gabriel--Rentschler
Krull dimension. Put `P = Q[z_1,z_2,...]`. Partition the variables into
successive blocks of sizes 1, 2, 3, and so on. Let `p_m` be the ideal generated
by block m, `E = P \ union_m p_m`, and `C = E^{-1}P`. The ring C is the
commutative Noetherian Nagata domain of
[W5-T, Lemma 1.1](lane-W5-T-transfinite-testbed.md).

Write `y_i = 1+z_i`, `epsilon = partial/partial z_1`, and
`delta(z_i) = y_{i+1}`. Every coordinate partial derivation and delta extend
to C by the quotient rule. Let `eta = delta-y_2 epsilon`, and form

```
A = C[b; eta],       b c = c b + eta(c),
T = A[x; epsilon],   x c = c x + epsilon(c),  x b = b x.
```

Here epsilon fixes b, and commutes with eta on C. This is the ring T of
[W6-T, Section 2](lane-W6-T-localization-transfer.md), with `b = theta'`.
It is a simple Noetherian domain. Put `L=Q[z_1]_(z_1)`, the rational
functions regular at zero, a subring of C central in A. Choose `r,s in L`
with r nonzero, and set `d=x+rb+s` and `M=T/dT`.

The right normal form in powers of d identifies M with A as an additive
group and a right A-module. Under this identification,

```
a . d = -[d,a],
[d,a] = epsilon(a) + r[b,a]                      (a in A).
```

Thus the submodules of M are precisely the right ideals J of A preserved
by the derivation `D = epsilon+r ad_b`. On coefficients,

```
D(z_1)=1,          D(z_i)=r(1+z_{i+1}) (i>=2),    D(b)=0.
```

The Ore relations show directly that D is a derivation of A: its restriction
to C commutes with eta, since eta(r)=0 and [epsilon,eta]=0. The central term
s has zero commutator with A and does not enter D.

## 2. A finite-support proof of differential simplicity

**Lemma 1.** C has no nonzero proper D-stable ideal, and its D-constants
are Q.

*Proof.* Finite generation of an ideal lets partial derivatives in variables
beyond its generators act on it. Commuting those derivatives with D brings
that invariance down to every coefficient variable after inverting r.

First work in `C_r=C[r^{-1}]`. Let I be a D-stable ideal of C_r.
Since C_r is Noetherian, choose finitely
many generators, whose numerators and denominators use only
`z_1,...,z_N`, with N>=2. For every j>N, the derivation `partial_j`
annihilates those generators, so `partial_j(I) subset I` by the Leibniz
rule. On C_r one has

```
[partial_{j+1},D] = r partial_j                (j>=2).
```

Invertibility of r and induction downwards therefore give
`partial_j(I) subset I` for every
j>=2. For each f in I, only finitely many partial derivatives of f are
nonzero. The identity

```
partial_1(f) = D(f) - r sum_{j>=2} y_{j+1} partial_j(f)
```

gives `partial_1(I) subset I` as well. If I is
nonzero, clear a denominator to obtain a nonzero polynomial in I.
Repeated coordinate partial derivatives of an appropriate highest-degree
monomial give a nonzero rational constant in I. Thus I=C_r.

Now let I be a nonzero D-stable ideal of C. Its localization at r is
C_r, so `r^k in I` for some k>=0. If r is a unit, I=C already.
Otherwise write `r=z_1^m u` with m>=1 and `u in L` a unit. The derivative
of order mk of r^k has nonzero value at zero. It is therefore a unit of
L, hence of C. Since D restricts to the ordinary z_1-derivative on L,
this derivative belongs to I. Thus I=C in this case too.

For the constants, let `f in C subset Q(z_1,...,z_N)` satisfy D(f)=0.
For N>=2 the only term involving z_{N+1} is
`r z_{N+1} partial_N(f)`, so `partial_N(f)=0`.
Descending reduces to `f in Q(z_1)` and then `f'=0`; hence f is in Q.
The converse is immediate. QED.

## 3. Classification of every submodule

**Lemma 2.** Let B be a commutative differentially simple domain for a
derivation v, with constant field k. Let h be another derivation commuting
with v. Extend v to `B[b;h]` by v(b)=0. Every nonzero v-stable right ideal
of `B[b;h]` is `p B[b;h]` for a unique monic expression
`p=sum_i c_i b^i` with all c_i in k.

*Proof.* Differential simplicity makes a least-degree element monic, after
which its derivative has smaller degree and must vanish.

Let J be such an ideal and n the least b-degree of a nonzero element
of J. The coefficients of b^n in elements of J of degree at most n form
a nonzero ideal L of B. Right multiplication by c in B multiplies that
coefficient by c; applying v differentiates it. Thus L is v-stable and
L=B. There is a monic f of degree n in J. Now v(f) lies in J and has
degree less than n, so v(f)=0. Consequently all coefficients of f=p
belong to k. (In general h preserves k without annihilating it; in our
application k=Q and h kills k.)
Right division by the monic p expresses every g in J as
`g=p q+r`, with q,r in `B[b;h]` and deg r<n. Since J is a right ideal,
r is in J and hence zero. Thus J=pB[b;h]. Uniqueness follows by monic
division, or by comparing degrees and leading coefficients. QED.

**Theorem 3.** The submodule lattice of M is isomorphic to the ideal
lattice of Q[b]. In particular M is 1-critical: it has dimension one and
every quotient by a nonzero submodule has dimension below one. For nonzero monic p,
`M/pA` has composition length equal to the number of irreducible factors
of p in Q[b], counted with multiplicity.

*Proof.* Lemmas 1 and 2 classify its nonzero submodules as pA, while
the zero submodule corresponds to the zero ideal. Conversely every pA
is D-stable, since D(p)=0. For p,q in Q[b], monic right division shows
`pA subset qA` if and only if q divides p in Q[b]. This proves the
lattice isomorphism and the stated length formula. Every proper quotient
by a nonzero submodule therefore has finite length. The strictly
descending chain `A > bA > b^2A > ...` proves that M itself does not
have finite length. Its Krull dimension is consequently one, and all
its nonzero submodules have dimension one. QED.

**Corollary 4.** For all `a != 0` and B in T there are H,U,V in T with
`1=dU+(B+Ha)dV`. More generally, for every f and every `t != 0` there is
H with `dT+(f+Ht)T=T`.

*Proof.* The anchor d is nonzero, hence regular in the domain T. The
central field Q is infinite, and Theorem 3 gives `Kdim(T/dT)=1`.
Apply [the fixed-ideal theorem](core-theorem.md) at I=dT. QED.

The sentence asserting that this M is omega-critical in
[W13-E2, Section 5](lane-W13-E2-limit-compactness.md) is incompatible
with Theorem 3. That sentence is not used in its proof that the quotients
by nonconstant p(b) have finite length; that proof and its counting
conclusions remain valid. The coordinate anchor x still has the established
omega-dimensional quotient. No dimension of the ambient ring has changed.

## 4. What the local literature supplies, and the next bridge

Stafford, [*Stable structure of noncommutative Noetherian
rings II* (1978)](https://doi.org/10.1016/0021-8693(78)90270-3),
Theorem 5.1, printed p. 232, states a prescribed-tail
top-dimension drop. On passage to opposite rings its correction is
`a+b f d`, with d nonzero and on the right. It lowers the dimension
of a quotient below the dimension of the **ambient module** when its
parameter r is chosen as that dimension. It does not
lower an already smaller residual dimension while retaining the old
cyclic submodule. Theorem 3 takes a different route: it calculates the
actual dimension of the difficult quotient before applying any descent.

Robson, [*Cyclic and faithful objects in quotient categories*
(1976)](https://doi.org/10.1007/BFb0080310),
Propositions 4.1--4.2, printed pp. 165--166, provides cyclicity for the
specified quotient-category extensions: a nonsplit extension with simple
kernel and cyclic quotient in Proposition 4.1, with additional length and annihilator conditions
in Proposition 4.2. They do not identify the original submodule lattice.
Lemma 2 supplies that integral identification here.

## 5. The next bridge: monic elements for higher-degree residues

The next mechanism is to replace b in `d=x+(z_1-1)^{-1}b` by a polynomial
`beta in Q[b]` of degree at least two, at the anchor
`d_beta=x+(z_1-1)^{-1}beta(b)`. Then `[d_beta,-]` on A can raise b-degree,
so the minimal-degree proof of Lemma 2 no longer applies. Write
`D_beta=epsilon+(z_1-1)^{-1}ad_beta`.

**Proposition 5 (sufficient monic-element criterion).** If every nonzero
D_beta-stable right ideal of A contains a polynomial monic in b, then
`Kdim(T/d_beta T)=1`, and the prescribed affine identity holds at d_beta.

*Proof.* A quotient A/J with a monic polynomial of degree n in J is finite
over C, generated by `1,b,...,b^{n-1}`. It is also a T-module. Right actions
of the original theta and x provide its delta- and epsilon-connections.
The same is true of every T-subquotient, which remains finite over the
Noetherian ring C. By C's delta-simplicity and the connection/Fitting-ideal
lemma ([W4-C, Theorem 2, Step 5](lane-W4-C-transfinite-testbed.md)), every
nonzero such subquotient is projective of positive C-rank. Consequently
A/J has T-length at most n. All quotients by nonzero submodules therefore
have finite length, while `b^j A` gives a strictly descending chain of
D_beta-stable right ideals. The dimension is one. Apply the fixed-ideal
theorem as in Corollary 4. QED.

**Lemma 6 (quadratic residue, monic linear ideals).** Put `w=z_1-1` and
`beta=b^2`. For `u in C`, the ideal `(b-u)A` is D_beta-stable if and only
if u is a rational constant.

*Proof.* Monic right division gives the exact remainder identity

```
D_beta(b-u) - (b-u)(-2 eta(u)/w)
    = -epsilon(u) + (eta^2(u)-2u eta(u))/w.
```

Thus stability is equivalent to
`w epsilon(u)=eta^2(u)-2u eta(u)`. If u involves a highest-index tail
variable z_N with N>=2, the coefficient of the new variable z_{N+2}
on the right is `partial_N(u)`. All other terms involve variables of
index at most N+1. Algebraic independence forces `partial_N(u)=0`.
Descending removes every tail variable. Then u is in Q(z_1), eta(u)=0,
and the equation gives epsilon(u)=0, so u is in Q. Conversely constants
clearly give stable ideals. QED.

The unproved bridge is the monic-element criterion at beta=b^2, for
arbitrary invariant right ideals, including those with no degree-one
element. Lemma 6 checks the first possible monic factors; it neither proves
that criterion nor establishes affine cyclicity at d_{b^2}.

```text
TASK / MODE / RESULT: W15-T-invariant-ideals / DISCOVER / audited classification
CLAIM AND SCOPE: all submodules at d=x+r(z_1)theta'+s(z_1); Kdim(T/dT)=1
EVIDENCE: Lemmas 1--2, Theorem 3; monic criterion and quadratic rank-one control
FIRST GAP: none for the linear family; quadratic monic-element hypothesis is open
SURVIVING CONDITIONAL SUFFIX: the fixed-ideal theorem supplies all source witnesses
NON-CLAIMS: no all-anchor or universal theorem; no formalization or priority claim
LEDGER: PR-50, DI-51; corrected FA-15 and FA-17
NEXT DISTINCT ACTION: produce a monic element in every nonzero D_{b^2}-stable ideal
```
