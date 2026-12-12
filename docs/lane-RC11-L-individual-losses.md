# Individual exponential losses under strengthened diagonal selection

Let \(R\) be a nonzero unital simple right Noetherian ring with centre
\(k=Z(R)\). All modules are right \(R\)-modules. Write \(\dim\) for right
Gabriel--Rentschler Krull dimension (with \(\dim 0=-1\)), \(\ell_\alpha\)
for the additive top-stratum critical length in dimension \(\alpha\), and
\(h\) for semisimple head length. For a vector \(v\) in a module, write
\(\operatorname{ann}_R(v)=\{a\in R:va=0\}\).

This note sharpens the
[residual-growth theorem](lane-RC10-N-residual-growth.md) by charging the
entire finite grid at step \(i\) to the single successive loss
\(D_i=zA_{i-1}/zA_i\). Over a finite centre of size \(q\), each individual
loss grows at least like \((q-1)q^{i-1}c(A)\). Over an infinite centre, each
individual loss has Krull dimension at least \(e+i\).

## 1. Strengthened selection and the individual loss bound

Let \(M\) be a finitely generated Goldie-torsion right \(R\)-module, and let
\(A=A_0\subseteq R\) be a nonzero right ideal. Put
\[
 d(A)=\min_{v\in M}\dim(M/vA),
\]
and suppose \(e=d(A)\ge0\). Write \(c(A)\) for the minimum of
\(\ell_e(M/vA)\) over all \(v\in M\) with \(\dim(M/vA)=e\). When \(e=0\),
also write \(h_{\min}(A)\) for the minimum of \(h(M/vA)\) over all \(v\in M\)
with \(\dim(M/vA)=0\).

Fix \(z\in M\) and choose \(x_1,\dots,x_r\in M\) (\(r\ge1\)). Define
\[
 A_i=A_{i-1}\cap\operatorname{ann}_R(x_i),\qquad
 W_i=x_i(A_{i-1}\cap\operatorname{ann}_R(z)),\qquad
 D_i=zA_{i-1}/zA_i \tag{1}
\]
for \(1\le i\le r\). Write \(W_0=zA\). Require at each step \(i\) the
pairwise comaximality conditions
\[
 W_i+zA_{i-1}=M,\qquad W_i+W_j=M \quad (1\le j<i). \tag{2}
\]
Since \(zA_{i-1}\subseteq zA=W_0\), the first condition in (2) implies
\(W_i+W_0=M\).

**Theorem 1 (Individual loss bound).** Let \(k_0\subseteq Z(R)\) be a
subfield. For every \(1\le i\le r\) satisfying (1) and (2):

1. If \(|k_0|=q<\infty\), then there is a surjective \(R\)-module
   homomorphism
   \[
    D_i\twoheadrightarrow
    \bigoplus_{\substack{\lambda_0\in k_0^\times\\
    \lambda_1,\dots,\lambda_{i-1}\in k_0}}
    \frac{M}{(x_i+\lambda_0 z+\sum_{j=1}^{i-1}\lambda_j x_j)A}. \tag{3}
   \]
   Consequently either \(\dim D_i>e\), or \(\dim D_i=e\) and
   \[
    \ell_e(D_i)\ge (q-1)q^{i-1}c(A). \tag{4}
   \]
   When \(e=0\) and \(\dim D_i=0\), the same inequality holds for head
   length: \(h(D_i)\ge (q-1)q^{i-1}h_{\min}(A)\).
2. If \(|k_0|=\infty\), then
   \[
    \dim_R(D_i)\ge e+i \tag{5}
   \]
   (ordinal addition).

**Proof.** The proof constructs one polynomial module \(V\) whose constants
already surject onto \(V\) by lexicographic reduction, restricts constants to
\(zA_{i-1}\) using (2), and multiplies by \(X_0\) so that \(zA_i\) maps to
zero.

Fix \(i\ge1\) and let \(P=R[X_0,X_1,\dots,X_{i-1}]\) be the central
polynomial ring in \(i\) commuting indeterminates over \(R\). Form the right
\(P\)-module
\[
 V=M[X_0,\dots,X_{i-1}]\Big/\Big(
 \big(x_i+X_0 z+\sum_{j=1}^{i-1}X_j x_j\big)AP\Big). \tag{6}
\]
Write \(x_0=z\) and check three families of relations in \(V\):

- For \(a\in A_{i-1}\cap\operatorname{ann}_R(z)\), we have \(za=0\) and
  \(x_j a=0\) for \(1\le j<i\), so \(x_i a=0\) in \(V\). Hence every element
  of \(W_i\) vanishes in \(V\).
- For \(a\in A=A_0\),
  \[
   (za)X_0+\sum_{j=1}^{i-1}(x_j a)X_j+x_i a=0 \quad\text{in }V.
  \]
- For \(1\le k<i\) and \(a\in A_{k-1}\cap\operatorname{ann}_R(z)\), we have
  \(za=0\) and \(x_1 a=\dots=x_{k-1}a=0\), so
  \[
   (x_k a)X_k+\sum_{j=k+1}^{i-1}(x_j a)X_j+x_i a=0 \quad\text{in }V.
  \]

Order the monomials \(\mu=X_0^{e_0}\cdots X_{i-1}^{e_{i-1}}\) in
\(\mathbb{N}^i\) lexicographically with \(X_0>X_1>\cdots>X_{i-1}\). This is a
well-order. We claim that the constant-inclusion \(R\)-module map
\(M\to V\) is surjective. Let \(\mu\ne1\) be a monomial and pick an index
\(k\in\{0,\dots,i-1\}\) with \(e_k\ge1\), writing \(\mu=X_k\nu\). By (2),
\(M=W_i+W_k\). For any \(m\in M\), write \(m=w+u\) with \(w\in W_i\) and
\(u\in W_k\). Then \(w\mu=0\) in \(V\) because \(w=0\) in \(V\) and \(\mu\)
is central. By the second or third relation above, \(uX_k\) equals in \(V\) a
sum of terms \(u_j X_j\) (\(k<j<i\)) and \(u_i\). Multiplying by \(\nu\),
every monomial \(X_j\nu\) (\(j>k\)) and \(\nu\) has the same exponents in
\(X_0,\dots,X_{k-1}\) as \(\mu\) and strictly smaller exponent \(e_k-1\) in
\(X_k\), hence precedes \(\mu\) in lexicographic order. By well-founded
induction on \(\mu\), every element of \(V\) lies in the image of \(M\).

Since \(W_i+zA_{i-1}=M\) and \(W_i\) maps to zero in \(V\), the restriction
\(zA_{i-1}\to V\) is surjective as an \(R\)-module map. Composing with
multiplication by the central element \(X_0\) gives a surjective
\(R\)-module homomorphism
\[
 \phi:zA_{i-1}\twoheadrightarrow X_0 V,\qquad m\longmapsto X_0\bar{m}.
\]
For any \(a\in A_i=A_{i-1}\cap\operatorname{ann}_R(x_i)\), we have
\(x_1 a=\dots=x_i a=0\), so in \(V\) the defining relation gives
\[
 0=\big(x_i+X_0 z+\sum_{j=1}^{i-1}X_j x_j\big)a=X_0(za)=\phi(za).
\]
Hence \(zA_i\subseteq\ker\phi\), yielding a surjective \(R\)-module
homomorphism
\[
 \overline{\phi}:D_i=zA_{i-1}/zA_i\twoheadrightarrow X_0 V. \tag{7}
\]

**(1) Finite subfield \(|k_0|=q\).** In \(P\), the central elements
\(X_j^q-X_j=\prod_{\lambda\in k_0}(X_j-\lambda)\) factor into pairwise
comaximal central elements, so the Chinese remainder theorem identifies
\[
 V\Big/\sum_{j=0}^{i-1}(X_j^q-X_j)V
 \ \cong\
 \bigoplus_{\lambda\in k_0^i}
 \frac{M}{(x_i+\lambda_0 z+\sum_{j=1}^{i-1}\lambda_j x_j)A}.
\]
On each summand with \(\lambda_0\in k_0^\times\), multiplication by \(X_0\)
acts as the unit \(\lambda_0\), so the image of \(X_0 V\) in the direct sum
of all summands with \(\lambda_0\ne0\) is the entire direct sum. Composing
with (7) gives (3). If \(\dim D_i\le e\), every summand in (3) is a quotient
of \(D_i\), hence has dimension at most \(e\), and therefore dimension
exactly \(e\) by minimality of \(e=d(A)\). Each of the \((q-1)q^{i-1}\)
summands then has \(\ell_e\ge c(A)\), giving (4) by additivity of \(\ell_e\).
At \(e=0\) and \(\dim D_i=0\), each summand has head length at least
\(h_{\min}(A)\), and head length is monotone on quotients and additive on
finite direct sums.

**(2) Infinite subfield \(|k_0|=\infty\).** For every
\(\lambda=(\lambda_0,\dots,\lambda_{i-1})\in k_0^\times\times k_0^{i-1}\),
the composite \(X_0 V\hookrightarrow V\twoheadrightarrow
V/\sum_{j=0}^{i-1}(X_j-\lambda_j)V\) is surjective because \(X_0\) acts as
the unit \(\lambda_0\) on the target, and it factors through
\(X_0 V/\sum_{j=0}^{i-1}(X_j-\lambda_j)(X_0 V)\). Thus every such fibre of
\(X_0 V\) surjects onto
\(M/(x_i+\lambda_0 z+\sum_{j=1}^{i-1}\lambda_j x_j)A\), which has
\(R\)-Krull dimension at least \(e\).

By induction on \(r\ge0\), any \(R[Y_1,\dots,Y_r]\)-module \(N\) whose
fibres \(N/\sum_{m=1}^r(Y_m-\mu_m)N\) have \(R\)-Krull dimension at least
\(e\) for all \(\mu\) in a product \(S_1\times\cdots\times S_r\) of infinite
subsets \(S_m\subseteq k_0\) satisfies \(\dim_{R[Y_1,\dots,Y_r]}N\ge e+r\).
Indeed, for \(r=0\) this is the hypothesis. For \(r\ge1\), choose distinct
\(\mu_1^{(1)},\mu_1^{(2)},\dots\in S_1\) and set
\(N_n=\prod_{t=1}^n(Y_1-\mu_1^{(t)})N\). Because
\(\prod_{t=1}^{n-1}(Y_1-\mu_1^{(t)})\) specializes at \(Y_1=\mu_1^{(n)}\) to
a nonzero element of \(k_0\), the factor \(N_{n-1}/N_n\) surjects onto
\(N/(Y_1-\mu_1^{(n)})N\), which has Krull dimension at least \(e+(r-1)\) by
induction. The descending chain \(N_0\supseteq N_1\supseteq\cdots\) therefore
forces \(\dim N\ge e+r\).

Applying this to \(N=X_0 V\) with \(S_1=k_0^\times\) and \(S_2=\dots=S_i=k_0\)
gives \(\dim_P(X_0 V)\ge e+i\). Every \(P\)-submodule of \(X_0 V\) is an
\(R\)-submodule, so \(\dim_R(X_0 V)\ge\dim_P(X_0 V)\ge e+i\). By (7),
\(\dim_R(D_i)\ge\dim_R(X_0 V)\ge e+i\). \(\square\)

## 2. Supply of directions and cumulative consequence

**Proposition 2 (Supply and telescoping).**

1. Suppose \(M\) is a cyclic critical Goldie-torsion counterexample of least
   dimension \(\delta\) to the affine identity at \(A=tR\), and fix \(z\in M\)
   with \(\dim(M/zA)=e<\delta\). Then lists \(x_1,\dots,x_r\in M\) satisfying
   (1), (2) and \(\dim(M/W_i)<\delta\) exist for every \(r\ge1\). The same
   holds in a noncyclic dimension-one Goldie-torsion module \(M\) with
   \(A=R\) and \(\dim(M/W_i)=0\) at every critical length.
2. Under the hypotheses of Theorem 1(1) with \(z\) attaining \(e\) and
   \(c(A)\), if \(\dim(M/zA_r)=e\) then
   \[
    \ell_e(M/zA_r)\ge q^r c(A). \tag{8}
   \]

**Proof.** For (1), proceed by induction on \(i\ge1\). At step \(i\),
\(\dim(M/zA)<\delta\) and each \(D_j=zA_{j-1}/zA_j\cong U_j/W_j\) embeds in
\(M/W_j\) for \(1\le j<i\), where \(U_j=x_j A_{j-1}\). Hence
\(\dim(D_j)<\delta\) for all \(j<i\), so the filtration
\(M\supseteq zA\supseteq zA_1\supseteq\cdots\supseteq zA_{i-1}\) gives
\(\dim(M/zA_{i-1})<\delta\). Put
\(T_i=zA_{i-1}\cap\bigcap_{j=1}^{i-1}W_j\). Then \(M/T_i\) embeds in
\(M/zA_{i-1}\oplus\bigoplus_{j<i}M/W_j\), so \(\dim(M/T_i)<\delta\) (and
\(\dim(M/T_i)=0\) in the dimension-one case). Since \(A_{i-1}\ne0\) and
\(M\) is Goldie-torsion, pick \(0\ne b\in A_{i-1}\) and a regular \(s\in R\)
with \(zbs=0\), giving \(0\ne a=bs\in A_{i-1}\cap\operatorname{ann}_R(z)\).
Choose \(x_i\in M\) so that \(x_i a\) generates \(M/T_i\) (applying
[relative dimension drop](lane-RC8-G2-compatible-presentations.md#relative-dimension-drop)
with correction module \(T_i\) in the dimension-one case so that
\(\dim(M/x_i aR)=0\)). Then \(W_i\supseteq x_i aR\) satisfies
\(W_i+T_i=M\) (hence (2)) and \(\dim(M/W_i)<\delta\) (respectively
\(\dim(M/W_i)=0\)).

For (2), \(\dim(M/zA_r)=e\) implies \(\dim(D_i)\le e\) for all \(1\le i\le r\).
Summing (4) over \(i=1,\dots,r\) gives
\[
 \ell_e(M/zA_r)=\ell_e(M/zA)+\sum_{i=1}^r\ell_e(D_i)
 \ge c(A)+\sum_{i=1}^r(q-1)q^{i-1}c(A)=q^r c(A). \quad\square
\]

## 3. Remarks on the lower bound

- At \(i=1\) and \(A=R\) in the dimension-one normal form
  (\(N=zR\) cyclic essential maximal, \(I=\operatorname{ann}_R(z)\),
  \(e=0\), \(c(R)=1\)), condition (2) is simply \(x_1 I+N=M\). Theorem 1(1)
  gives \(\ell_0(R/(\operatorname{ann}_R(x_1)+I))\ge q-1\) and
  \(h(R/(\operatorname{ann}_R(x_1)+I))\ge q-1\) for every \(x_1\in M\) with
  \(x_1 I+N=M\). Over \(\mathbb{F}_3\) or larger, \(\operatorname{ann}_R(x_1)+I\)
  cannot even be a maximal right ideal.
- Over an infinite centre, Theorem 1(2) at \(i=1\) gives
  \(\dim_R(M/W_1)\ge\dim_R(D_1)\ge e+1\), which immediately excludes any
  successor-ordinal minimal counterexample \(\delta=e+1\).
- Comparing with the
  [four-quotient bound](lane-RC10-N-residual-growth.md#four-quotients-from-two-corrections),
  Theorem 1(1) replaces the tight threshold \(\ell_e(D_1)+\ell_e(D_2)<3c(A)\)
  by any subexponential upper bound \(\ell_e(D_i)<(q-1)q^{i-1}c(A)\) at any
  single step \(i\ge1\) (in particular any uniform bound independent of
  \(i\)).
