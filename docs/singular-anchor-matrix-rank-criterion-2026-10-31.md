# Exact matrix-rank boundary for singular Stafford anchors

31 October 2026. Independent elementary boundary note for the unrestricted Generalized Stafford problem. **This is not a proof or counterexample for the regular-anchor conjecture.** It sharpens the already known rank-one obstruction for nonregular anchors and identifies the exact role of a fixed affine offset. No novelty/priority claim is made.

## Statement

Let \(D\) be any division ring, \(Q=M_n(D)\), and \(d,a,B\in Q\). Let \(V=D^n\) (right \(D\)-space), \(D_0=\operatorname{im}(d)\), \(A=ad\), \(K=\ker(A)\), and \(\pi:V\to V/D_0\). Put

\[
r=\dim_D D_0,\qquad
s=\operatorname{rank}_D(ad),\qquad
g_B=\dim_D\bigl(\pi(Bd(K))\bigr).
\]

**Theorem.** There are \(H,U,W\in Q\) with

\[
I_n=dU+(B+Ha)dW
\]

if and only if

\[
\boxed{n-r\le s+g_B.}\tag{1}
\]

In particular, for \(B=0\) this is equivalent to \(\operatorname{rank}d+\operatorname{rank}(ad)\ge n\). Consequently the identity holds for **every** prescribed offset \(B\) (with \(d,a\) fixed) if and only if \(r+s\ge n\). No commutativity, characteristic, or finiteness hypothesis is imposed on \(D\).

## Proof

For a fixed \(H\), the displayed matrix identity is solvable in \(U,W\) precisely when the combined column spaces of \(d\) and \(T_H=(B+Ha)d=Bd+HA\) span \(V\). Equivalently, \(\pi T_H:V\to V/D_0\) is surjective.

On \(K=\ker A\) we have \(\pi T_H|_K=\pi Bd|_K\), independently of \(H\). Write \(W_0=\pi Bd(K)\), of dimension \(g_B\). The contribution to the image from the quotient \(V/K\cong\operatorname{im}A\) has dimension at most \(s\). Surjectivity therefore forces (1).

Conversely, \(\pi Bd\bmod W_0\) vanishes on \(K\), so it descends through \(A\) to a well-defined \(D\)-linear map \(G:\operatorname{im}A\to(V/D_0)/W_0\). If (1) holds, there exists a surjective \(D\)-linear map \(T:\operatorname{im}A\to(V/D_0)/W_0\). Choose a \(D\)-linear \(L:\operatorname{im}A\to V/D_0\) lifting \(T-G\). Because \(D\) is a division ring, \(L\) extends to a map \(\pi H:V\to V/D_0\), hence to some \(H\in\operatorname{End}_D(V)=Q\). Then \(\pi(Bd+HA)\bmod W_0=T\circ A\), which is surjective onto \((V/D_0)/W_0\). Its restriction to \(K\) has image \(W_0\), so \(\pi(Bd+HA)\) is surjective onto all of \(V/D_0\). Hence the combined column spaces span \(V\), and choosing preimage columns gives matrices \(U,W\) with the identity. QED.

Since \(g_0=0\) and \(g_B\ge0\), success for all \(B\) is equivalent to success at \(B=0\), proving the final equivalence.

## Consequences and examples

* \(n=3\), \(d=\operatorname{diag}(1,0,0)\), \(a=I_3\): \(r=s=1\), so \(r+s=2<3\). **No** \(H,U,W\) solve \(I_3=dU+HadW\), even though \(Q\) is simple Artinian and Noetherian.
* \(n=2\), \(d=e_{11}\), \(a=e_{22}\): \(ad=0\), so \(r+s=1<2\). The offset-free identity again fails.
* If \(d\) is regular in \(Q\), then \(d\) is a unit, \(r=n\), and the identity is trivial. The obstruction therefore concerns **singular** anchors only, not the proposed regular-anchor theorem.
* If a simple right Noetherian ring \(R\) embeds into its simple Artinian Goldie quotient \(Q\), any identity over \(R\) must satisfy (1) after passage to \(Q\). This gives an effective necessary obstruction for proposed singular-anchor extensions. It does not furnish a sufficient lifting criterion back to \(R\).

## Exact finite check

An independent exhaustive Python test over \(M_2(\mathbb F_2)\) enumerated all \(16^3=4096\) triples \((d,a,B)\), all 16 choices of \(H\), and tested the spanning-column criterion by exact rank. Both (1) for fixed \(B\) and \(r+s\ge n\) at \(B=0\) agreed for all cases. This finite check is **not** the proof; the division-ring argument above is.

## Relevance to the universal frontier

The currently open fixed-anchor law assumes \(d\) **regular** and \(a\ne0\) possibly singular. This lemma neither removes its critical-source obstruction nor disproves it. In particular, it must not be used to claim that arbitrary nonzero anchors can be admitted: the sharp Artinian criterion shows that they cannot.
