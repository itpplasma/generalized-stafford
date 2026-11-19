# A universal normal form for a counterexample to torsion cyclicity

## Setting and imported input

Let \(R\) be a nonzero simple unital right Noetherian ring. All modules and
ideals below are right modules and right ideals. A module is **Goldie-torsion**
if each of its elements is annihilated on the right by a regular element of
\(R\), where regular means neither a left nor a right zero divisor. Write
\(\mu(X)\) for the minimum number of generators of a finitely generated module
\(X\), and \(\operatorname{Kdim}X\) for its right Gabriel--Rentschler Krull
dimension, with \(\operatorname{Kdim}0=-1\). The radical of a module is the
intersection of its maximal proper submodules, and its socle is the sum of
its simple submodules.

We use the following ordinal dimension-drop input: if \(X\ne0\) is a
Noetherian completely faithful right \(R\)-module with
\(\operatorname{Kdim}X<\operatorname{Kdim}R_R\), then there is a cyclic
submodule \(C\subseteq X\) such that

\[
\operatorname{Kdim}(X/C)<\operatorname{Kdim}X.
\]

This is the right-module form of Lemma 4.1 in Jaikin-Zapirain--Lopez-Alvarez,
*On the space of Sylvester matrix rank functions*,
[arXiv:2012.15844v1](https://arxiv.org/pdf/2012.15844v1), printed p. 17
(PDF page index 16), applied to \(R^{\mathrm{op}}\); see the applicability check in
[the compression note, Section 3](source-retaining-compression-2026-11-01.md).
Here completely faithful means that every nonzero subquotient has zero
annihilator in \(R\). Simplicity supplies this condition. For a finitely
generated Goldie-torsion \(X\), the right Ore property gives a common regular
right annihilator \(c\) of a finite generating list. Thus \(X\) is a quotient
of a finite direct sum of copies of \(R/cR\). The regular self-embedding
\(R_R\longrightarrow R_R\), \(r\longmapsto cr\), gives

\[
\operatorname{Kdim}X\leq\operatorname{Kdim}(R/cR)
 <\operatorname{Kdim}R_R.
\]

Consequently the imported input applies to every nonzero finitely generated
Goldie-torsion right module used below. No finite Krull dimension, condition
on the centre, domain hypothesis, or left Noetherian hypothesis is imposed.

## Counterexample normal form

**Lemma.** Suppose that some finitely generated Goldie-torsion right
\(R\)-module is not cyclic. Then there are an ordinal \(\delta\geq1\) and a
finitely generated Goldie-torsion right \(R\)-module \(M\) with the following
properties:

1. \(M\) is not cyclic, and \(\operatorname{Kdim}M=\delta\) is the least Krull
   dimension of any noncyclic finitely generated Goldie-torsion right
   \(R\)-module.
2. \(M/L\) is cyclic for every nonzero submodule \(L\subseteq M\), including
   \(L=M\).
3. \(\operatorname{rad}M=0\) and \(\operatorname{Soc}M=0\).
4. For every positive integer \(r\), \(\mu(M^{\oplus r})=2\).

**Proof.** Choose a counterexample of least dimension and then a maximal
noncyclic quotient. Minimal dimension will turn cyclic dimension drop in
every finite direct power into an exact two-generator bound.

Let \(\delta\) be the least dimension of a noncyclic finitely generated
Goldie-torsion right module, and choose such a module \(T\) of dimension
\(\delta\). Since \(T\) is Noetherian, there is a submodule \(N\subseteq T\)
maximal subject to \(T/N\) being noncyclic. Put \(M=T/N\). Quotients preserve
finite generation and Goldie torsion. Monotonicity of Krull dimension and
the choice of \(\delta\) give \(\operatorname{Kdim}M=\delta\). Maximality of
\(N\) gives property 2.

We first prove the radical assertion without any hypothesis involving the
Jacobson radical of \(R\). Every proper submodule \(A\) of the finitely
generated module \(M\) lies in a maximal proper submodule: apply Zorn's lemma
to the proper submodules of \(M/A\), noting that a chain whose union contains
a finite generating list already contains the whole module. It follows that
\(\operatorname{rad}M\) is superfluous, meaning that
\(A+\operatorname{rad}M=M\) implies \(A=M\). If \(\operatorname{rad}M\ne0\),
property 2 makes \(M/\operatorname{rad}M\) cyclic. A lift \(x\) of a generator
then satisfies \(M=xR+\operatorname{rad}M\). Superfluity gives \(M=xR\),
contrary to the choice of \(M\). Hence \(\operatorname{rad}M=0\).

Suppose next that \(M\) contains a simple submodule \(S\). Property 2 gives
\(M=xR+S\) for some \(x\in M\). Choose a regular \(b\in R\) with \(xb=0\).
The simple nonzero module \(S\) is faithful, because its annihilator is a
proper two-sided ideal of the simple ring \(R\). Since \(b\ne0\), there is an
\(s\in S\) with \(sb\ne0\). Simplicity of \(S\) gives \(sbR=S\). For
\(z=x+s\) we have \(zb=sb\), so \(S\subseteq zR\), and hence
\(x=z-s\in zR\). Thus \(M=zR\), a contradiction. This proves
\(\operatorname{Soc}M=0\). A nonzero Noetherian module of Krull dimension zero
is Artinian and therefore has a simple submodule. Thus \(\delta\geq1\).

Fix \(r\geq1\). The finite direct sum \(M^{\oplus r}\) is a nonzero finitely
generated Goldie-torsion module of dimension \(\delta\). Apply the imported
dimension-drop input to obtain a cyclic submodule \(C_r\subseteq M^{\oplus r}\)
with

\[
\operatorname{Kdim}(M^{\oplus r}/C_r)<\delta.
\]

By the minimality of \(\delta\), the quotient \(M^{\oplus r}/C_r\) is cyclic.
A generator of \(C_r\) and a lift of a generator of this quotient generate
\(M^{\oplus r}\). Therefore \(\mu(M^{\oplus r})\leq2\). Projection onto one
coordinate maps \(M^{\oplus r}\) onto the noncyclic module \(M\), so
\(M^{\oplus r}\) is not cyclic. It follows that
\(\mu(M^{\oplus r})=2\), as required. The argument uses no uniform bound on
the dimensions of the quotients as \(r\) varies, including when \(\delta\)
is a limit ordinal. \(\square\)

## Scope

This lemma reduces a failure of universal torsion cyclicity to one module
with the four stated properties. It does not exclude such a module and
does not prove universal torsion cyclicity. The epimorphisms
\(R^2\twoheadrightarrow M^{\oplus r}\) supplied by property 4 may be chosen
independently for different \(r\); compatibility or lifting of coordinate
idempotents to \(\operatorname{End}_R(R^2)\) is not asserted.
