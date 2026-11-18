# An entire fixed-retention fibre can contain no generator

Task RC2-A / DISCOVER. Research note, 18 November 2026. This is a method
obstruction in a simple Noetherian domain, not a counterexample to G3.

All modules are right modules. For an element b of a ring acting on a
module K, write K[b] = {h in K : hb = 0}; this is an additive subgroup,
not generally an R-submodule. A fibre of right multiplication by b is a
set {z in K : zb = yb}. No chain condition on these additive sets is used.

## 1. Main statement

**Theorem 1.** There is a simple left and right Noetherian domain R of
centre F_p and a cyclic 1-critical Goldie-torsion right module K with the
following property. For every nonzero t in R there are nonzero g in Kt,
a nonzero regular b in R, and y in Kt such that

    gR is proper,    gb = 0,    K = gR + ybR,

but every element of the entire fibre

    {z in K : zb = yb}

generates a proper submodule of K. In fact this fibre is exactly

    y + F_p g.

Consequently there is no successful correction z = y + gq preserving zb =
yb, even if q is chosen adaptively from an infinite family after g, b and y
are known. This includes the whole cofactor algebra

    Q_(t,b) = {q in R : tq in Rt and qb in bR}.

The module K nevertheless has prescribed generators for every nonzero
tail; that positive assertion is already proved in the cited construction.
The obstruction concerns this fixed fibre and does not forbid changing b,
changing the retained value, or choosing the spanning source y differently.

The new step beyond the finite-menu obstruction is that the *complete*
correction fibre is proved finite in this eligible example. Its finiteness
is not a restriction imposed on the search algorithm.

## 2. A first-order annihilator with a computed kernel

**Lemma 2.** Let T be a right Ore domain, D its right fraction division
ring, and sigma an automorphism of T, extended to D. Let

    R = T[w^+/-1; sigma],    wc = sigma(c)w,

and regard K = T as a right R-module by its usual right T-action and

    h . w = sigma^(-1)(h).

For each nonzero g in T there are nonzero c,d in T such that, for
b = wc - d,

    gb = 0,
    K[b] = (D^sigma g) intersect T.

Here D^sigma g means left multiplication of g by the fixed division ring.
If D^sigma = F_p, then K[b] = F_p g.

*Proof.* The right Ore condition supplies nonzero c,d with

    sigma^(-1)(g)c = gd.

The two terms of b have different w-degrees, so b is nonzero. For h in T,
the equation hb = 0 is

    sigma^(-1)(h)c = hd.

Since d = g^(-1)sigma^(-1)(g)c in D, cancellation on the right gives

    sigma^(-1)(h) = hg^(-1)sigma^(-1)(g),
    sigma^(-1)(hg^(-1)) = hg^(-1).

Thus h belongs to D^sigma g. Reversing these equations proves the other
inclusion. If D^sigma = F_p, all these scalar multiples already belong
to T. The skew Laurent ring over a domain is a domain, so b is regular.
[]

The product hg^(-1), rather than g^(-1)h, is forced by the right-module
convention. No commutativity of D is assumed in the lemma.

## 3. The eligible module and its radical

Use the ring and module of
[W23-C, Section 3, Theorem 3](lane-W23-C-function-field-dichotomy.md).
For clarity, their complete presentations are recalled here. Fix a prime p,
put P = [[2,1],[1,1]], and write

    k = F_p(mu_1,mu_2),
    C = k[u_1^+/-1,u_2^+/-1],
    theta(mu_i) = mu_i,           theta(u_i) = mu_i u_i,
    T = C[z^+/-1;theta],          zc = theta(c)z,
    alpha(mu^m) = mu^(Pm),       alpha(u^m) = u^(Pm),
    lambda = 1 + mu_1,
    sigma|_C = alpha,            sigma(z) = lambda z,
    R = T[w^+/-1;sigma],
    K = R/(w-1)R = T,            h . w = sigma^(-1)(h).

The four variables mu_1,mu_2,u_1,u_2 are algebraically independent over
F_p, and P acts on column exponent vectors. The cited Theorem 3(a)--(c)
proves that R is simple and two-sided Noetherian with centre F_p, and
that K is cyclic, Goldie-torsion, 1-critical and has infinitely many
pairwise nonisomorphic simple quotients. Its Theorem 3(e) proves the
prescribed affine generation property on every submodule of K.

The fixed-division-ring input is

    Frac(T)^sigma = F_p,                                      (1)

proved in W23-C Lemmas 3.1--3.2, not inferred from End_R(K) alone. The
canonical proof embeds Frac(T) in Frac(C)((z;theta)). A fixed Laurent
series has coefficients c_i satisfying alpha(c_i)lambda^i = c_i.
Valuations at the distinct primes alpha^j(lambda) exclude every nonzero
coefficient with i != 0; the remaining coefficient belongs to
Frac(C)^alpha = F_p. The latter fixed-field calculation is the Newton
polytope argument in
[L4b, Section 4](lane-L4b-rp-critical-anchor.md).
These are the exact canonical proof locations used here.

**Lemma 3.** The module K has radical zero.

*Proof.* The radical is the intersection of all maximal submodules. If it
were nonzero, 1-criticality would give K/rad(K) finite composition length.
Every simple quotient of K factors through K/rad(K), so only finitely many
isomorphism types of simple quotient would occur. This contradicts the
infinitely many pairwise nonisomorphic simple quotients in Theorem 3(c).
[]

For an explicit proper submodule one may use

    N = (u_1-1,u_2-1)C T.

The coefficient ideal is alpha-stable, so N is an R-submodule. It is
nonzero and proper by the Laurent normal form of T. This is also the
submodule I_1 T in the proof of the cited Theorem 3(c).

## 4. Proof of Theorem 1

*Strategy.* First make the entire kernel of one annihilator equal to the
finite central line through g. Then apply the finite-menu theorem to that
whole kernel while enforcing the spanning equation.

Fix t != 0. The nonzero proper submodule N from Section 3 is faithful:
its annihilator is a proper two-sided ideal of the simple ring R. Thus
Nt != 0. Choose g != 0 in Nt. Then g belongs to Kt and gR is contained
in the proper submodule N.

Because K is 1-critical, gR has infinite composition length and
Q = K/gR is nonzero of finite length. Q is Goldie-torsion as a quotient
of K. By Lemma 2 and (1), choose nonzero b with

    gb = 0,    K[b] = F_p g.

The domain property makes b regular and gives tb != 0. Apply
[RC1-M, Theorem 1](lane-RC1-M-finite-recovery-menus.md) to the finite menu
{lambda g : lambda in F_p}. Every menu member lies in Kt, since F_p is
central. Its hypotheses now hold: R is simple, rad(K) = 0 by Lemma 3,
gR has infinite length, Q is finite-length Goldie-torsion, gb = 0 and
tb != 0. It gives y in Kt with

    K = gR + ybR,
    (y + lambda g)R != K for every lambda in F_p.

Finally, zb = yb holds precisely when z-y belongs to K[b] = F_p g.
This proves the complete-fibre conclusion.

If q satisfies qb in bR, then (gq)b = 0 and therefore gq belongs to
F_p g. If q also satisfies tq in Rt, the source is preserved as in
RC1-M Section 2. Conversely every scalar in F_p satisfies both
idealizer conditions, so in this example

    g Q_(t,b) = F_p g.

For t = 1 the cofactor algebra contains the infinite right ideal bR,
while its image under g is the displayed finite line. The use of an
infinite parameter set therefore gives no additional corrections. []

**An explicit choice of the annihilator.** For t = 1 take g = u_1-1.
The matrix inverse gives alpha^(-1)(g) = u_1 u_2^(-1)-1. Since these
two coefficient elements commute, Lemma 2 permits

    c = g,
    d = alpha^(-1)(g),
    b = w(u_1-1) - (u_1 u_2^(-1)-1).

The exact ordered calculation is

    gb = sigma^(-1)(g)g - g alpha^(-1)(g) = 0.

The source y is supplied by the finite-menu construction with this fixed
g and b. No formula for y is required to assert existence; the cited
construction specifies it by finite quotient interpolation and the
finite-length affine selection lemma.

**Pairwise generation does not select a source.** Any two distinct
members u = y+lambda g and v = y+mu g of the bad fibre jointly generate
K. Indeed g = (u-v)(lambda-mu)^(-1) belongs to uR+vR, and then so does
y. Hence K = gR+ybR is contained in uR+vR. Each of uR and vR is still
proper by Theorem 1. Thus taking the sum of the cyclic submodules reaches
K after two candidates while selecting no generator from the fibre.

## 5. Every fixed operator has a finite kernel in this module

The first-order construction is not the only source of finite fibres.
The following elementary bound also shows the limit of replacing b by a
finite list of more complicated operators fixed in advance.

**Lemma 4.** With D, sigma and the right action as in Lemma 2, let
F = D^sigma. For a nonzero Laurent operator

    b = sum_(j=l)^u w^j c_j,    c_j in D,    c_l c_u != 0,

the left F-dimension of {h in D : hb = 0} is at most u-l.
Consequently every nonzero operator in the ring of Section 3 has a
finite kernel on K, of cardinality at most p^(u-l).

*Proof.* Replace h by sigma^(-l)(h) to reduce to l = 0 and put n = u-l.
For n = 0 the operator has zero kernel. Induct on n. If there is no
nonzero solution there is nothing to prove. Otherwise fix one solution
g != 0, put h = fg, and set a_j = sigma^(-j)(g)c_j. The equation for f is

    sum_(j=0)^n sigma^(-j)(f)a_j = 0,
    sum_(j=0)^n a_j = 0.

Let Delta(f) = sigma^(-1)(f)-f. Telescoping in the displayed order gives

    sum_(k=0)^(n-1) sigma^(-k)(Delta(f)) A_k = 0,
    A_k = sum_(j=k+1)^n a_j.

Here A_0 = -a_0 != 0 and A_(n-1) = a_n != 0, so the new operator has
width n-1. The map Delta is left F-linear with kernel F. Its restriction
to the original solution space therefore has kernel of dimension at
most one and image of dimension at most n-1 by induction. Right
multiplication by g is a left F-linear bijection between the two
solution descriptions, proving the bound. []

**Corollary 5.** In the ring and module of Section 3, fix nonzero
g in Kt with gR proper. For every finite list b_1,...,b_m, m >= 1, of nonzero
annihilators of g there is y in Kt such that

    K = gR + yb_jR for every j,

and no element z in Kt satisfying zb_j = yb_j for at least one j
generates K. For t = 1 the restriction z in Kt is vacuous.

*Proof.* Each F_j = K[b_j] intersect Kt is finite by Lemma 4. Choose a
nonzero common right multiple r of the b_j using the right Ore property
of the Noetherian domain R. Then gr = 0 and tr != 0. Apply the finite-menu
theorem with annihilator r and menu the union of the F_j. It supplies y
with K = gR + yrR and makes every y+c, c in that union, nongenerating.
Writing r = b_j q_j gives K = gR + yb_jR. Since Kt is additive, the
source elements in the jth fibre are exactly y+F_j. []

The annihilators in Corollary 5 are fixed before y. The assertion is not
an obstruction to choosing a new annihilator in response to y.

## 6. What a change of annihilator can repair

Changing b genuinely enlarges the available corrections. For the module
in Section 3, fix g != 0. Then

    union_(0 != b in ann_R(g)) K[b] = K.                      (2)

Indeed each h in K has a nonzero regular annihilator by Goldie torsion.
The right Ore property gives a nonzero common right multiple of an
annihilator of h and one of g. This common multiple kills both.
Consequently any proposed source z can be put in the same fibre as y
by choosing b to annihilate both g and z-y. What (2) does not retain is
the spanning equation K = gR + ybR.

There is an exact right-ideal test for retaining it under one such change.
Suppose 0 != b belongs to ann_R(g) and K = gR + ybR. Let W = K/gR
and put v = yb+gR, so W = vR. Given a proposed correction c in K,
a right multiple b' = br satisfies

    cb' = 0,    yb'+gR = v

precisely when

    r in ann_R(cb),    1-r in ann_R(v).

Such an r exists if and only if the two actual right ideals satisfy

    ann_R(cb) + ann_R(v) = R.                               (3)

When (3) holds and W != 0, the equality vr = v forces r != 0.
If W = 0, then v = 0; choose instead any nonzero regular r annihilating
cb, available because K is Goldie-torsion. The second condition is then
automatic. Thus in either case r can be chosen nonzero, and the domain
property makes b' = br nonzero and regular. The identities gb' = 0,
K = gR + yb'R and (y+c)b' = yb' all hold.
This is a conditional repair, proved by the two
displayed products; no ACC argument has been supplied for producing c
with (3), or for making y+c a generator. In particular the antichain
result for annihilators of critical-module elements does not decide
(3): v belongs to the finite-length residual W, not to K.

## 7. Cycle record

TASK / MODE / RESULT: RC2-A / DISCOVER / exact whole-fibre obstruction,
with a first-order kernel lemma and a finite-operator extension.

CLAIM AND SCOPE: Theorem 1 keeps simplicity, right Noetherianity,
Goldie torsion, 1-criticality, the prescribed source, a regular
annihilator and the exact spanning equation. It excludes every
correction preserving that fixed retained value, including an adaptive
search of the complete infinite cofactor algebra.

EVIDENCE: The written ordered proofs above; canonical ring, criticality,
fixed-division-ring and positive-generation inputs at W23-C Theorem 3
and Lemmas 3.1--3.2; the finite-menu selection at RC1-M Theorem 1.

FIRST GAP: To repair this route, change the annihilator or retained value
while preserving the spanning equation and produce an actual generator.
Equation (3) is the exact right-ideal condition for the stated
spanning-preserving right-multiple change, not an established selector.

SURVIVING CONDITIONAL SUFFIX: If gb = 0, K = gR + ybR and y = ybq,
then (g+y)bq = y and (g+y)(1-bq) = g, so g+y generates K.

NON-CLAIMS: No universal proof or counterexample to G1, G2 or G3;
no obstruction to joint selection of y and b; no claim that a moving
annihilator or retention only modulo gR cannot work; no Lean, manuscript
or authoritative status change.

LEDGER: Proposed strengthening of DI-81 (or a new row): the entire
fixed-retention fibre can fail in an eligible critical module. DI-80's
annihilator-antichain obstruction and PR-89's conditional recovery remain
unchanged. No ledger file was edited by this worker.

NEXT DISTINCT ACTION: Seek a construction of a correction and a changed
annihilator satisfying (3), or a weaker retention condition modulo gR,
with progress measured by actual right submodules or right ideals.
