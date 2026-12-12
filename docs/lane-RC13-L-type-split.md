# Places split by type and the type-S separation step

Packets `Fable 3` and `Blind7 A1` of [idea-inbox.md](idea-inbox.md).
Dimension-one normal form as in [the orbit window](lane-RC13-G-orbit-window.md):
\(R\) simple right Noetherian, not Artinian, centre \(k=\mathbb F_q\),
\(0\to N\to M\to S\to0\), \(N=nR\) 1-critical, \(S\) simple,
\(D=D_S=\operatorname{End}_RS\), \(g\in M\setminus N\),
\(J=\{r:gr\in N\}\), \(e=1+J\in S=R/J\). A place is a maximal submodule
\(Y\subset N\). The candidate \(g+x\), \(x\in N\), generates \(M\) iff
\((g+x)J=N\).

## 1. Fable 3: type split (proved, new to the ledger)

With \(L_Y=\{x\in N:xJ\subseteq Y\}\) and \(B_Y=\{x:(g+x)J\subseteq Y\}\):

1. \(B_Y\) is empty or a coset \(x_Y+L_Y\), nonempty iff \(M/Y\) splits.
2. \(L_Y/Y=\{s\in N/Y:sJ=0\}\cong\operatorname{Hom}(S,N/Y)\), which is
   \(0\) if \(N/Y\not\cong S\) and \(\cong D\) (additively) if \(N/Y\cong S\).
3. In the window \(g+n\lambda(z)\), \(\lambda\in F=k[t]/(f)\), \(\deg f=d\):
   a place of another type kills at most one candidate, since two would
   give \(n\in Y\) (this uses \(nR=N\)). A type-S place kills a coset of
   \(F_Y=\{\lambda:n\lambda(z)\in L_Y\}\), a \(k\)-subspace injecting
   \(k\)-linearly into \(D\) (not shown to be a subfield, and the count needs
   only \(|F_Y|\le\min(q^d,|D|)\)), and \(F_Y=F\) iff \(PJ\subseteq Y\),
   \(P=nk[z]\).
4. For a finite \(k\)-subspace \(V\subseteq N\) and
   \(T_V=g(J\cap\operatorname{ann}V)\subseteq(g+v)J\) for all \(v\in V\):
   \(\#\text{bad}\le|V|\sum_{\text{split }Y\supseteq T_V}q^{-\operatorname{rank}_YV}\),
   \(\operatorname{rank}_YV=\dim_k V/(V\cap L_Y)\).
5. Badness depends on \(x\) only, so unions and intersections of windows
   add no condition beyond the subspace window of SJ-18/SJ-26.

The correction to DI-111/DI-113 is one of wording: the count of maximal
submodules \(X\subset M\) there is correct, but all \(X\) over one type-S
place share the trace \(Y=X\cap N\), and \(M/Y\cong S\oplus S\) has \(|D|\)
complements, so one place can carry up to \(\min(q^d,|D|)\) bad candidates.
`frontier.py dup` returns only the window notes, SJ-18 and DI-111/113.
CF-43's sharp example counts traces \(W\cap N\) of subspaces of \(Mt\) and
PR-75 separates annihilator spaces of two right ideals. Neither states the
split.

**Status: WALL.** Combining windows is the subspace window. The remaining
implication is a \(V\) with \(\sum_{\text{split }Y\supseteq T_V}q^{-\operatorname{rank}_YV}<1\).

## 2. Blind7 A1: type-S separation

\(H=\operatorname{im}(\operatorname{Hom}(M,S)\to\operatorname{Hom}(N,S))\), a
left \(D\)-space, \(V(a)=\{\varphi(a):\varphi\in H\}\),
\(B(a)=\{\varphi\in H:\varphi(a)\in De\}\).

| Check | Verdict |
| --- | --- |
| (i) split type-S places = kernels of \(H\setminus0\), kernels equal iff \(D^\times\)-proportional, \(S[J]=De\) | Correct. The extension argument works for every type: split places of type \(T\) are the kernels of \(H_T=\operatorname{im}(\operatorname{Hom}(M,T)\to\operatorname{Hom}(N,T))\) |
| (5) type-S condition \(PJ\not\subseteq Y\) at \(d=1\), \(P=ka\) | Correct: \(aJ\subseteq\ker\varphi\iff\varphi(a)\in De\) |
| (ii) bound (6) \(\dim_DB(a)\le\ell(N/aR)+1\) | Correct: \(\ker ev_a\hookrightarrow\operatorname{Hom}(N/aR,S)\), \(ev_a(B(a))\subseteq De\) |
| (iii) minimisation (7)-(12) | Correct: \(B(a+br)=B(a)\cap\ker ev_b\) under (2),(3), strict by (1), \(a+br\ne0\) |
| (iv) collapse to UM-24 | No collapse. \(B(a)=0\) is vacuous when \(H=0\), so it cannot imply a generator, and in ring (ii) the construction stays in \(c^2B\) with \(y\operatorname{ann}(c)\subseteq c^2B\) |
| (v) ring (ii) proof via \(t_j\), (14), (16) | Correct (shortest-dependence lemma over \(E=K^\sigma\), \(D\) preserves \(WK\) and each \(U_I\)). Ring (ii) is covered by PR-7, so this is a positive control only |

**New: (13) holds whenever \(\dim_DH<\infty\).** Then \(A=V(a)+De\) and
\(C=V(b)\) are finite-dimensional over \(D\), while \(\dim_DS=\infty\)
(otherwise density makes \(R\) Artinian). Choose a \(D\)-basis
\(c_1,\dots,c_m\) of \(C\) and \(y_1,\dots,y_m\) independent modulo \(A\).
Jacobson density gives \(r\in R\) with \(c_ir=y_i\), so \(Cr\cap A=0\) and
\(r\) is injective on \(C\). Hence \(B(a)=0\) for some \(a\ne0\). Since
\(\ker ev_a\) is finite-dimensional, \(\dim_DH=\infty\) forces
\(\dim_DV(b)=\infty\) for every \(b\), and density no longer applies.
\(\operatorname{Hom}(N,S)\) can be infinite-dimensional: in \(A_2(\mathbb C)\)
with \(N=A/x_1A\) and a point module \(S\), \(S[x_1A]\supseteq\mathbb C[\partial_2]\)
([W29-U](lane-W29-U-common-simple-quotients.md)).

**Status: WALL.** The step is correct and proved for \(\dim_DH<\infty\).
The covering question (13) is open only for \(\dim_DH=\infty\). The count
in §3 still remains.

## 3. Combined reduction

The two packets do **not** reduce (H1) to (A)+(B) as stated, for two reasons.

1. **Type S still needs a count.** \(B(a)=0\) gives only
   \(\operatorname{rank}_Y\ge1\) at each split type-S place, i.e.
   \(|F_Y|\le q^{d-1}\) in any window through \(a\). Each such place still
   kills a fraction \(1/q\) of the candidates for every \(d\). So fewer than
   \(q\) split type-S places over \(T_V\) are needed, unless \(B(v)=0\) holds
   for all \(v\in V\setminus0\) (full rank). That would need a
   \(d\)-dimensional minimisation, and Blind7 gives one vector only.
2. **The minimiser need not generate \(N\).** For \(a\in Y\) with
   \(N/Y\not\cong S\) split, \(\operatorname{rank}_Y(ka)=0\), and such a place
   kills all candidates or none. Item 3 of §1 assumed \(nR=N\).

The correct form is: (H1) follows from (A) the covering statement (13) for
the window vector \(a\) (proved if \(\dim_DH<\infty\)), together with
(B') a window \(V\ni a\) such that the rank-weighted count of split places
over \(T_V\) is below 1 for all types, including type S. At
\(\dim V=1\) and \(\ell(N/T_V)=0\), (B') is
\(\operatorname{ann}(a)+\operatorname{ann}(g)=R\), the UM-24 comaximal pair.
In general it is the aggregate place count missing in DI-111, SJ-26 and
DI-113 (H1). So (B') is a recorded wall. (A) is new and not a recorded
wall, but it does not remove the hard part.

Open: is \(\dim_{D}\operatorname{Hom}(N,S)<\infty\) for every 1-critical
\(N\) and simple \(S\) in the DI-86 domain? A yes settles (A) there, and
the residual problem is then (B') alone.
