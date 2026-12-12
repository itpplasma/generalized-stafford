# Blind6 A1: simultaneous direct-power generation (DUPLICATE of UM-24)

Packet `Blind6 A1` of [idea-inbox.md](idea-inbox.md), in the dimension-one G2
normal form: \(R\) simple right Noetherian, \(N\subsetneq M\) cyclic essential
1-critical, \(S=M/N\) simple, \(\pi:M\to S\), \(x\in M\setminus N\),
\(I=\operatorname{ann}(x)\), \(r_1,\dots,r_s\in I\) with
\(\sum_j W_j=N\) for \(W_j=Nr_jR\). The packet's claim is a tuple
\(a_0,\dots,a_{m-1}\in N\) with

\[
(a_i)R=N^m,\qquad (a_ir_j)_iR=W_j^m\ \ \forall j. \tag{2,3}
\]

## 1. Checks

- **Two blocks.** Correct. If \(\pi(x)J_B=\pi(x)J_C=0\), the maps
  \(Br\mapsto\pi(x)r\), \(Cr\mapsto\pi(x)r\) are well defined on
  \(N^d\cong R/J_B\), \(R/J_C\), and \(e\) with \(Be=B\), \(Ce=0\) (from (2)
  projected to \(2d\) coordinates) gives \(\pi(x)=\pi(x)e=0\).
- **\(N\subseteq G\).** Correct: \(r_je\in J_B\) and \(xr_j=0\) give
  \(gr_je=a_0r_je=w\). With \(S\) simple, \(G=gJ_B=M\).
- **Finite-length result (6).** Correct. \(H_j=\ker(a\mapsto ar_je_j)\) is a
  \(k\)-subspace of infinite codimension by (7). A finite-dimensional \(V\)
  whose image in each \(N/H_j\) has dimension \(\ge h\), \(q^h>s\), gives
  \(|V\cap\bigcup_jH_j|\le sq^{-h}|V|<|V|\), valid over \(\mathbb F_2\). The
  kernel of \(L_{j,l+1}\to L_{j,l}\) is \(0\times a_lr_jJ_j\), nonzero, and
  \(W_j\) is 1-critical, so the defect stays finite. This is the
  simultaneous-in-\(j\) form of the finite-colength first vector of `UM-20`
  and is not new.

## 2. The claim is the comaximal pair

Project (3) onto coordinate 0: \(a_0r_jR=W_j\) for every \(j\). Since
\(r_jR\subseteq I\),

\[
N=\textstyle\sum_jW_j\subseteq a_0I\subseteq N,\qquad a_0I=N . \tag{A}
\]

Then \(g=x+a_0\) gives \(gR\supseteq gI=a_0I=N\) and \(\pi(g)=\pi(x)\ne0\), so
\(gR=M\). (2), the blocks, the companion \(z\) and \(m=2d+1\) are not used.
Conversely, (A) is one projection of (3) with \(s=1\), \(r_1\) any element of
\(I\) with \(a_0r_1R=N\). By `DI-114` (2),

\[
a_0I=N\iff a_0R=N\ \text{and}\ \operatorname{ann}(a_0)+\operatorname{ann}(x)=R ,
\]

the `UM-24` / `EQ-10` pair, which `UM-24` records as cyclicity at the next
critical length, not a reduction. The rest of (2)+(3) adds G2 instances:
cyclicity of \(N^m\) and \(W_j^m\). `UM-20` gives generating pairs of powers,
not single generators, so it does not supply (2).

Test (10), \(arR=W\) and \(br\operatorname{ann}(ar)=W\), contains the
coordinate-0 condition \(arR=W\), which at \(s=1\) is (A). The second
equation is `DI-108`'s one-term target \(y\operatorname{ann}(c)=W\) and is not
needed for cyclicity.

## 3. Outcome

- Weakest sufficient statement: (A), \(\exists a_0\in N\) with
  \(a_0\operatorname{ann}(x)=N\) (`DI-114` \(P_1\)). One operator suffices
  and no power or window is needed.
- `DI-86` domain: (A) already holds at \((R/(w-1)R,\ u_1-1,\ 1)\) (`RC9-P`,
  recorded in `UM-24`). No new computation was run, because the packet's
  claim reduces to that recorded statement.
- Reopen only with a producer of (A) that does not presuppose cyclicity of
  \(N+gR\), as for `UM-24`.
