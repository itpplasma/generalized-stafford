# Blind5 A1: companion action of one annihilator on a window (DUPLICATE of UM-24)

This note executes packet `Blind5 A1` of [idea-inbox.md](idea-inbox.md) in the
dimension-one G2 normal form: \(R\) simple right Noetherian, not Artinian,
\(N\subsetneq M\) cyclic essential 1-critical, \(M/N\) simple, \(g\notin N\),
\(I=\operatorname{ann}(g)\ne0\). The packet's property is

\[
(P_d)\quad \exists\,x_1,\dots,x_d\in N,\ x_1R=N:\quad (x_1,\dots,x_d)I=N^d .
\]

\(P_d\) supplies \(z\in I\) acting on \(x_1,\dots,x_d\) as the companion matrix
of a monic \(f\) of degree \(d\) with \(a_0=f(0)\ne0\), so with \(n=x_1\):
\(nf(z)=0\), \(gf(z)=a_0g\), \((g+n)f(z)=a_0g\), and \(g+n\) generates \(M\).
All of this is correct.

## 1. The mechanism is the comaximal pair

Write \(f(z)=a_0+zh(z)\) with central scalars \(a_i\). Then

\[
a_0=f(z)-zh(z)\in\operatorname{ann}(n)+\operatorname{ann}(g), \tag{1}
\]

since \(nf(z)=0\) and \(gz=0\). As \(a_0\) is a central unit,
\(\operatorname{ann}(n)+\operatorname{ann}(g)=R\) for the generator \(n\) of
\(N\): the `UM-24` / `EQ-10` pair, and \(g+n\) generates \(M\) by `UM-24`.
Conversely, from \(1=e+i\) with \(ne=0\), \(gi=0\), the element
\(z=-a_0i\in I\) satisfies \(nz=-a_0n\), the companion action for
\(f=t+a_0\). Hence

\[
\exists\,d,\ \text{companion action of some } z\in I
\iff \operatorname{ann}(n)+\operatorname{ann}(g)=R
\iff nI=N\iff P_1 . \tag{2}
\]

The last step uses that \(nI\) is a submodule: \(n\in nI\) forces
\(nI=N\). Test (13) of the packet, \(xI=N\) for a generator \(x\), is exactly
`DI-108`'s one-term target \(d_1\operatorname{ann}(z)=N\). The degree \(d\)
and the type count it was meant to control are unnecessary: \(d=1\) already
gives the generator, and a larger \(d\) only enlarges the hypothesis.

## 2. \(P_d\) against the pair

- **Fixed \(g\).** \(P_d\Rightarrow P_1\) by projection to the first
  coordinate, and \(P_1\) is the pair. \(P_d\) for \(d\ge2\) also makes
  \(N^d=(x_1,\dots,x_d)R\) cyclic, itself an instance of G2. No separating
  example is known, but \(P_d\) is at least as strong and never easier.
- **All nonzero right ideals.** If every nonzero right ideal \(I\) has a
  generator \(x\) of \(N\) with \(xI=N\), then \(P_d\) holds for every \(I\) and
  \(d\). Put \(I_r=I\cap\operatorname{ann}(x_1)\cap\dots\cap\operatorname{ann}(x_r)\),
  nonzero because annihilators of torsion elements are essential. Choose
  \(x_{r+1}\) with \(x_{r+1}I_r=N\). Then
  \((x_1,\dots,x_{r+1})I\supseteq 0^r\times N\) and projects onto \(N^r\).
  So the universal forms of (13) and \(P\) are equivalent.
- **Density.** On a faithful simple module \(V\) density gives \(P_d\) for
  every nonzero \(I\): a nonzero \(b\in I\) has infinite rank over
  \(D=\operatorname{End}V\) (else \(1=\sum a_ibc_i\) has finite rank), so
  \(x_ib\) can be chosen \(D\)-independent and \(bR\subseteq I\) prescribes
  their images. This is the finite-length interpolation of `DI-110` /
  `PR-16`. On a 1-critical \(N\) there is no simple module to apply it to,
  which is the recorded per-vector wall.

## 3. Ring checks

**Ring (ii).** \(R=K[u^{\pm1},v^{\pm1};\sigma,\tau]\),
\(K=\mathbb F_p(s_i,t_i)\), \(\sigma\) shifting the \(t_i\), \(\tau\) the
\(s_i\), \(N=R/(u-1)R\cong K[v^{\pm1};\tau]\), the `DI-109` / `DI-112` test
module. With \(A=K[u^{\pm1};\sigma]\), \(V=K\) is a simple \(A\)-module,
\(D=K^\sigma=\mathbb F_p(s_i)\), \(N=\bigoplus_j v^jK\) as \(A\)-modules, and
\(xb=\sum_{j\in F}v^jB_j(x)\) with
\(B_j(x)=\sum_{r\in E_j}c_{jr}\tau^{-j}\sigma^r(x)\). The determinant argument
checks. For \(x_i=\sum_{h=1}^{m}s_{P_h}t_{L_{ih}}\), \(m=|F|\), with fresh,
separated indices, the coefficient of the fresh variable \(t_{L_{ih}+r}\) in
\(\sum\lambda_{ij}B_j(x_i)\), \(\lambda_{ij}\in D\), is
\(\sum_j s_{P_h-j}\,\lambda_{ij}c_{jr}\). The \(m\times m\) matrix
\((s_{P_h-j})_{h,j}\) has distinct independent entries, so its determinant is
a nonzero element of \(K\) in every characteristic. This holds even though
\(\lambda_{ij}\) may involve the same \(s\)-variables, because invertibility
over \(K\) is all that is used. Hence \(\lambda_{ij}c_{jr}=0\) and
\(\lambda_{ij}=0\). The stress test \(b=1+v\) correctly defeats
\(x=t_L\) alone. Density over \(A\) then gives \(a\in A\) with \(x_iba\)
prescribed in \(v^{j_0}K\), and \(ba\in I\).

Result: in ring (ii), every nonzero right ideal \(I\) has a generator \(x\) of
\(N\) with \(xI=N\). Therefore every \(M\supseteq N\) essential with \(M/N\)
simple is cyclic, and the pair holds at every \(g\notin N\). This is a new
proof route, not a new case: the ring is a field crossed product covered by
`PR-7`. The packet's bound
\(|\operatorname{End}_R S|\le p^{l^2}\) is not needed and was not checked.

**Rings (i) and (iii).** Correct. In \(K[u^{\pm1};\sigma]\) over a field,
\(R/bR\) has finite right \(K\)-dimension for \(b\ne0\), so every finite
torsion module has finite length and no torsion module of Krull dimension 1
exists. The simple-module tests there are the density statement of Section 2.

## 4. Remaining implication and what is recorded

The sharp remaining implication is `UM-24` itself: for some \(g\notin N\) a
generator \(x\) of \(N\) with \(x\operatorname{ann}(g)=N\). \(P_d\) for
\(d\ge2\) adds nothing to the route.

Recordable:

1. Equivalence (2): every companion or eigen-window action of one element of
   \(\operatorname{ann}(g)\) is the `UM-24` pair.
2. Criterion (S): if a subring \(A\) makes \(N\) a direct sum of copies of
   one \(A\)-simple \(V\) with \(\dim_DV=\infty\), and the components of
   \(x_ib\) can be chosen \(D\)-independent, then (13) holds at \(I\ni b\).
   Ring (ii) satisfies it for every nonzero \(b\), inside the known `PR-7`
   class.

Reopen with a subring \(A\) over which a 1-critical module of the `DI-86`
domain or of \(R_P\) (`FA-12`) is semisimple of infinite \(D\)-dimension. In
\(R_P\), \(N=R_P/(w-1)R_P\) is free of rank one over the commutative Laurent
coefficient ring, not semisimple, and the `DI-86` Casoratian bound makes every
\(N[a]\) finite-dimensional, so neither ring has an evident such \(A\).
