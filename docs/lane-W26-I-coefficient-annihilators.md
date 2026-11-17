# Prescribed generators from a common coefficient annihilator

Let \(R\) be a simple right Noetherian ring and \(K\) an infinite commutative
subfield with the same identity. Modules are right modules. Write
\(C=\{b\in R:bc=cb\text{ for all }c\in K\}\). An element is regular if it is a
non-zero-divisor on both sides. Assume that, for each \(t\in R\), the space
\(KtK\) of finite sums of \(c t c'\), \(c,c'\in K\), has finite dimension
as a right \(K\)-vector space. This holds, for example, if every element
of \(R\) is a finite sum of elements \(v\) satisfying \(Kv=vK\) with
\(v\) a unit. It also holds for a skew Laurent extension of a ring with
central subfield \(K\) when its automorphism preserves \(K\).

A module is Goldie-torsion if each of its elements has a regular right
annihilator. Call a module 1-critical if it has infinite length and all
its proper quotients have finite length.

**Theorem 1.** Let \(N\) be a finitely generated 1-critical Goldie-torsion
module. Suppose every nonzero proper quotient of \(N\) has finitely many
maximal submodules. This holds in particular if all simple quotients of
\(N\) have finite endomorphism rings. Suppose \(N\) has a nonzero submodule
\(L\) such that every finite list in \(L\) has a common regular right
annihilator in \(C\). Then for every \(x\in N\) and every \(0\ne t\in R\)
there exists \(h\in N\) with \(N=(x+ht)R\).

In the skew Laurent ring \(R=T[w^{\pm1};\alpha]\), where \(T\) is a right
Noetherian domain, \(K\subseteq Z(T)\) and \(\alpha(K)=K\), the annihilator
hypothesis follows from the existence in \(N\) of one nonzero element killed
by a nonzero element of \(T\). Indeed the \(T\)-torsion elements form an
\(R\)-submodule by the right Ore property and conjugation by \(w\). The same
Ore property supplies the common annihilator in \(T\subseteq C\).

## 1. Images of a coefficient field

**Lemma 2.** Let \(s\) belong to any right \(R\)-module and let \(t\in R\).
If \(st\ne0\), the additive map \(F(c)=sct\) on \(K\) has infinite image.

*Proof.* The multiplicative translates \(F_a(c)=F(ca)\), for \(a\in K\),
lie in a finite-dimensional right \(K\)-space of functions on \(K\). Indeed
\(a t\) belongs to \(KtK\), and \(v\mapsto(c\mapsto scv)\) is right
\(K\)-linear. Finitely many evaluations determine a function in that
space, since a nonzero common kernel of evaluations can be made smaller
by adding a point where one of its functions is nonzero. If \(F(K)\)
were finite, these evaluations could distinguish only finitely many
\(F_a\). But \(F_a-F_b=F_{a-b}\), and \(F_{a-b}\) takes the value \(st\)
at \(c=(a-b)^{-1}\) whenever \(a\ne b\). This contradicts infinitude of
\(K\). \(\square\)

## 2. The common annihilator

*Proof of Theorem 1.* We keep one cyclic submodule inside every candidate
and choose a coefficient that generates the quotient by that submodule.
First take \(x=0\). Simplicity gives \(RtR=R\), so some \(h\in L\) has
\(y=ht\ne0\). If \(yR=N\) we are done. Choose a right \(K\)-basis
\(v_1,\ldots,v_s\) of \(KtK\). Take a regular \(b\in C\) killing all
\(hv_i\) on the right. Since \(b\) commutes with \(K\),

$$
 hctb=0 \qquad(c\in K).                                             \tag{1}
$$

The quotient \(N/yR\) has finite length. Finite-length prescribed
generation applied to its nonzero tail \(tb\) gives \(k\in N\) such that

$$
 N=yR+mR, \qquad m=ktb\ne0.                                       \tag{2}
$$

[Finite-length prescribed generation, §3](hereditary-monoform-obstruction-2026-10-31.md)

Every \(u_c=hct+kt\) satisfies \(u_cb=m\). Thus \(u_cR\) contains \(mR\).
There are only finitely many maximal submodules \(P\) containing \(mR\).
For each of them \(y\notin P\) by (2). In \(N/P\), Lemma 2 applied to
\(h+P\) shows that \(c\mapsto hct+P\) has infinite image. The set of
\(c\) with \(u_c\in P\) is empty or a coset of an additive subgroup of
infinite index. Finitely many such cosets cannot cover \(K\). The resulting
\(u_c=(hc+k)t\) generates \(N\). For general \(x\), take regular \(b_0\)
with \(xb_0=0\), and use the zero-offset case at \(t b_0\ne0\).
Then \((x+ht)b_0=htb_0\) generates \(N\). \(\square\)
[Finite coset avoidance, §2](ideal-exchange-2026-10-31.md)

## 3. Finite integer dimension

Let \(M=R/I\), where the right ideal \(I\) contains a regular element.
Dimension is right Gabriel–Rentschler Krull dimension. At integer level
\(e\ge0\), let \(F_e\) be the functor from Goldie-torsion modules to the
Gabriel quotient by modules all of whose finitely generated submodules have dimension less than \(e\), and \(G_e\) its
section functor. When \(X\) is finitely generated and has dimension at most \(e\), \(F_eX\) has
finite length and its vanishing means \(\dim X<e\). For \(J\supseteq I\)
with \(\dim R/J\le e\), write \(q_J\in G_eF_e(R/J)\) for the image of
\(1+J\) under the adjunction unit. A test \((e,J)\) asks that the image
of \(g+J\) generate \(F_e(R/J)\) in this quotient category, meaning that the image of the cyclic submodule is the whole object. Equivalently
\(G_e(\pi)(q_Jg)\ne0\) for every epimorphism \(\pi\) onto a simple
quotient, with one representative per kernel.
[Strata and tests, §§2–3](core-theorem.md)

**Theorem 3.** Suppose \(D=\dim M\) is a nonnegative integer and every
finite list in \(M\) has a common regular right annihilator in \(C\).
Suppose that, for every \(0\le e<D\) and \(J\supseteq I\) with
\(\dim R/J\le e\), the object \(F_e(R/J)\) has finitely many maximal
subobjects. Then for every \(f\in R\) and \(0\ne t\in R\) some \(H\in R\)
satisfies \(I+(f+Ht)R=R\).

*Proof.* We vary the first source in the ordinary two-call descent.
For \(1\le j\le D+1\), let the induction assertion be that for every
nonzero \(t\) and finite list of tests at levels below \(D\), some
\(y=Ht\) passes them and \(\dim R/(I+yR)\le D-j\). The base \(j=1\)
uses the finite-test source selection over an arbitrary centre, including
the test at \((D,I)\). This base allows an arbitrary finite-length top
at level \(D\). For \(D=0\) it gives the conclusion directly.
[Centre-free base, Theorem 1](lane-W13-E1-natural-pencil.md)

For a step put \(e=D-j\ge0\). Choose \(y=Ht\) by the induction assertion.
If \(J=I+yR\) already gives dimension less than \(e\), keep \(y\).
Otherwise take a regular \(b\in C\) killing the images of the finitely
many \(Hv_i\) in \(M\), for a right \(K\)-basis of \(KtK\). As in (1),
\(Hctb\in I\) for every \(c\in K\). Apply the same induction assertion
with tail \(tb\) and the test \((e,J)\). It gives \(g=H_2t\) such that
\(Q=I+gbR\) has quotient dimension at most \(e\) and \(gb\) passes
\((e,J)\). Consequently \(y\) passes \((e,Q)\), since
\(F_e(R/(J+Q))=0\). [Two-call descent, §4, steps 1–4](core-theorem.md)

For each old test and for \((e,Q)\), take one simple quotient map per
maximal subobject. There are finitely many. If \(q\) is the image of the
corresponding unit germ under its section map, then \(qHt=qy\ne0\).
Lemma 2 makes \(c\mapsto qHct\) an additive map with infinite image.
A single \(c\in K\) therefore makes \(q(Hct+g)\ne0\) for every selected
map. Set \(y'=Hct+g=(Hc+H_2)t\). Since \(y'b\equiv gb\pmod I\),
\(Q\subseteq I+y'R\). The new quotient has dimension at most \(e\) and
zero image under \(F_e\), so its dimension is less than \(e\).
This proves the induction. At \(j=D+1\) the quotient is zero.
A regular right annihilator of \(f+I\) handles the offset as in §2.
\(\square\)

The common-annihilator hypothesis can fail even for a torsion module over
a skew Laurent ring. If \(T=K\), \(R=K[w^{\pm1};\sigma]\) and \(\sigma\)
has infinite order, \(N=R/(w-1)R\) is one-dimensional over \(K\) and
torsion-free over \(T\). The general critical-source problem still includes
such coefficient-torsion-free modules of infinite length, and simple
rings admitting no infinite coefficient field with the stated property.
