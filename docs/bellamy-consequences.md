# Module consequences for differential operators and simple quantizations

**Proposition.** Each of the following algebras has the module properties stated below, on both the right and the left.

1. The ring \(R=D_k(A)\) of \(k\)-linear differential operators on a smooth integral finitely generated \(k\)-algebra \(A\), where \(k\) has characteristic zero.
2. A simple filtered complex algebra \(R=U\) quantizing an irreducible conic affine symplectic singularity \(X\), with an isomorphism of its actual associated graded algebra \(\operatorname{gr}_F U\cong\mathbb C[X]\). Here the filtration is exhaustive, increasing, nonnegative, unital and multiplicative. An isomorphism of graded Poisson algebras, as in the usual definition of quantization, supplies the required algebra isomorphism.

More generally, the assertions about finitely generated modules hold for a domain \(R\) satisfying both Ore conditions and the following identity for \(R\) and \(R^{\mathrm{op}}\):

$$
\tag{S1}
\text{for each }d\ne0\text{ there exist }H,u,v\in R
\text{ with }1=du+Hdv.
$$

The right Ore condition means that any two nonzero elements have a nonzero common right multiple; the left condition is its reversed-product version. Let \(Q\) be the resulting division ring of fractions. All modules in the following list are right modules, and “finite” means finitely generated. Write \(r=\dim_Q(M\otimes_R Q)\) for the Ore rank of a finite module \(M\), and \(\mu_R(M)\) for its minimum number of generators. A module is torsion if each of its elements has a nonzero right annihilator.

(a) Every finite torsion module is cyclic. If \(I\) is a finite right ideal and \(0\ne a\in I\), then \(I=aR+bR\) for some \(b\in I\). In either geometric example every right ideal is finite and hence at most two-generated. Every left ideal is likewise at most two-generated.

(b) Every finite module satisfies \(r\le\mu_R(M)\le r+1\). Moreover, \(\mu_R(M)=r\) if and only if \(M\cong R^r\). Thus each finite nonfree module requires exactly \(r+1\) generators, including nonzero torsion modules when \(r=0\).

(c) The ring has right stable range at most two. More precisely, for \(a,b,c\in R\) and arbitrary nonzero \(t_1,t_2\in R\), there exist \(f,g\in R\) such that

$$
aR+bR+cR=(a+cft_1)R+(b+cgt_2)R.
$$

(d) If \(M\) is finite of rank \(r\ge1\), then \(M\cong R^{r-1}\oplus M_1\), where \(M_1\) is finite of rank one. If \(M\) is torsion-free, \(M_1\) can be taken to be a nonzero right ideal \(I\). If \(M\) is projective, this ideal \(I\) is projective.

(e) A stably free module of rank at least two is free: if \(M\oplus R^m\cong R^n\) and \(n-m\ge2\), then \(M\cong R^{n-m}\).

(f) If \(M\) is finite of rank at least two, \(P\) is finite projective, and \(M\oplus P\cong N\oplus P\), then \(M\cong N\). This includes cancellation for projective \(M\) of rank at least two; projectivity of \(M\) is not required. The module \(N\) is automatically finite.

**Hypothesis checks.** For (1), use the differential-order filtration. Its degree-zero part is \(A\); its actual associated graded algebra is

$$
\operatorname{gr}D_k(A)\cong
\operatorname{Sym}_A\operatorname{Der}_k(A).
$$

For \(n=\dim A>0\), smoothness makes the derivation module finite projective of rank \(n\). The symbol isomorphism follows from differential-operator normal forms on an étale-coordinate cover, with localization detecting the global isomorphism. The symmetric algebra is a commutative finite-type \(k\)-algebra of dimension \(2n\). It is a domain: its homogeneous pieces are \(A\)-torsion-free and it embeds after localization into a polynomial algebra over \(\operatorname{Frac}(A)\). Simplicity of \(D_k(A)\) follows independently by the order-lowering commutator argument in [the differential-operator application](../docs/applications.md#1-smooth-differential-operators-including-constants). These structural inputs are also supplied by Bavula, [Theorems 3.4 and 3.7](https://arxiv.org/html/math/0504475v2#S3), over arbitrary characteristic-zero fields. If \(n=0\), affineness and integrality make \(A\) a finite separable field extension of \(k\); then \(D_k(A)=A\), with its filtration concentrated in degree zero. The identity holds using \(u=d^{-1}\), \(H=v=0\); ideals are principal and the module statements reduce to vector-space statements. This field case does not assert \(D_k(k(x))=k(x)\).

For (2), irreducibility and affineness make \(\mathbb C[X]\) a commutative Noetherian domain of finite Krull dimension. Simplicity of \(U\) is assumed. These are precisely the remaining hypotheses of the [common filtered theorem, Theorem 1](../docs/proof.md#1-proof-of-the-affine-identity), which applies to both algebras in (1)–(2) and to their opposites. Consequently they are bilateral Noetherian Ore domains, and, for all \(d,a\ne0\) and all \(B\), they satisfy

$$
1=du+(B+Ha)dv.
$$

Taking \(a=1,B=0\) gives (S1). Reversing products gives the distinct left-handed certificate \(1=u'd+v'd(B+aH')\); no anti-isomorphism between \(U\) and \(U^{\mathrm{op}}\) is needed. Finite-dimensional filtration pieces and \(F_0U=\mathbb C\) are unnecessary for the filtered theorem. The symplectic structure supplies the named application, but no extra symplectic input is needed in this hypothesis check. If \(X\) is a point, its graded coordinate ring is \(\mathbb C\) in degree zero, so \(U=\mathbb C\), and the same division-ring argument applies.

**Derivation of the consequences.** The common algebraic input is [prescribed-tail torsion compression, Lemma 2](../docs/proof.md#2-the-elementary-module-mechanism): for torsion elements \(x,y\) and \(t\ne0\), some \(H\) satisfies \(xR+yR=(x+yHt)R\). Iterating gives (a)'s cyclicity. The quotient \(I/aR\) is finite torsion by right Ore, so lifting its cyclic generator gives the stated ideal generators. Alternatively, any nonzero finite right ideal has Ore rank one: its localization is a nonzero right ideal of \(Q\), hence \(Q\); then (b) gives the two-generator bound.

For (b), select lifts \(x_1,\ldots,x_r\) of a basis of \(M\otimes_R Q\) from a finite generating family. The quotient by their span is finite torsion, hence one further lift generates it. Conversely, \(r\) generators induce a surjection \(R^r\to M\) whose localization is an isomorphism. Any relation therefore has all coefficients zero in \(Q\), hence in \(R\), so the map is an isomorphism. This is [the retained-generator argument](../docs/rank-consequences.md#1-localization-facts-and-retained-generators).

The prescribed-tail triple reduction proves (c); unimodular-row completion proves (e), using right Ore and (S1) alone ([rank consequences, Sections 2–3](../docs/rank-consequences.md#2-prescribed-tail-triple-reduction-proved-from-torsion-compression)). For (d), bilateral Ore clears left denominators of rational coordinate functionals. Their integral diagonal values and (S1) yield a unimodular element whenever the rank is at least two, which splits off a copy of \(R\). Repeat to rank one; for a torsion-free remainder, clearing left denominators embeds it in \(R\). Finite projectives are summands of finite free modules and hence torsion-free, and projectivity is inherited by direct summands ([Sections 4–5](../docs/rank-consequences.md#4-integral-diagonal-functionals)). For (f), (S1) for \(R^{\mathrm{op}}\) supplies the left-coefficient correction making a unimodular element of \(M\oplus R\) unimodular inside \(M\). Explicit shears then cancel \(R\); adding a projective complement to \(P\) reduces cancellation of \(P\) to cancellation of a finite free module ([Sections 6–7](../docs/rank-consequences.md#6-opposite-prescribed-tails-and-unimodular-correction)). Applying the same arguments to \(R^{\mathrm{op}}\) proves the left-module assertions.

**Relation to the literature.** [Bellamy, *Module structure of Weyl algebras*, J. London Math. Soc. 113 (2026), e70373](https://doi.org/10.1112/jlms.70373), Section 6, identifies Björk's Problem 2.10 with the two-generator question for \(D(X)\). The implication above gives that bound at the stated smooth integral affine characteristic-zero scope. [Coutinho–Holland (1988)](https://doi.org/10.1112/plms/s3-57.3.417) already prove three-generation and freeness of stably free modules of rank at least three. Bellamy's Section 3 attributes Weyl triple reduction, splitting, cancellation and rank-plus-one bounds to Stafford (1978), Theorems 3.1, 3.3, 3.6 and 3.9; the two-generator torsion bound is Theorem 3.7. Bellamy states torsion cyclicity as his Conjecture 3.4 and describes Stafford's Conjecture 3.8 as a slightly stronger formulation. The second example supplies the module conclusions asked for after Bellamy's Conjecture 7.5, conditional on simplicity. The Stafford and Björk attributions here follow Bellamy's account; no historical priority is claimed.

The proposition does not establish canonical simplicity, characteristic-support, simple-module dimension, extension-group or automorphism-groupoid conclusions. It also does not assert rank-one cancellation or freeness of every projective module.

## Source-to-conclusion map

The common filtered theorem supplies (S1) and both Ore conditions after the structural hypotheses have been checked. The finite-module consequences use only the hypotheses in the following table. Noetherianity additionally extends the finite-ideal assertion to every ideal; applying each result to the opposite ring gives its left-module version.

| Hypotheses | Consequence | Source |
| --- | --- | --- |
| \(A\) smooth integral affine over a characteristic-zero field | Actual order symbols \(\operatorname{Sym}_A\operatorname{Der}_k A\), a commutative Noetherian domain of finite dimension; simplicity of \(D_k(A)\) | [Differential-operator application, §1](../docs/applications.md#1-smooth-differential-operators-including-constants); [Bavula, Theorems 3.4 and 3.7](https://arxiv.org/html/math/0504475v2#S3); finite-type dimension-zero case above |
| \(U\) simple, with the stated filtration and actual \(\operatorname{gr}U=\mathbb C[X]\), \(X\) irreducible affine | Commutative Noetherian domain symbols of finite dimension | Quantization hypothesis check above |
| Either geometric hypothesis check | Bilateral Noetherian Ore domain; affine identity and (S1) on both sides | [Common filtered theorem, Theorem 1 and §1](../docs/proof.md#1-proof-of-the-affine-identity) |
| Right Ore and (S1) for \(R\) | Finite torsion modules cyclic; finite right ideals \(I=aR+bR\) for prescribed \(0\ne a\in I\) | [Torsion compression, Lemma 2 and Corollary 3](../docs/proof.md#2-the-elementary-module-mechanism) |
| Previous row and right Noetherianity | Every right ideal at most two-generated | [Corollary 3](../docs/proof.md#2-the-elementary-module-mechanism) |
| Right Ore and (S1) for \(R\) | \(r\le\mu_R(M)\le r+1\) for finite \(M\); equality with \(r\) exactly when \(M\) is free | [Rank consequences, §1](../docs/rank-consequences.md#1-localization-facts-and-retained-generators) |
| Right Ore and (S1) for \(R\) | Prescribed-tail triple reduction; right stable range at most two; stably free modules of rank at least two free | [Rank consequences, §§2–3](../docs/rank-consequences.md#2-prescribed-tail-triple-reduction-proved-from-torsion-compression) |
| Bilateral Ore and (S1) for \(R\) | Finite rank-\(r\) modules, \(r\ge1\), split as \(R^{r-1}\oplus M_1\); \(M_1\) is an ideal if the module is torsion-free, and a projective ideal if it is projective | [Integral functionals and splitting, §§4–5](../docs/rank-consequences.md#4-integral-diagonal-functionals) |
| Bilateral Ore and (S1) for \(R^{\mathrm{op}}\) | Cancel finite projective summands from finite modules of rank at least two | [Opposite correction and cancellation, §§6–7](../docs/rank-consequences.md#6-opposite-prescribed-tails-and-unimodular-correction) |
