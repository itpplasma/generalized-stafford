# Strategic ideas from the `gln` repository

**Result.** Three ideas in the anonymous Lean repository `gln` bear on G1--G3. Two stop at
Goldie torsion. The third, a height with a convergent sum over places, led to the
criterion in [RC18-H](lane-RC18-H-place-heights.md). No theorem of `gln` is used here.

**Source.** Anonymous, *gln*, Lean 4 sources, Apache-2.0, GitHub repository
`constantterm/gln`, state of 29 December 2026
([permalink](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451)).
Its README claims Langlands reciprocity for \(GL_n\), the Riemann hypothesis and further
results. We have neither built nor checked it. The search covered all files by keyword and
the Lean files cited below by reading. The two folders in Section 3 were not read in full.

## 1. Exactness by completion

`gln` works in rings with a real-valued rank \(\|\cdot\|\), where

\[
                         \|r\|=1\ \Longrightarrow\ r\text{ is a unit}      \tag{1}
\]

([`isUnit_of_norm`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/SteinbergForms/Lifting/AbsoluteField/LimitModel.lean#L47)).
Related selection results hold up to rank \(\varepsilon\)
([`Mod.exists_regular`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/FormsAsCovers/SheavesAsTuples/StableRanks/Main.lean#L12))
or rank zero
([`exists_generators`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AllRanks/Variety/LimitDimensions.lean#L15)).

**Obstruction.** Let \(R\) be simple right Noetherian, \(T\) a finitely generated
Goldie-torsion module and \(\mu\) the least number of generators. For a normalized real
rank that is additive on direct sums and does not increase under quotients,

\[
     j\,\operatorname{rk}(T)=\operatorname{rk}(T^j)\le\mu(T^j),\qquad
     \mu(T^j)/j\to0,\qquad\text{so }\operatorname{rk}(T)=0 .              \tag{2}
\]

The limit is SJ-5 ([asymptotic rank](source-retaining-compression-2026-11-01.md)). Such a
rank does not distinguish cyclic from noncyclic torsion modules. A regular nonunit \(d\)
has full rank, so (1) fails in \(R\), and a ring where (1) holds inverts \(d\).

## 2. Canonical extremal submodules

`gln` selects least maximisers of supermodular functions on subspaces
([`DefinableShadow.lean`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/FormsAsCovers/SheavesAsTuples/StableRanks/DefinableShadow.lean#L42)).
Our analogue takes \(C\) cyclic 1-critical, \(V\subset C\) finite-dimensional over a
central finite field, \(c>0\), and submodules \(L\) of finite colength:

\[
              \varphi(L)=\dim V/(V\cap L)-c\,\operatorname{length}(C/L).   \tag{3}
\]

At a minimiser \(L\), every maximal \(P\not\supseteq L\) satisfies
\(\varphi(P\cap L)\ge\varphi(L)\), that is

\[
                     \dim (V\cap L)/(V\cap L\cap P)\ge c .                 \tag{4}
\]

**Obstruction.** The first term of (3) is at most \(\dim V\). So \(\varphi\) is bounded
below only if the lengths of \(C/L\) are bounded, that is if \(C/\operatorname{rad}C\) has
finite length. That case is settled by finite-top compression
([structured places](lane-RC14-S-structured-places.md)). At radical zero no minimiser
exists.

## 3. Heights with a convergent sum

`gln` orders places by a size and sums over them, with heights from number fields and
curves (folders
[`Arakelov`](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Arakelov)
and
[`RankTwo/Heights`](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/RankTwo/Heights)).
A general simple Noetherian ring has no such field. The replacement is the first window
that meets a place \(P\) of \(C\):

\[
     h(P)=\min\{n:(\mathbb F_qa+V_n)\cap P\ne0\},\qquad
     \sum_Pq^{-\dim V_{h(P)-1}}<\infty\ \Longrightarrow\ (a+v)R=C
     \text{ for some }v\in\bigcup_nV_n .                                   \tag{5}
\]

The precise hypotheses are in [RC18-H, Theorem 1](lane-RC18-H-place-heights.md#1-criterion).
Height arguments were already in use here for \(R_H\) (UM-34,
[RC14-G](lane-RC14-G-rh-avoidance.md)), and the union bound is SJ-18.

**Open.** Convergence of (5) at a general radical-zero 1-critical module.
