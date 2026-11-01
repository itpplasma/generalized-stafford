# Two comaximal charts: S at chart-filtered anchors of the finite-centre ring R_P

Wave-3 lane evidence (task W3-A-classN-proof), 1 November 2026. Independent
proof-audit (note sha256 9f897b31...0e8): PASS on all five scopes (two charts,
comaximality, chart lemma including the imported PR-7 steps, module theorem and
Corollary 5, residue equivalence and Lemma D); no first bad bridge. 'Outside every
producer' is relative to the L4 filter: PR-6/10/11/12/20/22/25 are not excluded and
PR-21 was not re-audited. Sections 5(v)/(vi) and the Section 6 generality were not
audited. Checker: `python3 -I research/lane_W3_A/check_two_chart.py` run from
`research/lane_W3_A/` (89 relation assertions, 6 comaximality certificates, 3 control
certificates).

---

# Two charts for R_P: torsion splitting and S at every chart-filtered anchor

Wave-3 worker note, task W3-A-classN-proof, mode DISCOVER, 1 November 2026.
Packet P-C1 (finite centre). No independent review. Conventions of PLAN.md
Section 1: right modules, two-sided regular, products in displayed order.
G(X) means: for every x in X and every t != 0 there is h in X with
X = (x+ht)R. For X = R/dR, G(X) is equivalent to S at d for all a != 0 and all B
(lane L1b 1.2; recalled in Proposition 6).

## 0. Results in one paragraph

R_P (lane L4 Section 2; simple Noetherian domain, centre F_p) is a crossed
product over TWO commutative coefficient rings,
C1 = K[u1^{±1},u2^{±1}] with group Gamma' = <z,w> = Z^2 and
C2 = K[z^{±1}] with group Gamma2 = <u1,u2> ⋊ <w> = Z^2 ⋊_P Z, and each group
acts FAITHFULLY on the fraction field of its chart (Lemma 1), although no
field-crossed-product presentation of R_P itself is faithful (Lemma R).
Localizing at a chart therefore lands in the audited PR-7 territory, and the
multiaffine argument of PR-7, run with H restricted to the chart, gives a
chart lemma: some H in C_i makes dR+(B+Ha)dR meet C_i (Lemma 3). The two
charts are comaximal: c1R + c2R = R for all nonzero c1 in C1, c2 in C2
(Lemma 2). Hence a finitely generated module that is torsion for one chart is
killed by the other chart's lemma, and **G holds for every finitely generated
Goldie-torsion module with a finite filtration by C1-torsion and C2-torsion
factors (Theorem 4)**. In particular **S holds in R_P for every anchor d with
dR ∩ C1 != 0 or dR ∩ C2 != 0 (for example every nonzero d in K[u^{±1},v^{±1}]
or in K[z^{±1}]), and for every product of such anchors and units, for EVERY
a != 0 and EVERY B** (Corollary 5). This includes d = u+1, a = w+1, the
configuration of the point-module obstruction FA-14, and d = 1+u+v for all a,
B (previously only a in C, Remark 3.3 of lane L4). For a general anchor, S at
d is EQUIVALENT to G on the doubly torsion-free residue of R/dR
(Proposition 6); the w-anchors d = w-1 have residue R/dR itself. That residue
is the first gap.

## 1. The two charts of R_P

Notation of lane L4 Section 2: K = F_p(mu1,mu2), P in GL_2(Z) hyperbolic,
mu^m := mu1^{m1} mu2^{m2}, u^x := u1^{x1} u2^{x2}; z u^x z^{-1} = mu^x u^x,
mu central in <mu,u,z>, w u^x w^{-1} = u^{Px}, w mu^m w^{-1} = mu^{Pm}, wz = zw.
sigma = conjugation by w on K, theta = conjugation by z on C1.

**Definition (chart).** A chart of a ring R is a commutative domain C ⊆ R
together with a group Gamma and units u_gamma in R (gamma in Gamma, u_1 = 1)
such that u_gamma C u_gamma^{-1} = C, u_gamma u_delta in C^× u_{gamma delta},
R = ⊕_gamma C u_gamma (free left C-module), Gamma is amenable, and the induced
action of Gamma on L = Frac(C) is faithful.

For a chart, S_C = C \ {0} is a two-sided Ore set of regular elements: for
r = Σ_gamma u_gamma a_gamma and s in S_C put s' = Π_{gamma in supp r}
sigma_gamma^{-1}(s); then r s' = s r'' because s u_gamma = u_gamma
sigma_gamma^{-1}(s) and C is commutative (left Ore symmetrically). The
localization is the crossed product R_C = ⊕_gamma L u_gamma = L * Gamma. If R
is prime right Noetherian, R_C embeds in the classical quotient ring Q(R), so a
regular element of R is a unit of Q(R) and stays regular in R_C.

**Lemma 1 (charts of R_P).**
(a) C1 = K[u^{±1}] with Gamma' = {z^l w^n} = Z^2 is a chart.
(b) C2 = K[z^{±1}] with Gamma2 = {u^x w^n} = Z^2 ⋊_P Z is a chart.
Both cocycles are trivial.

*Proof.* R_P has the K-basis u^x z^l w^n. (a) z^l w^n z^{l'} w^{n'} =
z^{l+l'} w^{n+n'} (wz = zw); u^x z^l w^n is a basis, so R = ⊕ C1 z^l w^n. z
and w normalize C1 (theta(u^x) = mu^x u^x, w u^x w^{-1} = u^{Px},
w k w^{-1} = sigma(k)). If z^l w^n acts trivially on K(u1,u2) it acts trivially
on K, so P^n = I, so n = 0 (P has infinite order); then mu^{lx} = 1 for all x,
so l = 0. (b) z^l u^x w^n = mu^{lx} u^x z^l w^n, so {z^l u^x w^n} is again a
K-basis and R = ⊕ C2 u^x w^n. u^x w^n u^{x'} w^{n'} = u^{x+P^n x'} w^{n+n'} with
no scalar (group law with l = 0). From z u^x = mu^x u^x z: u^x z u^{-x} =
mu^{-x} z; u fixes K; w fixes z and acts by sigma on K. If u^x w^n acts
trivially on K(z), then sigma^n = id gives n = 0 and mu^{-x} = 1 gives x = 0.
Gamma' and Gamma2 are polycyclic, hence amenable. ∎

(Checked on instances: `check_two_chart.py` part A, 89 assertions.)

**Lemma 2 (comaximality of the charts).** For all nonzero c1 in C1 and c2 in
C2, 1 ∈ c1 T + c2 T, where T = K-span of u^x z^l ⊆ R_P. Hence c1R + c2R = R,
and no nonzero right R-module element is killed both by a nonzero element of
C1 and by a nonzero element of C2.

The proof uses only the following structure, stated abstractly so that it can
be reused: T is a K-algebra with K central; C1 ⊆ T a commutative domain that is
a finitely generated K-algebra; z in T a unit with z C1 z^{-1} = C1
(automorphism theta, K-linear); T = ⊕_{l in Z} z^l C1; and

(O) for every finite field extension F/K and every nonzero c in C1, the
elements theta^l(c), l in Z, generate the unit ideal of F ⊗_K C1.

*Verification of (O) in R_P.* F ⊗_K C1 = F[u^{±1}], theta(u^x) = mu^x u^x,
theta fixes K. A common zero zeta in (Fbar^×)^2 of all theta^l(c),
c = Σ_x c_x u^x, gives Σ_x (c_x zeta^x)(mu^x)^l = 0 for all l in Z. The nodes
mu^x are pairwise distinct (mu1, mu2 multiplicatively independent), so the
Vandermonde determinant on |supp c| consecutive values of l forces
c_x zeta^x = 0, i.e. c = 0. By the weak Nullstellensatz the ideal is the unit
ideal.

*Proof of Lemma 2.* Suppose J = c1T + c2T is proper; let S = T/𝔐 for a maximal
right ideal 𝔐 ⊇ J and s = 1 + 𝔐, so s c1 = s c2 = 0.

Step 1. V = s K[z^{±1}] is a right K[z^{±1}]-module (K[z^{±1}] commutative)
which is a quotient of K[z^{±1}]/c2 K[z^{±1}], hence finite dimensional over K.
It has a simple submodule v K[z^{±1}] ≅ K[z]/(pi) with pi irreducible, v != 0,
v pi(z) = 0.

Step 2. Every element v = s p(z), p = Σ_l p_l z^l, is killed by the nonzero
c'' = Π_{l in supp p} theta^{-l}(c1) in C1: z^l c'' = theta^l(c'') z^l and
theta^l(c'') = c1·r_l with r_l in C1, so s p_l theta^l(c'') z^l =
(s c1)(p_l r_l z^l) = 0 (p_l in K is central).

Step 3. Let F = K[z]/(pi) and beta the class of z, T_F = F ⊗_K T, S_F = F ⊗_K S.
The F[z^{±1}]-submodule generated by 1⊗v is F ⊗_K K[z]/(pi) ≅ F[z]/(pi), and
since (z - beta) divides pi in F[z] it contains v' = (1⊗v)p'(z) != 0 with
v'(z - beta) = 0. By the argument of Step 2 (F is central in T_F), v' is killed
by c''' = Π_{l in supp p'} theta^{-l}(c''), a nonzero element of C1.

Step 4. T_F/(z-beta)T_F ≅ F ⊗ C1 via z^l c ↦ beta^l c (well defined and
bijective since T_F = ⊕ z^l (F⊗C1) and z^l - beta^l ∈ (z-beta)F[z^{±1}]). On it
C1 acts by multiplication and z by c ↦ beta theta^{-1}(c) (as cz = z theta^{-1}(c)).
The submodule generated by the class of c''' contains
beta^k theta^{-k}(c''')(F⊗C1) for every k, hence the ideal generated by the
theta-orbit of c''', which is the unit ideal by (O). So
1 ∈ c'''T_F + (z-beta)T_F, and v' = v'·1 = 0, a contradiction. ∎

(Six explicit certificates 1 = c1X + c2Y, up to a unit of K, are verified
exactly in `check_two_chart.py` part B. They illustrate; they prove nothing
universal.)

## 2. The chart lemma

**Lemma 3 (chart lemma).** Let R be prime right Noetherian and (C, Gamma) a
chart of R. For every regular d, every a != 0 and every B there are H in C and
a nonzero c in C with

    c ∈ dR + (B+Ha)dR.

One H in C serves any finite list of triples. Equivalently, R/(dR+(B+Ha)dR)
is C-torsion (every element is killed by a nonzero element of C).

*Proof.* R_C = L*Gamma is a crossed product of a field by an amenable group
acting faithfully, and d is regular in R_C (Section 1). Run the proof of
Theorem A of multiaffine crossed products (`docs/multiaffine-crossed-products-2026-10-31.md`)
(PR-7) in R_C, with the following two changes, which I re-checked line by line.

1. *Restricted specialization.* Lemma 2.1 there is applied with h ranging over
   the subring C instead of the field L. Its proof uses only that the
   evaluation set is an additive group (finite differences D_b P with b in C)
   and Artin independence of the distinct maps sigma_{w^{-1}}. These maps
   restrict to pairwise distinct homomorphisms of the multiplicative monoid
   C \ {0} into L^× (they are distinct on L = Frac C), and Dedekind's lemma
   applies to monoid homomorphisms. So a nonzero multiaffine Delta over L has
   some h in C with Delta((sigma_{w^{-1}}(h))_w) != 0.

2. *Clearing denominators.* The proof yields, in R_C,

       d(Σ_{h in F_0} u_h beta_h) + (B+Ha)d(Σ_{h in F_1} u_h delta_h) = u_j

   with beta_h, delta_h in L (coefficients to the right of the units, as in
   PR-7 Section 4) and H in C. Let c_0 in C \ {0} be a common denominator;
   then beta_h c_0, delta_h c_0 ∈ C, the u_h are units of R, and multiplying on
   the right by c_0 gives u_j c_0 ∈ I := dR+(B+Ha)dR. Since I is a right ideal,
   c := u_j c_0 u_j^{-1} = sigma_j(c_0) ∈ I, and c ∈ C \ {0}.

The finite-list statement is PR-7's disjoint-translation argument with change
1. The equivalence: if c ∈ I then R/I is a quotient of R/cR, and every r + cR
is C-torsion by the right Ore condition (r s' = c r''). Conversely the class of
1 is killed by some c, i.e. c ∈ I. ∎

The PR-7 inputs used are its Lemma 2.1 (restricted as above), Lemma 3.1
(derivative trick), Lemma 3.2 (multiaffine Cramer minor) and the Følner packing
of Section 4. I re-verified each step; PR-7 itself is recorded in the ledger as
PROVED-POSITIVE with self-audit only, so Lemma 3 inherits that review level
plus this lane's check. PR-7 never uses e = ad except as a nonzero element and
f = Bd except as an element, so Lemma 3 also holds in the fixed-anchor form
"c ∈ dR + (x + Ht)R" for any x and t != 0.

## 3. The module theorem

**Theorem 4 (two-chart torsion splitting).** Let R be prime right Noetherian
with two charts (C1, Gamma1), (C2, Gamma2) satisfying c1R + c2R = R for all
nonzero c_i in C_i. Then G(X) holds for every finitely generated Goldie-torsion
right R-module X that has a finite filtration whose factors are each
C1-torsion or C2-torsion.

*Proof.* By field-free extension closure (lane L1b 1.1, re-verified there; it
needs only a regular b with cb = 0, supplied by Goldie), it suffices to treat X
C1-torsion (the C2 case is symmetric). Fix x in X and t != 0, and generators
x_1,...,x_n of X. Put z_0 = x. For i = 1..n choose a regular b_i with
z_{i-1}b_i = 0 = x_i b_i (common regular annihilator, Goldie). Lemma 3 for the
chart C2 at anchor b_i, tail t, offset 0 gives H_i in C2 and c_i in C2 \ {0}
with c_i = b_i U_i + H_i t b_i V_i. Put z_i = z_{i-1} + x_i H_i t. Then

    z_i b_i V_i = x_i H_i t b_i V_i = x_i (c_i - b_i U_i) = x_i c_i,

so x_i c_i ∈ z_i R, and z_{i-1} = z_i - x_i H_i t. In the localization
X_{C2} = X ⊗_R R_{C2} this gives x_i, z_{i-1} ∈ z_i R_{C2}; by induction
X_{C2} = z_n R_{C2}, where z_n = x + (Σ_i x_i H_i) t has the required affine
form with h = Σ x_i H_i in X. Localization is exact, so (X/z_nR)_{C2} = 0:
every element of X/z_nR is C2-torsion. It is also C1-torsion, as a quotient of
X. An element xi killed by c1 in C1 \ {0} and by c2 in C2 \ {0} satisfies
xi = xi·1 ∈ xi(c1R + c2R) = 0. So X = z_n R. ∎

**Corollary 5 (S in R_P at chart-filtered anchors).** In R_P, S holds at every
regular d such that R/dR has a finite filtration with C1-torsion and C2-torsion
factors, for EVERY a != 0 and EVERY B. This holds in particular when

(i) dR ∩ C1 != 0 or dR ∩ C2 != 0 (R/dR is then C1- resp. C2-torsion), for
    example every nonzero d in K[u^{±1},v^{±1}] or in K[z^{±1}], every left
    divisor of such an element, and every right associate d·unit;
(ii) d = d_1 d_2 ... d_k with each d_j as in (i) (left multiplication by d_1
    gives 0 -> R/d_2...d_kR -> R/dR -> R/d_1R -> 0).

For d in C1 the proof is two lines: d ∈ I = dR+(B+Ha)dR ∩ C1, Lemma 3 for C2
gives H in K[z^{±1}] with I ∩ C2 != 0, and Lemma 2 gives 1 ∈ I.

*Scope check.* For d = u+1 (p = 2) the head of R/dR has infinite length: the
simple module Y = ⊕_k K e_k of lane L4 Section 4 (e_k·c = ev_{Q_k}(c)e_k,
e_k·z = e_{k-1}, (lambda e_k)·w = sigma^{-1}(lambda)e_k) is simple (separate
the distinct K-points Q_k = (mu1^{-k},mu2^{-k}) by CRT in C1, then shift with z),
End(Y) = F_p (an endomorphism preserves the C1-eigenlines, is a scalar beta by
z-equivariance, and beta ∈ K^sigma = F_p by w-equivariance), and
Hom(R/dR,Y) ≅ ann_Y(d) = K e_0 is infinite dimensional over F_p, so by density
R/dR maps onto Y^n for every n. Hence delta(u+1) >= 1 and PR-9 does not apply;
Theorem A, PR-7, PR-8 do not apply (Lemma R); PR-21 covers only a in C1. The
anchors of Corollary 5 are therefore outside every producer listed in the
L4 candidate filter, with the caveat already recorded there that PR-6, PR-10,
PR-11, PR-12, PR-20, PR-22, PR-25 were not excluded for R_P.

FA-14 is consistent with this: Y is C1-torsion and C2-torsion-free; the H
produced by Lemma 3 lies in K[z^{±1}] and must, by Lemma 4.1 of L4, have at
least two nonzero z-degrees with non-proportional coefficients.

*Computation.* Lemma 3 is constructive but its Følner frames in the
exponential-growth group Z^2 ⋊_P Z are very large. Bounded searches for an
explicit certificate at d = u+1, a = w+1 with H in {mu1 z+z^2, z+z^2, mu1+z,
mu1 z+mu2 z^2+z^3} found none in boxes up to 63525 columns per side (scratch,
not persisted). This is a size statement about the boxes, not evidence against
Corollary 5. Three T-internal control certificates of the chart shape
(d = u+1, a in {z+v, z+v+1, uz+v}, H = z) are verified in part C of the checker.

## 4. The exact residue for a general anchor

For a finitely generated module M put N_0 = 0 and, alternately,
N_{k+1}/N_k = the C1-torsion (k even) or C2-torsion (k odd) submodule of M/N_k.
The chain is ascending, so it stabilizes at N_∞; the residue D(M) = M/N_∞ is
C1-torsion-free and C2-torsion-free ("doubly torsion-free"), and N_∞ has a
finite chart filtration.

**Proposition 6 (EQUIVALENT).** In R_P (more generally under the hypotheses of
Theorem 4), for a regular d the following are equivalent:
(a) S holds at d for all a != 0 and all B;
(b) G(R/dR);
(c) G(D(R/dR)).

*Proof.* (a) => (b): S at (d,a,0) for all a says G_0(R/dR, sd) for all s;
G_0(M, sd) implies G_0(M, s) (as (n s d)R ⊆ (ns)R), and G_0 for all tails
implies G (lane L1b 1.2). (b) => (a): take x = qBd, t = ad. (b) => (c):
quotients inherit G. (c) => (b): G(N_∞) by Theorem 4 and extension closure. ∎

For d = w-1, R/dR ≅ T as a right T-module (L4 Lemma 3.1, pi is a right T-linear
bijection), and right multiplication by a nonzero element of C1 or C2 ⊆ T is
injective on T. So D(R/(w-1)R) = R/(w-1)R: the w-anchors lie entirely in the
gap. Via L4 Lemma 3.1 and Lemma 2, S at (w-1, a, B) is equivalent to: some h in T
makes the alpha-stable right ideal 𝔍(h) = Σ_j alpha^j(m(h))T of T meet BOTH C1
and C2 (m(h) = alpha^{-1}(phi) - phi, phi = pi(B) + Σ_n alpha^{-n}(h)a_n).

## 5. Mechanisms tried and their exact status

(i) *Lemma 3.1 transfer (task idea i).* Exact: the w-anchor problem is the
simultaneous two-chart condition inside T just stated. Each chart condition
alone is an S-type condition; the simultaneous one is not proved.

(ii) *Central-in-T pencils (task idea ii).* No infinite subfield of K is fixed
by a power of alpha: for N != 0, sigma^N is the monomial automorphism of
P^N, which is hyperbolic, so the Newton-polygon argument of L4 (P3) gives
K^{sigma^N} = F_p. Observation (no claim beyond it): for lambda in K and a
w-homogeneous y = w^n tau (tau in T), lambda y = y sigma^{-n}(lambda), so
lambda y R = yR and the inclusion hypothesis of Lemma C (CF-23) holds with
c = lambda whenever the second-call element is w-homogeneous. The pencil
v + "lambda u" is then a left multiplication by a non-central scalar, which is
not E-linear on the top stratum, so the core's finite-bad-set count is
unavailable, and the second call cannot be forced to be homogeneous.

(iii) *Lemma C with c in K.* Only in the homogeneous case of (ii).

(iv) *Finite return.* Superseded for anchors in C1: Corollary 5 gives all a and
B, where Remark 3.3 of L4 needed a in C.

(v) *Simultaneous generic choice (heuristic, not an obstruction).* Writing
H = h_1 + h_2 (h_i in C_i), chart i sees h_{3-i} as part of the offset, so its
Følner frame must absorb the support of h_{3-i}; the slice-independence bound
that makes a generic h_i a Lemma 2.1 witness then requires |supp h_1| to exceed
the z-width of a frame containing supp h_2 and conversely, which is
inconsistent. This shows only that this particular route does not close; a
witness need not satisfy the slice bound. The structural reason is that the
only common coefficient field of the two charts is C1 ∩ C2 = K, on which both
groups act non-faithfully (z fixes K in chart 1, u fixes K in chart 2).

(vi) *K-only parameters give the T-chart (worker sketch, not used).* With
H in K the derivative trick in chart C1 yields a vector supported on one
w-slice, i.e. I ∩ T w^k != 0, hence I ∩ T != 0 after a polynomial
specialization; this needs Lemma D below in place of multiaffinity. T-torsion
modules are not chart-filtered in general (e.g. R/(1+u+z)R is expected to be
doubly torsion-free), so this does not close the gap. Unreviewed sketch.

**Lemma D (orbit density for imperfect fields; reusable tool).** Let K be a
field of characteristic p with K != K^p, sigma_1,...,sigma_n pairwise distinct
automorphisms of K, L ⊇ K a field, and P in L[Z_1,...,Z_n] nonzero of any
degree. Then P(sigma_1(x),...,sigma_n(x)) != 0 for some x in K (and for several
independent arguments by iteration).

*Proof.* The embeddings tau_{k,i} = Frob^i ∘ sigma_k (i >= 0) are pairwise
distinct: Frob^i sigma_k = Frob^j sigma_l with i > j gives
Frob^{i-j} sigma_k = sigma_l, so K = sigma_l(K) = K^{p^{i-j}}, contradicting
imperfection; i = j gives k = l. Expanding each exponent in base p writes
P(sigma(x)) = Q(tau(x)) with Q nonzero of individual degree < p (the digit map
on monomials is injective). PR-7 Lemma 2.1 (restricted-degree case) gives x. ∎

K = F_p(mu1,mu2) is imperfect, so in R_P every nonzero polynomial condition in
finitely many sigma-twists of finitely many K-parameters can be avoided. Lemma D
is not used in Theorem 4 or Corollary 5.

## 6. Generality (class N)

Theorem 4 is stated for any prime right Noetherian ring with two comaximal
charts. For a field crossed product K*G it applies when G has normal subgroups
A_1, A_2 contained in the kernel N with K*A_i commutative, G/A_i amenable and
acting faithfully on Frac(K*A_i), and the comaximality holds; Lemma 2's proof
gives comaximality whenever A_2 = <z> is infinite cyclic, K*A_1 is finitely
generated over K, T' = K*(A_1 A_2) = ⊕ z^l K*A_1 with K central, and (O) holds
(for instance z u^a z^{-1} = beta(a) u^a with beta: A_1 -> K^× injective, by the
Vandermonde argument). The proof for R_P uses only that P has infinite order and
mu1, mu2 are multiplicatively independent. Class N in general is NOT covered:
a class-N ring need not have two comaximal charts.

## 7. First gap

G(D) for a finitely generated Goldie-torsion R_P-module D that is both
C1-torsion-free and C2-torsion-free. Equivalently: for x in D and t != 0 find
h in D with D_{C1} = (x+ht)R_{C1} AND D_{C2} = (x+ht)R_{C2}. Each condition
alone is solved by Lemma 3 (module form, proof of Theorem 4). The first
unsupported inference is that the two good sets intersect. Model case:
D = R/(w-1)R ≅ T (Section 4).

## 8. Non-claims

S is not proved for all anchors of R_P, nor for class N. No counterexample is
claimed. Lemma 3 inherits PR-7's review level. Computations are finite
illustrations. No novelty or priority claim; the chart idea is the classical
observation that an Ore localization of a crossed product can be a crossed
product with a faithful action, combined with PR-7.
