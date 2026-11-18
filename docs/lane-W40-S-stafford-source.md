# Stafford's original retention moves and the rank-one source

This note checks two mechanisms against the original 1978 paper and
transfers its finite-length mechanism to the rank-one source. It does not
prove the unrestricted source criterion.

## 1. Sources and conventions

J. T. Stafford, *Module Structure of Weyl Algebras*, J. London Math. Soc.
(2) **18** (1978), 429--442,
[original publisher PDF](https://londmathsoc.onlinelibrary.wiley.com/doi/pdf/10.1112/jlms/s2-18.3.429),
doi:10.1112/jlms/s2-18.3.429. The original PDF was read, including its
page images at printed pp. 432--435. Its SHA256 is
`5308443d758fc6f9fca84de3bf017fff56bf8c8b387df50fd549e16cba3af840`.
The exact locations used are:

| Location | Role |
| --- | --- |
| p. 430, Section 1 | Two-sided partial quotient rings; the restricted minimum condition; the need to localize beyond a Weyl algebra with division-ring coefficients |
| pp. 431--432, Lemmas 2.1--2.2 | Finite length of the local quotients and spanning by the permitted source after every nonzero right tail |
| pp. 432--433, Sublemma 2.4 | Recovery of the old source after adding a correction |
| pp. 433--434, Theorem 2.5 | Fixed-first-ideal generation in the specified partial localizations |
| pp. 434--435, Theorem 3.1 | Two-slot syzygy retention followed by denominator elimination |
| p. 438, Conjecture 3.8 | The prescribed-first-generator statement is presented as a conjecture |

The two earlier requested originals were bibliographically verified but
their full texts were not retrieved in this audit:

- *Completely Faithful Modules and Ideals of Simple Noetherian Rings*,
  Bull. London Math. Soc. **8** (1976), 168--173,
  [doi:10.1112/blms/8.2.168](https://doi.org/10.1112/blms/8.2.168).
- *Stable Structure of Noncommutative Noetherian Rings*, J. Algebra
  **47** (1977), 244--267,
  [doi:10.1016/0021-8693(77)90224-1](https://doi.org/10.1016/0021-8693(77)90224-1).

No item-level theorem from those two papers is imported here. In particular,
historical acquisition entries do not count as inspection of their proofs.

All modules and ideals below are right modules and right ideals. Rings
acting on modules have an identity. The auxiliary ring \(A\) in Section 3
may have no identity. Products of additive subgroups mean finite sums of
products. In the original paper the Weyl convention is
\(x_i\theta_j-\theta_jx_i=\delta_{ij}\). The identities below use no Weyl
commutator sign.

## 2. The local retention equation

The elementary recovery identity isolates the precise part of Stafford's
argument that makes addition of sources safe.

**Lemma 1.** Let \(M\) be a right \(R\)-module. Suppose \(g,y\in M\) and
\(b\in R\) satisfy
\[
 gb=0,\qquad M=gR+ybR,\qquad yR=ybR.                         \tag{1}
\]
Then \(M=(g+y)R\). The last condition in (1) is equivalent to
\[
                  \operatorname{ann}_R(y)+bR=R.              \tag{2}
\]
Here \(\operatorname{ann}_R(y)=\{r\in R:yr=0\}\) is the right
annihilator of \(y\).

*Proof.* Choose \(q\in R\) with \(y=ybq\). Then
\[
 y=(g+y)bq,\qquad g=(g+y)(1-bq).
\]
Thus the new generator recovers both old summands. Moreover,
\(y=ybq\) holds exactly when \(1-bq\in\operatorname{ann}_R(y)\),
which proves the equivalence with (2). \(\square\)

Here is how the original Sublemma 2.4 supplies the third condition; it
does not infer it from an ascending-chain condition. Its notation is
\(\mathbf a=(a_1,\ldots,a_r)\), where \(k\) has characteristic zero
and the \(a_i\in A_1(k)\) are linearly independent over \(k\).
Here \(S=A_1(K)\) for a field \(K\supseteq k\), or
\(S=B_1(D)=D(\theta)[x]\) for a division ring \(D\) containing
\(k\) in its centre. Fix \(0\ne p\in S\), as in Lemma 2.3, whose
proof contains Sublemma 2.4. For \(N\supseteq(pS)^r\) and
\(0\ne u\in S\), the
goal is
\[
                         S^r=N+f\mathbf a uS.                \tag{3}
\]
The module \(S^r/N\) has finite length. The source-spanning Lemma 2.2
first supplies \(g\) with \(g\mathbf a u\notin N\). Choose
\(b\ne0\) with \(g\mathbf a ub\in N\), and choose
\[
 N\subsetneq N'\subseteq N+g\mathbf a uS,
                  \qquad N'/N\text{ simple}.
\]
Length induction, with the right tail \(ub\), supplies \(f\) with
\(S^r=N'+f\mathbf a ubS\). Put \(y=f\mathbf a u+N\) in \(M=S^r/N\).
If \(yS=M\), the desired source has already been found. Otherwise
\(M/ybS\) is a nonzero quotient of \(N'/N\), hence is simple.
Consequently \(ybS\) is maximal. The inclusions
\(ybS\subseteq yS\subsetneq M\) now force \(ybS=yS\).
Lemma 1 applied to \(g\mathbf a u+N\) and \(y\) gives (3), with the
single multiplier \(g+f\).

Thus finite length has two jobs: it makes the induction terminate, and
it supplies a simple submodule inside the newly found nonzero source.
The latter is the exact reason the old source is recovered.

## 3. Applying that move to the rank-one row module

Use the [rank-one construction](lane-W32-R-rank-one-domain.md): \(R\)
is simple right Noetherian, its classical right quotient ring is
\(Q=M_n(D)\), \(c=uv\in R\) has matrix
rank one, and
\[
                  A=vRu\subset D,\qquad L=vR.
\]
In particular \(AL=L\). Fix \(0\ne s\in A\). The desired conclusion
is \(L=sL+hsL\) for some \(h\in A\), equivalently
\(A=sA+hsA\).

Two of the inputs to Stafford's induction hold without any dimension
restriction.

**Source fullness after a regular tail.** For every regular \(t\in R\),
\[
                             AsvtR=L.                       \tag{4}
\]
Indeed \(usv\in R\): if \(s=vru\), then \(usv=crc\). It is nonzero,
and \(usvt\ne0\) because \(t\) is regular. Simplicity gives
\(R(usvt)R=R\). Multiplying by \(v\) on the left proves (4).

**Right annihilators.** Every element of \(L/sL\) has a regular right
annihilator. The two submodules \(L\) and \(sL\) localize to the same
simple row module over \(Q\). Equivalently, write a row in \(L\) as
\(svq\), with \(q\in Q\), and clear a regular right denominator.
The same assertion holds for every quotient \(L/N\) with \(N\supseteq sL\).

The following is therefore a direct transfer of Sublemma 2.4, not a
dimension-free inference.

**Proposition 2.** If \(L/sL\) has finite length, then there is \(h\in A\)
such that \(L=sL+hsL\).

*Proof.* Prove the stronger statement that, for every \(N\supseteq sL\)
and every regular \(t\in R\), there is \(h\in A\) with
\[
                            L=N+hsvtR.                       \tag{5}
\]
Induct on the finite length of \(L/N\). The zero-length case permits
\(h=0\). Otherwise (4) supplies \(g\in A\) with \(gsvt\notin N\).
Choose a regular \(b\) with \(gsvtb\in N\), and a submodule
\[
       N\subsetneq N'\subseteq N+gsvtR,
                      \qquad N'/N\text{ simple}.
\]
The product \(tb\) is regular. Induction gives \(f\in A\) such that
\(L=N'+fsvtbR\). If \(L=N+fsvtR\), use \(h=f\). Otherwise,
exactly as in Section 2, simplicity of \(N'/N\) forces
\[
                          N+fsvtbR=N+fsvtR.                  \tag{6}
\]
In \(L/N\), Lemma 1 applies to \(gsvt+N\), \(fsvt+N\) and \(b\).
It gives (5) with \(h=g+f\in A\). Finally take \(N=sL\), \(t=1\),
and use \(svR=sL\). \(\square\)

**First missing input for a general transfer.** If \(L/N\) is a
positive-dimensional critical module, every nonzero submodule has the same
positive Krull dimension. It therefore has no nonzero simple submodule.
The displayed choice of \(N'/N\) in the proof is unavailable. Replacing
it by a critical submodule does not make \(L/(N+fsvtbR)\) simple, and
does not imply (6).

A precise alternative input would produce \(f\in A\), for the chosen
\(g,t,b,N\), such that in \(M=L/N\), with \(y=fsvt+N\),
\[
 M=(gsvt+N)R+ybR,
       \qquad \operatorname{ann}_R(y)+bR=R.                  \tag{7}
\]
If (7) is produced, Lemma 1 completes that merge with the permitted
single source \((g+f)svt+N\). Neither (4), the existence of regular
annihilators, nor right Noetherianity proves the simultaneous conditions
in (7). This note supplies the recovery lemma, not such a producer.

## 4. The two-slot syzygy in Theorem 3.1

The original global Weyl proof preserves a known equation while changing
both generators. Write \(W=A_n(k)\) over a field \(k\) of characteristic
zero. Let \(I=aW+bW+cW\), and fix the prescribed nonzero right factors
\(d_1,d_2\in W\). Theorem 3.1 seeks \(F,G\in W\) with
\(I=(a+cFd_1)W+(b+cGd_2)W\). After the trivial case \(c=0\)
and initial refinements, assume \(a,b,c\ne0\).
Let \(\widehat W\) be the partial localization at the current stage,
and choose \(0\ne q\in W\) with \(cq\in aW+bW\). Starting with
\[
cq=ah_1+bh_2,
\]
after the original proof's initial nonzero refinements, choose the
representation with \(h_1,h_2\ne0\). This harmless adjustment is
implicit on p. 435: right Ore gives \(a\rho=b\sigma\) with
\(\rho,\sigma\ne0\), and replacing the cofactors by
\(h_1+\lambda\rho,h_2-\lambda\sigma\) preserves the equation.
At most two central scalars \(\lambda\in k\) make a cofactor zero.
Left Ore then supplies the nonzero syzygy coefficients below.
Stafford chooses \(g_1,g_2,t\ne0\) and \(z\) in \(W\) with
\[
             g_1d_1h_1+g_2d_2h_2=0,\qquad bt=cqz.            \tag{8}
\]
The local Theorem 2.5 supplies \(f\in W\) such that
\[
 \widehat W=q\widehat W+(qz+fg_2d_2t)\widehat W.              \tag{9}
\]
Set
\[
                 a'=a+cfg_1d_1,\qquad b'=b+cfg_2d_2.
\]
The first relation in (8) preserves the exact old equation:
\[
                              cq=a'h_1+b'h_2.                \tag{10}
\]
More explicitly, if \(1=qr+(qz+fg_2d_2t)w\) in \(\widehat W\), then
\[
                   c=a'(h_1r)+b'(h_2r+tw).                  \tag{11}
\]
Right denominator clearing converts (11) to \(cq'\in a'W+b'W\),
where \(q'\) uses fewer of the Weyl variables. The specific chain of
partial localizations terminates after removing all variables from
\(q'\); this proves the two-slot result.

The algebraic identity (11) only requires (8)--(9). Producing (8)--(9)
and reducing the denominator in this proof use additional Weyl
structure: compatible partial localizations, their finite-length
source theorem, and appropriate Ore operations on both sides. These
inputs are not consequences asserted here for an arbitrary simple
right Noetherian ring.

There is also a precise obstruction to freezing one generator in this
particular retention equation. In a domain, if \(c,h_2\ne0\), changing
only \(b\) to \(b+c\eta\) while retaining \(a,h_1,h_2\) preserves
\(cq=ah_1+bh_2\) only if \(c\eta h_2=0\), hence \(\eta=0\).
This excludes only a nonzero one-slot correction with the *same right
cofactors*. It says nothing against changing the cofactors.

Another possible repair is to require, in addition to (9),
\[
                              cfg_1d_1\in aW.                \tag{12}
\]
Then \(a'\in aW\), so (11) gives recovery inside
\(a\widehat W+b'\widehat W\) while the first ideal is retained.
Selecting \(f\) to satisfy both (9) and (12) is an additional, unproved
constraint. Theorem 3.1 itself does not provide it.

The surviving mechanism is exact recovery through (2) or (12). No
argument here replaces either selection problem by finite-test
compactness, arbitrary-source monotonicity, or a universal form of
Conjecture 3.8.
