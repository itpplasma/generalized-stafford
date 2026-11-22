# Compatible presentations of one-dimensional torsion modules

## Conventions and inputs

Rings are nonzero, associative and unital. Modules and ideals are right
modules and right ideals unless a side is displayed. A regular element is
neither a left nor a right zero divisor. A module is Goldie-torsion if each
element is annihilated on the right by a regular element. We write
\(\mu(X)\) for the minimum number of generators of a finitely generated
module, and \(\operatorname{Kdim}X\) for Gabriel--Rentschler Krull dimension,
with \(\operatorname{Kdim}0=-1\). Finite colength means that the quotient has
finite composition length. For a tuple \(x\),
\(\operatorname{ann}_R(x)=\{a\in R:xa=0\}\).

We use exactness of Krull dimension and finite critical filtrations of
Noetherian modules. A nonzero module \(K\) is \(\gamma\)-critical if it has
dimension \(\gamma\) and every quotient by a nonzero submodule has smaller
dimension. The critical-filtration proof in
[Lemma 2 of the sharpened normal form](lane-RC7-G2-sharpened-normal-form.md)
uses Noetherianity of the module, not of its ring. The Exact Split-Drop
Lemma 1 there uses simplicity, a regular annihilator of the current vector,
and criticality; its proof therefore also applies over a simple right
Goldie ring. In such a ring, the regular right Ore property supplies a
common regular right annihilator for every finite list of torsion elements.
Every nonzero module is faithful, since its annihilator is a proper
two-sided ideal.

The relative correction recalled below is the basic-element mechanism
already recorded in DI-7 and the
[literature audit, Section 3](../literature/unrestricted-source-methods-audit-2026-10-31.md).
It is an input, not a claim of historical novelty. The conclusion developed
here is a simultaneous construction of compatible presentations, with the
second generator in a fixed submodule of finite colength and the first
generator of finite colength. No centre or domain hypothesis is imposed.

## Relative dimension drop

**Lemma 1.** Let \(R\) be simple and right Goldie, let \(X\) be a
Goldie-torsion right module, and let \(L\subseteq X\) be Noetherian with
\(\operatorname{Kdim}L\le\delta\), where \(\delta\ge0\) is an ordinal.
Suppose that \(x\in X\), \(a\in R\setminus\{0\}\), and
\[
 \operatorname{Kdim}\bigl(X/(xR+L)\bigr)<\delta.
\]
Then some \(l\in L\) satisfies
\[
 \operatorname{Kdim}\bigl(X/(x+la)R\bigr)<\delta.                 \tag{1}
\]

**Proof.** Descend a finite critical filtration of the correction module,
absorbing one factor at a time by split-drop before mapping the external
direct sum onto the actual sum of submodules.

Choose \(0=L_0<L_1<\cdots<L_t=L\) with
\(L_i/L_{i-1}\) critical of dimension \(\gamma_i\le\delta\). Starting
with \(x_t=x\), maintain
\[
 x_i\in x+La,\qquad
 \operatorname{Kdim}\bigl(X/(x_iR+L_i)\bigr)<\delta.
\]
In \(X/L_{i-1}\), put \(\bar x=x_i+L_{i-1}\),
\(A=\bar xR\), and \(K=L_i/L_{i-1}\). Choose regular \(b\) with
\(\bar x b=0\). Since \(ab\ne0\) and \(K\) is faithful, there is
\(\bar n\in K\) such that \(\bar n ab\ne0\).

The proof of Exact Split-Drop, with cyclic first summand \(A\), second
summand \(K\), \(\beta=\delta\), and \(w=\bar n a\), gives
\[
 \operatorname{Kdim}\bigl((A\oplus K)/(\bar x,\bar n a)R\bigr)
 <\delta.
\]
The addition map \(A\oplus K\twoheadrightarrow A+K\) induces a
surjection onto \((A+K)/(\bar x+\bar n a)R\). Thus this last quotient
has dimension below \(\delta\). Choose \(n_i\in L_i\) lifting
\(\bar n\) and set \(x_{i-1}=x_i+n_i a\). The exact sequence whose
left term is this last quotient and whose right term is
\(X/(x_iR+L_i)\) proves
\[
 \operatorname{Kdim}\bigl(X/(x_{i-1}R+L_{i-1})\bigr)<\delta.
\]
After finitely many steps, \(L_0=0\) and the sum of the corrections
belongs to \(La\), proving (1). The direct sum used above is external;
no intersection or splitting assertion about \(A+K\) is needed.
\(\square\)

At \(\delta=0\), Lemma 1 gives the following exact absorption statement:
if \(L\) has finite length and \(X=zR+L\), then for every \(a\ne0\)
some \(l\in L\) satisfies \(X=(z+la)R\). In particular, if \(F\)
is a finite-length Goldie-torsion module and \(b\ne0\), then
\[
                 F=(wb)R\quad\text{for some }w\in F.             \tag{2}
\]
This includes \(F=0\), with \(w=0\).

## Compatible presentations with a prescribed submodule

**Theorem 2.** Let \(R\) be simple and right Goldie. Let \(M\) be a
Noetherian Goldie-torsion right module with
\(\operatorname{Kdim}M\le1\), and fix \(N\subseteq M\) such that
\(F=M/N\) has finite length. There are elements
\(x_i\in M\), \(y_i\in N\), for \(i\ge1\), such that, for every
\(r\ge1\), the vectors
\[
 x^{(r)}=(x_1,\ldots,x_r),\qquad
 y^{(r)}=(y_1,\ldots,y_r)
\]
satisfy
\[
 M^{\oplus r}=x^{(r)}R+y^{(r)}R,
 \qquad M^{\oplus r}/x^{(r)}R\text{ has finite length}.           \tag{3}
\]
The image of \(x^{(r)}\) generates \(F^{\oplus r}\). More precisely,
every pair satisfying (3) and \(y^{(r)}\in N^{\oplus r}\) extends
to a pair at \(r+1\) while retaining all its existing coordinates.

**Proof.** First choose a generator modulo \(N\) whose cyclic submodule
has finite colength. To extend a pair, use an annihilator of its first
vector to cover the new finite-length quotient; then perform two relative
corrections, both confined to the new coordinate.

The case \(M=0\) uses zero vectors. Otherwise choose a generator of
\(F\), allowing the zero generator when \(F=0\), and lift it to
\(x_0\in M\). Then \(M=x_0R+N\). Lemma 1 with \(\delta=1\) and
\(a=1\) gives \(x_1\in x_0+N\) such that \(Q=M/x_1R\) has
dimension below one. This quotient is Noetherian, so it has finite
length. Its image of \(N\) is all of \(Q\). By (2), \(Q\) is
cyclic; lift one of its generators to \(y_1\in N\). This proves
(3) at \(r=1\). If \(N=cR\), one may instead take \(y_1=c\).

Now let \(x=x^{(r)}\) and \(y=y^{(r)}\) satisfy (3), with
\(y\in N^{\oplus r}\), and put \(A=\operatorname{ann}_R(x)\).
Choose regular \(b\in A\). By (2), choose \(w\in F\) with
\((wb)R=F\). Since \(bR\subseteq A\), it follows that
\[
                              wA=F.                            \tag{4}
\]
Lift \(w\), rather than \(wb\), to \(u\in M\). Projection to the
first \(r\) coordinates induces an isomorphism
\[
 \frac{M^{\oplus r}\oplus F}{(x,w)R}
       \ \cong\ \frac{M^{\oplus r}}{xR}.                       \tag{5}
\]
Indeed, the induced map is onto and its kernel is \(F/wA=0\):
after subtracting \((x,w)t\), a vector above \(xt\) is represented
by \((0,f)\), and \((0,f)\in(x,w)R\) exactly when \(f\in wA\).

Set \(X=M^{\oplus(r+1)}\), \(B=0^{\oplus r}\oplus N\), and
\(z_0=(x,u)\). Equation (5) shows that \(X/(z_0R+B)\) has finite
length. Apply Lemma 1 with correction module \(B\), \(\delta=1\),
and \(a=1\). It produces \(u'\in u+N\) such that
\[
             z=(x,u'),\qquad Q=X/zR
\]
has finite length. Only the new coordinate of the first vector has
changed. Write \(\bar B=(B+zR)/zR\). Since \(z-z_0\in B\), (5)
also identifies \(Q/\bar B\) with \(M^{\oplus r}/xR\); the image
of \((y,0)\) generates this quotient by (3). Consequently
\[
                         Q=\overline{(y,0)}R+\bar B.
\]
Finite-length absorption at \(\delta=0\) gives \(v\in N\) such
that \(\overline{(y,v)}\) generates \(Q\). Thus
\[
 x^{(r+1)}=(x,u'),\qquad y^{(r+1)}=(y,v)
\]
generate \(X\), have finite-length first cokernel, and extend both
old vectors exactly. Finally, reducing (3) modulo \(N^{\oplus r}\)
shows that \(x^{(r)}\) generates \(F^{\oplus r}\). \(\square\)

**Corollary 3 (Actual kernel sequences).** Define
\[
 p_r:R^2\twoheadrightarrow M^{\oplus r},\qquad
 p_r(a,b)=x^{(r)}a+y^{(r)}b,
 \qquad K_r=\ker p_r.
\]
These maps are compatible under deletion of the last coordinate, and
\[
  K_{r+1}\subseteq K_r,
  \qquad 0\longrightarrow K_{r+1}\longrightarrow K_r
       \longrightarrow M\longrightarrow0.                    \tag{6}
\]
If \(R\) is right Noetherian, each \(K_r\) is finitely generated.
Each \(K_r\) is essential in \(R^2\) and becomes \(Q_R^2\) over
the classical right quotient ring \(Q_R\).

**Proof.** Compatibility follows from the retained coordinates. On
\(K_r\), take the last coordinate of \(p_{r+1}\). It is onto
\(M\), since surjectivity of \(p_{r+1}\) permits arbitrary last
coordinate with all earlier coordinates zero. Its kernel is
\(K_{r+1}\), proving (6). For essentiality, any nonzero vector
\(v\in R^2\) has a regular \(s\) annihilating \(p_r(v)\).
Then \(0\ne vs\in K_r\cap vR\). Localization of the exact
presentation kills its torsion quotient, giving \(K_rQ_R=Q_R^2\).
Finite generation follows from right Noetherianity. \(\square\)

For the \(\delta=1\) normal form of
[Theorem 3 in RC7](lane-RC7-G2-sharpened-normal-form.md), take \(N=C\).
The vectors in (3) then satisfy \(y_i\in C\), their first vectors
generate \(S^{\oplus r}\), and (6) consists of actual compatible
presentations. Theorem 2 uses neither minimality of the counterexample,
purity, the vanishing of its radical and socle, nor the previously known
numerical bound on \(\mu(M^{\oplus r})\).

If \(R\) is simple right Noetherian with
\(\operatorname{Kdim}R_R\le2\), every finitely generated
Goldie-torsion module satisfies \(\operatorname{Kdim}M\le1\), by
the regular self-embedding dimension bound recalled in
[UM-17](lane-RC6-B-universal-cyclicity.md). Thus the theorem covers
the full ring class in the question, including arbitrary finite centres
and zero divisors.

## Noetherian modules and the FA-26 test

**Lemma 4 (Sublinear generation).** Over a simple right Goldie ring,
every Noetherian Goldie-torsion module \(X\) satisfies
\[
                \lim_{r\to\infty}\frac{\mu(X^{\oplus r})}{r}=0. \tag{7}
\]
No dimension bound on \(X\) and no Noetherian hypothesis on the ring
are required.

**Proof.** Apply relative dimension drop to a large direct power, then
use induction on the quotient's smaller ordinal dimension.

The integers \(a_r=\mu(X^{\oplus r})\), with \(a_0=0\), are
subadditive. Their normalized limit exists and equals
\(\eta(X)=\inf_{r\ge1}a_r/r\): writing \(r=kn+t\),
\(0\le t<n\), gives \(a_r\le k a_n+a_t\), proving the upper
limit bound for each fixed \(n\); the lower limit bound follows
from the infimum.

Use transfinite induction on \(\delta=\operatorname{Kdim}X\), with
\(X=0\) immediate. For each \(n\ge1\), Lemma 1 applied with
correction module \(X^{\oplus n}\), initial vector zero, and
\(a=1\) gives a cyclic \(C_n\subseteq X^{\oplus n}\) such that
\(Q_n=X^{\oplus n}/C_n\) has dimension below \(\delta\). The
quotient is Noetherian and Goldie-torsion, so induction gives
\(\eta(Q_n)=0\). Taking \(k\) direct copies of the exact sequence
gives
\[
 \mu(X^{\oplus nk})
       \le \mu(C_n^{\oplus k})+\mu(Q_n^{\oplus k})
       \le k+\mu(Q_n^{\oplus k}).
\]
Divide by \(nk\) and let \(k\) tend to infinity to obtain
\(\eta(X)\le1/n\). Since \(n\) is arbitrary, (7) follows.
This is an asymptotic statement, not a deduction of cyclicity.
\(\square\)

**Proposition 5 (Explicit failure in FA-26).** Let \(R\) and \(d\)
be the simple two-sided Ore domain and distinguished element in
[FA-26](lane-W37-D-simple-ore-domain.md), and set \(T=R/dR\).
For every \(r\ge1\),
\[
             \mu(T^{\oplus r})\ge\left\lceil\frac{7r}{16}\right\rceil.
                                                                  \tag{8}
\]
The module \(T\) is not Noetherian. Each \(T^{\oplus r}\) is
nevertheless finitely presented, Goldie-torsion, and of projective
dimension exactly one. In particular, \(T^{\oplus3}\) is not cyclic
and \(T^{\oplus5}\) is not two-generated.

**Proof.** A finite generating list would give a right-invertible matrix
at one construction stage; the stage representation bounds its rank.

Use the notation of FA-26: \(R=\bigcup_iR_i\),
\(N_i=|G_i|\), \(q_0=N_0=1\),
\(N_i=m_iN_{i-1}\), \(q_i=(m_i-1)q_{i-1}\), and
\(m_i=2^{i+3}\). Its stage representation, evaluated at any point
of the nonempty projector variety over the stated algebraically closed
field \(k\), is a unital map
\[
 \rho_i:R_i\longrightarrow M_{2N_i}(k),\qquad
 \operatorname{rank}\rho_i(d)=2N_i-q_i.
\]
The rank assertion follows from the \(q_i\) rank-one projector-complement
blocks and the invertible remaining blocks in that construction. Moreover,
\[
 \frac{q_i}{N_i}=
    \prod_{j=1}^i(1-m_j^{-1})
    \ge 1-\sum_{j=1}^{\infty}2^{-j-3}=\frac78.                  \tag{9}
\]

If \(T^{\oplus r}\) has \(g\) generators, lift them to the columns
of \(A\in M_{r\times g}(R)\). Then
\[
       [\,dI_r\ \ A\,]:R^{r+g}\longrightarrow R^r
\]
is a surjective right-module map. It has a right inverse because
\(R^r\) is free. All entries of both matrices lie in one \(R_i\).
Applying \(\rho_i\) preserves their right-inverse identity, so
\[
  2N_i r\le r(2N_i-q_i)+2N_i g.
\]
Thus \(g\ge r q_i/(2N_i)\ge7r/16\), proving (8). Lemma 4 now
shows that \(T\) cannot be Noetherian: (8) contradicts (7).

The domain property gives the exact finite free resolution
\[
 0\longrightarrow R^r\xrightarrow{\ dI_r\ }R^r
       \longrightarrow T^{\oplus r}\longrightarrow0.           \tag{10}
\]
The right Ore property makes \(T\) Goldie-torsion: for \(a\ne0\),
choose nonzero \(c,e\) with \(ac=de\), so
\((a+dR)c=0\). Common nonzero right multiples handle a finite tuple.
The element \(d\) is not a unit, because an inverse would lie in
some stage and its represented matrix would be invertible. Hence
\(T\ne0\). A projective module embeds in a free module, and free
modules over a domain are torsion-free; consequently these nonzero
torsion modules are not projective. Equation (10) proves projective
dimension exactly one. \(\square\)

This test identifies an actual failed input: \(R/dR\) in FA-26 is
not Noetherian, so the finite critical-filtration construction is not
available for it. Finite presentation and even (10) do not replace that
input. No bound on the Krull dimension of the FA-26 ring is asserted.

## Boundary of the result

Theorem 2 supplies compatible epimorphisms and (6), rather than assuming
them from the independent numerical bounds. It does not lift coordinate
idempotents to \(\operatorname{End}_R(R^2)\), and it does not eliminate
the second generator. In the normal form, the kernel chain has
one-dimensional successive quotients; this is consistent with a ring of
Krull dimension two.

The compatible maps define a map into \(\prod_{i\ge1}M\) whose finite
coordinate projections are onto. They do not prove that this map is onto
the product. Nor do the finite-prefix annihilators provide a common
regular annihilator for an infinite sequence. No inverse-limit or
endomorphism-dimension inference is made.

Thus universal torsion cyclicity, two-generation of right ideals, and
exclusion of the nonsplit RC7 normal form remain unproved here. The
persisted conclusions are the compatible-presentation theorem, its exact
kernel sequences, the module-Noetherian sublinear bound, and the explicit
FA-26 torsion-generator obstruction. No formalization or historical
novelty claim is made.
