# Generalized Stafford: live research state

Updated: 21 October 2026. Private repository; work on `main`.

## Vision

Stafford's Conjecture 3.8, 1=dR+FdS in every Weyl algebra, is formally
proved in Lean by Stafford38. It is the sharpest known instance of a
phenomenon we aim to identify as a structural principle of noncommutative
mathematics: **quantization collapses dimension in nonstable structure.**

Commutative k[x_1,...,x_2n] has stable range 2n+1 and generation overhead
about its dimension (Bass, Serre, Forster–Swan). Its quantization A_n has
stable range 2 and S1 in every dimension (Stafford; Conjecture 3.8). The
same collapse was found independently for C*-algebras: C(X) has
topological stable rank floor(dim X/2)+1 (Rieffel), irrational rotation
algebras have stable rank 1 (Putnam), and simple Z-stable algebras are
either stably finite of stable rank 1 or purely infinite (Rørdam), within
the Toms–Winter regularity programme. These traditions do not cite each
other. The programme's thesis is that they study one principle, with
noncommutative tori as common ground and Stafford38 as its algebraic
cornerstone. (Classical values above are recalled, not yet re-inspected.)

The goal is a theorem of that scope: an intrinsic obstruction theory that
computes nonstable structure (generation, stable range, splitting,
cancellation, anchored identities) from two-sided or Poisson data, proves
when local information forces exact global algebraic solutions, and yields
certified witnesses. Generality is pursued only through stronger theorems,
never through definitions; every conjecture below is unproved.

## Summit conjectures

**C1. Dimension collapse.** Generation overhead and the other nonstable
ranges are paid in two-sided dimension; one-sided excess costs at most one.
For Noetherian R and finitely generated M,

    mu(M) <= sup over primes P of [ lambda_P(M) + clKdim(R/P) ],

    lambda_P = ceil(rho_P)      if Kdim(R/P) = clKdim(R/P),
    lambda_P = floor(rho_P)+1   if Kdim(R/P) > clKdim(R/P),

with rho_P the normalized rank of M in Q(R/P)=M_(s_P)(D_P), Kdim
one-sided Gabriel–Rentschler dimension and clKdim the length of chains of
two-sided primes. In words: two-sided dimension costs what it costs, and
any excess of one-sided over two-sided dimension costs at most one
generator. Checks: commutative and fully bounded rings have Kdim=clKdim,
recovering Forster–Swan and Warfield's bound (up to Jdim<=clKdim); simple
non-Artinian strata give torsion cyclic (Conjecture 3.8's module form) and
rank r -> r+1 (Stafford's Theorem 3.9); Artinian strata give the matrix
count. The exact predecessor is Stafford (1981, Generating modules
efficiently, Theorem 3.1, inspected in the corpus text): over every
Noetherian ring mu(M) <= max_P [ g(M,P) + Kdim(R/P) ] with Warfield's local
count and ONE-SIDED Kdim, including a prescribed-generator
(Eisenbud–Evans) form. C1's whole claim is replacing Kdim(R/P) by
clKdim(R/P) plus at most one. The [precise local-count comparison](docs/two-sided-dimension-frontier.md)
records the strict formula, the existing Warfield fully bounded branch,
and the unresolved torsion-absorption step. Analogous bounds are sought for stable range, Serre
splitting, cancellation and K_1 stability. For quantizations the
two-sided spectrum is compared with the Poisson spectrum of the symbol
algebra (Goodearl-type correspondences): zero bracket recovers Bass and
Forster–Swan, symplectic leaves collapse to Stafford. Canonical
quantizations of conical symplectic singularities show the quantum
spectrum can be smaller than the Poisson one; that gap is C3's benchmark.

*Semiclassical cost (job 10, single worker, exact checks; unaudited).* In
A_hbar with [p,x]=hbar, 1=x(-p/hbar)+px(1/hbar) has a simple pole; at
hbar=0 the ideal (x) is proper. Let nu(d) be the least pole order over
certificates 1=du+hdv. Exact criterion: for nonconstant d_0, nu(d)=1 iff some
H gives dR+cR=R with c=[H,d]/hbar; hence d_0A_0+{H_0,d_0}V_0=1 is necessary,
so the Hamilton derivative of one global H must be a unit on the
characteristic hypersurface. The proposed equivalence with real principal
type is REFUTED globally: f=x^2+p^3-1 is smooth, but its affine curve has only
constant units (one point at infinity), so nu_C(f)!=1; real closed orbits
give a further obstruction (circle: cost 1 over C, 2 over R). Locally, in
the hbar-completed algebra with local phase coefficients, nu=1 iff
d d_0!=0 at the point. Values: nu(x^m)=2m-1 for m<=4 (all m open),
nu(xp)=2, cusp x^2-p^3 cost 4; hbar-dependent terms change costs
(nu(x^m+hbar)=2). So nu(global) minus nu(local) measures a global
obstruction at infinity on the characteristic variety, a local-to-global
phenomenon of C3 type; no formula in classical singularity data alone can
hold.
*Job 30 (single worker, exact checks, unaudited):* nu(x^m)<=2m-1 for all m
by explicit certificates, with a sharp lower bound for homogeneous
certificates (unrestricted lower bound open); A_k curves closed:
nu(x^2-p^(k+1))=2 for k=1 and 4 for k>=2, over R and C. The classical
criterion fails for polynomial families but holds in the global
hbar-adic completion. Two smooth families with singular projective
boundary have polynomial cost 1, while a smooth quartic with nonconstant
units still fails cost 1, so units alone do not decide the boundary
obstruction. *Audit (job 41):* all these claims PASSED with independent
exact code, and the unrestricted lower bound improves to nu(x^m)>=m+3 for
m>=4; the 2m-1 equality is open for m>=5.

| Setting | Generation | Overhead |
| --- | --- | --- |
| Commutative Noetherian | local + Kdim | dim Spec R |
| Simple Noetherian, e.g. A_n of Kdim n | torsion cyclic, rank r needs r+1 | 1 in every dimension |
| M_n(k), rank r | ceil(n/r) | 0 |
| Purely infinite simple | xdy=1 | at most 1 |
| U(g), quantum groups, Azumaya over Z | predicted from two-sided spectrum | open |

**C2. Comparison and anchoring: original dichotomy refuted.** For any
ring, mu(d)=min{m: 1=sum_(i<=m) a_i d b_i} is the unanchored comparison
width; mu_anch(d) fixes the first left multiplier to 1, and
mu<=mu_anch<=mu+1. The proposed implication "stably finite simple implies
free anchoring" is FALSE. The [explicit counterexample](docs/anchoring-obstruction.md)
in M_2(A_1(Q)) has an idempotent e with mu(e)=2 and mu_anch(e)=3.
Its proof passed a separate model audit and exact PBW checks. The gap is
caused by a noncyclic projective complement, despite stable finiteness.
Thus it cannot detect the stably-finite/purely-infinite fork.

The repaired question is an exact relative-comparison/cancellation
criterion retaining the marked embedding. For idempotent e, ordinary
width compares R with copies of eR; anchored width compares (1-e)R with
one fewer copy. Cancellativity of the projective-module monoid suffices
for free anchoring of idempotents, but stable finiteness does not.
The separate strict-rank conjecture for simple Noetherian R with
Q(R)=M_s(D), mu_anch(d)<=floor(s/r)+1, survives this counterexample.
Connections with C*-comparison remain research questions, not a proved
dichotomy or an established equivalence of regularity properties.

*Repaired C2, conjecture K (job 46; lemma L and all examples PASSED audit, job 52; 36 matrix certificates and
Weyl, Leavitt, smooth-torus and Dedekind examples checked exactly).* With
rho the normalized Goldie rank (support trace tau(supp(dd*)) on
A_theta^infinity) and b=ceil(1/rho(d)): mu(d)=b+delta_o, mu_anch(d)=b+delta_a.
If b*rho(d)>1 both corrections vanish. If b*rho(d)=1, delta_o=0 exactly
when d is von Neumann regular and R~=I^b, and delta_a=0 exactly when d is
regular and R/I~=I^(b-1) (I=dR); otherwise the correction is 1. Proved
without K: the lower bound b and these zero-defect criteria at exact
equality (lemma L). K's open content is the strict-surplus implication
m*rho(d)>1 => mu_anch(d)<=m. Scope: simple bilateral Noetherian rings with
infinite central field, End of projectives over S1 Ore domains (recovered
from Conjecture U), A_theta^infinity, and regular d over Dedekind domains.
The purely infinite branch is proved with the absorbing scale {0,omega}
(AGP Thm 1.6). Unrestricted generic-rank comparison over Dedekind domains
is false even at strict surplus (residue-rank drops), so K is a scoped
comparison conjecture, not a universal rank formula.
*Strict surplus (job 50, unaudited):* m*rho(d)>1 implies mu_anch(d)<=m is
proved in classes (ii) (from conditional U), (iii) (smooth torus, for
arbitrary smooth elements, using Corollary 5.8 of arXiv:2107.13850 for
the comparison input) and (iv) (marked-complement Steinitz splitting;
regularity is necessary by a residue-rank counterexample), and in class
(i) for simple Artinian rings and integral Morita partners of S1 Ore
domains, hence for Kdim<=omega domain bases via fixed anchor. Unrestricted
class (i) is open: Goldie localization does not supply the integral
comparison step. With lemma L, K is thus proved in three of its four
classes. *Class (i) (job 57, unaudited):* the first gap is torsion
compression with singular tails; its unshifted form is equivalent to the
needed comparison, rank-one tails suffice, and it would give integral
strict-surplus reconstruction. Lorenz uniform endomorphism domains fail S1
even with Kdim<=2 (an explicit nilpotent has both widths three), so class
(i) needs singular-tail compression, not domain S1.

**C3. Local-to-global obstruction and reconstruction.** Find an intrinsic
unstable obstruction theory, grown from the Gabriel-quotient machinery,
whose vanishing forces exact global solutions: Stafford identities,
simplicity certificates, and reconstruction maps. Benchmark: Losev's
conjecture that canonical quantizations of conical symplectic singularities
are simple (Bellamy 2026, Conjecture 7.5). Proving it through a computed
quantum spectrum would, with Symplectic Stafford, give the full
dimension-collapse package for that class. Stable K-theory is too coarse;
not every local equivalence algebraizes, so the prize is the exact
obstruction. Stafford's identity does not by itself imply simplicity
criteria; that implication must be proved, not assumed.

**Cross-cutting: effective realization.** Every theorem should have an
oracle form whose oracles are computable in effective classes, giving
witnesses checked by multiplication, sharp lower bounds and the source
degree target deg H <= C_R delta, with Stafford38's ell^(deg d) as the
Weyl model. Exhaustive enumeration does not count, and algorithms must
measure the whole presentation, not only the generator count.

## Roadmap

Each stage has a decision test; failure reshapes the conjectures rather
than being worked around.

0. **Certify the base.** Human reading of the finite-Krull and categorical
   documents; priority against Robson (1976, pp.153–172), Stafford (1981),
   Warfield and Coutinho; inspect the bridge literature (Bass, Vaserstein,
   Rieffel, Putnam, Rørdam, Toms–Winter, algebraic Cuntz semigroups,
   Goodearl, Losev). *Decision:* which simple-ring results are new.
   *Wave 1 (21 Oct, model workers, reports in `.lake/research/active/wave1-*.md`):*
   a fresh-context audit, not a fork, passed the finite-Krull and
   categorical proofs with no unsupported implication (still not human
   review). *Robson settled (full text, job 18):* LNM 545 (1976) 151–172
   proves only dimension-dependent bounds (Theorem 4.3: modules of
   Kdim m<n need m+1 generators, right ideals n+1, credited to Stafford
   1976) and finite-length cyclicity; no S1, no dimension-free torsion
   cyclicity, no prescribed-first two-generation beyond Kdim 1 (where his
   essential-subideal proof already gives it). Prior and to be attributed:
   localizing kernels C_alpha, finite top length, cyclic-top and lifting
   arguments. Absent from Robson: Schur-space escape with prescribed tails,
   affine source selection, activated pencils and colon support,
   synchronized and fixed-anchor descent. *Stafford 1976 and 1977 settled
   (full texts, job 19):* neither states S1 in Krull dimension >=2, all-
   dimension torsion cyclicity or all-dimension prescribed-first
   two-generation. Prior and to be attributed: S1 whenever R/dR has finite
   length, hence for all simple right Noetherian domains of Kdim 1, with no
   central-field hypothesis (deduced from S77 Thm 2.2), so the Wave 1
   finite-centre dimension-one result is a consequence of Stafford 1977;
   the element-wise dimension-reduction lemma (S77 Prop 2.1, ordinal-valid,
   so one-level ordinal elimination is prior); prescribed-right-tail affine
   unimodularity (S77 Thm 4.1); a fixed regular principal generator in
   ideal shortening (S77 Thm 2.6, with n further slots); prescribed
   essential first generator plus n others (S76 Cor 1.5); sr<=Kdim+1 under
   ideal invariance (S77 Thm 2.5); Weyl bounds of five (S77 Thm 6.5,
   Cor 6.6), improved to range two in Stafford 1978 (Thm 3.1, Cor 3.2).
   New relative to Robson 1976 and Stafford 1976–78 (wider literature
   unchecked): S1 for simple domains of finite Krull dimension >=2 and
   Kdim<=omega, the synchronized and fixed-anchor descent, and sharp
   Conjecture U. C1 remains unresolved.
   *Post-1978 search (job 21):* no inspected source gives S1, all-torsion
   cyclicity or prescribed-first two-generation for simple Noetherian
   domains of Kdim>=2. Stafford (1982) states S1 in dimension one;
   Caro–Levcovitz (2010) prove unprescribed two-generation for
   E_n=Frac(K[[x]])<d> and call general simple-Noetherian two-generation a
   conjecture; Stafford (1978, §5) asserts two-generation for Shamsuddin's
   simple ring of infinite Krull dimension; Warfield (1980, Thm 4.2) gives
   stable range 2 in Krull dimension at most one; Bellamy (2026) lists Weyl
   torsion cyclicity as open. Still unobtained: McConnell–Robson Ch. 11
   body and notes, Warfield's generator originals (LNM 700, 734), Bavula
   (1996, An. Şt. Univ. Ovidius Constanţa 4(2) 7–21) and Byun (1993, Comm.
   Algebra 21, 991–998, DOI 10.1080/00927879308824602). C1 is partly prior: Warfield's fully bounded branch, Goodearl's
   conditional J-spectrum bound and the dimension-equality cases follow from
   published results; the universal replacement of one-sided by
   prime-chain dimension with the stated rounding remains the open claim
   (priority not exhaustive; Warfield originals and McConnell–Robson Ch. 11
   body inaccessible). S1 for every nonzero element of simple Noetherian
   rings fails without the regular/domain qualification (M_3(Q)).
1. **Complete the simple layer.** Precise target, Conjecture U: for simple
   bilateral Noetherian R with an infinite central field, Q(R)=M_s(D),
   finite projective P, V=P tensor Q(R) of length n, nonzero
   d in End(P) with image length r, injective a and arbitrary B_i, there
   are H_i,U_i in End(P) with
   id_P = dU_0 + sum_(i=1)^(m-1) (B_i+H_i a) d U_i,  m=floor(n/r)+1,
   all in the original endomorphism ring. Domains give S1 with affine
   offset; the fixed Weyl source ell^(deg d) stays a separate refinement.
   Named mechanism problem (Conjecture T): a source-preserving gluing
   lemma that survives Kdim(R/dLR)=max(Kdim(R/dR),Kdim(R/LR)), so that
   well-ordered families of Gabriel quotients with detection, a highest
   active level and finite top length give the affine identity without a
   global finite height; it would cover ordinal Krull dimension and
   suitable non-Noetherian categories. *Decision:* rank-2
   d=diag(d_1,d_2,0) in M_3(A_1), where the third row of (U) with m=2 is
   exactly Stafford's Theorem 3.1, 1=h_1d_1v_1+h_2d_2v_2, and rows 1–2 add
   a compatibility condition; finite-centre skew Laurent PIDs before
   dropping the field hypothesis; the gluing lemma itself.
   *Wave 1 results (single model workers; independent audit pending):*
   (i) Conjecture U at rank two holds conditionally on scalar S1: over any
   bilateral Ore domain A with S1, every d in M_3(A) of rank two has
   anchored width exactly two, with full affine offsets, via affine torsion
   compression and a rank-one module lemma; five explicit PBW certificates
   in M_3(A_1) verified exactly, including a rank-two idempotent with the
   noncyclic marked complement. (ii) Fixed-anchor gluing: a mixed-anchor
   colon lemma (Q=dR+gdLR with L=Tad, recursive tail a'=adTa) keeps d fixed,
   so S1 with affine form holds for every d with Kdim(R/dR) a finite
   integer; since Kdim(R/dR)<Kdim R for nonunits, S1 holds for all simple
   right Noetherian domains with infinite central field and Kdim R<=omega.
   I checked the colon lemma and the affine bookkeeping against the
   written proof; a separate-context model audit then passed all of B–D,
   including the pencil step with nonzero cokernels.
   Beyond omega remains open; low-dimensional denominator selection and
   the naive (weight,length) measure fail in A_2(Q). (iii) Finite centre:
   S1 with affine form holds for simple skew Laurent PIDs, including
   K=F_p(x_i), sigma(x_i)=x_(i+1), centre exactly F_p; infinite Schur rank,
   not central scalars, drives escape, and finite central pencils fail.
   The field hypothesis in higher dimension stays open.
   *Wave 2 (job 13; independent model audit, job 16, PASSED with nine
   certificates re-verified by separate code):* conditional on scalar
   S1, Conjecture U holds for every nonzero finite projective over a
   bilateral Ore domain, hence for every ring integrally Morita equivalent
   to one; no heredity, Noetherianity, central field or split image is
   needed. Sharp count: ceil(n/r) is the universal lower bound and is
   attained for every input when r does not divide n; when r divides n one
   extra term can be necessary, with an exact marked-image criterion, so
   floor(n/r)+1 is the optimal uniform bound. Ten Weyl certificates passed
   exact checks. Combined with S1 for Kdim<=omega, U holds for M_n(A) over
   all such domains A. Open: simple Noetherian rings not integrally Morita
   equivalent to a domain (Goldie localization does not supply that).
   *Non-domain case (job 28, unaudited):* simple Noetherian rings with
   infinite central fields that are not Morita equivalent to a domain exist
   (Lorenz 1984, projective-rank divisibility); their uniform endomorphism
   domain fails scalar S1, so the conditional proof does not apply. A
   natural nilpotent there has width exactly three, attaining floor(n/r)+1,
   and invertible affine inputs follow; arbitrary injective noninvertible
   affine inputs remain open.
   *Krull dimension one (job 39, unaudited):* Conjecture U holds for every
   finite projective, nonzero d, injective a (including nonunits) and offsets
   over every simple bilateral Noetherian ring of right Krull dimension one,
   with no central-field hypothesis and no domain assumption, by integral
   uniform-column compression; this covers the characteristic-two Lorenz
   ring. Certificates for n=2,r=1 and n=4,r=3 pass exact arithmetic.
   Independent model audit (job 43) PASSED, and found that the existence
   statement follows from Stafford 1977's finite-length theorem plus
   standard algebra; only the rank-sensitive formulation and its sharp
   count may be new. Higher-dimensional Lorenz cases need an explicit
   torsion-compression input.
   *Beyond omega (job 14, single worker, unaudited):* an explicit simple
   bilateral Noetherian domain with infinite central field and Kdim>=omega+2
   has d,f with Kdim(R/(dR+fdR))=omega and top Gabriel image of length one,
   every admissible Ore denominator there having quotient dimension
   >omega. So "the top surviving weight is a successor" is false, and the
   successor-only repair fails; one-level elimination works at any ordinal
   ceiling, but uniform selection below limit ceilings is the open step.
   This obstructs proof repairs, not S1 (the example has an elementary S1
   certificate). *Job 27:* further obstructions at omega: colon top length
   can rise from one to three, a finite quotient dimension can rebound to
   omega, dimension-nonincreasing anchor changes preserve alpha, and finite
   scalar avoidance supplies no compactness. All-ordinal S1 remains open.
2. **Leave simplicity: prove C1.** Noetherian induction on the two-sided
   spectrum, with the existing one-slot nesting inside each stratum.
   *Decision:* U(sl_2), an Azumaya algebra over a surface, a quantum group;
   compare measured stable range and overhead with the prediction.
   *Wave 1:* no refutation. U(sl_2) and its primitive quotients follow from
   Coutinho's basic-dimension bound; Azumaya surfaces and A_1 in
   characteristic p follow from the fully bounded branch (central ideals of
   char-p A_1 need unboundedly many generators, as C1 predicts). These are
   classical consequences, not evidence for general C1.
   *First new case (job 22; independent model audit, job 25, PASSED with
   re-computation; conditional on the stated scalar-S1 inputs):*
   C1 holds for every finitely generated right module over
   R=A_2(Q)[t] localized at the central prime (t): a prime, nonsimple, not
   fully bounded Noetherian domain with prime chain 0 < tR and R/tR simple
   non-Artinian. With r=rho_0(M), s=rho_tR(M): mu(M)<=max{r+2,s+1}, exactly
   the sharpened C1 count (lambda_0=floor(r)+1 plus clKdim 1, lambda_tR=
   floor(s)+1). Mechanism: keep t-power torsion in an intermediate discrete
   valuation localization, then fuse a closed-stratum column xi+eta t with
   a generic cyclic generator. Unrestricted prescribed-tail gluing fails
   explicitly when the tail is t. Arbitrary prime chains open.
   *Length-one chains (job 26; all claims PASSED independent audit, job 36):* universal length-one C1 stays
   open; a two-prime Weyl–cusp ring defeats the lattice inference
   (torsion-free ideal of generic rank one, closed rank two; normalization
   loses a tensor kernel). Conditional absorption extends to skew-polynomial
   normal parameters and, by CRT, to finitely many central primes.
   U(sl_2) has classical Krull dimension two, outside this class; its
   primitive quotients satisfy C1 by classical bounds.
   *Length two (job 38, unaudited):* a conditional chain fusion lemma holds,
   but its direct iteration fails for R=A_2(Q)[u,v] localized at (u,v):
   inverting u leaves torsion modules M_n=(R/vR)^n needing unboundedly many
   generators (consistent with C1 at the prime vR), and composing the two
   flag valuations is not flat (explicit tensor kernel for I=(u,v)R).
   Neither witness refutes C1; all-module length-two C1 stays open, and a
   proof must treat each height-one stratum, not only one flag.
   *All strata (job 44; conditional claims PASSED independent audit, job 52):* fixing a generic generating tuple
   leaves only finitely many exceptional divisors, and each height-one DVR
   argument works separately (conditional on scalar S1). The first
   unsupported step is gluing: Goldie torsion can survive on every height-one
   stratum, and for N=R/x_1R each affine candidate fails at a different
   divisor, so infinite-field avoidance does not give one simultaneous
   choice (two candidates do generate N; C1 not refuted). The precise
   missing statement is a one-extra-slot simultaneous gluing lemma across
   finitely many exceptional divisors; its conditional consequence is
   proved.
   *Architecture (job 45; deductions PASSED audit, job 52; Stafford page attribution still to be checked):* Stafford 1981 pays one generator per
   one-sided dimension in its residual critical-module descent (Prop 3.4 to
   Thm 3.1, pp.321–327); patch continuity is §4. Numerical propagation along
   proper prime specializations is proved, and fixed-anchor nesting replaces
   repeated slot spending in the simple-domain setting, but no integral
   relative prime-stratum lemma follows. Open dependencies of a general C1
   proof: generic small-rank compression (first gap; includes unresolved
   simple-ring cases), preservation of finite tests, and boundary fusion
   (the job 44 gluing lemma; the Weyl–cusp tensor kernel is its test).
   *Generic compression (job 58; PASSED independent audit, job 63):* stated precisely and proved
   from regular S1 in the central-localization domain case, for integral
   Morita partners and fractional normalized ranks, keeping affine tails
   and correction ideals; residuals have a central annihilator.
   Non-Morita fractional-rank compression, protected tests and boundary
   fusion remain open.
   *Gluing (job 51, unaudited):* central product weights glue the cyclic
   local residuals of one fixed generic tuple simultaneously without new
   exceptional divisors (the Chinese-remainder half works), but a fixed
   generic tuple cannot always be repaired with one slot, and product
   weights can miss the required closed-fiber rank even when both local
   residuals are cyclic; explicit modules show both, and both satisfy C1
   (M_n needs exactly n generators; a two-column certificate repairs N).
   The remaining step is selecting the retained tuple and the affine slot
   together so that closed-fiber Goldie rank is preserved.
   *Joint selection (job 56, unaudited):* generic choice is fundamentally
   the wrong tool here: exact divisorial generation can have a nonempty
   good locus with empty Zariski interior, and an explicit module with full
   closed Goldie rank for every parameter has disjoint good loci at its two
   exceptional divisors, so alternating repairs cycle. Enlarged explicit
   choices repair this example and all earlier test modules. C1 is not
   refuted; a proof must use non-generic (existential) selection.
   *Proof, independent model audit PASSED (job 64; audit job 68, which also
   checked every height-one prime and found a family attaining the bound):* by explicit non-generic selection
   (retained closed generators, element-wise mergers, a curve-valuation
   argument killing divisorial residual rank, product weights, nilpotent
   lifting), every finitely generated module over A_2(Q)[u,v]_(u,v)
   satisfies mu(M)<=max{r+2,z+1} (r generic, z closed-point rank),
   conditional on scalar S1. This implies C1 here and is SHARPER at the
   generic stratum (r+2 instead of C1's r+3), suggesting C1's dimension term
   is not sharp. Audit (job 68) and a sharp-overhead study (job 69) run.
   *Refutation search (job 65, unaudited):* no counterexample among
   systematically tested families (centrally induced modules, arbitrarily
   many divisors, large central tensor kernels, the selection obstructions,
   specified nonsplit extensions; 1,728 central presentation families
   checked exactly). A sharp nonflat family attains C1's bound:
   M=(u,v)^e tensor_C (x_1,(u,v)^d)R needs exactly e+2 generators for all
   e>=2, d>=1, its lower bound detecting closed-fiber torsion beyond Goldie
   rank (consistent with job 64's z+1 term).
   *Sharpness (job 69, unaudited):* modules needing exactly r+2 exist, but
   their counts are forced by the closed fiber, so whether the generic term
   r+2 is sharp is open; every Goldie fiber rank is at most z, and lowering
   the bound to z+1 is equivalent to a relative torsion-cyclicity statement
   (already open in the length-one model). Commutative and Azumaya local
   counts have zero overhead (Nakayama), while an explicit ideal in a central
   quotient of U(sl_2) refutes any formula using centre dimension alone.
   Conjectural C1' (scoped, speculative): overhead at a non-FBN prime factor
   S governed by Jdim of its centre plus the length v(S) of prime chains with
   identical central contraction; it reproduces both localized Weyl models
   (generic term r+2) and Azumaya algebras. C1 stays the universal target.
   *Relative torsion cyclicity (job 73; independent model audit PASSED, job 77,
   with 113 PBW identities rechecked):* RC_1 and RC_2 hold via
   a relative fixed-anchor theorem for an Ore set of full elements with
   Gabriel kernels restricted to its torsion class, giving mu(M)<=s+1 over
   A_2(Q)[t]_(t) and mu(M)<=z+1 over A_2(Q)[u,v]_(u,v), sharp at the closed
   fiber (123 exact PBW identities). In these centrally local models the
   overhead beyond the closed-fiber count is one, independent of chain
   length, as in Stafford's simple case; C1's two-sided-dimension term then
   matters only for non-local centres (Forster–Swan behaviour). C1' agrees
   with C1 on U(sl_2) and all its central quotients; a separating test is
   (U(sl_2)[u,v]_(u,v))/(Omega+1).
3. **Build the bridge: C2.** Algebraic and C*-noncommutative tori side by
   side; Leavitt and purely infinite rings; exact relative cancellation.
   *Decision already reached:* M_2(A_1) refutes free anchoring from stable
   finiteness. Retain the projective-complement obstruction in any repair.
   *Wave 1:* Ara–Goodearl–Pardo Theorem 1.6 verified (purely infinite
   characterizes ordinary width one, not free anchoring); the 2025 Selecta
   and September 2026 Ara–Perera–Quingles papers exist and were read; stable
   rank one of the marked corner eRe suffices for free anchoring of regular
   elements. Repaired target (hypothesis): strict comparison of finite
   projectives by Goldie rank, equality governed by the actual complement.
4. **Local-to-global: C3.** Statement (Q): for every complex affine
   conical symplectic singularity X with canonical quantization U_X, every
   nonzero d has 1=du+hdv. (Q) implies simplicity, hence Losev's
   conjecture; given simplicity the filtered theorem supplies (Q), so the
   independent content is a geometric criterion. gr sends two-sided ideals
   to Poisson ideals; for singular X the task is to rule out proper leaf
   closures as characteristic supports of two-sided ideals by a computable
   obstruction, then derive the package. Start with Kleinian and Slodowy
   cases. *Wave 1:* BFN abelianization embeds quantized Coulomb branches in
   localized difference operators, and in a simple field crossed product
   only after fixing hbar!=0 and scalar flavours; S1 does not descend along
   such embeddings, even in rank-one BFN (special-parameter quotient), so
   the target is parameter-controlled descent with image constraints.
   Canonical simplicity is proved for subfamilies (nilpotent covers,
   Kleinian, quiver cases; slice claims tentative) and open in general.
   *Rank one (job 42, unaudited):* for rank-one quantized Coulomb branches
   (generalized Weyl algebras), exact image constraints inside the localized
   difference-operator ring give a parameter-controlled descent: S1 for every
   nonzero input at the simple parameters (Bavula's criterion; repeated roots
   allowed, nonzero integral root differences obstruct), with coefficients
   reconstructed inside the branch and 43 exact certificates. Since these
   algebras have Krull dimension one, S1 itself is also deducible from
   Stafford 1977 Thm 2.2; the new content is the descent template, which
   fails unchanged in higher rank (finite-length descent breaks).
   *Reduction (job 47; reduction and G_5 leaf exclusions PASSED audit, job 52):* conditional on the written intrinsic
   theorem, universal S1 for a canonical quantization U_X is equivalent to
   its simplicity; the filtration supplies domain, bilateral Noetherianity
   and finite Krull dimensions, so C3's S1 content is exactly Losev's
   conjecture. First test case: X=(h+h*)/G_5 with dim h=2, an exceptional
   case left open in the inspected LMM sources (Example 5.18; not certified
   as globally smallest open). Canonical parameter zero excludes both
   two-dimensional leaves as maximal characteristic supports; the remaining
   step is the origin, equivalently that the canonical U_X has no
   finite-dimensional modules. G_4 is already covered in the literature.
   *Candidate, unaudited (job 49):* the origin step closes: at the
   canonical parameter c(s)=-1/2 on all reflections, exact characters of all
   21 standard modules give five spherical formulas whose degrees (numerator
   <=15, denominator 18) force eM=0 for every finite-dimensional
   H_{1,c}(G_5)-module, so U_X has no finite-dimensional modules and, with
   the leaf exclusions, is simple. *Independent model audit (job 53):
   PASS,* with its own exact matrix, character, Molien and PBW code: the
   canonical quantization is U=eH_{1,-1/2}(G_5)e, all 21 characters and
   lowest weights (GGOR Euler shift) agree, degree 15<18 forces eM=0, and
   the slice exclusions with Losev's total-asphericity criterion give
   simplicity. *Priority (job 54):* the checked sources (LMM, Bellamy,
   Losev, Losev–Shelley-Abrahamson, Griffeth–Juteau, Thiel/CHAMP) do not
   settle this spherical t=1 case; LMM leaves exceptional groups as a
   conjectural residual branch, LSA covers exceptional Coxeter groups,
   Griffeth–Juteau treat the polynomial head and Thiel restricted t=0
   algebras. Status: WRITTEN, MODEL-AUDITED; unresolved in the checked
   sources but not certified new; human review open. One case of Losev's
   conjecture, not C3 in general.
   *Family candidate, unaudited (job 55):* the same degree obstruction
   gives simplicity of the canonical quantization eH_{1,-1/2}(W)e for all 19
   rank-two exceptional groups W=G_4..G_22 (1,011 exact standard
   characters; cyclic slices of orders 2–5 pass; G_4 matches the published
   control; no counterexample). *Priority (job 62):* G_4 and G_12 already
   follow from prior results (G_12 from Balagović–Policastro,
   arXiv:1011.4126, with Losev's criterion), so they must be excluded from
   any novelty claim; no deciding result was found for the remaining 17
   groups, and LMM keeps the exceptional family as a conjectural residual
   branch (not a certificate of openness). *Independent model audit (job 61):
   PASS for all 19 groups,* with independently reconstructed matrix groups
   and character tables, all 1,011 spherical standard characters recomputed,
   canonical parameter -1/2 on every reflection class, the degree
   obstruction, every cyclic slice, and Losev's criterion with all
   quantifiers. Status: WRITTEN, TWICE MODEL-AUDITED (G_5 and family); human
   review open; new in the checked sources for 17 groups (all except G_4,
   G_12), not certified new. Dossier: [exceptional rank-two
   simplicity](docs/exceptional-rank-two-simplicity.md).
   *Higher-rank candidate, unaudited (job 67):* simplicity of
   eH_{1,-1/2}(W)e for all nine non-Coxeter exceptional groups of rank >=3
   (G_24, G_25, G_26, G_27, G_29, G_31, G_32, G_33, G_34): 525 spherical
   standard characters pass the degree obstruction, all 70 proper parabolic
   classes pass the essential-slice condition, with repairs for non-integral
   Euler weights and parabolics of rank >2. It uses CHEVIE character data.
   With the rank-two family and Losev–Shelley-Abrahamson's exceptional
   Coxeter groups this would cover every exceptional complex reflection
   group. *Priority (job 71):* no inspected source settles any of the nine;
   all lie in LMM's conjectural exceptional residual branch; the published
   GGJL tables (2017, absent from its arXiv version) leave half-integer
   candidates and do not prove the invariant vanishing. For imprimitive
   groups, G(m,1,n) is a prior affine-quiver consequence, while G(m,p,n)
   with p>1 is described by LMM as anticipated, not proved. So, if the
   audit passes, the remaining part of Losev's conjecture for (h+h*)/W over
   complex reflection groups would be the imprimitive family G(m,p,n),
   p>1. *Independent model audit (job 70): PASS for all nine,* with all nine
   groups rebuilt from Cohen's root vectors, fresh GAP4 character tables, all
   525 standard-character data and 18 auxiliary groups recomputed, the 70
   proper classes checked against a published census, and both repairs
   re-derived. Status: WRITTEN, MODEL-AUDITED; human review open; no deciding
   prior result found for these nine. Together with the rank-two family and
   Losev–Shelley-Abrahamson's Coxeter groups: canonical simplicity holds for
   (h+h*)/W for EVERY exceptional complex reflection group W (model-audited;
   novelty not certified). Open within this class: G(m,p,n) with p>1
   (job 72). *Imprimitive candidate, unaudited (job 72):* a uniform
   hook-formula/Clifford degree bound and an essential-parabolic slice
   argument give canonical simplicity for EVERY G(m,p,n), p>1 (checks:
   G(4,2,3) 13<18, G(3,3,3) 8<12, G(4,4,3) 21/2<15, D_4 control 11<16;
   47 groups and 2,268 standards). With G(m,1,n) prior and the exceptional
   results this would give Losev's conjecture for (h+h*)/W for all complex
   reflection groups W. *Independent model audit (job 75): PASS for the
   uniform family,* auditing the general argument (canonical parameter via
   Losev's period map, Clifford characters including split constituents and
   p=m, the uniform numerator-degree inequality, all essential parabolic
   types, Losev's criterion with every quantifier) and recomputing 259
   standards in six new cases with fresh code. Status: WRITTEN,
   MODEL-AUDITED, human review open. Consequence (model-audited, novelty
   not certified): the canonical quantization of (h+h*)/W is simple for
   EVERY complex reflection group W. *Priority (job 76, twenty primary
   PDFs):* no complete uniform canonical theorem for G(m,p,n), p>1, and no
   all-reflection-group theorem was located; LMM v4 (§5.5, Examples
   5.17–5.18) anticipates the p>1 extension by prior methods and in context
   presents these as known cases, and substantial Clifford and support
   descent machinery is prior (descent needs a different ambient
   parameter). Honest verdict: the imprimitive case is expected by experts
   and its machinery is prior; the explicit uniform proof and the complete
   reflection-group statement are not established in the checked
   literature; the 26 exceptional groups are the more clearly new part.
   Dossier: [exceptional higher-rank
   simplicity](docs/exceptional-higher-rank-simplicity.md).
5. **Effective realization, throughout.** Oracle form, certified Weyl and
   D(X) algorithms, comparison with Leykin and Quadrat–Robertz, linear
   source-degree bounds with matching lower bounds.
   *Fixed-anchor algorithm (job 40, unaudited):* an explicit PBW/Groebner
   implementation of fixed-anchor gluing for A_n using GK dimension, depth
   at most n, d unchanged, with a finite full-source-family fallback;
   prototypes for A_1 and A_2 produced 21 exact certificates, each checked
   independently in Singular/Plural (powers, x^2+D, random and affine
   inputs). For x^m it returns deg H=2m versus the optimal m. GK dimension
   cannot replace intrinsic Kdim, so depth N+1 with N=Kdim(R/dR) is not
   obtained this way; only a coarse polynomial source-degree majorant is
   derived, and the linear bound remains a hypothesis.
   *Linear source degree (job 60; PASSED independent audit, job 63, conditional on Stafford38's fixed-source theorem; the exact correspondence to its Lean statement is still to be checked):* an Ore-sandwich construction
   avoids recursive tail growth and, assuming Stafford38's fixed-source
   theorem, gives deg H<=10*delta in A_1 and deg H<=16*delta in A_2 for
   affine inputs of degree delta, i.e. the conjectured linear bound
   D(delta)=O(delta) in these ranks; x^m now returns the optimal degree m.
   The sharper target deg H<=deg d fails for general affine inputs. 19 earlier
   and 14 random inputs pass, with 56 identities checked in Plural; that the
   finite directional sampler always succeeds is a hypothesis.

## Applications

The programme's physics motivation is quantization itself: when passing
from commuting classical observables to [x,p]=i hbar collapses nonstable
algebraic obstructions. What collapses is the number of algebraic
generators and stable-range overhead, not phase-space dimension, states or
entanglement. Algebraic simplicity does not imply a unique vacuum or
absence of superselection sectors, and identities of formal operators do
not by themselves hold for unbounded Hilbert-space operators with domains.
Supersymmetric field theories supply mathematical test families, not
physical evidence or motivation.

| Track | Relevance | Stage | First concrete target |
| --- | --- | --- | --- |
| Quantized Coulomb branches (BFN) | structural mathematics; 3d N=4 test family | 4 (C3) | abelianization embeds them in localized difference operators, a crossed product covered by our producer (embedding recalled, to verify); descend to the branch, starting with abelian/Kleinian cases; track the canonical parameter, since special parameters are not simple |
| Smooth noncommutative torus A_theta^infinity | quantum Hall, magnetic translations; experimentally realized | 3 (C2), Horizon I | the algebraic quantum torus is a domain without idempotents, so Bloch-bundle projections live only in completions; seek a Stafford-type theorem for the simple non-Noetherian smooth torus and compare with Putnam's stable rank one; compression alone does not determine Hall conductance. *Job 33, independent model audit PASSED (job 35):* S1 FAILS on A_theta^infinity for every irrational theta, even for two-sided regular elements; ordinary and anchored widths are unbounded although every nonzero element is algebraically full; Bass stable range is 1 on both sides; for nontrivial projections both widths equal ceil(1/tau(p)), the trace playing the role of rank. Supports comparison by trace, not S1, as the right invariant beyond Noetherian rings |
| Linear plasma systems on D(algebraic torus) | computational physics | 5 (effective) | Fourier-truncated toroidal equilibria give Laurent coefficients, covered by Theorem 1; compute certified minimal gauge-free potential parametrizations (poloidal–toroidal as prototype) for a cold-plasma or linear MHD model and compare complexity; usefulness is a hypothesis. *Job 31 (unaudited):* for a Laurent-coefficient divergence-free model the system module has rank two, is torsion-free and reflexive but not projective (nonzero Ext), so Stafford freeness gives no basis; curl potentials give an exact parametrization with gauge, two potentials suffice on nonzero Fourier modes, periodic fields need separate mean and flux terms. Benefit for plasma dynamics unestablished |
| Certified Hofstadter gaps on the quantum torus | quantum Hall spectra; observable | 3, 5 | H=U+U*+V+V*: prove (H-E)^2-gamma^2 = sum a_i* a_i exactly in the algebraic torus, valid in every *-representation including the C* completion; archimedean noncommutative Positivstellensatz (Schmüdgen, Cimprič; recalled, to verify) suggests strict positivity suffices; SDP plus exact rational rounding at irrational flux. A positivity, not ideal-membership, certificate; the Chern number C(P_F) needs the analytic Fermi projection and is the next step. *Wave 2 result:* the archimedean strict Positivstellensatz (arXiv:1011.4931v2) applies to every algebraic unitary quantum torus; exact 13-square degree-two certificates with E=4/3, gamma=1/2 prove the spectral gap (5/6,11/6) at theta=1/3 and at the irrational theta=arctan(97/56)/pi (q in Q(i)), in every *-representation. I reran the independent exact oracle (regular action, Fraction arithmetic): zero residual for both. Consistent with the known theta=1/3 gap (sqrt3-1,2). Chern number not yet computed; no novelty claim. *Job 29, independent model audit PASSED (job 34):* occupied Chern number -1 at theta=1/3 by exact eigenline winding (matches TKNN), and -1 at the irrational theta via a uniform gap and explicit polynomial and derivative bounds; Streda gives density 1-theta |
| Feynman-integral D-modules | particle-physics computation; secondary | 5 | holonomic cyclicity is classical and holonomic rank is unchanged; only controlled degree and coefficient bounds could add value (Henn–Pratt–Sattelberger–Zoia as entry point); compare with NeatIBP and Griffiths–Dwork/Macaulay-matrix methods, not naive Groebner elimination |

## Transfer to inversion problems

The Jacobian conjecture fails in three variables (Alpöge, July 2026;
Isabelle/HOL check reported), so DC_n fails for n>=3 since DC_n implies
JC_n, while JC_2 and DC_2 remain open. S1 holds in A_3 (Stafford38), so
Stafford compression cannot imply Weyl-algebra rigidity. Sharper: for a
Keller pair, 1=P(-D_P)+D_P P with D_P=Q_y d_x-Q_x d_y is a certificate inside
the image algebra, isomorphic to A_2, for every Keller pair, so image-internal
Stafford arguments never detect surjectivity. Stafford source selection
avoids finitely many scalars (open condition); boundary elimination in JC2
must hit prescribed ones simultaneously at several divisors (closed
condition). The transferable ingredient is fixed-anchor gluing, adapted to
simultaneous cancellation with the marked embedding and polynomial lattice
retained, and it must contain a genuinely two-dimensional step. Work lives in
[JC2](https://github.com/itpplasma/jc2) (intake and falsifier recorded
there) and [DC2](https://github.com/itpplasma/dc2), under their own plans.
The JC2 agent ran the proposed principal-part falsifier on 21 October: it
was vacuous, since in a mixed frame v(X-F(Y))=v(X)<0 for every polynomial F,
so there is no cancellation parameter; JC2 parked this transfer.

## Consolidated simple layer

A single 745-line consolidated proof of the simple-ring layer (affine S1 for
finite principal quotients and Kdim<=omega, consequences with explicit side
hypotheses, conditional sharp U) exists for human review as the ignored
`.lake/research/active/consolidated-simple-layer.md` (job 32). Its 16
recorded findings are wording, notation and scope issues, none
invalidating a proof: stale status lines; I's N=Kdim R versus F's
N=Kdim(R/dR); C's changed divisor dLR+gdLR versus F's mixed anchor dR+gdLR,
which must not be combined; per-d versus universal quantifiers;
opposite/left Ore inputs needed for cancellation and projective transport
beyond right Ore; notation clashes (A, Q, E, r); units outside the
finite-quotient hypothesis.

## Paper map (tentative; not a release decision)

Publication stays deferred under this repository's rules; venues are
Chris's decision once theorem scope is stable. Planned split, if the
results are obtained:

| Paper | Content | Fed by |
| --- | --- | --- |
| I Foundation | Stafford's Conjecture 3.8 and the prescribed-source theorem, with the Lean development | Stafford38 (independent; submitted first) |
| II Structure | dimension-independent generation in simple Noetherian rings: intrinsic S1 (finite Krull and Kdim<=omega), Conjecture U, C1 on simple strata; absorbs Symplectic Stafford (its Target A is essentially Theorem 1, its package the consequences section) and Global Stafford (D(X) as an application, its Lean development cited) | Stages 0–1, 2 |
| III Summit | one mechanism with consequences beyond Stafford theory (C1 with C3, C2 only if made precise) | Stages 2–4 |
| IV Complexity and software | implementations, complexity bounds and benchmarks against Leykin, Quadrat–Robertz and NeatIBP | Stage 5 |

Each paper carries its own constructive layer (oracle form, certified
examples, lower bounds), since computability is a central objective, not
an appendix. Paper II fallback: if Robson or Stafford's 1976–77 originals
already give finite-Krull S1, its new content is Conjecture U (projective,
rank-sensitive, affine), the Kdim<=omega and per-d finite-quotient
extension, finite-centre results, and C1 beyond Stafford 1981's one-sided
bound.

Physics results go separately to physics venues. Level of ambition: the
realistic target is Paper II; Paper III requires a lemma or invariant that
explains Stafford compression intrinsically AND has independent
consequences outside Stafford theory, otherwise C1–C3 may be three
theories. The leading candidate is the Rees-algebra pole-order mechanism
(C1 semiclassical cost), linking classical Poisson strata to quantum
spectra. C2 is the least mature summit after the M_2(A_1) refutation and
stays last until a precise repaired statement exists. *Job 48 (separating pair PASSED audit,
job 52):* the direct identification is refuted: C1's prime and rank data for the Weyl
Rees algebra do not determine pole order (nu(x_1^2)=3 but nu(x_1^2+hbar)=2
with identical rank profiles in A_1 and A_2; same-profile families have
unbounded nu). What survives is coarser: Poisson simplicity controls
homogeneous hbar-saturated two-sided ideals and proves Weyl simplicity,
while pole order measures central-torsion thickness under a two-term
factorization constraint. A unifying lemma would need a marked, filtered
refinement of C1; none is established. *Job 59 (unaudited):* uniting C1 and K
fails as an exact formula (already for k[t], M=R, d=1). A common upper-bound
conjecture for module generation and full von Neumann regular elements can
be stated, but it is equivalent to universal C1, does not recover K's
nonregular branch or sharp Dedekind values, and predicts nothing new for
U(sl_2), Azumaya or BFN algebras. The substantive missing mechanism is
constrained comparison on prime strata (nonregular factorization plus
stratum fusion).

Provenance is a publication obligation: some journals now require authors
to describe AI contributions and their locations (Annals policy as
reported secondhand, to verify). Keep, per result, which job or agent
proposed, proved and audited what, with report paths and revisions, plus
the Lean development where one exists.

## Scope and authority

This file owns research status. The written dossier starts at
[docs/proof.md](docs/proof.md), with dependencies in
[docs/proof-graph.yaml](docs/proof-graph.yaml). Model audits, human review,
formal verification, correspondence and originality are separate
obligations. Audits by forks of one controller share model and context;
they are bug finders, not independent review. No journal level or priority
is established by a proof or an audit alone. Stafford38 stays a separate
first paper; its fixed source F=ell^(deg d) is recovered by no other
programme and is the constructive benchmark.

Containment of the main identities: A_n(k) is both D(A^n) and a filtered
algebra with polynomial symbols, so Global and Symplectic each contain
Conjecture 3.8, and Theorem 1 contains both. Global's proof consumes
Stafford38 on charts; the D(X) adapter here uses PBW and simplicity only.
Theorem 1 is Symplectic Target A without F_0=k and finite-dimensional
pieces, so novelty relative to Symplectic lies beyond commutative affine
symbols.

## Foundations: established written results

The complete commutative-symbol proof is in
[filtered localization](docs/proof-filtered.md) and
[source descent](docs/proof-source-descent.md). Separate mathematical scopes
were independently reconstructed and cross-audited, followed by an integration
audit. The exact result is Theorem 1 of the dossier: simple U over infinite
central k, exhaustive unital nonnegative filtration, actual commutative
Noetherian domain symbols of finite Krull dimension imply

    forall d,a != 0, forall B, exists H,u,v: 1=d u+(B+H a)d v.

No connectedness or finite-dimensional-piece hypothesis is used. The opposite
identity is proved with its full affine offset. Degree-zero extraction uses
injectivity of the symbol map, never invertibility of arbitrary F_0 elements.

The [central-finite extension](docs/central-finite-symbols.md), Theorem 6,
allows the actual symbol domain to be noncommutative but finite over a graded
commutative Noetherian central subring of finite Krull dimension. Its producer
has a complete written proof and independent model audit. Passing to the full
center repairs central-denominator closure; minimal central support supplies
finite-length tests. A_n(D) for finite-dimensional division D, including real
quaternions, gives a strict example beyond every commutative-symbol filtration.
This stronger theorem is not yet in Lean.

The [weighted-localization theorem](docs/localization-theorem.md) now gives
one proof for central-support charts and finite coordinate charts. Its
structural conditions are actual Ore fractions, detection of proper ideals,
and finite-length quotients at finitely many maximum-weight active charts.
No source-generating or cyclicity assumption is hidden in the interface.

The [crossed-product producer](docs/crossed-products.md) proves the full
affine identity and torsion cyclicity for every simple D*Z^N containing an
infinite central field. Its coordinate charts, nested denominators and top
finite-length argument have separate audits; the common induction has its
own audit. No GK-dimension identification is used. The
[ordered-coordinate producer](docs/coordinate-producer.md) also covers
A_n(D) for arbitrary characteristic-zero division D, without central
finiteness. All three are written results with agent audits; none of these
extensions is yet formalized.

[Applications](docs/applications.md) verify Weyl and old Symplectic structural
inputs, smooth integral finite-type differential operators, and Laurent–Euler
examples beyond both earlier structural classes. Essentially finite-type D(A)
uses Bavula's stated extension; its zero-dimensional fields need not be finite
algebraic. The Lie–Rinehart criterion is proved conditional on projective PBW;
the original PBW theorem's archival PDF inspection remains a source obligation,
not a refutation of that conditional argument.

[Projective transport](docs/applications.md) proves the identity in End_R(P)
for injective d,a when R is an S1 right Ore domain. The
[finite-top argument](docs/intrinsic-finite-top.md) gives a different local
version over any simple non-Artinian ring: ad!=0 and finite semisimple top of
P/dP suffice. The Weyl A2 example shows why finite top cannot be assumed for
all torsion cokernels. All rank, splitting and cancellation suffixes are
written in [rank consequences](docs/rank-consequences.md), with precise sides.

[Matrix anchored width](docs/matrix-anchored-width.md) proves, conditional on
base S1, w(d)<=ceil(n/r)+1 for every nonzero rank-r matrix over a simple
bilateral Noetherian right hereditary domain. The proof preserves the anchor
and lifts actual integral maps through an essential ideal, rather than
assuming rational sections are integral. It passed a separate model audit.
The bound is sharp on diag(x I_r,0) for nonunit x when r divides n. For
nondivisible ranks it is still one term above the new strict-rank target;
that gap and the full intrinsic/Omega targets remain open. The
[explicit diagonal certificates](docs/explicit-matrix-certificates.md) attain
exact width floor(n/r)+1 for diag(x I_r,0) at every rank, with degree
and denominator bounds; this does not prove the arbitrary-matrix target.

[Quantum finite-return certificates](docs/quantum-finite-return.md) give the
affine identity for coefficient inputs d,a and arbitrary B, with exact
integral witnesses. For d=product(x_i-1), the least possible number of source
shifts is exactly n. This is a proved sparsity tradeoff. The separate full
crossed-product
theorem supplies qualitative existence for arbitrary inputs; it does not
supply these controlled sources or establish practical performance.

The [categorical localization theorem](docs/categorical-localization.md)
replaces fraction rings by exact Gabriel quotients. Local tests need finite
length only at the largest surviving weight; source escape uses ordinary
torsion of the uniform section modules, not their simplicity or
projectivity of F(R). Its algebra passed an agent audit in the nonzero-tail
scope (b!=0 is required in the escape lemma).

The [finite-Krull candidate](docs/intrinsic-finite-krull.md) applies it to
every simple right Noetherian domain with an infinite central field and
finite integer right Krull dimension: S1, the full affine identity, torsion
cyclicity and the prescribed-element ideal conclusion. The dimension
producer kills the localizing class of modules whose finitely generated
submodules have dimension below e, not the literal dimension condition.
Dimension and categorical audits passed separately. The document proves the
finite-dimension bridge for the filtered and central-finite classes; no such
bridge has yet been checked here for general crossed products. If the
candidate is confirmed, the first two classes become corollaries. Not
promoted: all audits so far are forks of one
controller, no human has read it, and priority against Stafford, Robson and
McConnell–Robson is unresolved. Robson (1976) uses the same
dimension-quotient strategy with a dimension-dependent generator bound.
A regular-d, arbitrary nonzero-a Goldie extension and its audit exist only
as ignored scratch; d must be regular, as an M_3(k) example shows.

[Controlled chart sources](docs/controlled-chart-sources.md) give explicit
original-ring sources in a differential chart with localized module dimension
r over its coefficient division ring and tail order m. Each polynomial f_i
in H=sum_i w_i f_i(x) has degree at most m+r-1 and coefficients on the grid
{0,...,r}; the words w_i have length at most r-1. For Weyl coordinates of
Bernstein degree one, deg H<=m+2r-2. A quantum interpolation analogue is also
proved. The generic short-word lemma needs an explicit
scalar-moving hypothesis, supplied after a counterexample. General top
charts lack the separating coordinates these constructions use.

For ordinary Weyl algebras over computable characteristic-zero fields,
[polarized normalization](docs/effective-weyl-normalization.md) now supplies
those coordinates for every finite test family. One chart detects the top
Bernstein dimension of every subquotient of a normalized module. Its geometric
proof and finite-model implementation were audited in separate scopes.
[The effective Weyl algorithm](docs/effective-weyl-algorithm.md) composes this
with source grids and two-call descent, using only PBW/Groebner and division-ring
linear algebra. The composition audit supplied an explicit colon-dimension
argument and corrected joint versus individual rank-test counts. The recursion
has depth n and at most 2^(n+1)-1 nodes. This is a written algorithm and proof,
not an executable implementation or a practical runtime result.

[Quantitative normalization](docs/effective-weyl-bounds.md) identifies the
localized rank with Bernstein multiplicity and bounds the coordinate search
and rational coordinate heights. The search bound uses degrees of ALL reduced
support components, with a computable Fitting-ideal majorant; leading
multiplicity alone cannot control lower-dimensional components. Both numerical
refinements passed separate mathematical audits. They do not bound all later
Ore arithmetic or the final certificate's bit complexity.

[Effective reductions](docs/effective-construction.md) include the existing
Aschenbrenner–Leykin Weyl degree baseline, explicit height bounds, bounded
rank-one feasibility, generic specialization, reconstruction and relation
transfer. The [univariate source theorem](docs/sharp-univariate-sources.md) gives the
exact minimum selected derivative order and Bernstein degree of H for
d=f(x), a=g(x) and polynomial B: the maximum multiplicity of fg at a root
of f. The source is partial^r; a bounded coefficient system constructs its
recovery witnesses without factoring f. For d=x^m and a=x^s the minimum
is m+s, with explicit linear recovery-degree and factorial denominator bounds.
These family results passed model audit and exact PBW checks; neither
optimal recovery cost nor novelty is claimed. A separate
[affine Weyl baseline](docs/affine-weyl-baseline.md) derives explicit global
degree bounds and three bounded linear systems from our unpublished
Stafford38 prescribed-source theorem and published Aschenbrenner–Leykin bounds.
Thus mere Weyl computability or existence of a degree bound is not a new
contribution. The full effective target across the structural classes,
substantially better bounds and useful presentation costs remain open.

## Gates

| Gate | State | Evidence or remaining obligation |
| --- | --- | --- |
| Exact commutative-symbol target | WRITTEN; MODEL-REVIEWED | Theorem 1 and complete two-part proof; actual symbol-map interface checked. |
| Complete abstract written proof | WRITTEN; MODEL-REVIEWED | Localization, survival, finite tests, source selection, colon identities, both recursive calls and extraction are explicit. |
| Stronger central-finite symbols | WRITTEN; MODEL-REVIEWED | Theorem 6 and actual central-support producer; formalization and prior-art comparison pending. |
| Independent mathematical audit | MODEL COMPLETE; HUMAN OPEN | Separate scopes and integration reviewed; no human review is claimed. |
| Concrete structural applications | WRITTEN; MODEL-REVIEWED | Application proofs; geometric Lean adapters remain absent; broad PBW source boundary retained. |
| Rank and cancellation suffix | WRITTEN; MODEL-REVIEWED | Explicit functionals and shears; no Noetherianity needed here; opposite S1 retained where used. |
| Common weighted-localization theorem | WRITTEN; MODEL-REVIEWED | Independently audited common induction, central-support composition and ordered-coordinate producer. |
| Categorical localization theorem | WRITTEN; MODEL-REVIEWED | Gabriel-quotient form of the weighted theorem; nonzero-tail escape scope. |
| Finite-Krull intrinsic candidate | WRITTEN; FRESH-CONTEXT AUDIT PASSED; PRIORITY OPEN | Sibling-fork audits plus one fresh-context model audit (Wave 1) passed; human review and Robson/Stafford 1976–77 originals outstanding. |
| Conjecture U over S1 Ore domains (conditional) | WRITTEN; INDEPENDENT MODEL AUDIT PASSED; LEAN VERIFIED (formal 46d9c6f, left Ore + scalar S1 hypotheses) | [Projective anchored width](docs/projective-anchored-width.md), superseding the ceil(n/r)+1 bound; unrestricted simple-Noetherian U open. |
| Fixed-anchor extension to Kdim R<=omega | WRITTEN; INDEPENDENT MODEL AUDIT PASSED; LEAN VERIFIED (formal 5072f62, complete from 5c92c4d: affine_of_finite_deviation, affine_of_devLE_omega, s38_of_devLE_omega, torsion_cyclic_of_devLE_omega; finite germ tests, not arbitrary categorical tests) | [Fixed-anchor gluing](docs/fixed-anchor-gluing.md), from the Wave 1 proof, passed a separate-context audit; human review and priority outstanding; arbitrary ordinals open. |
| Controlled differential/quantum chart sources | WRITTEN; MODEL-REVIEWED | Differential coefficient polynomials have degree <=m+r-1, with r the localized module dimension; Weyl source degree <=m+2r-2. Scalar-moving hypothesis retained; general top charts open. |
| Constructive Weyl descent | WRITTEN; MODEL-REVIEWED | Polarized all-subquotient normalization, effective finite models, corrected source grids and adaptive recursion; no executable implementation. |
| Weyl quantitative comparison | WRITTEN; MODEL-REVIEWED | Rank=multiplicity, bounded Cayley chart search/heights, and predecessor-plus-AL global degree baseline; improved bounds and practical usefulness open. |
| Full quantum/crossed-product theorem | WRITTEN; MODEL-REVIEWED | Source-free actual coordinate charts for all simple D*Z^N; opposite producer and torsion cyclicity included. |
| Rank-sensitive matrix checkpoint | WRITTEN; MODEL-REVIEWED | Conditional hereditary-base bound ceil(n/r)+1; explicit diagonal family has exact width floor(n/r)+1 at every rank. Arbitrary nondivisible-rank target remains open. |
| Free anchoring from stable finiteness | REFUTED; MODEL-REVIEWED | Explicit idempotent in M_2(A_1(Q)): ordinary width 2, anchored width 3; exact projective-complement obstruction. |
| Effective construction across structural classes | OPEN | Weyl algorithms and bounds are written; the full filtered/crossed-product classes lack a comparable constructive producer. |
| Literature and contribution comparison | OPEN | Exact classical finite-length and dimension-one predecessors identified; no novelty conclusion for the stronger results. |
| Renamed commutative Lean replay | PASSED | Native full verifier passed at d6a0eaba9dbef273a324fed8e0018728f92296db; subsequent affine-left patch also passed. Formal repository owns exact revision evidence. |
| Written-to-Lean correspondence | CHECKED COMMUTATIVE BASELINE | Formal repository has 19 source-map cards, all 19 endpoints and checked declaration ownership. Broader written extensions are explicitly outside the map. |
| Publication/Palomar | DEFERRED | Stable theorem scope, completed correspondence and human release decisions first; no submission performed. |

## Technical targets and mechanism

These refine Stages 1 and 5; none of the new claims is proved.

**Mechanism.** Put N=R/dR and W=image of Rd in N. Simplicity at d says W
has no base point; S1 says W contains a generator, since dR+hdR=R iff
hd+dR generates N. Stafford is thus a dimension-free basic-element theorem:
obstructions filter by dimension, each layer is finite at its top after
localization (finitely many Schur spaces, avoided over infinite k by a
determinant-degree argument), and the prescribed-tail form nests later
corrections into one slot, H=H_0+H_1a_1+H_2a_2a_1+..., because every
nonzero tail is nondegenerate in a simple ring. Commutative basic-element
theory (Eisenbud–Evans, Forster–Swan) lacks this and pays one generator per
layer. The categorical form is the framed width of f:P->Q, least m with
id_Q=f b_0+sum a_i f b_i; the marked morphism is data, since unmarked
Morita equivalence changes widths.

**Theorem A details.** Widenings of the finite-Krull candidate, in
decreasing confidence: regular d in simple Noetherian rings (scratch Goldie
extension; M_3(k) shows regularity is needed for S1 itself); all nonzero d
via rank-sensitive width ([matrix anchored width](docs/matrix-anchored-width.md)
proves ceil(n/r)+1 in M_n(A) for simple Noetherian hereditary S1 domains A,
hence M_n(A_1), model audit only; floor(n/r)+1 open when r does not divide
n; rank two in M_3 now conditional width two, Stage 1); ordinal Krull
dimension (the synchronized divisor dL can raise principal-quotient
dimension, Kdim(R/dLR)=max(Kdim(R/dR),Kdim(R/LR)); fixed-anchor gluing
avoids this and gives Kdim R<=omega, Stage 1; arbitrary ordinals open, and
simple Noetherian domains of infinite Krull dimension exist; see the
ledger); a field-size bound |k| > local length. S1 passes to injective
directed unions (A_infinity(k) is non-Noetherian with S1), so beyond
Noetherianity the question is an intrinsic mechanism.

**Oracle form.** O1 active charts or quotient categories with finite-length
data; O2 simple composition types and Hom-spaces; O3 finite exceptional
lambda-sets for each escape; O4 lifting through colon and recursive calls.
With every source choice "all lambda outside a finite set", generic H
works. The good-H set is constructible but not automatically open
((u,v)->(u,hu) hits (1,0) only at h=0), so genericity must come from O3.
Candidate O3: a two-sided certificate 1=sum a_i d b_i gives
h(t)=a_1+t a_2+...+t^(m-1)a_m; with s maximal obstructions at most s(m-1)
scalars fail, but Schur spaces of dimension >1 need a determinant-degree
repair and more parameters, and this bounds trials, not deg u,v.

**Effective classes.** In Groebner/normal-form classes with centre k
(Weyl, D(X), quantum tori, Laurent–Euler, simple affine-gr quotients; A_n(D)
only for D with computable arithmetic and equality), O1–O4 are computable.
For fixed H the identity is linear in (u,v): random H plus one linear solve
is Las Vegas with multiplication-checked output, given a proved finite
sampling space. Sketch, unverified: Chevalley constructibility and
Noetherian induction on the input space give computable uniform bounds
D(delta), E(delta). Conjecture D(delta)=O(delta), natural given the x^m and
product(x_i-1) lower bounds, controlled charts m+r-1 and ell^(deg d); E is
governed by membership bounds, and a degree bound alone does not make a
solver efficient. Examples: A_1/A_n, D(X) for a smooth affine curve,
k_q[Z^N], A_n(H), Laurent–Euler and M_n(A_1), with measured source count
and degree. Applications include free-module bases and flat outputs of
linear time-varying systems, extended to D(X), difference and quantum
settings.

## Active mathematical frontier

The structural core is S1: for every nonzero d, some H,u,v satisfy
1=du+Hdv. Over right Ore domains, prescribed-tail compression gives the full
affine identity, torsion cyclicity and the generic module consequences.
Stafford38's controlled source belongs to a stronger layer. The weighted
localization theorem supplies a noncircular S1 producer; the filtered and
coordinate classes instantiate its actual localization hypotheses.

The constructive Weyl gap now has a written solution through polarized charts
and finite rank tests. For the broader structural classes, a finite chart index
set alone still does not compute active charts, simple quotients, Schur-space
escape witnesses or bounded original-ring sources. Seek a comparable effective
producer, accounting for input tail complexity and whole-presentation costs.
Compare any proposed improvement with the shorter predecessor-plus-AL Weyl
baseline, rather than treating mere computability as the breakthrough.

First settle the finite-Krull candidate: check the primary Stafford
(1976–1983), Robson (1976) and McConnell–Robson stable-structure sources for
the d-independent S1 statement or its two-generation consequence, then
obtain human reading of the categorical and dimension documents. Until then
the special-class producers keep their own status and are not reframed.
The additional Salem (1994) and Bellamy comparisons retain dimension-dependent
bounds. Robson's full pp.153–172 and the original stable-structure texts remain
uninspected; the bounded search settles neither priority nor a counterexample.

In parallel, compare exact fixed-divisor and cyclicity conclusions against
the full crossed-product literature. Jaikin-Zapirain already proves controlled
stable TWO-generation throughout the simple D*Z^N class, and affine corrections
chosen in the original ring for localized targets. Neither two-generation nor
localization-based lifting is a new contribution of this programme. The
precise stronger output and proof comparison remain open.

The intrinsic conjecture beyond finite Krull dimension and the arbitrary
twisted-symbol producer remain open. Ordinary coefficient-point complements are not Ore even
in one quantum pair; the explicit obstruction defeats that localization route,
not quantum geometry. Clearing a division-localized certificate cannot turn
a nonzero coefficient into 1. The established coordinate descent avoids that
invalid inference and constructs original-ring qualitative witnesses.

Identify effective primitives for the actual local tests and source choices. The abstract filtered proof's first
algorithmic gap is computing homogeneous ideal generators with lifts,
representations and bounded decompositions. Later Schur-space and module
operations need separate effective contracts. No generic-source argument may
infer generic membership merely from one good specialization.

## Literature and repository boundaries

Use the [literature workflow](literature/README.md) and
[source ledger](literature/SOURCES.md). The ignored corpus contains 64 PDFs
(61 distinct hashes), including the existing mailuefterl collection. PDF
bytes, extracted text and the local manifest remain ignored. Zotero yielded
no matching local items; no account reconfiguration was performed.

For the constructive layer, Leykin (2004), Hillebrand–Schmale (2001),
Quadrat–Robertz (2007, 2014; Stafford/OreModules), Stafford's 1981
Forster–Swan theory and Coutinho's basic-element papers are already in the
ledger but not yet compared. Compare Leykin's algorithm and primitives first,
before any constructive novelty claim. The inspected Leykin preprint
(arXiv:math/0204303v2, 2002) already constructs finite-length cyclic vectors,
effective escape and polynomial-Weyl two-generator reductions without
computing irreducible submodules. Quadrat–Robertz also supplies explicit
presentation and cancellation transformations. The present algorithm must be
compared by its stronger affine same-divisor output and quantified source
spaces, not by calling these earlier tasks constructive for the first time.
The full 2004 Leykin journal version remains uninspected.

Stafford's finite-length prescribed-tail methods and dimension-one results
are prior inputs. Generic Weyl membership bounds, constructive generation
algorithms and reconstruction methods also exist. Compare the exact strongest
statements before attributing any extension to this programme.

Keep one research repository and one formal repository. Select eventual paper
and Palomar entry boundaries from the actual proved contributions. There is no
publication/Overleaf repository yet. Preserve historical research notes as
evidence; this PLAN remains the only live status authority.

## Handover: paused at Chris's request

Current research is paused; all running worker agents were interrupted for
handover. The written additions in this checkpoint include sharp univariate
sources, the conditional hereditary-base matrix bound, exact diagonal matrix
certificates, the free-anchoring counterexample and the two-sided-dimension
source boundary. They are not additional Lean theorems. The formal repository
retains its separately pinned, checked commutative baseline.

One worker's last, UNREVIEWED lead may improve the matrix bound when the
saturated image L is free. Write P=L direct-sum K, N=im d, C=L/N and
q=floor(n/r). The surplus qr-rank(K)>0 may allow a map L^q->K surjective
on N^q whose projective kernel absorbs the cyclic torsion module C, then
lift to P and reconstruct q corrected terms plus the anchor. The complete
factorization and applicability of free-image hypotheses have not been
audited; do not promote this lead. General nonfree saturation remains open.
Ignored proof/review/oracle packets remain under .lake/research/active/;
reviewed mathematical content is preserved in the linked tracked documents.
Human review, primary-source priority, the general intrinsic/Omega claims,
and the full constructive complexity target remain open.
