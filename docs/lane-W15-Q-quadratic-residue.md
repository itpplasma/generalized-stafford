# Quadratic residues in the transfinite testbed T (lane W15)

**Current scope:** [W17](lane-W17-T-polynomial-residues.md) replaces the
quadratic recursion by one proof for all positive polynomial degrees.
The [fixed-localization](lane-W17-T-fixed-localization.md) and
[linear-coefficient](lane-W17-T-linear-coefficients.md) arguments also
allow arbitrary coefficient variables, with finite dimension rather
than this exact lattice conclusion. The open-cubic descriptions below
record the earlier frontier.

Lane W15-T-polynomial-monic, 2 November 2026. Independent proof-audit (note sha256
d1fea822...e5c9, checker 113e1480...ffe): Lemmas 1-3, Proposition 4, Theorem 5 and Corollary 6
PASS. REPAIRS (binding): Lemma 3 reads "r·eta(Lambda) ⊆ Lambda"; in Corollary 6 replace the
parenthetical by "(At r = (z_1-1)^{-1}, s = 0, Theorem 5 also verifies the hypothesis of W15-T
Proposition 5; for general r, s the corollary follows from the lattice isomorphism directly, as
in W15-T Theorem 3.)" and read "number of irreducible factors counted with multiplicity".
Remarks 4.1 and 4.3 (heat-operator analogue) are unverified commentary, not used. Scope: S at
d_beta follows from Theorem A once delta(d_beta) = 1 is known (T has centre Q); the result is a
dimension computation inside Theorem A's scope, not a new hypothesis removal. Checker:
`python3 -I research/lane_W15_Q_monic_check.py` (bookkeeping controls only).

---

# Invariant ideals at the quadratic residue anchor

Proposed persisted name: `docs/lane-W15-Q-quadratic-residue.md`; checker
`research/lane_W15_Q_monic_check.py`. Task W15-T-polynomial-monic, mode
DISCOVER, 2 November 2026. Not yet independently audited.

**Result.** At `d_beta = x + r(z_1) b^2 + s(z_1)` (b = theta'), with r, s in L
and r nonzero (in particular r = (z_1-1)^{-1}, s = 0), every nonzero
D-stable right ideal of A is `pA` for a unique monic `p in Q[b]`. Hence the
monic-element hypothesis of DI-51 holds at beta = b^2, T/d_beta T has the
submodule lattice of Q[b], is 1-critical, and the prescribed affine identity
holds at d_beta for every nonzero tail.

## 0. Notation

As in [W15-T, Section 1](lane-W15-T-invariant-ideals.md): `C` the Nagata
domain, `L = Q[z_1]_(z_1)`, `eta = sum_{i>=2} y_{i+1} partial_i` (the
displayed `delta - y_2 epsilon`; it does not involve z_1), `epsilon =
partial_1`, `A = C[b; eta]`, `T = A[x; epsilon]`. Elements of `L` are killed
by eta, hence central in A. Put

```
D(a) = [d_beta, a] = epsilon(a) + r [b^2, a]   (a in A),
[b^2, c] = 2 eta(c) b + eta^2(c)                (c in C),   D(b) = 0.
```

`K = Frac(C)`, a subfield of `Q(z_1, z_2, ...)`; `K[b; eta]` is right
Euclidean. For `f in Q(z_1,...,z_R)` the *top index* of f is the largest
`i >= 2` with `partial_i f != 0` (none if `f in Q(z_1)`). "Monic" means
leading b-coefficient 1; a unit leading coefficient c is normalised by right
multiplication with c^{-1}.

**Submodules.** Right division by d_beta (monic in x) gives `T = d_beta T + A`
uniquely, so `M = T/d_beta T` is A as a right A-module, and
`[a]x = [-D(a) - a r b^2 - a s]`. A right ideal J of A is the trace of a
submodule iff `D(J) subset J`; the correspondence is a lattice isomorphism.
(Same argument as W15-T Section 1; s is central in A and drops out.)

## 1. Three tools

**Lemma 1 (top variable).** If `f in Q(z_1,...,z_M)`, M >= 2 (rational, not
only polynomial), then `eta^m(f) = y_{M+m} partial_M f + (an element of
Q(z_1,...,z_{M+m-1}))` for m >= 1; here `partial_M f` may vanish. If
`eta(f) in Q(z_1)` then `f in Q(z_1)` and `eta(f) = 0`.

*Proof.* `eta(f) = y_{M+1} partial_M f + sum_{i<M} y_{i+1} partial_i f`; the
first term is the only one containing z_{M+1}. Induct on m, using that
`eta(partial_M f)` and eta of the remainder involve only z_{<=M+m}. For the
second claim, a top index M would force `partial_M f = 0`. QED.

**Lemma 2 (eta-stable ideals).** Let `C' = C[z_1^{-1}]`. Every nonzero
eta-stable ideal of C' equals C'.

*Strategy: the coordinate-derivative argument of W15-T Lemma 1 with eta.*
Let I be such an ideal; C' is Noetherian, so choose generators in
`Q(z_1,...,z_N)`, N >= 2. Each `partial_j` is a derivation of C' (quotient
rule, E multiplicative), and for `j > N` it maps I into I by Leibniz. Since
`[partial_{j+1}, eta] = partial_j` for j >= 2, descending induction gives
`partial_j(I) subset I` for all j >= 2. Clear denominators to get a nonzero
polynomial `F = sum_alpha F_alpha(z_1) z^alpha in I` (alpha over tail
monomials); for alpha of maximal total degree with `F_alpha != 0`,
`partial^alpha F = alpha! F_alpha(z_1) in I`. Write `F_alpha = z_1^k u` with
`u(0) != 0`. Then u avoids every block prime `p_m` (p_1 = (z_1), and
`p_m cap Q[z_1] = 0` for m >= 2), so u is a unit of C and `F_alpha` is a unit
of C'. QED.

**Lemma 3 (leading ideals).** For a D-stable right ideal J of A (or of
`A' = A[z_1^{-1}]`, to which D extends) let `Lambda_n` be the set of leading
coefficients of degree-n elements of J, with 0. Then `Lambda = union_n
Lambda_n` is an eta-stable ideal of C (resp. C'), up to the factor r:
`r eta(Lambda) subset Lambda`.

*Proof.* Right multiplication by `c` and by `b` gives ideals with `Lambda_n
subset Lambda_{n+1}`. For `f = c b^n + (lower)`, `D(f) = 2 r eta(c) b^{n+1} +
(lower)`, because `D(c' b^i) = D(c') b^i` has degree <= i+1 with
`b^{i+1}`-coefficient `2 r eta(c')`. QED.

In C', `r = z_1^j (unit)` is a unit, so there `Lambda` is eta-stable.

## 2. The generic fibre: invariant monic polynomials are rational

**Proposition 4.** Let `p = sum_{i=0}^n a_i b^i in K[b; eta]`, `a_n = 1`,
with `D(p) in p K[b; eta]`. Then `p in Q[b]`.

*Strategy: equate b-coefficients of D(p) = pk top-down and track the newest
tail variable. Each step raises the top index of a_{n-1-m} by one with an
explicit coefficient; the last equation demands that coefficient be 2, while
binomial bookkeeping forces 2 - 2^{1-n}.*

Since `deg D(p) <= n`, `D(p) = p k` with `k in K`. Using
`b^i k = sum_j C(i,j) eta^{i-j}(k) b^j`, the coefficient of `b^j` gives, for
`0 <= j <= n`,

```
(E_j)  epsilon(a_j) + r eta^2(a_j) + 2 r eta(a_{j-1})
              = sum_{i=j}^{n} C(i,j) a_i eta^{i-j}(k),     a_{-1} = 0.
```

(E_n) reads `k = 2 r eta(a_{n-1})`.

*Case 1: a_{n-1} has a top index N.* Put `phi = partial_N a_{n-1} != 0`.
By Lemma 1, k has top index N+1 with `partial_{N+1} k = 2 r phi`. Claim, for
`m = 0, ..., n-1`: `a_{n-1-m} in Q(z_1,...,z_{N+m})` and
`partial_{N+m} a_{n-1-m} = c_m phi`, where

```
c_0 = 1,    c_{m+1} = C(n, m+1) - c_m / 2.
```

m = 0 is the definition. Assume the claim for 0..m and read (E_j) at
`j = n-1-m`. Every term except `2 r eta(a_{j-1})` lies in
`Q(z_1,...,z_{N+m+2})`: `eta^2(a_j)` by Lemma 1; for i = n,
`eta^{m+1}(k)` has top index <= N+m+2; for `j <= i < n`, `a_i` lies in
`Q(z_{<=N+n-1-i})` and `eta^{i-j}(k)` in `Q(z_{<=N+1+i-j})`, both within
`z_{<=N+m+1}`. If m < n-1 and `a_{j-1}` had top index `R >= N+m+2`, Lemma 1
would put `y_{R+1} partial_R a_{j-1}` into the equation alone; so
`a_{j-1} in Q(z_{<=N+m+1})`. Now compare coefficients of the linear variable
`z_{N+m+2}` (Lemma 1 for each of the three contributing terms):

```
r c_m phi + 2 r partial_{N+m+1} a_{j-1} = 2 C(n, m+1) r phi.
```

Dividing by `2 r` proves the claim for m+1. At m = n-1 (j = 0) there is no
`a_{-1}`, and the same comparison gives `c_{n-1} = 2`, i.e.
`c_n := 1 - c_{n-1}/2 = 0`. But by induction
`c_m = sum_{i=0}^{m} C(n,i) (-1/2)^{m-i}`, so `c_n = (1 - 1/2)^n = 2^{-n}`.
This contradiction excludes Case 1. (For n = 1 this is the degree-one
Riccati equation `w epsilon(u) = eta^2(u) - 2u eta(u)` of W15-T Lemma 6,
now for u in K.)

*Case 2: a_{n-1} in Q(z_1).* Then `k = 0` and `D(p) = 0`. Suppose
`a_{n-1}, ..., a_j in Q(z_1)` (true for j = n-1). (E_j) becomes
`epsilon(a_j) + 2 r eta(a_{j-1}) = 0`, so `eta(a_{j-1}) in Q(z_1)`; Lemma 1
gives `a_{j-1} in Q(z_1)` and `eta(a_{j-1}) = 0`, hence `epsilon(a_j) = 0`
and `a_j in Q`. At j = 0, `epsilon(a_0) = 0`. All `a_i in Q`. QED.

## 3. Classification

**Theorem 5.** Every nonzero D-stable right ideal J of A equals `pA` for a
unique monic `p in Q[b]`; conversely each such pA is D-stable.

*Strategy: Proposition 4 fixes the generic generator p; the cofactor ideal
has a C-torsion quotient, which Lemmas 2--3 and D(z_1) = 1 kill.*

*Step 1 (generic fibre).* Every element of `K[b; eta]` is `a t^{-1}` with
`a in A`, `t in C \ 0`: use `t^{-k} b = (b t + k eta(t)) t^{-k-1}` and common
denominators. So `J_K = J K[b;eta] = {g t^{-1} : g in J}`; it is D-stable
(D extends to K by the quotient rule) and nonzero. Its monic generator p of
least degree n satisfies Proposition 4, so `p in Q[b]`.

*Step 2 (J subset pA).* For g in J divide by the monic p in A:
`g = p q + h`, `deg h < n`. Then `h in pK[b;eta]`, whose nonzero elements
have degree >= n; so h = 0. Put `J_1 = {g in A : pg in J}`. Then
`J = p J_1`, J_1 is a right ideal, and it is D-stable since
`D(pg) = p D(g)` (`D(p) = 0`). Writing `p = g t^{-1}` with g in J gives
`pt in J`, so `t in J_1 cap C`, `t != 0`.

*Step 3 (J_1 = A).* Let `J_1' = J_1 A'` in `A' = A[z_1^{-1}]` (z_1 is
central in A). It is D-stable, and its leading ideal `Lambda` contains t.
By Lemma 3 and Lemma 2, `Lambda = C'`, so J_1' contains a monic `f` of some
degree m. Then `V = A'/J_1'` is generated as a right C'-module by the classes
of `1, b, ..., b^{m-1}`. Since `b^i t^{i+1} in tA subset J_1`,
`t^m` annihilates V, so `Ann_{C'}(V)` is nonzero. It is eta-stable: if
`Vc = 0` then `v eta(c) = (vb)c - (vc)b = 0`. By Lemma 2, `Ann_{C'}(V) = C'`,
so `V = 0` and `z_1^e in J_1` for some e >= 0. Finally `D(z_1) = 1`, so
`D(z_1^e) = e z_1^{e-1} in J_1`; descending gives `1 in J_1`.

Hence `J = pA`. Conversely `D(pa) = p D(a)`. Uniqueness: `pA subset qA`
iff q divides p in Q[b] (monic division). QED.

**Corollary 6.** `T/d_beta T` has submodule lattice isomorphic to the ideal
lattice of `Q[b]`; it is 1-critical with `Kdim = 1`; `M/pA` has length equal
to the number of irreducible factors of p. For all `a != 0` and B in T there
are H, U, V with `1 = d_beta U + (B + H a) d_beta V`.

*Proof.* As W15-T Theorem 3 and Corollary 4, with Theorem 5 replacing Lemma 2
(equivalently, Theorem 5 verifies the hypothesis of W15-T Proposition 5).
d_beta is regular in the domain T, Q is infinite, apply the fixed-ideal
theorem of [core-theorem](core-theorem.md) at I = d_beta T. QED.

## 4. Remarks

1. *Where the obvious obstruction dies.* In the Weyl analogue
   `d = x + r(t) partial_s^2` (heat operator) the Galilean element
   `G = s - 2 tau(t) partial_s`, `tau' = r`, has `D(G) = 0`, and GA has no
   monic element when the leading coefficient is a non-unit. Here two things
   block it: eta has no rational "coordinate" (no u in K with `eta(u)` a
   nonzero element of Q(z_1), Lemma 1), and for `r = (z_1-1)^{-1}` the time
   function `tau = log(1 - z_1)` is not rational. Proposition 4 is the
   general form of the first block.
2. Only the following properties of the residue were used: r, s are killed
   by eta and epsilon-differentiable inside L, r is nonzero, and r is a unit
   of C'. Proposition 4 used `beta = b^2` through the explicit form of
   `[b^2, c]`; a general polynomial beta of degree >= 3 needs its own
   top-variable recursion (not done).
3. Proposition 4 corrects the reading in the W15-T packet that degree
   raising defeats a classification: it defeats the least-degree argument of
   W15-T Lemma 2, but not the generic-fibre argument.

## 5. Evidence

`lane_W15_Q_monic_check.py` (sympy, exact rational arithmetic, `python3 -I`,
about 8 s), all PASS: (1) `c_n = 2^{-n}` for n <= 40 from the recursion;
(2) `[partial_{j+1}, eta] = partial_j` and the Lemma 1 top coefficient on
random polynomials; (3) the displayed top-coefficient identity for (E_j),
computed directly from independent implementations of D on A and of
right multiplication by k in K[b;eta], for n = 1, 2, 3 and random a_i with
the prescribed top indices, including the absence of higher variables;
(4) the degree-one Riccati identity for a rational u; (5) `D(z_1) = 1`,
`D(Q[b]) = 0`. These checks are controls of the bookkeeping only; the proof
is Sections 1--3.

## 6. Audit scopes requested

Sidedness (right ideals; left coefficients in `K[b;eta]`; the right-fraction
form of Step 1); the index range of the recursion in Case 1 (j = n-1-m,
binomial C(n, m+1), last step j = 0); Lemma 1 for rational (not only
polynomial) f; Lemma 2's unit claim for `F_alpha` in C'; the V-annihilator
step and `b^i t^{i+1} in tA`.

```text
TASK / MODE / RESULT: W15-T-polynomial-monic / DISCOVER / theorem (unaudited)
CLAIM AND SCOPE: at d=x+r(z_1)theta'^2+s(z_1), r,s in L, r nonzero (incl.
  r=(z_1-1)^{-1}), every nonzero D-stable right ideal of C[theta';eta] is pA,
  p in Q[theta'] monic; hence DI-51's monic hypothesis holds at beta=theta'^2,
  Kdim(T/d_beta T)=1 (1-critical) and S at d_beta for every nonzero tail.
EVIDENCE: Lemmas 1-3, Proposition 4 (generic-fibre top-variable recursion,
  obstruction value 2^{-n} != 0), Theorem 5, Corollary 6; checker
  lane_W15_Q_monic_check.py ALL PASS (bookkeeping controls only).
FIRST GAP: none found by the author; independent proof-audit pending.
SURVIVING CONDITIONAL SUFFIX: W15-T Proposition 5 and the fixed-ideal theorem
  turn Theorem 5 into Corollary 6.
NON-CLAIMS: no result for deg beta >= 3, for other anchors, for universal E2
  or the universal conjecture; no formalization, no novelty claim.
LEDGER: DI-51 CONDITIONAL -> PROVED-POSITIVE at beta=theta'^2 after audit
  (new PR row); FA-15 next-anchor pointer to be advanced.
NEXT DISTINCT ACTION: independent proof-audit of Proposition 4 and Theorem 5;
  then the cubic residue beta=theta'^3, where [b^3,c] has three lower terms
  and the recursion must be redone.
```
