# One integral multiplier on finitely many quotient rings

Let \(A\) be a nonzero simple right Noetherian ring with infinite centre
\(k\) and classical right quotient ring \(Q\). A regular element is a
non-zero-divisor on both sides. Let \(S_i\), for finitely many indices
\(i\), be right Noetherian rings with \(A\subseteq S_i\subseteq Q\),
all with the same identity. Choose right ideals \(I_i\subseteq S_i\)
containing units of \(Q\). Suppose the right Gabriel–Rentschler Krull
dimension of each \(S_i/I_i\) is a finite integer or the module is zero.

**Theorem.** For arbitrary \(f_i,t_i\in S_i\) with \(t_i\ne0\), some
\(H\in A\) satisfies
\[
                       I_i+(f_i+Ht_i)S_i=S_i\quad\text{for all }i.       \tag{1}
\]
The ideals, offsets, tails and intermediate rings can all differ.
In particular the new multiplier has no denominator in any chart.

*Proof.* Use the finite-dimension descent in the intermediate rings,
restricting its additive choices to the original ring. The proof needs
two common choices: a right denominator for the first sources and a
central scalar for the final pencils.

Each \(S_i\) is simple: a nonzero element of a two-sided ideal has
a nonzero right multiple in \(A\) by denominator clearing, so its
contraction to \(A\) is a nonzero two-sided ideal.
Every regular element of \(S_i\) is invertible in \(Q\). Indeed a singular
matrix in the simple Artinian ring \(Q\) kills a nonzero matrix on the
right. Clearing its right denominator in \(A\) gives a nonzero vector
of \(A\) killed on the right. Conversely a unit of \(Q\) is regular in
every subring containing it. Thus the classical quotient ring of each
\(S_i\) is \(Q\). The field \(k\) commutes with \(Q\).

For one \(S=S_i\), let \(W\) be a Goldie-torsion right \(S\)-module:
each vector has a regular right annihilator. Let a division ring \(D\)
act on its left, commuting with \(S\). For \(0\ne w\in W\) and
\(0\ne u\in S\),
\[
           wAu\text{ spans an infinite-dimensional left }D\text{-space}. \tag{2}
\]
Choose a regular \(v\in A\) with \(uv\in A\). Every finite list
in \(W\) has a common regular right annihilator in \(S\) by the Ore
condition. Clearing its right denominator gives one in \(A\). If
\(wAu\) had finite-dimensional span, so would \(wAuv\). An annihilator
\(r\in A\) of a basis would give \(wA(uvr)=0\). The ideal
\(\{a\in A:wAa=0\}\) is proper since \(w\ne0\), hence zero by
simplicity. But \(uvr\ne0\) as \(v,r\) are regular. This proves (2).

We use the finite tests in [the fixed-ideal theorem, §§3–4](core-theorem.md).
At an integer level \(e\) take the quotient of the torsion category
by modules all of whose finitely generated submodules have dimension
below \(e\). The image of a finitely generated torsion module of
dimension at most \(e\) has finite length there. A germ is epic if
its cyclic submodule generates the given object in this quotient
category. A test specifies a finite-length object, an epic germ
\(q\), an arbitrary germ \(z\) and a regular right factor \(c\);
a source \(y\) passes when \(z+qyc\) is epic.
For the image of 1 in \(S/J\) of dimension at most \(e\),
testing a source \(y\) means \(\dim S/(J+yS)<e\).
In the proof of core Lemmas 3.5–3.6 the only use of the multiplier range
in a given simple component is the escape assertion of Lemma 3.4.
Equation (2) supplies it for \(H\in A\). The subsequent rank improvement
and adjoining of one more test use addition and scalars from an infinite
central field. These operations stay in \(A\), and a finite union of
bad scalar sets from the different components and rings remains finite.
Thus a single \(H\in A\) passes any finite list of these tests, with the
specified \(f_i,t_i\) in their own rings. Each passed test persists on
a pencil through that choice for all but finitely many scalars of \(k\).

Let \(e\) initially be the maximum of the dimensions, omitting zero
modules. If none remain there is nothing to prove. With any finite
list of tests one can now choose first sources \(y_i=f_i+Ht_i\) with
residuals \(S_i/(I_i+y_i S_i)\) of dimension at most \(e\).
Suppose this assertion holds at a given \(e\ge0\) for every set of
offsets, tails and tests. Put \(J_i=I_i+y_iS_i\). Take an invertible
\(d_i\in I_i\) in \(Q\) and a common regular right denominator
\(b\in A\) for all \(d_i^{-1}y_i\), so \(y_i b\in I_i\). Apply the
assertion at level \(e\) with zero offsets and tails \(t_i b\ne0\),
requiring generation at the top of each \(S_i/J_i\) of dimension \(e\).
Writing \(g_i=K t_i\) for the resulting common \(K\in A\), we have
\[
 Q_i=I_i+g_i b S_i,\qquad
 \dim S_i/Q_i\le e,\qquad \dim S_i/(Q_i+y_i S_i)<e.                    \tag{3}
\]
The last quotient also has dimension below \(e\) when \(S_i/J_i\)
already did, since it is a quotient of \(S_i/J_i\).

By (3), \(y_i\) generates the top of \(S_i/Q_i\) at level \(e\).
Choose \(0\ne\lambda\in k\) preserving all these tests and the
original tests at \(y_i+\lambda g_i\). Then
\[
      \lambda g_i b=(y_i+\lambda g_i)b-y_i b\in I_i+(y_i+\lambda g_i)S_i.
                                                                            \tag{4}
\]
Consequently this right ideal contains \(Q_i\) and its quotient has
dimension below \(e\). This proves the induction step with multiplier
\(H+\lambda K\in A\). At dimension below zero all residuals vanish.

**A prescribed highest term.** Let \((F_j A)_{j\in\mathbb Z}\) be
increasing \(k\)-subspaces with union \(A\). Suppose a family
\(h_m\in F_m A\setminus F_{m-1}A\) is given for arbitrarily large
integers \(m\). In (1) one may require, for any prescribed lower
bound \(m_0\),
\[
               H\in \alpha h_m+F_{m-1}A,\qquad
                    0\ne\alpha\in k,\quad m\ge m_0.                    \tag{5}
\]
Indeed, in the initial test selection choose any passing multiplier
\(H_0\); then take \(m\ge m_0\) high enough that \(H_0\in F_{m-1}A\).
Pencil stability preserves all tests at \(H_0+\alpha h_m\) for some
nonzero \(\alpha\). Carry (5), with *every* lower bound, through
the dimension induction. In its second call choose the bound high
enough that the first multiplier belongs to \(F_{m-1}A\) for every
allowed second index \(m\). The multiplier \(H+\lambda K\) then
has the required highest term because \(\lambda\ne0\). The family
\(h_m\) remains fixed when the intermediate offsets and tails change.

**A single coefficient localization.** Suppose \(A\) is a domain and
the powers of a nonzero \(c\in A\) admit a two-sided Ore localization
\(S=A[c^{-1}]\). Given \(0\ne d\in A\), assume
\[
           \dim_S S/dS<\infty,\qquad dA+c^jA=A\quad(j\ge1),             \tag{6}
\]
where the dimension bound means a finite integer or the zero module.
Then for every \(f,t\in A\) with \(t\ne0\), some \(H\in A\) has
\(dA+(f+Ht)A=A\). Indeed \(S\) is simple right Noetherian:
nonzero two-sided ideals meet \(A\) by right clearing and right ideals
are generated by their contractions. Equation (1) gives an integral
source generating with \(d\) over \(S\). Clear the two local cofactors
on the right by a common power of \(c\). The resulting global right
ideal contains that power as well as \(d\), so (6) gives the claim.
The second condition is equivalent to saying that no nonzero cyclic
right quotient of \(A/dA\) vanishes after this localization.
