# Generation over Weyl algebras with Azumaya coefficients

For Weyl algebras with Azumaya coefficients over any Noetherian rational
base, closed fibres determine the number of generators after full right
Ore localization. Integrally, one additional generator suffices when the
selected principal quotients have finite integer right Krull dimension;
finite Krull dimension of the base suffices. These are consequences of the
[graded Azumaya theorem](graded-azumaya-generation.md#1-hypotheses-and-conclusions).

## 1. Statement and inputs

Let \(C\) be a nonzero commutative Noetherian \(\mathbb Q\)-algebra,
\(B\) an Azumaya \(C\)-algebra of constant degree \(s\geq1\), and
\(R=A_n(B)\), with \(n\geq1\). Thus \(B\) is finite projective of
rank \(s^2\); the generators \(x_i,y_i\) commute with \(B\) and satisfy
\([y_i,x_j]=\delta_{ij}\), with all other generator commutators zero.
Here \([a,b]=ab-ba\) and \(\delta_{ij}\) is one for \(i=j\), zero
otherwise. All modules are right modules, finite means finitely generated,
matrices act on columns by left multiplication, and products retain their
written order. Integral matrices have entries in \(R\).

Give \(X=\operatorname{MaxSpec}C\) its subspace Zariski topology. For
\(\mathfrak m\in X\), put \(k_{\mathfrak m}=C/\mathfrak m\) and write
\[
 B/\mathfrak mB=M_{g_{\mathfrak m}}(\Delta_{\mathfrak m}),\qquad
 \dim_{k_{\mathfrak m}}\Delta_{\mathfrak m}=e_{\mathfrak m}^2,
 \qquad e_{\mathfrak m}g_{\mathfrak m}=s.
\]
Here \(\Delta_{\mathfrak m}\) is central division and \(e_{\mathfrak m}\)
is its Schur degree. Let \(D_{\mathfrak m}\) be the classical right
quotient division ring of \(A_n(\Delta_{\mathfrak m})\), and put
\(F_{\mathfrak m}=R/\mathfrak mR\),
\(Q_{\mathfrak m}=M_{g_{\mathfrak m}}(D_{\mathfrak m})\).
Write \(\phi_{\mathfrak m}:R\to F_{\mathfrak m}\hookrightarrow Q_{\mathfrak m}\), and set
\[
 U=\{u\in R:\phi_{\mathfrak m}(u)\text{ is invertible for every }\mathfrak m\}.
\]
Regular means that multiplication on either side is injective; full means
that the generated two-sided ideal is \(R\). Write \(\mu_E(V)\) for
the least number of generators of a finite right \(E\)-module, with
\(\mu_E(0)=0\). Length is ordinary composition length, so
\(\operatorname{length}_{Q_{\mathfrak m}}Q_{\mathfrak m}=g_{\mathfrak m}\).

**Corollary.** The set \(U\) is multiplicative, regular, full and right
Ore. For \(T=RU^{-1}\), the maps extend to surjections
\(T\to Q_{\mathfrak m}\) with kernels \(\mathfrak mT\), and every
simple right \(T\)-module factors through one of them. Every finite
right \(T\)-module \(N\) satisfies
\[
 \mu_T(N)=\max_{\mathfrak m}\left\lceil
 \frac{\operatorname{length}_{Q_{\mathfrak m}}(N\otimes_T Q_{\mathfrak m})}
 {g_{\mathfrak m}}\right\rceil. \tag{1}
\]
No dimension hypothesis is needed for these conclusions.

For the integral conclusions assume additionally
\[
 \operatorname{Kdim}_R(R/uR)\text{ is a finite integer whenever }
 u\in U\text{ and }R/uR\ne0. \tag{K}
\]
Here \(\operatorname{Kdim}\) is right Gabriel--Rentschler module Krull
dimension, with dimension \(-\infty\) for zero. For finite \(M\), put
\(M_{\mathfrak m}=M\otimes_R Q_{\mathfrak m}\) and
\(k(M)=\max_{\mathfrak m}\lceil\operatorname{length}(M_{\mathfrak m})/g_{\mathfrak m}\rceil\).
Then \(k(M)\leq\mu_R(M)\leq k(M)+1\). For any \(q\geq k(M)+1\)
and arbitrary \(\beta_i\in M\), \(a_i\in U\), there are \(z_i\in M\)
with
\[
 M=\sum_{i=1}^q(\beta_i+z_i a_i)R. \tag{2}
\]
For finite projective \(P\) and endomorphisms \(d,a\), put
\(n_{\mathfrak m}=\operatorname{length}(P_{\mathfrak m})\),
\(r_{\mathfrak m}=\operatorname{length}(\operatorname{im}d_{\mathfrak m})\) and
\(t_{\mathfrak m}=\operatorname{length}(\operatorname{im}(a_{\mathfrak m}d_{\mathfrak m}))\).
If \(t_{\mathfrak m}>0\) everywhere, let
\(\ell=\max_{\mathfrak m}\lceil(n_{\mathfrak m}-r_{\mathfrak m}+g_{\mathfrak m})/t_{\mathfrak m}\rceil\).
For prescribed offsets \(b_1,\ldots,b_\ell\in\operatorname{End}_R(P)\),
distinct from the coefficient algebra \(B\), there are endomorphisms
\(h_j,v_j\), including \(v_0\), such that
\[
 \operatorname{id}_P=dv_0+\sum_{j=1}^{\ell}(b_j+h_j a)dv_j. \tag{3}
\]
A projective frame of size \(L\) gives \(n_{\mathfrak m}\leq Lg_{\mathfrak m}\)
and \(\ell\leq(L+1)s\); no projectivity or splitting of \(dP\) is assumed.
All normalized maxima exist: a finite generating list bounds the numerators
and \(1\leq g_{\mathfrak m}\leq s\). In particular, if
\(\rho(M)=\max_{\mathfrak m}\operatorname{length}(M_{\mathfrak m})/g_{\mathfrak m}\),
then \(k(M)=\lceil\rho(M)\rceil\); a floor cannot replace this ceiling.
Finite Krull dimension of \(C\) implies (K). For every integer \(z\geq0\),
\(R^z\oplus R/x_1R\) has \(k=z\) and \(\mu_R=z+1\), even without (K).

<a id="2-fibre-ranks-and-uniform-powers"></a>

## 2. Verification of the graded theorem's hypotheses

Take \(k=\mathbb Q\), \(A=A_n(\mathbb Q)\), and \(\tau=x_1\).
Simplicity follows by repeated coordinate commutators on a minimum-degree
nonzero ideal element, as in [central-finite symbols, §7](central-finite-symbols.md#7-concrete-strictness-and-limitations);
commuting with all coordinates also shows \(Z(A)=\mathbb Q\).
The Poincaré--Birkhoff--Witt ordered monomial basis gives
\(A_L=A_n(L)\) for every field extension \(L/\mathbb Q\); its
total-degree associated graded ring is a polynomial domain, so \(A_L\)
is a domain. The grading \(\deg x_1=1\), \(\deg y_1=-1\), with all
other generators of degree zero, is compatible with the Weyl relations.
The total-degree associated graded ring of \(A\otimes_{\mathbb Q}C\)
is the central Noetherian polynomial ring over \(C\), proving right
Noetherianity. The same argument works after central localization or any
Noetherian base change. Finally \(R=A\otimes_{\mathbb Q}B\), and its
graded ring is \(B[X_1,\ldots,X_n,Y_1,\ldots,Y_n]\), finite over the
central polynomial ring over \(C\). Thus all abstract hypotheses hold;
\(\mathbb Q\) supplies the infinite central field for the integral part.

For a division coefficient algebra \(E\) finite over its centre, ordered
monomials likewise make \(A_n(E)\) a right Noetherian domain. Matrix
formation commutes with the Weyl presentation, so
\(F_{\mathfrak m}=M_{g_{\mathfrak m}}(A_n(\Delta_{\mathfrak m}))\).
Common right denominators clear matrices over \(D_{\mathfrak m}\),
and a singular matrix has a nonzero kernel column that right-clears into
the order. Its classical quotient is therefore exactly the displayed
\(Q_{\mathfrak m}\). In this Weyl case the coefficient matrix size
is the intrinsic Goldie size, and the abstract weight is \(e_{\mathfrak m}\).

For \(r_{\mathfrak m}(H)=\operatorname{length}\operatorname{im}H_{\mathfrak m}\),
the [weighted rank-openness theorem](azumaya-rank-frontier.md#3-schur-index-weighted-rank-is-open)
gives open thresholds for \(e_{\mathfrak m}r_{\mathfrak m}(H)\).
The abstract uniform-power argument gives one \(N_0\geq0\) for every
finite compatible family \((H_i,L_i,V_i)\) of sizes
\(a_i\times b_i,a_i\times t_i,t_i\times b_i\), such that every \(N\geq N_0\) satisfies
\[
 r_{\mathfrak m}(H_i+L_i(x_1^N I_{t_i})V_i)
 \geq r_{\mathfrak m}(H_i)\quad\text{for all }i,\mathfrak m. \tag{4}
\]
Empty sizes are permitted, and \(x_1^N\in U\) for every \(N\geq0\).
The argument uses [scalar Gaussian certificates](tensor-rank-preservation.md#3-finite-gaussian-charts)
and the restricted étale cover of the [rank-openness note](azumaya-rank-frontier.md#3-schur-index-weighted-rank-is-open).

<a id="3-full-rank-ideal-packing-before-global-localization"></a>

<a id="4-regularity-right-ore-fullness-and-residues"></a>

Packing occurs before global localization; regularity uses
[Krull intersection](https://stacks.math.columbia.edu/tag/00IP), and right
Ore lifting extends [content localization, §3](tensor-content-generation.md#3-regularity-ore-localization-and-division-residues)
by the regular-mod-semiprime-ideal method of
[Ardakov--Brown, §3.6](https://arxiv.org/pdf/math/0412401v1).

<a id="5-generator-counts-integral-corrections-and-sharpness"></a>

Then [Artinian rank exchange](artinian-rank-exchange.md#1-hypotheses-and-conclusions)
gives (1), without compression or dimension input. Under (K),
[relative full-Ore compression, Theorem A and Corollary B](relative-full-ore-2026-10-30.md#1-statements)
verifies its prescribed-coset torsion premise and gives (2)–(3), retaining
the source-selection and gluing attribution in that source. No global
matrix splitting or Morita equivalence to a domain is assumed.

## 3. Dimension and sharpness

If \(\dim C=d_C<\infty\), the total-degree graded ring of \(R\) is finite
over \(Z=C[X_1,\ldots,X_n,Y_1,\ldots,Y_n]\), of dimension \(d_C+2n\).
The filtration is exhaustive and nonnegative, its graded ring is right
Noetherian and finite over \(Z\), and the regular module has a good
filtration. The [direct filtered dimension bridge, §5](intrinsic-finite-krull.md#5-a-direct-filtered-dimension-bridge)
gives \(\operatorname{Kdim}_R R\leq d_C+2n\), without domain symbols.
The quotient bound proves (K).

Ordered monomials show that \(x_1R\) consists exactly of terms with
positive \(x_1\)-exponent, so \(R/x_1R\ne0\). Since \(x_1\in U\),
this quotient vanishes after localization and in every \(Q_{\mathfrak m}\).
Hence \(M_z=R^z\oplus R/x_1R\) has \(k(M_z)=z\) and \(z+1\)
explicit generators. A surjection \(R^z\to M_z\), followed by projection,
would be a surjective endomorphism of the Noetherian module \(R^z\),
hence injective by stabilization of kernels of its powers. It could then
hit no nonzero element of the second summand, a contradiction. For \(z=0\),
nonzero cyclicity gives the same conclusion. This proves sharpness.

Finite clopen degree decomposition also removes the constant-degree
restriction. No unrestricted primitive cost-one, universal C1, originality,
formal-verification, semantic-correspondence or human-review claim is made.
The independent Stafford38 manuscript and earlier Stafford results retain
their own scopes.
