# Proof ledger: one-generated torsion versus two-generated ideals

1 November 2026. This is a status/implication ledger, not a new producer, an unrestricted theorem, a formal build, or a priority claim. The sole live research status remains [PLAN.md](../PLAN.md). It reconciles [generator-boundary-status](generator-boundary-status-2026-11-01.md), [compact corollaries](compact-corollaries-2026-10-31.md), [prime affine generation](prime-affine-generation.md), and the 1978/2026 primary-source comparison.

## 1. Definitions, historical result, and the quantifier trap

Write mu_R(M) for the least number of right-module generators. The word "one-generated" has two different referents that must never be conflated:

* A **finitely generated Goldie-torsion module** C has C tensor_R Q=0. **Cyclic** means C=cR, i.e. mu_R(C)=1 if C!=0.
* A **right ideal** I is a submodule of R_R. **Principal** means I=iR, i.e. mu_R(I)=1. This is NOT implied by cyclicity of torsion modules. Nonzero ideals in a simple right Ore domain have rank one, not rank zero.
* The exact **same-divisor** identity 1=dU+HdV for every nonzero d in a domain (every two-sided regular d in a Goldie ring) is a statement about choosing a source H, not a claim that dR or every right ideal is principal.
* The **prescribed-affine** strengthening 1=dU+(B+Ha)dV allows every B and every nonzero a (which may be singular), with H chosen after d,a,B. A theorem for one chosen d does not imply all-module cyclicity; the identity must hold for every needed regular anchor.

**Stafford 1978, Weyl A_n(k), char(k)=0:** Theorem 3.1 establishes a **relative three-to-two reduction**: for I=aR+bR+cR and prescribed nonzero d_1,d_2, there exist f,g with I=(a+cfd_1)R+(b+cgd_2)R. Hence each ideal is at most two-generated, but this relative statement is stronger than the bare count. Theorem 3.7 establishes at most two generators for each finitely generated torsion module. The stronger Conjecture 3.8 asks for A_n=dA_n+FdA_n for each nonzero d. Bellamy's 2026 survey distinguishes the two-generator theorems, the cyclic torsion conjecture, and its slightly stronger same-divisor formulation. Source: https://doi.org/10.1112/jlms/s2-18.3.429 ; https://doi.org/10.1112/jlms.70373 . None of the 1978 proofs is to be re-labelled as a proof of Conjecture 3.8. Conversely, our abstract one-source theorem implies the generator-count conclusion, but should not without a separate deduction be advertised as reproducing every two-tail relative constraint in historical Theorem 3.1.

## 2. Precisely what has a written producer

| Producer | EXTRA hypotheses | What has been proved at written level | Verification |
| --- | --- | --- | --- |
| Abstract fixed-anchor direct descent | R simple right Noetherian, infinite central field, d two-sided regular, finite integer right Kdim(R/dR) | For this d and every a!=0, B, actual H,U,V: 1=dU+(B+Ha)dV | Complete written proof, scoped model audits; not identical to formally checked generalized endpoint |
| Intrinsic prime version | Prime right Noetherian, infinite centre, finite intrinsic dimension of principal quotient, stated section-category hypotheses | Nonzero ordinary two-sided ideal in dR+(B+Ha)dR; in a simple ring yields equality | Written, scoped review |
| Filtered core + adapters | Infinite central field; simple filtered ring with commutative Noetherian domain symbols of finite dimension (or separately proved centrally finite-symbol extension) | All-anchor affine identity; Weyl, supported smooth D(X), symplectic and simple PBW examples | Filtered domain-symbol and selected deviation cases have formal counterparts; broader adapters do not thereby become formal |
| Faithful field crossed products | Faithful coefficient field action, twisted field-crossed-product hypotheses, amenable grading group (automatic for right Noetherian crossed products under checked strong-rank theorem) | All-anchor affine identity, even finite centre and singular nonzero tail | Written proof and finite exact tests; no new Lean endpoint |
| Semilocal principal quotient | For a particular regular d, (R/dR)/rad(R/dR) is finite semisimple | All offsets and nonzero tails at this anchor; common correction for finite input lists | Written field-free Amitsur source lemma |
| Finite-stage transfer | Every finite datum belongs to eligible stages, regularity reflects | Scalar certificates for the ring; module/ideal consequences require separate Ore and finite-generation hypotheses | Written proof |
| Arbitrary-centre finite-integer dimension | Simple right Noetherian, Kdim(R)=n<omega | n correction slots give 1=dU+sum_(i=1)^n (B_i+H_i a_i)dV_i; this is NOT two terms for n>1 | Written finite-width proof |
| **Unrestricted simple right Noetherian** | No central-field or finite-dimension assumption | **NOT proved or disproved**: requires cyclic-critical prescribed source I+HtR=R for every admissible critical R/I | Exact conditional equivalence only |

When a **single** d has the fixed-anchor property, it says nothing about generators of a torsion module whose annihilators require different regular denominators. To invoke the consequences below, one needs the all-anchor property (or another producer explicitly supplying universal torsion compression).

## 3. The short algebraic bridge S1 -> cyclic torsion (domain case)

Assume R is a right Ore **domain** and S1 holds for **every nonzero** e:

    1=eU+HeV.

For torsion x,y in a right module and prescribed t!=0, choose b!=0 annihilating both x and yt (right Ore). Since R is a domain, e=tb!=0. S1 gives 1=tbu+Htbv. Set z=x+yHt. The ordered identities are

    zbv = yHtbv = y(1-tbu) = y,       x=z-yHt.

Hence xR+yR=zR, with z in x+Mt. Finite iteration proves:

    for every nonzero finite torsion C, mu_R(C)=1,
    and for every x in C and every t!=0, C=(x+ht)R for some h in C.

This uses the all-anchor S1 hypothesis, and does NOT follow from Noetherianity or simplicity alone. The stronger affine identity implies S1 by setting B=0,a=1. Conversely the full affine identity is equivalent to S1 for a right Ore domain via the same module mechanism. The general simple-Goldie case uses the independently written singular-tail scalar-compression theorem.

## 4. Why right ideals still need two generators

In a right Ore domain, fix any nonzero a in a finitely generated right ideal I. The quotient I/aR is Goldie-torsion: for each x in I, right Ore gives xr=as!=0 with r!=0. It is finitely generated, so Section 3 makes it cyclic. Lifting its generator b gives

    I = aR+bR.

Thus mu_R(I)<=2; one can *prescribe the first nonzero generator*. A nonzero ideal has Ore rank one, not torsion rank zero. Nothing in the proof says I=aR.

Sharp control: in A_1(k), [p,x]=1, the ideal

    I=x^2 R+(xp-1)R

is nonprincipal and isomorphic to a stably free rank-one module (the exact proof is [sharp rank-one boundary](sharp-rank-one-boundary-2026-10-31.md)). Even in a ring where finite torsion modules are cyclic, **two generators for ideals are genuinely necessary**.

For simple Noetherian rings with zero divisors, a right ideal may have no regular element. Do NOT apply the domain argument at an arbitrary nonzero a. Under the all-anchor singular-tail theorem, the separately proved [prime affine generation](prime-affine-generation.md) gives the appropriate normalized Goldie rank result.

## 5. Stronger consequences, exact hypotheses

**Right Ore domain with all-anchor S1 (one-sided):**

1. Every nonzero finitely generated torsion module has exactly one generator, with an arbitrary prescribed affine coset x+Ct for t!=0.
2. Every finitely generated nonzero right ideal is at most two-generated, retaining any prescribed nonzero first generator; if R is right Noetherian, this is all right ideals.
3. For a finitely generated right module M of Ore rank r, r <= mu_R(M) <= r+1. Moreover mu_R(M)=r iff M is free of rank r. A nonfree finite rank-r module therefore needs exactly r+1 generators.
4. Every finitely presented rank-r M has an exact presentation R^2 -> R^(r+1) -> M ->0 (the first map need not be injective); if R is right Noetherian, all finite modules are finitely presented.
5. Right stable-range/two-row reduction, freeness of stably free modules of rank >=2, and surjectivity GL_2(R)->K1(R) follow from right S1 (not injectivity of a K1 presentation).

**Extra LEFT Ore and/or opposite-side S1, not a consequence of only the right-hand identity:**

6. Under bilateral Ore, positive-rank finite modules split as R^(r-1) direct_sum N_1 with rank(N_1)=1; finite projectives have a rank-one projective-ideal remainder represented by a 2-by-2 idempotent.
7. With opposite S1 as well, cancellation and stable K0 classification for projectives of rank >=2 follow. Rank-one cancellation is false in general; stably free modules of rank >=2 are already free under the right-hand S1 hypothesis in item 5.

**Simple Goldie rings with possible zero divisors, assuming the applicable all-anchor prime affine-generation producer:**

Let Q=M_s(D), and rho(M)=length_Q(M tensor_R Q)/s, possibly fractional. The supported quantitative estimate is

    ceil(rho(M)) <= mu_R(M) <= floor(rho(M))+1.

For noninteger rho this fixes mu_R(M)=ceil(rho(M)); when rho=r is an integer >=1 it leaves r or r+1 (r precisely for free R^r). For nonzero torsion rho=0 and mu=1. Every nonzero right ideal has 0<rho(I)<=1: if rho(I)<1 it is principal, while an ideal of full normalized rank 1 requires at most two generators. This is the correct non-domain version, not an unqualified integer-rank statement.

**Extra geometric/family hypotheses:** supported global D(X), simple filtered symplectic quantizations and TDO/line-bundle adapters yield analogous right/left generation, differential-operator presentations, projective comparison and some K-theoretic conclusions, each under its stated simplicity, filtration, characteristic, left/right, and projectivity assumptions. The separate coefficient/Azumaya and marked-width theorems use their own fibre-rank hypotheses, not an unrestricted simple-Noetherian theorem.

## 6. Formal, novelty and still-open gates

* Historical Weyl two-generated ideals, stable range and projective cancellation are classical and must be attributed to Stafford/related authors. The Weyl torsion **cyclicity** and fixed-divisor identities are the conjectural stronger 1978 targets; the independent Stafford38-formal repo reports a Lean proof with a distinct human semantic-review gate.
* Generalized-stafford-formal currently has narrower filtered/finite-deviation endpoints. None of the arbitrary-centre, non-domain written generalizations or characteristic-free crossed-product statements is thereby Lean verified.
* The universal critical-source test remains open: if R simple right Noetherian, I contains a regular element, R/I is critical, and t!=0, prove (or refute by a real counterexample) that I+HtR=R for some H. The finite-critical-factor theorem makes this equivalent to unrestricted affine same-divisor compression.
* Finite-dimensional field-free width N+1 is NOT the one-source theorem. Failure of a fixed central or idealizer activation direction is NOT a counterexample to the original target. No publication/priority or expert-review completion is claimed.

Primary/context: [Stafford 1978](https://doi.org/10.1112/jlms/s2-18.3.429), [Bellamy 2026](https://doi.org/10.1112/jlms.70373), [Caro--Levcovitz 2010](https://arxiv.org/abs/1005.4427), [Stafford38 formal](https://github.com/itpplasma/stafford38-formal), [Generalized formal](https://github.com/itpplasma/generalized-stafford-formal).
