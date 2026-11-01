# Transfinite second call: bilateral merge, colon splitting and the one-merge formula

Independent proof-audit (wave 2, note sha256 7e9233d4...4c1c): S1, S2 PASS; S3, S4, S5 REPAIR applied here. Checker: python3 -I research/check_bilateral_merge.py (10 polynomial identities; module claims verified by hand in review). Conventions: PLAN.md Section 1 and
[transfinite-descent-2026-11-01.md](transfinite-descent-2026-11-01.md) (cited as [TD]). R is nonzero, simple,
right Noetherian, with an infinite central field k. Right modules; dim is
Gabriel--Rentschler dimension (-1 for the zero module). I is a right ideal
containing a regular element, M = R/I, and q: R -> M is the quotient map.
For a right ideal P and an element h of R, (P:h) = {r in R : hr in P}.
Products are in the displayed order. Nothing below uses criticality except
where it is stated explicitly (Section 5).

Fix a datum (x,t), t != 0, a source f = x + Ht with J = I + fR, residual
e = dim R/J >= 0, and A = A_f = (I:f). Second sources are g = H_2 t in Rt.
Write z = q(f), w = q(g). Then A = ann(z) and A_g := (I:g) = ann(w).

## 1. Exact colon splitting

**Lemma 1.1.** For every g in R and every right ideal P containing I,

    dim R/(P + gA) = max( dim R/(P + gR), dim R/(A + (P:g)) ).

In particular (P = I and P = J):

    dim R/(I + gA_f) = max( dim R/(I+gR), dim R/(A_f + A_g) ),
    dim R/(J + gA_f) = max( dim R/(J+gR), dim R/(A_f + (J:g)) ).

*Proof.* The sequence 0 -> (P+gR)/(P+gA) -> R/(P+gA) -> R/(P+gR) -> 0
is exact. The map R -> (P+gR)/(P+gA), r |-> gr, is onto. Its kernel is
{r : gr in P + gA}. If gr = p + ga then g(r-a) in P, so r in A + (P:g);
the converse is clear. Hence (P+gR)/(P+gA) = R/(A+(P:g)). Dimension is
the maximum on short exact sequences of finitely generated modules
(McConnell--Robson 6.2.4). QED.

**Consequence.** The frozen first bound dim R/(I+H_2tA_f) <= e of
[TD §7] contains, as a necessary part, the UNRESTRICTED offset-zero bound
dim R/(I + gR) <= e. So the frozen gap at (x,t,f) forces the offset-zero
datum (0,t) to have a source of residual <= e. The colon adds exactly
one further quantity, dim R/(A_f + A_g), the dimension of the pushout of
R/A_f <- R -> R/A_g, that is, of the largest common cyclic quotient of
zR and wR with z and w identified.

## 2. The bilateral inclusion

Define right ideals Q_0 = I and

    Q_{n+1} = Q_n + f(Q_n : g) + g(Q_n : f).

Each f(P:g) is a right ideal because (P:g) is one. The chain is ascending,
so it stops; let Q_inf(f,g) be its union. Put Q_1 = I + fA_g + gA_f.

**Theorem 2.1 (bilateral inclusion).** For every lambda in k^×,

    I + (f + lambda g)R  ⊇  Q_inf(f,g)  ⊇  Q_1 = I + fA_g + gA_f.

Moreover Q_inf(f,g) is the least right ideal Q ⊇ I with (Q:f) = (Q:g).
In module terms Q_inf/I is the least submodule N of M such that z+N and
w+N have equal annihilators in M/N; equivalently z r + N |-> w r + N is a
well-defined isomorphism (z+N)R -> (w+N)R.

*Proof.* Let P = I + (f+lambda g)R. Suppose Q_n ⊆ P. For r in (Q_n:g),
fr = (f+lambda g)r - lambda gr lies in P + Q_n = P. For r in (Q_n:f),
lambda gr = (f+lambda g)r - fr lies in P, and lambda is a central unit,
so gr lies in P. Hence Q_{n+1} ⊆ P, and by induction Q_inf ⊆ P.

If Q = Q_inf then f(Q:g) ⊆ Q and g(Q:f) ⊆ Q, that is (Q:g) ⊆ (Q:f) and
(Q:f) ⊆ (Q:g). Conversely let Q ⊇ I with (Q:f) = (Q:g). If Q ⊇ Q_n then
(Q_n:g) ⊆ (Q:g) = (Q:f), so f(Q_n:g) ⊆ Q, and similarly g(Q_n:f) ⊆ Q.
Thus Q ⊇ Q_inf. The module translation is immediate: (Q:f) is the
annihilator of q(f) modulo Q/I. QED.

*Remark.* The inclusion Q_inf ⊆ P_lambda also follows directly from the minimality clause: P_lambda ⊇ I, and (P_lambda:f) = (P_lambda:g) by the two identities in the proof, so P_lambda is one of the right ideals Q in that clause. Noetherianity, infinite k and simplicity are not used in this theorem.

[TD Prop. 4.2(a)] is the inclusion of the summand gA_f only. The summand
fA_g is new; it is what makes the first bound below splittable into a part
that is automatic.

## 3. Strengthened minimum principle and a relaxed descent criterion

**Theorem 3.1 (descent criterion).** Let T be a finite test list satisfied
by f. Suppose g in Rt and a right ideal Q with I ⊆ Q ⊆ Q_inf(f,g) satisfy

    dim R/Q <= e     and     dim R/(Q + fR) < e.

Then for all but finitely many lambda in k, lambda != 0, f+lambda g
satisfies T and dim R/(I + (f+lambda g)R) < e.

*Proof.* As in [TD Prop. 4.2(b)]. F_e(R/Q) has finite length
([TD §2 item 2]). v = q_Q f is epic in F_e(R/Q) because dim R/(Q+fR) < e.
By the ordinary pencil ([fixed ideal §1], "the same ordinary-pencil
statement holds for an arbitrary already epic germ v and any germ u"),
v + lambda q_Q g is epic and T holds at f + lambda g for all but finitely
many lambda. For lambda != 0, Theorem 2.1 gives Q ⊆ I + (f+lambda g)R,
so R/(I+(f+lambda g)R) = R/(Q + (f+lambda g)R) has zero F_e-image, and
its dimension is < e. QED.

**Corollary 3.2 (sufficient conditions, with Q = Q_1).** If g in Rt
satisfies

    (S1) dim R/(J + gR) < e,       (S2) dim R/(A_f + A_g) < e,

then f admits a descent step. If instead (S2') dim R/(A_f + A_g) <= e and
dim R/(J + gA_f) < e, the same holds.

*Proof.* Put N = q(Q_1) = zA_g + wA_f. M/N has the submodule
(zR + wR)/N with quotient M/(zR+wR) = R/(J+gR), of dimension <= e. The
submodule is generated by the images of z and w; z is killed by A_f
(zA_f = 0) and by A_g (zA_g ⊆ N), and w is killed by A_g and by A_f.
So it is an image of (R/(A_f + A_g))^2. Hence

    dim R/Q_1 <= max( dim R/(J+gR), dim R/(A_f+A_g) ) <= max(e, dim R/(A_f+A_g)).   (3.1)

Next Q_1 + fR = J + gA_f (since fA_g ⊆ fR), and by Lemma 1.1 and
(J:g) ⊇ A_g,

    dim R/(Q_1 + fR) <= max( dim R/(J+gR), dim R/(A_f + A_g) ).              (3.2)

Under (S1),(S2) both hypotheses of Theorem 3.1 hold with Q = Q_1. Under
(S2') and dim R/(J+gA_f) < e, (3.1) gives dim R/Q_1 <= e and the second
hypothesis is given. QED.

**Corollary 3.3 (strengthened minimum principle).** If f attains the
minimum residual mu(x,t,T) = e >= 0, then no g in Rt satisfies
dim R/Q_inf(f,g) <= e and dim R/(Q_inf(f,g)+fR) < e. In particular no g
satisfies (S1) and (S2), and no g satisfies dim R/(A_f+A_g) <= e together
with dim R/(J + gA_f) < e. This formally sharpens [TD Prop. 4.2(b)],
whose first bound dim R/(I+gA_f) <= e is, by Lemma 1.1, the conjunction
of dim R/(I+gR) <= e and dim R/(A_f+A_g) <= e; the unrestricted part
dim R/(I+gR) <= e is no longer required, being replaced by the automatic
bound dim R/(I+fR+gR) <= e in (3.1).

**Remark (pencil role).** Under (S1)+(S2), (3.1) gives dim R/Q_1 < e already, so dim R/P_lambda < e for EVERY lambda != 0 with no pencil, since Q_1 ⊆ Q_inf ⊆ P_lambda (Theorem 2.1). The pencil is needed only to keep the tests T.

## 4. The exact one-merge formula

**Theorem 4.1.** Suppose Q_inf + fR = R, where Q_inf = Q_inf(f,g) (this
holds whenever J + gA_f = R, since gA_f ⊆ Q_inf). Put
K = (Q_inf:f) = (Q_inf:g) and X = R/K. Choose r_0 with g - f r_0 in Q_inf.
Then r_0 K ⊆ K, left multiplication by r_0 induces an INJECTIVE
endomorphism phi of the right module X, and for every lambda in k^×

    R/(I + (f + lambda g)R)  ≅  coker(1 + lambda phi : X -> X).

Also X ≅ R/Q_inf, and dim X <= dim R/(A_f + A_g) (under Q_inf + fR = R alone).

*Proof.* r_0 exists because f generates R modulo Q_inf. For c in K,
f r_0 c = gc - (g - f r_0)c lies in Q_inf (gc in Q_inf as K = (Q_inf:g),
and Q_inf is a right ideal), so r_0 c in (Q_inf:f) = K. Hence
phi(r+K) = r_0 r + K is a well-defined module map. If r_0 r in K then
f r_0 r in Q_inf, so gr in Q_inf, so r in (Q_inf:g) = K: phi is injective.
The map X -> R/Q_inf, r + K |-> fr + Q_inf, is an isomorphism (onto since
Q_inf + fR = R; kernel K). For lambda != 0, Theorem 2.1 gives
I + (f+lambda g)R = Q_inf + (f+lambda g)R, and
f + lambda g ≡ f(1 + lambda r_0) mod Q_inf. Under the isomorphism the
image of (f+lambda g)R is ((1+lambda r_0)R + K)/K = (1 + lambda phi)(X).
For the last claim, A_f = (I:f) ⊆ (Q_inf:f) = K and A_g = (I:g) ⊆ (Q_inf:g) = K, so A_f + A_g ⊆ K and X = R/K is a quotient of R/(A_f+A_g). This uses neither (3.1) nor J + gA_f = R. QED.

So every one-merge with a good second source (J + gA_f = R, which
Fix(<gamma) on J supplies with tests, tail tb, b in A_f regular) is
controlled exactly by an injective endomorphism of one cyclic module of
dimension D = dim R/Q_inf < gamma, and the residual for EVERY nonzero
lambda is dim coker(1 + lambda phi). The ordinary pencil gives
dim coker(1 + lambda phi) < D for cofinitely many lambda, which is
[TD Prop. 5.1] with D sharpened from dim R/(I+gA_f) to dim R/Q_inf.

**Worked check ([TD Thm 5.2], A_2(Q)).** d = x_1(x_1-1), I = dR,
f = 1-x_1, g = x_2 + x_1 - x_1x_2, so g = f x_2 + x_1. Left multiplication
by x_2 is injective on R/x_1R (normal forms x_1^j d_1^i a with a in
A_1(x_2,d_2), a domain), so (x_1R : x_2) = x_1R. Since
g = x_2 + x_1(1-x_2) = 1 + (x_1-1)(1-x_2) and dR = x_1R ∩ (x_1-1)R (x_1,
x_1-1 commute and are comaximal), A_g = x_1R ∩ (x_1-1)R = dR and
A_f = x_1R. Thus A_f + A_g = x_1R and dim R/(A_f+A_g) = 1 = e: (S2) fails
by equality and (S2') holds. Q_1 = x_1R, and modulo x_1R the images 1 and
x_2 of f and g have the same annihilator x_1R, so Q_inf = K = x_1R,
X = R/x_1R, r_0 = x_2, and phi is left multiplication by x_2. Theorem 4.1
gives R/(I+(f+lambda g)R) ≅ R/(x_1R + (1+lambda x_2)R), exactly the
module of [TD Thm 5.2], nonzero of dimension 0 < 1 = e for every
lambda != 0. Dimension 0 holds for every lambda != 0 because the automorphism x_2 |-> x_2 - 1/lambda (d's fixed) carries x_1R + (1+lambda x_2)R to x_1R + x_2R, and R/(x_1R + x_2R) is simple (the 'delta' module, ≅ Q[d_1,d_2] with x_i acting as ∓∂/∂d_i), so its Gabriel dimension is 0. Theorem 3.1 thus correctly predicts a drop below e, and the
formula shows why no lambda reaches -1: 1 + lambda phi is never onto.
(Checked by `check_bilateral_merge.py` for the polynomial identities.)

## 5. Consequences for the gamma-critical first gap

Now let M be gamma-critical, gamma >= omega. Every g in Rt with
J + gA_f = R has gA_f not in I, so Q_inf ⊋ I and D_g := dim R/Q_inf(f,g)
< gamma; Fix(<gamma) applies to Q_inf, but its outputs are not on the line
f + kg, so (as for [TD §6]) they do not merge.

**Revised first gap (formally weaker per f than [TD §7]; globally equivalent to it and to
rho_I = -1).** For every f with residual e >= 0 there is g in Rt with

    dim R/Q_inf(f,g) <= e   and   dim R/(Q_inf(f,g) + fR) < e.

Sufficient: (S1) dim R/(J+gR) < e and (S2) dim R/(A_f + A_g) < e.
Equivalence: the revised gap gives a descent step from every f with
e >= 0 (Theorem 3.1), so all minima are -1. Conversely the fixed-I theorem
at I with offset 0 and tail tb (b in A_f regular) gives g with
I + gbR = R, hence Q_inf = R.

**Structure forced on a counterexample.** If rho_I is a limit and f is a
minimizer with residual e >= 0, then for EVERY g in Rt with J + gA_f = R:
dim X_g > e and dim coker(1 + lambda phi_g) >= e for all but finitely many lambda (every lambda != 0 when the test list T is empty),
where (X_g, phi_g) is the injective-endomorphism pair of Theorem 4.1; in
particular dim R/(A_f + A_g) > e for all such g. (S1)+(S2) is only a
sufficient condition, not the exact obstruction, which is the revised gap. Heuristically the second
source must make z·ann(w) e-large in zR (this is (S2)) while w·ann(z) generates M/zR (this is the
condition J + gA_f = R, not (S1)).

**Idea (a) worked out exactly.** For f'' in x + Rt and I' ⊋ I,
"I' ⊆ I + f''R and I' + f''R = R" is literally equivalent to
I + f''R = R (if I+f''R = R the inclusion is trivial). So (a) gives a
reduction only when the inclusion is forced structurally. Two known forcing
mechanisms are: f'' - f in kg + {c in Rt : cA_f ⊆ I} ([TD 4.2(a)], DI-24),
and, new here, f'' - f = lambda h for ANY h in Rt with Q_inf(f,h) ⊇ I'.
Fix(I') returns an unrestricted correction and supplies neither.

**Idea (b).** Maximal elements of {I + H tA_f} or of {Q_inf(f,g)} exist
by Noetherianity, but the families are not closed under sums, and a
maximal member equal to R is exactly the conclusion. No bound follows.

**Idea (d), control.** For any simple right Noetherian Q-algebra S and R = A_1(S),
I = xR: M = R/xR ≅ S[y] (x acts as d/dy), its submodules are J[y] for
right ideals J of S, so dim M = Kdim S_S (any ordinal; M critical iff S_S
is), and q(f) generates iff its coefficients generate S as a right ideal.
For m in M, t != 0 with a nonzero PBW coefficient s of t, put
u = sum_{i,l} y^{n_il} sigma_i with 1 = sum_i sigma_i s tau_i and widely
separated large n_il (B+1 values per i, B the top x-degree of t). The
coefficients of m + u·t in the separated windows are sigma_i P_c(n_il),
P_c(n) = sum_b (n)_b s_{b+c,b}; Vandermonde over Q extracts sigma_i s, and
the right ideal they generate contains sum sigma_i s tau_i = 1. So the
fixed-I theorem holds at xR (without tests) with no dimension or centre-size hypothesis.
This is the repository's coordinate argument
(integral-coefficient-compression.md, Appendix) in general form; it shows
that omega-critical test modules of the form A_1(S)/xA_1(S) can never
witness failure of the gap, so they are uninformative for (d).

With tests, the same u works for lambda·u for every lambda in Q^×, since the window coefficients become lambda sigma_i P_c(n_il) with lambda central and invertible. Using the offset q(f_0) for a T-satisfying f_0 and the pencil, some lambda keeps T; this uses an infinite central field.
