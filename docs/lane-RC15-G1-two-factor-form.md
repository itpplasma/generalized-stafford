# Two free left factors in the two-term identity

Blind Generator round (Claude Fable), 23 December 2026. Lemmas 1–4 checked by hand by
the controller. No independent audit, no computation.

**Question.** For regular $s$ in a simple right Noetherian ring $R$, does the
freedom in both left factors of
$$
 f_1sR+f_2sR=R                                                        \tag{1}
$$
help to prove the [two-term reduction](lane-W32-G-ordinary-fullness.md)?

**Result.** G1 stays open. Lemma 1 restates (1) exactly, and the first
instance with $f_1\ne1$ meets the known obstruction at infinitely many simple
quotients.

**Notation.** Modules are right modules, $R^2$ consists of columns,
$e_1=(1,0)^T$ and $M=R/sR$. For $f_1,f_2\in R$ put
$\varphi(x_1,x_2)=f_1x_1+f_2x_2$ and $Q=\ker\varphi$. Lemmas 1–4 hold in every
unital ring and for every $s$.

**Lemma 1.** (1) holds iff $\varphi$ is onto and $Q+sR^2=R^2$. Hence $s$ has a
two-term identity iff some $Q\subseteq R^2$ with $R^2/Q\cong R$ maps onto $M^2$.

*Proof.* $\varphi(sR^2)=f_1sR+f_2sR$. If this is $R$, each $v\in R^2$ has
$\varphi(v)=\varphi(sw)$ for some $w$, so $v-sw\in Q$. Conversely
$\varphi(sR^2)=\varphi(Q+sR^2)=R$. Every such $Q$ is the kernel of a row
$R^2\to R^2/Q\cong R$. $\square$

**Lemma 2.** If $q$ is the first column of $G\in GL_2(R)$ and $q$ generates
$M^2$, then (1) holds with $(f_1,f_2)$ the second row of $G^{-1}$.

*Proof.* That row is onto with kernel $qR$. Apply Lemma 1. $\square$

**Lemma 3.** For $y,d\in R$ the following are equivalent:
1. $(1+yd)sR+ysR=R$;
2. $(y,\,1+dy)^T$ generates $M^2$;
3. $(1+yd)s$ generates $R/ysR$.

Each implies $sR+yR=R$. The case $d=0$ is $sR+ysR=R$.

*Proof.* Lemma 2 applies to
$$
 G=\begin{pmatrix}y&-1\\1+dy&-d\end{pmatrix},\qquad
 G^{-1}=\begin{pmatrix}-d&1\\-(1+yd)&y\end{pmatrix},                   \tag{2}
$$
and Lemma 1 gives the converse. Item 3 restates item 1, and
$(1+yd)s=s+yds\in sR+yR$. $\square$

**Lemma 4.** If (1) holds, some $b\in R^2$ has $R^2=Q\oplus(e_1+sb)R$. A
two-term identity with $f_1=1$ exists iff some $Q$ with $Q+sR^2=R^2$ satisfies
$R^2=Q\oplus e_1R$.

*Proof.* Choose $b$ with $f_1sb_1+f_2sb_2=1-f_1$. Then $\varphi(e_1+sb)=1$. If
$f_1=1$, then $\varphi(e_1)=1$. Conversely the projection along $Q$ onto $e_1R$
is a row $(1,y)$ with kernel $Q$. $\square$

**Obstruction.** Take $y$ with $sR+yR=R$ and $R/(sR+ysR)$ of finite length. In
$N=R/ysR$ let $\alpha$ be the image of $s$ and $m_d$ the image of $yds$. By
Lemma 3 one needs $d$ with $\alpha+m_d$ outside every maximal submodule of $N$.
For the submodules containing $\alpha$ this is a finite-length condition, since
$N/\alpha R$ has finite length. At the infinitely many others $m_d$ can move
$\alpha+m_d$ into the submodule, and no control over all of them is known.
This is the covering obstruction of [CF-54 and DI-128](idea-ledger.md).

**Open.** Does (1) at $s$ imply (1) at $s$ with $f_1=1$? If yes, the second
free factor adds nothing.
- Evidence for yes, sketch only: $M_2(A)$ with $A$ commutative Noetherian and $s$
  of unit content. With $l$ the image line bundle of $s$ on $V(\det s)$, two terms
  need $l\oplus l$ trivial and $f_1=1$ needs $l\otimes l$ trivial. Both agree,
  because $\mathcal O^2\cong l\oplus l^{-1}$.
- Cheapest test, not run: a Noetherian ring, simple or not, with two terms but none
  with $f_1=1$. Candidates are quaternion orders over $\mathbb Q[u,v]$ and $M_3(A)$.

**Not tested.** Lemma 3 with $d\ne0$ on $s=w-(1+x+y)$ and $s=(1+x+y)(1+w)$ in
$R_H$. For $s=z-1$ the round recovers the commutator with $w$ of
[DI-132](lane-RC15-G1-commutator-witnesses.md).

## Separation over a prime Noetherian ring

The two conditions in the open question differ without simplicity. Let
\(A=\mathbb Q[x,y,z,(1+z^2)^{-1}]/(x^2+y^2+z^2-1)\),
\(R=M_3(A[t])\), \(v=(x,y,z)^T\), \(e=1-vv^T\), and
\(s=e+t(1-e)\). Then \(R\) is prime and Noetherian and \(s\) is regular,
with \(\det(s)=t\). There are \(f_1,f_2\in R\) with
\(f_1sR+f_2sR=R\), but no \(f\in R\) with \(sR+fsR=R\).

For the first assertion work in \(A[i]\), where \(i^2=-1\). Put
\(a=(x-iy)/2\), \(b=(x+iy)/2\), \(c=(1+z)/2\), \(d=(1-z)/2\), and
\[
 r=(a^2-c^2,\ i(a^2+c^2),\ 2ca),\qquad
 q=(d^2-b^2,\ i(d^2+b^2),\ 2db).
\]
Real and imaginary parts refer to the basis \(1,i\) over \(A\). Set
\[
 F=4\begin{pmatrix}\operatorname{Re}r\\\operatorname{Im}r\\\operatorname{Re}q\end{pmatrix},\qquad
 G=4\begin{pmatrix}-\operatorname{Re}q\\\operatorname{Im}q\\\operatorname{Re}r\end{pmatrix}.
\]
Direct polynomial reduction modulo \(x^2+y^2+z^2-1\) gives
\[
 Fs(eF^T)+Gs(eG^T)=8(1+z^2)1.                                      \tag{3}
\]
The scalar on the right is a unit of \(A\), giving the two-factor identity.

For the second assertion, reduce a putative identity modulo \(t\). It gives
\(eA^3+\bar f eA^3=A^3\), hence the map
\(v^T\bar f:eA^3\to A\) is onto. A preimage of \(1\) defines a continuous
nowhere-zero tangent vector field on the real unit sphere. The denominator
\(1+z^2\) never vanishes there, so this contradicts the hairy ball theorem.
The example does not settle the question for simple rings, since \(tR\) is a
proper nonzero two-sided ideal.
