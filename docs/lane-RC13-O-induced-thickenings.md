# Induced thickenings: bounded tops are proved, the class is covered by PR-83

Packet `Blind11 A1` of [idea inbox](idea-inbox.md#blind11-a1-low-effort),
ledger row `DI-122`. Verdict: the constant-top lemma and the chain criterion
are correct and give a structural rigidity lemma RL for `DI-120`. Every ring
of the packet's class that is simple is already covered by
[PR-83](lane-W34-L-skew-laurent.md), for all finitely generated Goldie-torsion
modules and every T-rank. The class does not contain the `DI-86` domain, and
there the relevant module has positive coefficient rank, so `I = 0`.

## Setting

\(T\) commutative Noetherian domain, \(\alpha\in\operatorname{Aut}T\),
\(R=T[w^{\pm1};\alpha]\), every maximal ideal of \(T\) with infinite
\(\alpha\)-orbit, \(\operatorname{Ind}V=V\otimes_TR\), \(S(\mathfrak m)=\operatorname{Ind}(T/\mathfrak m)\).
\(M=gR+yR\) finitely generated, \(I=\operatorname{ann}_T(y)\),
\(H=\operatorname{ann}_T(y+gR)\), \(J=\{b\in T: gb\in gIR\}\),
\(t_k=\) length of the top of \(M/yf^kR\).

## 1. Checked steps

1. \(S(\mathfrak m)|_T=\bigoplus_j T/\alpha^{\pm j}(\mathfrak m)\) with pairwise
   distinct, hence comaximal, annihilators. The Chinese remainder theorem cuts
   a nonzero vector to one component, \(w^{\mp j}\) moves it to \(1\otimes1\),
   so \(S(\mathfrak m)\) is simple. Correct.
2. \(B_k=T/(I+f^kT)\) is Artinian when \(\dim T/(I+fT)=0\), with the same
   \(d\) maximal ideals for all \(k\ge1\). \(R\) is free as a left
   \(T\)-module, so \(\operatorname{Ind}\) is exact and every map
   \(\operatorname{Ind}B_k\to S\) restricts to \(B_k\to S|_T\) (semisimple),
   which kills \(\operatorname{rad}B_k\). Hence
   \[
   \operatorname{rad}\operatorname{Ind}B_k=\operatorname{Ind}\operatorname{rad}B_k,\qquad
   \operatorname{top}\operatorname{Ind}B_k\cong\textstyle\bigoplus_{\mathfrak m\in\operatorname{Max}B}S(\mathfrak m). \tag{1}
   \]
   Correct, also when two \(\mathfrak m\) lie in one orbit (then isomorphic
   summands).
3. \(1\otimes r\mapsto yr\) is a well-defined surjection
   \(\operatorname{Ind}B_k\to yR/yf^kR\), since \(yI=0\). Top length is
   subadditive on short exact sequences, so
   \[
   t_k\le \operatorname{top}(M/yR)+d. \tag{2}
   \]
4. If \(z=f+h\in\operatorname{ann}_R(g)\) with \(h\in IR\), then
   \(yf^kh=0\) because \(T\) is commutative, so \(yf^kz=yf^{k+1}\) and
   \(y_k=yf^k\) is a `DI-120` chain. \(f\in J\) gives exactly such \(z\).
5. \(fT+H=T\) makes \(f\) a unit on \(\bar yT\cong T/H\subseteq M/gR\), so
   \(gR+yf^kR=M\) for all \(k\).

Thus criterion (9) of the packet (\(\dim T/(I+fT)=0\), \(f\in J\),
\(fT+H=T\), \(M=gR+yR\)) gives a chain with condition (a) of `DI-120` and
bounded tops, and `DI-120` gives a generator \(g+yf^k\). Simplicity of \(R\)
and T-torsion of \(M\) are not used. The construction of \(f\) in Section 4 of
the packet (translate \(g\) to \(gw^n\), take \(f\in\alpha^{-n}(\operatorname{ann}_Tg)\),
\(f\equiv1\) mod \(H\), coset prime avoidance off the curve components of
\(I\)) is correct given (15) and (16). If \(R\) is simple, \(T\) has no
\(\alpha\)-periodic height-one prime, so (16) holds for all but finitely many
\(n\). Condition (15) needs the finite-intersection hypothesis.

Hand example: \(M=\operatorname{Ind}(T/(u-1))\), \(g=e(v-1)w^{-1}\),
\(y=e(v-2)\), \(f=t_0uv-1\), \(H=(u-1,v-1)\), \(f\equiv t_0-1\) mod \(H\),
\(d=1\), \(t_k=2\) for \(k\ge1\). Recomputed, agrees with the packet.

## 2. T-torsion modules of dimension one exist

The claim "T-torsion over \(T[w^{\pm1};\alpha]\) with infinite orbits implies
finite length" is false. In \(M=\operatorname{Ind}(T/P)\), \(P\) a
height-one prime with infinite orbit, the components of a nonzero element sit
on distinct curves \(V(\alpha^j P)\). An element of \(T\) vanishing on all but
one of them cuts the element to \(aw^j\), \(a\in T/P\) nonzero, so every
nonzero submodule contains a translate of \(\operatorname{Ind}(aT/P)\) and
\[
M/\text{(submodule)}\ \twoheadleftarrow\ \operatorname{Ind}\big(T/(P+aT)\big)\ \text{of finite length}. \tag{3}
\]
So \(M\) is T-torsion and 1-critical. Finite length holds only when every
element has a zero-dimensional T-support.

## 3. Prior coverage

[PR-83](lane-W34-L-skew-laurent.md) proves the affine identity
\(1=dU+(B+Ha)dV\) in every simple \(C[z^{\pm1};\sigma]\) with \(C\)
semiprime right Noetherian whose essential right ideals contain nonzero
two-sided ideals, which includes every commutative Noetherian domain.
Hence every finitely generated Goldie-torsion module over a simple
\(R=T[w^{\pm1};\alpha]\) is cyclic, whether T-torsion or of positive T-rank.
A T-torsion module is Goldie-torsion because nonzero elements of \(T\) are
regular in the domain \(R\). For non-simple \(R\) the question is outside the
programme. The packet's class theorem is therefore not new, and its open case
"\(N\) of positive T-rank" is also covered by PR-83.

## 4. Relation to the DI-86 domain

The `DI-86` domain is \(R=T[w^{\pm1};\sigma]\) with
\(T=C[z^{\pm1};\theta]\) noncommutative, \(C=k[u_1^{\pm1},u_2^{\pm1}]\),
i.e. a \(\mathbb Z^2\)-crossed product over the commutative \(C\). Steps
1-5 transfer to \(C\) and \(\mathbb Z^2\) verbatim provided every maximal
ideal of \(C/(I+fC)\) has trivial stabilizer: with a nontrivial stabilizer
\(\operatorname{Ind}(C/\mathfrak m)\) contains a skew Laurent ring over a
field and has infinite top. The fixed point \(\mathfrak m_0=(u_1-1,u_2-1)\)
of \(\sigma\) shows such stabilizers occur. The module
\(K=R/(w-1)R\cong T\) of `DI-86` is free over \(C\), so \(I=0\) for every
\(y\in K\) and the lemma does not apply.

## Open

- RL for \(y\) with \(\operatorname{ann}_C(y)=0\) (positive coefficient rank),
  the case of the `DI-86` module.
- \(C\)-torsion modules over the `DI-86` domain: the transfer above gives a
  conditional criterion when the points of \(C/(I+fC)\) have trivial
  \(\mathbb Z^2\)-stabilizer and a translate of \(\operatorname{ann}_C(g)\)
  avoids the support of \(H\). Neither condition is checked there.
