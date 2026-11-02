# Prior art after Stafford: generator counts over simple Noetherian rings

Scope: a bounded reading of 15 local PDFs (`literature/pdfs/`) against Theorem A',
Theorem A, Corollary B and Corollary C.1--C.3 as stated in the formal repository's
README. Findings from wave 1 and 2 (`literature/SOURCES.md`, from line 1129) are not
repeated. "Verified" = read in the PDF at the page given; "hypothesis" = my inference,
not stated in the source. Page numbers are printed journal pages unless marked "PDF p.".
Our results are about right modules and right ideals; the opposite-ring version needs
(N) and (H_omega) on the left.

## Verdict

1. No read source states any of our results for general simple rings with infinite
   centre (verified, for these 15 sources only). This is not an originality claim.
2. Cases that must be attributed (verified unless marked):
   - Kdim R = 1: torsion modules cyclic (Robson, as cited by Warfield 1980, Cor. 7.1);
     simple Noetherian rings of Kdim 1 are "very simple" and have two-generated right
     ideals (Coutinho--Holland 1988, Prop. 1.3, "implicitly contained" in Stafford
     1978b; Bell 2009 citing Stafford 1976).
   - Weyl algebras A_n, char 0: right ideals two-generated (Stafford 1978, Thm 3.1, as
     quoted by Bellamy). C.2 for A_n reproves this; it is not new there.
   - E_n(k) = k((x_1..x_n))<d_1..d_n>, char 0: left and right ideals two-generated
     (Caro--Levcovitz 2010, Thm 5.2; Caro-Tuesta--Levcovitz 2020, Thm 1, Cor. 3.8).
     Our C.2 covers E_n only if Kdim E_n <= omega, which no read source states
     (hypothesis).
   - Holonomic A_n-modules are cyclic (Bellamy p. 7 of 16, citing Coutinho's book;
     Bavula 2024 p. 732). This is the finite-length case, classical.
3. Open problems that our statements address, if the paper's results stand
   (hypothesis: derived by me from the stated forms, check before writing):
   - Bellamy 2026, Conjecture 3.4 ("Every finitely generated torsion A_n-module is
     cyclic"): C.1 with R = A_n over a char-0 field (centre k infinite, Kdim A_n = n),
     both sides since A_n is isomorphic to its opposite (Bellamy p. 6 states the
     conjecture for A_n-modules without side; Bavula's text gives the opposite iso).
   - Coutinho--Holland 1988, Conjecture 4.3 = Björk's Problem 2.10: right ideals of
     D(X), X smooth affine, are two-generated. C.2 with Kdim D(X) = dim X (CH Prop.
     1.1(d)); left ideals by the opposite ring, since D(X) has left Kdim = dim X too.
   - CH Conjectures 4.4 and 4.5 (Weyl algebra, "1 1/2-generation"): Theorem A with
     B = 0 gives them directly. 4.5: anchor d, a = 1 gives 1 = dU + HdV, so
     A_n = dA_n + H d A_n. 4.4: anchor f, a = d gives 1 = fU + H d f V, so
     A_n = fA_n + H d A_n. (Substitution checked by hand; Kdim(A_n/dA_n) <= n.)
   - CH Theorem 2.9 (torsion left D(X)-modules stably 3-generated) is improved to
     cyclic by C.1 (hypothesis, same reasoning as for D(X) above).
   - Bellamy §7.1 ("If U is a simple quantisation, then it would be interesting to know
     if the results of [45] can be shown to hold for U"): C.1 and C.2 give two of those
     results (two-generated right ideals, cyclic torsion modules) provided Kdim U is
     finite (hypothesis: gr U = C[X] Noetherian of dimension dim X; the bound
     Kdim U <= Kdim gr U is a standard filtered-ring fact not checked here). Stafford's
     projective-module and cancellation results are not addressed.
   - Not addressed: Bellamy Question 7.3 (simple modules of prescribed GK dimension),
     Questions 7.1, 7.2, 7.4, 7.6; CH Conjecture 4.6 (D(X) very simple) and Problem
     4.7 (quadratic cone, singular). C.2's shape (one generator fixed with aQ = IQ)
     does not obviously give the "very simple" shape (both generators perturbed).
4. First appearance of the two-generator conjecture for all simple Noetherian rings:
   not settled. Earliest in the read sources: CH 1988 p. 430 frame it as a problem
   "around for some time" (find a simple Noetherian ring with a right ideal that needs
   more than n generators, n >= 2). Caro--Levcovitz 2010 (arXiv p. 1) is the first read
   source calling it "the conjecture", without attribution. CTL 2020 (PDF p. 2) poses it
   as a Question citing Goodearl--Warfield, 2nd ed. 2004, "Appendix, problem 19" (not
   checked: the local GW file holds only Chapter 1). Per SOURCES, Stafford 1978 §5 Q4
   doubts it for arbitrary simple rings. The paper should cite CH 1988 and GW 2004
   (after checking the appendix) and not assert a first proposer.

## Commutative ancestors (one related-work sentence)

- Forster 1964, Satz 1 (pp. 83--84, verified): A commutative Noetherian, b_p(M) =
  dim p + dim L_p(M) if L_p(M) != 0, else 0; "Dann besitzt M ein Erzeugendensystem aus
  höchstens b(M) Elementen", b(M) = sup b_p(M). Satz 2 (p. 84): Krull dim n gives n + d
  generators, d = sup over maximal m of dim M/mM.
- Swan 1967, Theorem 1 (p. 318, verified): R commutative, A a module-finite R-algebra,
  max spectrum Noetherian of dimension d; if each M_m is r-generated then M is
  (r + d)-generated. Lemma 4 (p. 321, verified, left modules): A semilocal, N = Au + Q
  cyclic; "there is an element q in Q such that N = A(u + aq) for every central unit a
  of A". This central-multiplier device is the closest ancestor of our affine form
  x + Ht; Warfield 1979 p. 22 credits it to Swan and says "None of this works in our
  setting". Cite in the mechanism remark.
- Eisenbud--Evans 1973 (verified): Theorem A (p. 282), basic elements, incl. (ii)(b) the
  shape m_1 + a m'; Corollary 5 (p. 286) recovers Forster--Swan; Theorem B (p. 298):
  elementary transformations M = sum A(m_i + a_i m_t). Commutative base, module-finite
  algebras. No overlap.

## Warfield 1979 (LNM 700, "Stable generation of modules")

Theorem 1 (p. 20): "If R is a Noetherian right fully bounded ring of finite classical
Krull dimension n ... then s(A) <= n + max{g(A,M)}". Theorem 2 (p. 22): right Noetherian
with R/P right bounded for J-primes. Theorem 4 (p. 25): n in the stable range gives
s(A) <= g(A) + n - 1. Hypotheses: bounded; a simple non-Artinian Noetherian ring is not
right bounded (hypothesis, standard). No overlap. Use: the Swan quote above (p. 22) and
the stable-generation notion s(A) (p. 16).

## Warfield 1980 (J. Algebra 66, "Generators ... fully bounded")

Theorem A (p. 426): Noetherian (two-sided, convention p. 425) right fully bounded,
Kdim d: g(A) <= d + max_M g(A/AM). Section 4, Cor. 7.1 (pp. 441--442, verified): R a
Goldie prime ring of right Kdim one; g(A) <= max of max_{M != 0} g(A/AM) and
1 + g(A tensor Q); "A could be singular, with g(A/AM) = 0 for all maximal ideals M,
M != 0, in which case our result says that A is cyclic (a result of Robson's.)"
Overlap: for simple R of right Kdim 1 this gives C.1 (cyclic torsion modules) and
two-generated right ideals (1 + g(I tensor Q) = 2), with no centre hypothesis. Must
attribute (Robson; Warfield). Cor. 6.1 Remark (p. 440): "either R is simple or all
maximal ideals are nonzero."

## Coutinho 1991 (Trans. AMS 323, "Generating modules efficiently")

Theorem 5.4 (p. 854): right Noetherian, finite right Kdim, F projective covering M:
s_F(M) <= b_F(M, J-Spec R). Definition (p. 850): b_F(M,P) = g_F(M,P) + Kdim(R/P) if
g_F(M,P) != 0, else Bdim(M,P) + 1; Bdim(M) <= Kdim M (Prop. 1.1(c), p. 845). For simple
R (J-Spec = {0}) and torsion M this gives s(M) <= Bdim M + 1 <= Kdim M + 1
(hypothesis: specialisation by me). Only right Noetherian, no field. No overlap beyond
the Kdim-0 case. Cite as the right-Noetherian Forster--Swan bound; it is the reason our
(N) can be one-sided in the bounds we compare against.

## Coutinho 1991 (J. Algebra 144, "Basic element theory")

Already in SOURCES (Thms 7.1, 8.1, Cor. 8.5). Quotes checked: Theorem 7.1 (p. 37) "Let
R be a left noetherian ring with finite left Krull dimension ... M a right R-module ...
If x ⊕ t in M ⊕ R is basic for Φ ⊕ R then there exists z in M such that x + zt is basic
for Φ." Note the sidedness: left Noetherian ring, right modules. Same affine shape
x + zt, but for large-rank modules (delta_P >= Kdim(R/P) + 1), not torsion modules.
Cor. 8.5 (p. 41): g(M) <= sup b'(M,P) with b' = Kdim(R/P) + 1 when g(M,P) = 0. No
overlap; cite for the shape.

## Coutinho--Holland 1988 (Proc. LMS 57)

- p. 417: "Let R be a simple right noetherian ring of Krull dimension d. Then Stafford
  showed [8, Corollary 1.5] that every right ideal of R can be generated by d + 1
  elements." ([8] = Stafford 1976.)
- p. 419: very simple = prime Noetherian with aR+bR+cR = (a+cfd)R + (b+cgd)R for d
  regular. Prop. 1.3: "If R is a simple noetherian ring of Krull dimension 1 then R is
  very simple", "implicitly contained in [9]" (Stafford 1978b, Lemma 3.1, Thm 5.1).
  Theorem 1.4: A_n (char 0) very simple, from Stafford 1978.
- Theorem 2.3 (p. 423, read from page image): X smooth irreducible affine, char 0;
  for a_1..a_4, d in D with d != 0 there are f_i with sum_1^4 a_i D =
  sum_1^3 (a_i + a_4 f_i d) D. Cor. 2.4 (p. 424): right ideals stably 3-generated,
  stable rank <= 3. Theorem 2.9 (p. 426): torsion left D-modules stably 3-generated.
  Remark 2.11 (p. 426): results hold on both sides.
- p. 430: Conjecture 4.3 (Björk [2, Problem 2.10]) two-generated right ideals of D(X);
  Conj. 4.4: "Given a non-zero f in O(A^n) and 0 != d in A_n, there exists λ in A_n
  such that A_n = fA_n + λdA_n", "a special case of the 1½-generation conjecture
  proposed by Stafford in [10]"; Conj. 4.5: A_n = dA_n + λdA_n; Conj. 4.6 D(X) very
  simple; Problem 4.7 quadratic cone.
- Hypotheses: char 0, smooth irreducible affine; D(X) simple two-sided Noetherian of
  left and right Kdim d (Prop. 1.1, p. 418).
Overlap: our D(X) application strengthens Thm 2.3/Cor. 2.4/Thm 2.9 and addresses Conj.
4.3--4.5 (see Verdict 3). Must cite, and must cite Björk 1981 for Problem 2.10.

## Caro--Levcovitz 2010 (arXiv:1005.4427v1) and Caro-Tuesta--Levcovitz 2020 (ART)

- CL abstract and p. 1: "This is in accordance with the conjecture that says that in a
  (noncommutative) noetherian simple ring, every left or right ideal is generated by two
  elements." Theorem 5.2 (p. 7): "Any left or right ideal in K((x_1..x_n))<d_1..d_n>
  can be generated by two elements. The same is true for ... C{{x_1..x_n}}<...>", K char 0.
- CTL (published version, no printed page numbers in the local copy): Theorem 1 (PDF
  p. 2) "E_n(k) is a very simple domain. In particular, any left ideal of E_n(k) can be
  generated by two elements"; Theorem 2: same for D_1(k) = k[[x_1]]<d>; Cor. 3.8 (PDF
  p. 14): aE_n + bE_n + cE_n = (a + cfr)E_n + (b + cgr)E_n for r != 0. Their "very
  simple" is left-sided: Ra+Rb+Rc = R(a+rdc) + R(b+rec) (PDF p. 2). PDF p. 2 also
  records: CH proved three-generation for D(X); Byun 1993 three generators for
  A_n(T), T a division ring; Bavula 1996 for generalized Weyl algebras; Quadrat--
  Robertz D_1(k) has Kdim 1.
- Hypotheses: char 0; E_n and D_n simple Noetherian (CTL p. 2). Kdim E_n is not stated in
  the read text. Overlap: two-generation part of CL Thm 5.2 / CTL Thm 1 would follow
  from C.2 if Kdim E_n <= omega (hypothesis); "very simple" does not. Must cite both.

## Bell 2009 (arXiv:0712.3794v2; PAMS 137)

Cor. 1.2 (arXiv p. 2): a finitely generated simple k-algebra of quadratic growth that is
a domain is Noetherian of Krull dimension 1; "In particular, every left and right ideal
can be generated by two elements", via Stafford [7] = Stafford 1976. Any field k.
Overlap: Kdim-1 case only, classical. Optional citation as an application of the Kdim-1
case; not required.

## Bavula 2010 (ART 13), 2021 (arXiv:2112.03177), 2024 (C. R. Math. 362)

- 2010: Theorem 3.7 (p. 181): A regular gives D(A) "a simple Noetherian algebra generated
  by A and Der_K(A)"; Lemma 3.9 (p. 183): Kdim A <= Kdim D(A) <= 2 Kdim A, and Kdim D(A)
  = Kdim A for regular A (stated for the natural operators, equal to D(A) when X is
  smooth, p. 159 abstract). Char 0, left modules. Use: source for the D(X) hypotheses
  (S), (N), (H_omega). The bib has only the arXiv version (`Bavula2005`); cite the
  published version.
- 2024 p. 732 (= 2021 p. 2): "Each holonomic module has finite length and is a cyclic
  A_n-module"; Thm 6 (p. 734): σP_n 1-generated. Classical finite-length case; no citation needed.

## Bellamy 2026 (J. LMS 113, e70373, published survey)

How it states Stafford (verified, p. 4 of 16): Cor. 2.5 [Stafford 1976, Cor. 1.5]
"If R is a simple right Noetherian ring with Krull dimension n, then any right ideal I
of R can be generated by n + 1 elements"; Thm 2.4 [1976, Thm 1.3] completely faithful
M with Kdim M = n - 1 is n-generated when r-Kdim R >= n; Thm 2.6 [1977, Thm 2.2]
M = sum_{i<=m}(a_i + a_{m+1} f_i)R for m >= n; Thms 2.7, 2.8 (p. 5) use left
Noetherian rings with right modules ("not a mistake"). p. 5: Stafford 1977 gets at most
five generators for right ideals of A_n. Thm 3.1 [1978, Thm 3.1] (p. 5): I = aA_n +
bA_n + cA_n, d_1, d_2 nonzero, I = (a + cfd_1)A_n + (b + cgd_2)A_n. p. 6: torsion
modules two-generated [1978, Thm 3.7]; Conjecture 3.4 "Every finitely generated torsion
A_n-module is cyclic", "stated in a different (and slightly stronger) form as [45,
Conjecture 3.8]", "As far as the author is aware, this conjecture is still open."
p. 13: Questions 7.1--7.4, §7.1 Conjecture 7.5 (canonical quantisation simple) and the
sentence quoted in Verdict 3. Base field C in §7. Must cite for Conjecture 3.4 and
§7.1; describe Q7.3 as not addressed.

## Draft related-work paragraph

New keys proposed (not in `refs.bib`): `Forster1964`, `Swan1967`, `EisenbudEvans1973`,
`Warfield1979`, `Warfield1980`, `Coutinho1991TAMS`, `CaroTuestaLevcovitz2020`,
`Bell2009`, `Bavula2010` (published form of `Bavula2005`), `GoodearlWarfield2004`
(only after the Appendix problem is checked), `Robson1975` (Warfield's [14], details
unread).

```latex
\paragraph{Related work.}
For commutative Noetherian rings the number of generators of a module is bounded by
local data plus the dimension \cite{Forster1964,Swan1967,EisenbudEvans1973}. Warfield
extended these bounds to fully bounded rings \cite{Warfield1979,Warfield1980}, and
Stafford to arbitrary Noetherian rings \cite{Stafford1981,Stafford1983}; Coutinho proved
the bound for right Noetherian rings of finite Krull dimension and developed basic
elements of the form $x+zt$ \cite{Coutinho1991TAMS,Coutinho1991}. Swan's lemma, which
modifies a generator by $q$ times an arbitrary central unit \cite[Lemma~4]{Swan1967},
is the commutative model for the affine form $x+Ht$ used here. For a simple right
Noetherian ring of Krull dimension $n$, Stafford showed that right ideals are
$(n+1)$-generated \cite[Cor.~1.5]{Stafford1976} and proved stable-range theorems for
modules of dimension $n-1$ \cite{Stafford1977,Stafford1978b}. When $\Kdim R=1$, torsion
modules are cyclic (Robson, see \cite[Cor.~7.1]{Warfield1980}) and $R$ is very simple
\cite[Prop.~1.3]{CoutinhoHolland1988}, so right ideals are two-generated; Bell applies
this to simple domains of quadratic growth \cite{Bell2009}. For the Weyl algebras in
characteristic zero Stafford proved two-generation of one-sided ideals and
two-generation of torsion modules \cite[Thms~3.1, 3.7]{Stafford1978}; cyclicity of torsion
modules is his Conjecture~3.8, recorded as open by Bellamy \cite[Conj.~3.4]{Bellamy2026}.
Coutinho and Holland showed that right ideals of $\mathcal D(X)$, $X$ smooth affine, are
three-generated and conjectured two \cite[Thm~2.3, Conj.~4.3]{CoutinhoHolland1988},
following Bj\"ork \cite[Problem~2.10]{Bjork1981}; Caro, Tuesta and Levcovitz proved
two-generation for differential operators over Laurent-series fields
\cite[Thm~5.2]{CaroLevcovitz2010}, \cite[Thm~1]{CaroTuestaLevcovitz2020}, where the
general statement for simple Noetherian rings is posed as an open question.
Bellamy asks whether Stafford's results extend to simple quantisations of symplectic
singularities \cite[\S7.1]{Bellamy2026}.
```

Before use: check Stafford 1978 Conj. 3.8 wording (Bellamy calls it "slightly
stronger") against our stable form of C.1; check GW 2004 Appendix problem 19; verify
Kdim E_n; keep each "settles"/"answers" sentence in the paper conditional on the
formal statement it rests on.
