# Pairwise generating subspaces: deficit-one rank at every place

Packet `Blind8 A1` of [idea-inbox.md](idea-inbox.md). Setting and notation as
in [the type split](lane-RC13-L-type-split.md): \(R\) simple right
Noetherian, not Artinian, centre \(k=\mathbb F_q\), \(0\to N\to M\to S\to0\),
\(N\) 1-critical, \(S=R/J\) simple, \(D=\operatorname{End}_RS\),
\(g\in M\setminus N\), \(J=\{r:gr\in N\}\), places \(Y\) maximal in \(N\),
\(L_Y=\{x\in N:xJ\subseteq Y\}\). Fix a nonzero proper submodule \(U\subset N\).

## 1. Construction (section 2): gap and repair

**Lemma 1.** For every \(d\ge1\) there is a \(d\)-dimensional \(k\)-subspace
\(E\subseteq U\) with \(aJ+bJ=U\) for every independent pair \(a,b\in E\).

The packet's proof avoids \(E+H_Z\) for all \(Z\in F\), the maximal
submodules of \(U\) over some \(aJ\), and needs \(F\) finite. That fails
whenever \(\operatorname{top}(U/aJ)\) has a simple \(P\) of multiplicity
\(\ge2\) with \(D_P=\operatorname{End}P\) infinite. **Repair** (no finiteness
needed, any centre): \(U/aJ\) has finite length, so
\(aJ+(b+c)J=U\) iff the image of \(b+c\) in \(\operatorname{top}(U/aJ)\)
generates that top through \(J\). For a tuple \(\beta\in P^m\) of a simple
\(P\), \(\beta J=P^m\) iff the components of \(\beta\) are \(D_P\)-independent
modulo \(P[J]\), where \(P[J]=0\) if \(P\not\cong S\) and \(P[J]=De\) if
\(P\cong S\). Let \(\Phi:U\to Q=\bigoplus_{a}\operatorname{top}(U/aJ)\),
over the finitely many lines \(ka\subseteq E\), and
\(Q'=\Phi(U)=\bigoplus_iP_i^{n_i}\). Each projection
\(\pi_a:Q'\to\operatorname{top}(U/aJ)\) is onto, hence a full-row-rank
\(D_i\)-matrix on each isotypic part. Choose the \(P_i\)-part of
\(\Phi(b)\) with components \(D_i\)-independent modulo
\(X_i=P_i[J]+\sum_{c\in E}D_i\cdot(\text{components of }\Phi(c)_i)\), a
finite-dimensional \(D_i\)-space. This is possible because
\(\dim_{D_i}P_i=\infty\) (density, \(R\) not Artinian). Then the components of
\(\pi_a\Phi(b+c)\) are independent modulo \(P_i[J]\) for all \(a\ne0\),
\(c\in E\), so \(aJ+(b+c)J=U\), and \(b\notin E\) (take \(c=-b\)). Row
reduction (section 2) finishes the induction. The repair is the
\(D_i\)-independence device of the packet's own section 3.

## 2. Base point and rank (sections 3, 4)

Put \(I=J\cap\operatorname{ann}E\) (contains a regular element) and
\(T=(g+x_0)I\). Section 3 is correct: the corrections \(r\mapsto pr\),
\(p\in P_i\), form a \(D_i\)-space \(\cong P_i/P_i[I]\) of infinite dimension
(finite-rank elements form an ideal), and \(D_i\)-independent coordinate maps
\(I\to P_i^{m_i}\) are onto. It is the finite-length statement of PR-16 and
DI-110 applied to \(N/U\), used only modulo \(U\).

Section 4 is correct. \(T+U=N\) gives \(U\not\subseteq Y\) for every place
\(Y\supseteq T\), so \(\dim(E\cap L_Y)\le1\) and, for every type,
\[
\sum_{\text{split }Y\supseteq T}q^{-\operatorname{rank}_YE}
 =q^{-d}\bigl(P(T)+(q-1)P_1(T)\bigr),\qquad
P(T)+(q-1)P_1(T)<q^d\ \Rightarrow\ \exists v\in E:\ (g+x_0+v)J=N. \tag{7a}
\]
\(P(T)\) is infinite when \(\operatorname{top}(N/T)\) has a split simple of
multiplicity \(\ge2\) with infinite endomorphism ring, so (7a) is useful only
with finite endomorphism rings or multiplicity one.

## 3. Collapse, test rings

No collapse: \(E\subseteq U\subsetneq N\), so
\(a\operatorname{ann}(g)\subseteq U\ne N\) and no \(a\in E\) generates \(N\),
so no UM-24 pair arises. \(P(T)=0\) means \(T=N\), which is itself a generator.

Ring (i) has no 1-critical \(N\) (packet section 5). Ring (ii) is a field
crossed product (PR-7), so its fixed-annihilator window
\(E_d=F_p\langle s_0^jc\rangle\) is a positive control only. It uses the
infinite endomorphisms \(F_p(s_0)\subseteq\operatorname{End}_RN\), the
mechanism already recorded in SJ-18 and SJ-24. Under the width bound of the
DI-86 domain, \(\operatorname{ann}E_d\) has width \(\ge d\), so \(T_d\) moves
with \(d\).

## 4. Verdict

**Status: WALL.** Lemma 1 (repaired) and (7a) are proved in general. They
settle the rank half of DI-116's reopen condition with deficit one: uniform
rank \(d-1\) at every place over \(T_d\), including places created by
\(\operatorname{ann}E_d\). SJ-26 gives only rank \(\ge m\) on windows of
uncontrolled dimension. The remaining statement,
\(P(T_d)+(q-1)P_1(T_d)<q^d\) for some \(d\) and choices, is a pure count of
places. It is not new. It is (B') with ranks removed, and it is the
maximal-submodule count of DI-111 and UM-22 (\(h(F)<q^r\)). Through
\(\operatorname{top}(N/T_d)\), it asks for subexponential growth in \(d\) of
the split simple types and bounded multiplicities of split simples with
\(|D|\ge q\).

Reopen with a bound on \(\operatorname{top}(N/T_d)\) for
\(T_d=(g+x_d)(J\cap\operatorname{ann}E_d)\) in the DI-86 domain. Cheapest
falsifier: \(P(T_d)+(p-1)P_1(T_d)\) at \(d=2,3,4\) there.
