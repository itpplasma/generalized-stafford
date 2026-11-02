# Lemma "select" versus Stafford 1978b Thm. 5.1 and Robson 1976 (attribution check, 2 November 2026)

Scope: how much of Lemma 3.6 (`docs/core-theorem.md`; `lem:select` in
`docs/manuscript/main.tex`) and of the two-call descent (Section 4;
`sec:descent`) is in Stafford 1978b (J. Algebra 52, 218-235), Stafford 1982
(LNM 924, 72-88) and Robson 1976 (LNM 545, 151-172). Stafford 1977 (J. Algebra
47, 244-267) was read too, because the proof of Thm. 5.1 defers to its
Prop. 2.1. Labels: **[V]** read in the source at the cited printed page, or
checked line by line in our proof; **[H]** our deduction, not audited.
Absence from these sources is not originality.

## Verdict

1. Mirrored to right modules, Thm. 5.1 holds for simple **right** Noetherian
   rings. The proof uses only one side, the Noetherian side of the modules [H,
   reconstructed below from the 1978b sketch and the 1977 proof it cites].
2. The single-test case of Lemma select (ii), one test at one level with any
   number of composition types, follows from the mirrored Thm. 5.1, with
   `b = q`, `f = H`, `d = tc`. It needs **no** hypothesis on the centre [H,
   reduction below].
3. Lemma select adds three things: several tests satisfied at once (different
   levels `e_i`, different `c_i`); stability (i) under `f -> f + lambda g` for
   all but finitely many central `lambda`; and the proof by linear algebra over
   `E = End(Q_1)` in the quotients `T/T_{<e}`. The affine shape `x + Ht` and
   the prescribed right factor `t` are **not** additions, since the mirrored
   Thm. 5.1 already has the shape `a + b f d` [V statement; H comparison].
4. None of the three sources contains the two-call mechanism. Thm. 5.5 and
   Robson's Thm. 4.3 iterate the one-level drop with a **new** generator or
   summand at each level [V for these sources only].

## Q1. Thm. 5.1 and its right-module mirror

Source (1978b p. 232, page image checked) [V]: "Let R be a simple left
Noetherian ring with K dim R > r and let M be a torsion left R-module with
K dim M ≤ r. Suppose that there exist a, b ∈ M with K dim M/Ra + Rb < r. Then
for any d ≠ 0 ∈ R, there exists f ∈ R such that K dim M/R(a + dfb) < r."
Conditions are two-sided unless stated (p. 219), so "left Noetherian" is
deliberately one-sided; §5 opens with finitely generated modules and Robson's
authorship [V].

Mirror [H, left-right symmetry]: *let R be simple right Noetherian, M a
finitely generated Goldie-torsion right module with Kdim M ≤ r, and
a, b ∈ M with Kdim M/(aR + bR) < r. Then for every d ≠ 0 there is f with
Kdim M/(a + b f d)R < r.* (d right of f, b left of f; Kdim R > r dropped,
see below.)

The source proof is a sketch: "reduce to the case where M ≅ Ra ⊕ Rb with Rb
being r-critical. Let K = l-ann a and ... L_f = l-ann dfb ... If L ⊇ K then
KdRb = 0. But K is an essential left ideal of R and so contains a regular
element. Thus Kd ≠ 0 and KdR = R. So Rb = 0 [printed 'Rd = 0', a misprint],
a contradiction. ... The remainder of the proof is similar to that of
Lemma 4.1 or [6, Proposition 2.1]" [V]. Here [6] is Stafford 1977 (1978b
p. 235) [V].

Stafford 1977 Prop. 2.1 (pp. 247-249) is for **right** modules over any ring
("R a ring and M a Noetherian right R-module with Kdim M = r < Kdim R"): an
induction on the critical length of bR, the non-split case, and the diagonal
map σ: R/(K ∩ L') -> R/K ⊕ R/L'; Kdim M < Kdim R only makes K, L nonzero [V].

Reconstruction of the mirror [H, checked step by step here]: the
critical-length induction keeps the shape, because a + bhd followed by a
correction (bg)f'd equals a + b(h + g f')d. In the split case put K =
r-ann(a) and L_f = r-ann(bfd). If every L_f contains K, then bRdK = 0. K
contains a regular c, because a is Goldie-torsion, and dc ≠ 0. Simplicity
gives RdKR = R, hence bR = 0, a contradiction. Otherwise some L_f does not
contain K, and the σ step of 1977 p. 249 applies verbatim. The steps use
right Noetherianity (so M is Noetherian and has critical filtrations), right
Goldie (Ore set, torsion annihilators) and simplicity. Left Noetherianity is
not used. Kdim R > r is not needed once K contains a regular element.
Remaining gap: the 1978b proof leaves details to Lemma 4.1. Lemma 4.1
(pp. 229-231) was read [V], and its case L ⊇ K uses primes and weak ideal
invariance, but 5.1 replaces that case by the simplicity argument quoted
above. So the mirror rests on the 1977 proof plus that replacement.

## Q2. Single-test case of Lemma select from the mirrored Thm. 5.1

Let τ = (e, V, q, z, c) be a test and f = x + Ht. Put z' = z + qxc and
M = z'R + qR, a finitely generated submodule of G_e(V) in T [V, defs.].
Then:

- F_e(M) ⊆ F_eG_eV ≅ V has finite length. For finitely generated X in T,
  F_e(X) of finite length implies Kdim X ≤ e. Indeed, in a descending chain
  in X the strict drops of F_e are at most length(F_e X) in number, and every
  other factor is finitely generated in T_{<e}, i.e. has Kdim < e. By C3,
  Kdim X ≤ e [H, short argument, not in the notes].
- Kdim M/(z'R + qR) = Kdim 0 < e, and tc ≠ 0.
- The mirrored Thm. 5.1 (r = e, a = z', b = q, d = tc) gives H with
  Kdim M/wR < e for w = z' + qHtc = z + qfc. Hence F_e(wR) = F_e(M), and this
  maps onto V because q is epic and qR ⊆ M. So f satisfies τ [H].

This covers one test, whatever the number of composition types of V, and it
does not use (Z) [H]. Our proof of the same case uses central λ through
Lemma 3.5 [V].

**What Lemma select proves beyond it** [V for our proof; H for the claim that
it does not follow from the sources]:

- **(ii) several tests at once,** at different levels e_i, with different
  right factors tc_i, by one f = x + Ht. A second application of Thm. 5.1
  need not preserve the first test, and Stafford has no stability statement. A direct sum
  M = ⊕M_i with b = (q_i) needs Kdim M/(aR + bR) < e and a common d, and
  neither holds in general. No derivation from the sources was found.
- **(i) pencil stability:** an epic germ v stays epic under v + uλ for all
  but finitely many λ in k = Z(R). This statement has no counterpart in the
  sources, and the descent (step 5) needs it to keep the test list L.
- **Method:** E-linear maps P_w on finite-dimensional E-spaces Hom(V, Q_1),
  Lemma 3.3 (pencils with central eigenvalues) and Lemma 3.5 (maximal rank)
  replace Stafford's annihilator-intersection argument. The escape step
  (Lemma 3.4) uses the same mechanism as Stafford's case L ⊇ K and as
  Stafford 1982 Prop. 1.3 ("fc ≠ 0, so a_2RfcR = a_2R", p. 75): a regular
  element times the prescribed factor generates R as a two-sided ideal
  [V both; comparison H].
- **Category:** we use F_e: T -> T/T_{<e} on the Goldie-torsion category.
  Robson uses mod-R modulo "the smallest localizing subcategory containing
  all modules of Krull dimension < m" (p. 166), and his generators are
  arbitrary maps R -> A ("C-generator", Def. 1.2, p. 153). He has no germs,
  no E-linear criterion, no prescribed factor and no central scalars [V].
  Stafford 1978b works with Kdim directly, without quotient categories [V].
- **Fixed tail B + Ha:** not an addition (Theorem A' with x = Bd, t = ad) [H].

## Q3. The two-call descent

- **Thm. 5.5** (1978b p. 234, page image) [V]: "R simple left Noetherian with
  K dim R = n and I_0, ..., I_n nonzero left ideals of R with I_0 essential.
  Then there exist r_1, ..., r_n ∈ R such that R = I_0 + I_1r_1 + ... +
  I_nr_n." The proof is an induction with Kdim R/(I_0 + ... + I_ir_i) ≤
  n − i − 1, and each step applies Thm. 5.1 with a = 0, b = 1, d ∈ I_{j+1}
  and takes r_{j+1} = f, a **new** summand. Mirrored with all I_i = tR, it
  gives R = I_0 + r_1tR + ... + r_ntR, so n corrections instead of one
  x + Ht [H].
- Thm. 5.1 cannot be applied again to the same pair at the lower level: its
  hypothesis Kdim M ≤ r fails for M = R/I once r < Kdim R/I [V statement].
- Robson Thm. 4.3 (p. 166) [V]: TA is cyclic in mod-R/C_m. "Therefore,
  there is a cyclic submodule B of A with T(A/B) = 0 ... By induction we may
  suppose that A/B has a set of m generators and so A has m + 1." Each level
  again takes a new generator.
- Stafford 1982 Prop. 1.3: finite-length level only (p. 74) [V].
- The nearest single-correction iteration is the critical-length induction
  inside one level (1977 p. 248; 1978b Lemma 4.1, p. 230). There, a + bh is
  refined to a + bh + bgf', but Kdim stays fixed and no inclusion of ideals
  is used [V].
- The identity λgb = (f + λg)b − fb with central λ, the second call with
  tail tb and test (e, V_J, q_J, 0, 1), and one correction carried through
  all levels: not found in the pages read of the three sources (Robson 1976
  §§1, 4; 1978b §§1, 4, 5; 1982 pp. 72-76) [V for those pages only].

## Q4. Proposed attribution sentence (replaces main.tex lines 232-238)

```latex
Theorem~5.1 of~\cite{Stafford1978b}, which Stafford attributes to Robson
\cite[p.~232]{Stafford1978b} and of which~\cite[Prop.~1.3]{Stafford1982} is
the finite-length case, is stated for left modules. Its proof transfers to
right modules over a simple right Noetherian ring and then yields
Lemma~\ref{lem:select}(ii) for a single test, with the same prescribed right
factor~$t$ and without any hypothesis on the centre.
What we did not find in~\cite{Stafford1978b,Stafford1982,Robson1976} is
the following: one $f=x+Ht$ satisfying finitely many tests at once, the
stability of each test under $f\mapsto f+\lambda g$ for all but finitely many
central~$\lambda$, and the two-call descent of Section~\ref{sec:descent},
which keeps this single correction through all levels, whereas there each
further drop of Krull dimension uses a new generator
\cite[Thm.~5.5]{Stafford1978b}, \cite[Thm.~4.3]{Robson1976}.
Cyclic objects in quotients of $\mathrm{mod}\text{-}R$ by modules of smaller
Krull dimension are due to Robson~\cite[Def.~1.4, Thm.~4.3]{Robson1976}; we
work instead in quotients of the Goldie-torsion category.
```

Optional: after "Its proof" add "(a modification
of~\cite[Prop.~2.1]{Stafford1977})" (key in refs.bib). "Its proof transfers"
rests on the [H] reconstruction in Q1; until that is audited, write "its
mirror for right modules gives ..." instead.

## Open

- The Q1 mirror and the Q2 reduction need a proof-audit before the paper
  states them as facts. Stafford's "torsion" (1978b) is not defined in the
  pages read; it is read as Goldie-torsion [H].
