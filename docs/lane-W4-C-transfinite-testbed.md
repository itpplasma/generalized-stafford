# Transfinite testbeds: Kdim R versus principal quotients, and simple rings of Kdim > omega

Wave-4 lane evidence (task W4-C-transfinite-testbed), 1 November 2026. Independent
proof-audit (candidate sha256 9f481930...6012): T1 PASS (add: prime right Goldie rings
are right nonsingular, used for the subisomorphism of uniform right ideals); T2 REPAIR:
the general bound Kdim M <= max Kdim(C/c_iC) + 2 is proved only when Kdim(C/cC) is
finite (otherwise cite [MR] 6.5.4, recollection); the consequences Kdim C = omega =>
Kdim C[theta;delta] = omega and omega-critical stand; [GW2] in the Yekutieli--Zhang
quote is the Goodearl--Warfield textbook (1989). C3 PASS: Kdim S_lambda = omega,
delta(x) = omega in A_1(S_lambda), Kdim A_1(S_lambda) >= omega+1 (the upper bound
omega+2 is a recollection); only the residual obstruction of DI-8 transports, and
f = p already gives 1 = px - xp, so the displayed residuals are not minima. Q3
(coverage by PR-6) is a SKETCH only: a stage need not contain p unless the datum does
(use B = p); Z need not contain theta; deviation >= omega of D unproved.

---

# W4-C transfinite testbed: written proofs

Conventions as in COMMON.md: right modules, Kdim = right Gabriel-Rentschler
dimension (deviation of the submodule lattice), Kdim 0 = -1. "Torsion" = Goldie
torsion. delta(d) = Kdim(R/dR).

Two standard facts used throughout (self-contained proofs sketched):

(F1) Deviation is monotone under strictly order-preserving maps of posets
(restrict descending chains; transfinite induction on intervals). In particular
a strictly increasing map from the submodule lattice of N into that of M gives
Kdim N <= Kdim M.

(F2) If M has a descending chain M_0 > M_1 > ... with infinitely many factors of
Kdim >= gamma, then Kdim M >= gamma + 1 (definition of deviation). Conversely
Kdim M <= alpha as soon as in every descending chain all but finitely many
factors have Kdim < alpha.

## Theorem 1 (Q1). Kdim R = sup_d (delta(d) + 1)

**Statement.** Let R be a prime right Noetherian ring that is not Artinian.
Then

    Kdim R = sup { Kdim(R/cR) + 1 : c regular }.

In particular, for every ordinal gamma: some regular c has Kdim(R/cR) >= gamma
iff Kdim R >= gamma + 1. With gamma = omega: **some regular d has
delta(d) >= omega iff Kdim R >= omega + 1**; equivalently, every regular d has
finite delta iff Kdim R <= omega. Hence a simple right Noetherian ring with an
infinite central field is an "eligible stage" of PR-6 iff Kdim R <= omega.

**Proof.** (<=) For regular c, left multiplication by c^i is injective, so
c^iR/c^{i+1}R is isomorphic to R/cR for every i (r -> c^i r induces
R/cR -> c^iR/c^{i+1}R, injective since c^i r in c^{i+1}R implies r in cR by
left cancellation). The chain c^iR is strictly descending when c is a nonunit
(and R/cR = 0 otherwise). By (F2), Kdim R >= Kdim(R/cR) + 1.

(>=) Let beta = Kdim R and gamma < beta. We find regular c with
Kdim(R/cR) >= gamma. Take a critical right ideal U (every nonzero Noetherian
module has a critical submodule). By Goldie, R has an essential right ideal
E = U_1 + ... + U_n (direct) of uniform right ideals; in a prime Goldie ring
each U_i embeds in U (choose v with vU_i nonzero and u -> vu injective), so
Kdim E <= Kdim U. E contains a regular c_0, so Kdim(R/E) <= Kdim(R/c_0R) <
beta by (<=). Hence beta = max(Kdim E, Kdim R/E) = Kdim E <= Kdim U <= beta,
i.e. U is beta-critical.

If Kdim(U/V) < gamma for every nonzero V <= U, then in any descending chain
U = V_0 > V_1 > ... every factor V_i/V_{i+1} is a subquotient of U/V_{i+1}
with V_{i+1} nonzero, hence has Kdim < gamma, and (F2) gives Kdim U <= gamma
< beta, a contradiction. So some nonzero V <= U has Kdim(U/V) >= gamma. As U
is uniform, V is essential in U, so U/V is Goldie torsion. U/V is finitely
generated, say by u_1,...,u_r + V, and Kdim(U/V) = max_j Kdim((u_jR+V)/V),
so some cyclic (u_jR+V)/V = R/J with J = {r : u_j r in V} has Kdim >= gamma.
J is essential (V essential in U), so by Goldie's theorem J contains a regular
element c. Then R/cR maps onto R/J and Kdim(R/cR) >= gamma.

Taking sup: if beta = gamma+1 the c found has delta(c)+1 >= beta; if beta is a
limit the values delta(c)+1 are cofinal in beta. QED.

Remarks. (i) The (<=) half is PR-2 ("Kdim R <= omega forces finite delta").
The (>=) half and the formula are very likely folklore (Gordon-Robson memoir
style); no novelty claimed. (ii) Theorem 1 does NOT assert that delta = omega
exactly is attained when Kdim R >= omega+1.

## Theorem 2 (Kdim of a differentially simple differential operator ring)

**Statement.** Let C be a commutative Noetherian domain, delta a derivation
with C delta-simple, and S = C[theta; delta] (theta c = c theta + delta(c)).
Then every finitely generated torsion right S-module M has

    Kdim M <= max_i Kdim(C/c_iC) + 2   for finitely many nonzero c_i in C

(depending on M). Consequently, if Kdim C <= omega (equivalently every proper
quotient C/cC has finite Krull dimension), every regular s in S has
delta(s) < omega and Kdim S <= omega; if moreover Kdim C = omega, then

    Kdim S = omega exactly, and S_S is omega-critical.

No characteristic assumption is used.

**Proof.**

Step 0 (Ore sets). For a nonzero sigma in C, ad(s) := s sigma - sigma s
lowers theta-degree by at least one (C commutative), so ad^{n+1}(s) = 0 when
deg s = n, and s sigma^N = sum_j binom(N,j) sigma^{N-j} ad^j(s). For N > n every
term lies in sigma S, so s sigma^N in sigma S: every multiplicative subset of
C\{0} is right (and symmetrically left) Ore in the domain S. Put T = C\{0},
K = Frac C. Then S_T = K[theta; delta], and for c in T, S_c = C_c[theta; delta]
(both inside K[theta;delta]).

Step 1 (C-torsion modules). For nonzero c in C, filter S/cS by theta-degree.
gr S = C[t] (domain), and gr(cS) = c C[t] because the symbol of cs is c times
the symbol of s. For submodules N < N' of a module with a discrete exhaustive
filtration, gr N < gr N' strictly, so (F1) gives Kdim_S(S/cS) <= Kdim_{C[t]}
(C/cC)[t] = Kdim(C/cC) + 1 (commutative Noetherian ring of finite classical
dimension, GR dimension = classical dimension; Kdim(C/cC) finite is the case
used; in general the bound is the GR dimension of (C/cC)[t]). Since C/c^kC and
C/cC have the same radical, Kdim(S/c^kS) <= Kdim(C/cC) + 1 for all k.
A finitely generated module X whose elements are each killed by some power of
c is a quotient of a finite sum of S/c^kS, so Kdim X <= Kdim(C/cC) + 1 =: D_c.
Likewise a finitely generated T-torsion module is a quotient of a finite sum of
S/c_iS and has Kdim <= max_i D_{c_i}.

Step 2 (generic fibre). M is torsion, so M_T is a finitely generated torsion
module over K[theta;delta], a right Euclidean domain (leading coefficients in a
field); hence dim_K M_T = N < infinity.

Step 3 (split off T-torsion). Let tau be the T-torsion submodule of M; it is
finitely generated, so Kdim tau < omega-type bound of Step 1. Put
Mbar = M/tau: T-torsion-free, finitely generated, Mbar embeds in Mbar_T = M_T.

Step 4 (a lattice with connection). Choose a K-basis e_1..e_N of M_T inside
Mbar and generators m_1..m_r of Mbar. Write m_j = sum e_i k_ij and
e_i theta = sum e_l g_li with k, g in K, and choose a common denominator c in T.
L := sum e_i C_c (free over C_c of rank N) satisfies
(e_i x) theta = (e_i theta) x - e_i delta(x) in L, so L is an S_c-submodule;
m_j in L and e_i in Mbar give L = Mbar S_c (= Mbar tensor S_c).
S_c-submodules of L are exactly the C_c-submodules stable under
nabla(p) = p theta, which satisfies nabla(p x) = nabla(p) x - p delta(x).

Step 5 (finite length of L). C_c is delta-simple (a delta-stable ideal J of C_c
has delta-stable contraction J cap C, which is 0 or C). Lemma: over a
commutative Noetherian ring B with a derivation, the Fitting ideals of a
finitely generated module P with a connection are delta-stable. (Lift nabla to
B^r -> B^r on a presentation with kernel Kmod; nabla'(Kmod) <= Kmod; the
derivative of a minor of columns k_1..k_p in Kmod is a sum of minors with one
column replaced by nabla'(k_l) - A k_l, A the matrix of nabla' on the basis; the
nabla' terms are minors of Kmod; the A-terms sum to d/de det(((1+eA)Kmat)_I) at
e = 0, a combination of minors of Kmat by Cauchy-Binet.) Over delta-simple B,
each Fitting ideal is 0 or B, so P is projective of constant rank. Any
nabla-stable submodule N' of L and the quotient L/N' carry connections, so a
strict inclusion N' < N'' of such submodules has N''/N' nonzero projective over
the domain C_c, of rank >= 1. Ranks add, so chains of S_c-submodules of L have
length <= N.

Step 6 (bound). Let Mbar = M_0 >= M_1 >= ... be a descending chain. The chain
M_i S_c in L stabilizes from some i_0. For i >= i_0, M_i/M_{i+1} becomes zero
after inverting c, i.e. every element is killed by a power of c (right Ore
common denominators), and it is finitely generated; by Step 1 its Kdim is
<= D_c. By (F2), Kdim Mbar <= D_c + 1. Hence
Kdim M = max(Kdim tau, Kdim Mbar) <= max(D_{c_i}, D_c + 1), as claimed.

Consequences. If Kdim C <= omega then each D_c is finite, so delta(s) < omega
for every nonzero (= regular) s in S, and Theorem 1 gives Kdim S <= omega.
For ideals I of C, IS = sum_n I theta^n (left coefficients) and IS cap C = I,
so (F1) gives Kdim S >= Kdim C. If Kdim C = omega, Kdim S = omega. Every
nonzero right ideal of the domain S contains a nonzero s, and S/sS has finite
Kdim, so S_S is omega-critical. QED.

Literature status. QUOTED (Yekutieli-Zhang, arXiv math/0110008, §3 and Example
6.1): "Examples of noetherian simple rings with infinite Krull dimension were
given by Shamsuddin [Sh] and Goodearl-Warfield [GW2]." and "Let R[θ; δ] be the
noetherian simple domain of infinite Krull dimension constructed in [GW2, 4.6].
... R is a noetherian regular commutative k-algebra of infinite Krull dimension
obtained by localizing a polynomial ring of countably many variables, which is
essentially the example of Nagata". QUOTED (search-engine summary of the
introduction of Goodearl-Lenagan, Trans. AMS 275 (1983), not read in full):
Goodearl-Warfield (PLMS 45 (1982) 49-70) give a formula when S is commutative
Noetherian of finite Krull dimension, and "when S is a commutative noetherian
ring with infinite Krull dimension, Lenagan has determined the Krull dimension
of T" (Lenagan, Rocky Mountain J. Math. 13 (1983) 475-480). RECOLLECTION
(unverified): the finite-dimensional formula is Kdim C[theta;delta] = Kdim C
unless some maximal ideal of maximal height is delta-stable, and Lenagan's
infinite case contains Theorem 2's value omega. Theorem 2 is therefore most
likely a special case of Lenagan 1983; the proof above is independent and
self-contained. ams.org and projecteuclid.org were not reachable from this
session (network allow-list), so the primary statements were not checked.

## Corollary 3 (Q2, Q4): the infinite-centre transfinite cell is not empty

Let S_lambda = C[theta;delta] be the repository's ring
(finite-data-compression §3 / integral-coefficient-compression Appendix:
Nagata block domain C over k = Q(lambda_{m,j}), delta(y_{m,j}) =
lambda_{m,j} y_{m,j}; C delta-simple, Kdim C = omega; S_lambda simple
Noetherian domain; centre contains the infinite field k).

(a) Kdim S_lambda = omega exactly (Theorem 2). Hence every anchor of S_lambda
has finite delta (Theorem 1 / PR-2) and S_lambda is covered DIRECTLY by
Theorem A (Corollary B, Kdim R <= omega), without finite-stage transfer. The
same holds for the Goodearl-Warfield / Shamsuddin-type simple rings C[theta;
delta] over any delta-simple Noetherian domain of Kdim omega.

(b) R = A_1(S_lambda) is a simple Noetherian domain with infinite centre
(contains k) and

    delta(x) = Kdim_R(R/xR) = Kdim S_lambda = omega exactly,  R/xR omega-critical,
    omega + 1 <= Kdim R <= omega + 2.

(Submodules of R/xR = S[p] are I[p] for right ideals I of S, as in the
appendix; criticality from (a); Kdim R >= delta(x)+1 by Theorem 1; upper bound
by two Ore extensions, McConnell-Robson 6.5.4, RECOLLECTION.)
So: **simple right Noetherian rings with infinite centre and Kdim >= omega+1
exist** (Q2 YES), and **simplicity plus infinite centre does not bound Kdim by
omega** (Q4 REFUTED). The infinite-centre cell of S is NOT closed by Theorem A
plus Theorem 1. This was already implicit in the repository (eq. (5) of
finite-data §3 plus the easy half of Theorem 1); what is new here is the exact
value omega of the anchor and its criticality.

(c) DI-8 in a SIMPLE ring. In R = A_1(S_lambda) with c_m = z_{m,1} in C and
source f_m = p c_m (H = p c_m, a = 1, B = 0): p c_m x = x c_m p + c_m, so
I_m = xR + f_m xR = xR + c_mR, corresponding to the right ideal c_mS of S;
m - 1 <= Kdim R/I_m <= m. For finite F, intersection_{m in F} I_m = xR + c_F R
with c_F = product c_m, while intersection over all m of c_m S =
sum_n (intersection c_m C) theta^n = 0, so intersection I_m = xR (dimension
omega). Thus the limit-cofinality obstruction DI-8 holds verbatim in a simple
Noetherian ring with infinite centre at an omega-critical anchor (where S is
known to hold by PR-6).

## Q3: coverage

R = A_1(S_lambda) is covered by PR-6 (finite stages A_1(S_{F,E_0}),
finite-data §3.2). For A_1(S) with S any simple Noetherian ring of Kdim omega
with infinite central field, PR-6 needs eligible stages, which by Theorem 1
means simple Noetherian subrings of Kdim <= omega with infinite central field
containing the datum. Structural remark: a subring A of A_1(S) containing x
and p and Q is A_1(Z) with Z = A cap S (coefficient extraction by the locally
nilpotent ad x, ad p; sketch, not audited), and Theorem 1 with the lattice
embedding of right ideals of Z into A/xA gives Kdim A >= Kdim Z_Z + 1; so a stage containing x, p needs Kdim Z < omega,
where Z ⊂ S contains the S-part of the datum. For S_lambda such Z exist
(S_{F,E_0}). They plausibly fail to exist when delta is not locally finite on
C (e.g. delta(y_n) involving y_{n+1}, so that any delta-closed subring contains
all y_n, and D := Z cap C contains Q[y_1,y_2,...]; any such D between P and
E^{-1}P has localizations P_{p_m}, so its ideal lattice has deviation >= omega).
Not proved: (i) delta-simplicity of a concrete non-locally-finite derivation on
the Nagata domain; (ii) Kdim Z_Z >= Kdim(Z cap C) for the relevant Z. Until
both are proved no provably uncovered testbed exists.
