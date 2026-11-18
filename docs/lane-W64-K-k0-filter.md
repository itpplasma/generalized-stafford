# A K₀ filter for counterexamples and a stable-deviation bound

Task W64-K. Mode: DISCOVER. Source: one expert-literature model pass over
`PLAN.md`, the idea ledger and the W63 notes, checked by the controller as
marked below. No literature claim from that pass is used here.

Notation. \(R\) is nonzero, simple and right Noetherian. Modules are right
modules. \(\mu(M)\) is the least number of generators of a finitely
generated \(M\), and \(\rho(M)\) its reduced rank normalized by
\(\rho(R)=1\). \(K_0(R)\) is the Grothendieck group of finitely generated
projective modules.

## 1. Necessary conditions on \(K_0\)

**Lemma 1.** Let \(P\) be a finitely generated projective right \(R\)-module.

1. If \(\mu(P)\le m\), then \(P\oplus Q\cong R^m\) for a finitely generated
   projective \(Q\).
2. Under G1, every projective right ideal \(P\) satisfies
   \(P\oplus Q\cong R^2\) for some projective \(Q\).
3. Under G2, every \(P\) is a summand of \(R^{\lceil\rho(P)\rceil+1}\).

*Proof.* (1) A surjection \(R^m\to P\) splits because \(P\) is projective.
Its kernel \(Q\) is a summand of \(R^m\), hence finitely generated
projective. (2) is (1) with \(m=2\). (3) is (1) with the bound
\(\mu(P)\le\lceil\rho(P)\rceil+1\) of UM-7, which holds under G2. ∎

**Corollary 2.** A simple right Noetherian ring with a projective right
ideal \(P\) such that \(2[R]-[P]\) is not the class of a projective module
refutes G1, hence G2 and G3.

Controller check (CC): the proof uses only splitting and UM-7.

**Scope.** Every ring covered by G0 or a positive class satisfies G1, so
the filter can detect a counterexample only in cell E1 (finite centre) or
cell E2 (infinite dimension). Lattice crossed products over commutative
Noetherian rings are positive classes (PR-139) and are controls.

**Target class and first hard step.** Differential-type simple rings over
an infinite-dimensional regular coefficient ring with \(K_0\ne\mathbb Z\),
for example a Nagata-type localization of \(\bigotimes_m\mathcal O(X_m)\)
with \(X_m\) smooth affine of dimension \(m\) carrying a line bundle that
needs \(m+1\) generators. The first hard step is a proof that
\(2[R]-[P]\) is not a projective class. The
[positive-multiple theorem](lane-RC3-K-projective-positive-multiples.md)
shows that all sufficiently large positive multiples of this class are
projective. Moreover every real-valued additive invariant nonnegative on
projectives is a nonnegative multiple of \(\rho\), so such an invariant
cannot detect this failure. A proof must retain the positivity obstruction
before taking large multiples, or use a nonadditive invariant. A candidate
that is finite-dimensional block by block probably
falls under PR-101, so the candidate must have unbounded dimension along a
single direction.

## 2. A bound by the deviation of \(\varphi\)-stable submodules

Setting of DI-26: after one merge, the residual quotient is
\(\operatorname{coker}(1+\lambda\varphi)\) on a finitely generated module
\(X\), where \(\varphi\) is an injective \(R\)-endomorphism of \(X\) and
\(\lambda\) a central scalar. Let \(X\) be a module over \(R[y]\) with \(y\)
acting as \(\varphi\), and let \(\operatorname{dev}_\varphi(X)\) be the
Krull dimension of \(X\) over \(R[y]\), the deviation of the lattice of
\(\varphi\)-stable submodules.

**Lemma 3.** If \(\lambda\ne0\) and \(1+\lambda\varphi\)
is injective, its cokernel is either zero or satisfies
\[
  \operatorname{Kdim}_R\operatorname{coker}(1+\lambda\varphi)+1
     \le\operatorname{dev}_\varphi(X).                                 \tag{1}
\]
Here \(+1\) is ordinal successor; no predecessor of a limit ordinal is
used. In particular, a finite bound \(\operatorname{dev}_\varphi(X)\le e\)
forces the cokernel to have dimension strictly less than \(e\).

*Proof.* Put \(c=-\lambda^{-1}\) and \(Y=X/(y-c)X\).
1. \(y\) acts on \(Y\) as the scalar \(c\), so \(R\)- and
   \(R[y]\)-submodules of \(Y\) coincide and
   \(\operatorname{Kdim}_RY=\operatorname{Kdim}_{R[y]}Y\).
2. \(y-c\) is injective, so \((y-c)^iX/(y-c)^{i+1}X\cong Y\) for every
   \(i\). If \(Y\ne0\), the strictly descending chain
   \(X\supset(y-c)X\supset(y-c)^2X\supset\cdots\) has factors of
   dimension \(\operatorname{Kdim}_{R[y]}Y\), so
   \(\operatorname{Kdim}_{R[y]}Y+1\le\operatorname{Kdim}_{R[y]}X\).
3. \(\operatorname{coker}(1+\lambda\varphi)=Y\). ∎

The \(\varphi\)-stable submodules form a sublattice of the \(R\)-submodules,
so \(\operatorname{dev}_\varphi(X)\le\operatorname{Kdim}_RX\). A bound on
this smaller lattice can therefore supply a sufficient condition for the
residual decrease in DI-27. No comparison with the algebraic-endomorphism
condition, or sharpness assertion for DI-29, is needed for the lemma.

**Open closing lemma for E2.** At an \(\omega\)-critical \(R/I\) in a simple
right Noetherian ring with infinite centre, every source \(f\) of residual
\(e\ge0\) admits a good second source \(g\) with
\(\operatorname{dev}_{\varphi_g}(X_g^{>e})\le e\).

A failure of this proposed closing lemma would say that every good
\(g\) has \(\operatorname{dev}_{\varphi_g}(X_g^{>e})>e\).
Extracting from such a failure a single torsion-free \(k[y]\)-family with
fibres of dimension exactly \(e\) requires a separate argument; it is not
a consequence of Lemma 3. Changing \(g\) changes \(X_g\) and
\(\varphi_g\) together, as in DI-12.

## 3. Routes for E1 discarded at a first check

| Route | Reason it gives nothing |
| --- | --- |
| Witt-vector lift of a finite-centre crossed product to characteristic zero | Generation of \(R/dR\) is decided modulo \(p\), where a pencil parameter enters only through its residue in \(\mathbb F_q\) |
| Pencils over \(\mathbb F_q[d]\) or \(\mathbb F_q+dR\) | Left multiplication by \(p(d)\) acts on \(R/dR\) as the scalar \(p(0)\) |
| \(\mathbb F_{q^n}\) inside \(M_n(R)\) | The centralizer is \(R\otimes\mathbb F_{q^n}\) with tails of rank \(n\): the rank-room cell UM-13 and the descent equivalence CF-30 |
| Counting over windows | At a 1-critical module the count is the average number of maximal submodules containing \(ntR\), which is SJ-18 |

## Cycle record

```text
TASK / MODE / RESULT: W64-K / DISCOVER / two new tools, no terminal change
CLAIM AND SCOPE: Lemma 1 and Corollary 2 for every simple right Noetherian ring; Lemma 3 in the DI-26 setting; the filter applies only in cells E1 and E2
EVIDENCE: proofs above; Lemma 1 controller-checked, Lemma 3 self-audit only
FIRST GAP: a positive-rank class 2[R]-[P] outside the projective cone despite eventual positivity of its multiples (Section 1); the closing lemma for E2 (Section 2)
SURVIVING CONDITIONAL SUFFIX: Corollary 2 refutes G1 from any ring with the K_0 property
NON-CLAIMS: no counterexample, no new positive class; Section 3 records first-check discards, not proofs
LEDGER: UM-15, DI-91, DI-92, CF-56
NEXT DISTINCT ACTION: FALSIFY lane W64-K0 on the target class; DISCOVER lane W64-V on the closing lemma
```
