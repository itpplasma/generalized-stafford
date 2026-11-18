# Rank concentration and bounded-degree geometric obstructions

Research baseline: 93352494172e9f6034c28a5a68b070acb2e961a9.

## Notation and imported premise

For a unital ring \(R\) and \(d\in R\), let \(w_d(a)\) be the least
integer \(b\) for which matrices over \(R\) satisfy
\[
                         I_a=X(dI_b)Y,                         \tag{1}
\]
or infinity if there is no such factorization.

The premise used below is [Proposition 1 of the amplified-fullness note](lane-W33-F-amplified-fullness.md): if \(R\) is nonzero simple
right Noetherian and \(d\) is two-sided regular, then
\[
                            w_d(a)/a\longrightarrow1.           \tag{2}
\]
Its written generator proof is in
[Sections 3.1–3.2 of the asymptotic-generator proof](source-retaining-compression-2026-11-01.md).
That proof imports the ordinal cyclic dimension-drop lemma, Lemma 4.1
of Jaikin-Zapirain–Lopez-Alvarez, *On the space of Sylvester matrix
rank functions*, [arXiv:2012.15844v1, Lemma 4.1, printed p.17](https://arxiv.org/pdf/2012.15844), applied to the
opposite ring. No novelty or formal-verification claim is made here.

## Uniform rank concentration

**Lemma 1.** Let \(R=\bigcup_iR_i\) be a directed union of unital
subrings, and let \(d\) belong to one of them. Suppose \(R\) is
nonzero simple right Noetherian and \(d\) is two-sided regular.
For every \(\epsilon>0\) there is a stage \(i\) such that, for every
later stage \(j\), every field \(F\), every \(n\ge1\), and every
unital homomorphism \(\phi:R_j\to M_n(F)\),
\[
                 \operatorname{rank}\phi(d)>(1-\epsilon)n.       \tag{3}
\]

*Proof.* The matrix witnesses in (2) give one finite stage controlling
all later representations. It suffices to treat \(0<\epsilon<1\).
Choose \(a,b\ge1\) and a factorization (1) with
\(a/b>1-\epsilon\). All its matrix entries lie in one \(R_i\).
Entrywise application of any later \(\phi\) gives
\(na\le b\operatorname{rank}\phi(d)\), proving (3).
The case \(\epsilon\ge1\) follows by using \(\epsilon=1/2\).
\(\square\)

The stage in (3) works for all representations and matrix sizes at
once. The lemma asserts no existence of such representations and
does not produce a two-term factorization.

## A uniform rank-defect obstruction

**Lemma 2.** Let \(R=\bigcup_iR_i\) be a directed union of unital
subrings with a fixed \(d\) from one stage. Suppose a cofinal family
of stages has unital representations
\(\phi_i:R_i\to M_{n_i}(F_i)\), where \(F_i\) is a field,
\(n_i\ge1\), and
\[
        \operatorname{rank}\phi_i(d)<\theta n_i,
                       \qquad 0<\theta<1                       \tag{4}
\]
for a fixed \(\theta\). Then \(w_d(a)>a/\theta\) for every \(a\ge1\).

*Proof.* Every prospective factorization (1) occurs at a finite
stage. Choose a later stage from the cofinal family. Its image
satisfies
\[
               an_i\le b\operatorname{rank}\phi_i(d)
                         <b\theta n_i,
\]
which gives the claim. If the rank is zero, this inequality shows
directly that no factorization is possible. \(\square\)

By (2), a ring satisfying Lemma 2 cannot be simple right Noetherian
with \(d\) two-sided regular. Every unital subring containing \(d\)
inherits its width lower bounds. Thus, if \(R\) is a domain, no
unital simple right Noetherian subring of \(R\) contains nonzero \(d\).

## Consequence for Chern-class detection

At cofinally many stages suppose there are unital representations
\[
 \phi_i:R_i\longrightarrow
       \operatorname{End}_{\mathcal O_{X_i}}
                           (\mathcal O_{X_i}^{n_i}),             \tag{5}
\]
where \(X_i\) is nonempty and connected, and the image of \(d\)
is a vector subbundle \(W_i\) of constant rank \(n_i-r_i\).
Chern classes are taken in a theory with the Whitney formula and
vanishing above the bundle rank, such as Chow groups on the smooth
varieties used in the baseline examples.

**Proposition 3.** Suppose \(C\ge0\) is fixed and, cofinally,
\[
  r_i>0,\qquad
  c_{e_i}(W_i\oplus W_i)\ne0,\qquad
                 n_i-2r_i<e_i\le Cr_i                         \tag{6}
\]
for integers \(e_i\ge0\). Then
\[
                   w_d(a)>\frac{C+2}{C+1}a
                         \quad(a\ge1).                         \tag{7}
\]
Consequently this cannot occur for a simple right Noetherian \(R\)
with regular \(d\).

*Proof.* The inequalities in (6) give \(n_i<(C+2)r_i\), and hence
\[
                n_i-r_i<\frac{C+1}{C+2}n_i.
\]
Evaluate (5) at any point of \(X_i\), obtaining a representation over
its residue field. Lemma 2 with \(\theta=(C+1)/(C+2)\) proves (7).
This also covers rank zero without division by \(n_i-r_i\).

To identify the geometric meaning of (6), a two-term factorization
would split \(\mathcal O^{n_i}\) off \(W_i\oplus W_i\).
If \(n_i-2r_i<0\), its rank already makes this impossible.
Otherwise the complement has rank \(n_i-2r_i\) and Chern class
\(c(W_i\oplus W_i)\); the nonzero \(e_i\)-th Chern class in (6)
contradicts vanishing above the complement's rank. \(\square\)

**Corollary 4.** In a simple right Noetherian \(R\) with regular
\(d\), a cofinal family of detections of the form
\(c_{e_i}(W_i\oplus W_i)\ne0\), \(e_i>n_i-2r_i\), \(r_i>0\)
must satisfy
\[
                     r_i/n_i\longrightarrow0,
               \qquad e_i/r_i\longrightarrow+\infty             \tag{8}
\]
along the family of detection stages.

*Proof.* Lemma 1 applied at residue fields gives the first limit,
uniformly after a finite stage. The detection inequality gives
\(e_i/r_i>n_i/r_i-2\), proving the second. \(\square\)

## Application to the current construction

The [baseline simple Ore construction](lane-W37-D-simple-ore-domain.md)
uses independent rank-one complementary line bundles on products
of rank-two projector varieties. There \(n_i=2N_i\), \(r_i=q_i\),
and every Chern class of \(W_i\oplus W_i\) above degree \(q_i\)
vanishes. Thus any detection by this construction obeys \(e_i\le r_i\).

Any modification preserving this bounded-degree detection at
arbitrarily late stages and excluding width two forces
\(w_d(a)>3a/2\) by Proposition 3 with \(C=1\). This obstruction
persists regardless of how simplicity is enforced or whether the
explicit ascending chain involving the new variables is removed.
The particular baseline construction has the stronger bound
\((16a+7)/9\).

More generally, take products of rank-one projector varieties, their
complementary hyperplane bundles and trivial summands, with block
dimensions at most \(m\). Their detecting degree is at most
\((m-1)r_i\): each rank defect contributes a projector factor whose
Chow ring vanishes above degree \(m_j-1\le m-1\).
If their rank/Chern detections exclude width two at arbitrarily
late stages, Proposition 3 forces \(w_d(a)>(m+1)a/m\).
This conclusion is restricted to that geometric detection mechanism;
it does not exclude an unrelated width-three obstruction in the
same ambient algebra.

For comparison, the coordinate representations in the separate
[variable-degree ultraproduct construction](lane-W33-P-polynomial-fullness.md) have \(r_i=1\),
\(n_i\to\infty\), and a nonzero detecting Chern class in degree
\(n_i-1\). They escape every fixed \(C\) in (6); this is a comparison of
rank and degree, not a directed-union presentation of that ultraproduct.
Its widths \(w_d(a)=a+2\) have slope one. It remains nonsimple
and non-Noetherian.

The unresolved construction problem is to enforce simplicity and
right Noetherianity while retaining a variable-degree obstruction
with (8). Merely changing copy numbers, or removing the displayed
ascending chain while preserving bounded-size projector detection,
cannot do this.


## Verification scope

An independent proof audit passed the frozen candidate with SHA-256
`b817aceae6e20900b8e205c91820b3840d60d91d81e1fb7b63397ef8ef7d21de`.
This revision makes unitality and the projector-block scope explicit, as
requested by the audit. The primary ordinal dimension-drop source was
checked on the opposite ring. The exact arithmetic control is in
`research/lane_W38_check.py`. These are written method obstructions; no
unrestricted theorem, admissible counterexample, formalization or novelty
claim follows.
