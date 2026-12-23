# Commutator witnesses for the two-term identity

Blind Generator round, 23 December 2026, controller-checked. No audit.

**Question.** For regular $s$ in a simple right Noetherian ring $R$, is there
$H$ with $sR+HsR=R$? This implies (1) of the
[two-term reduction](lane-W32-G-ordinary-fullness.md) with $f_1=1$, hence G1.

**Lemma 1.** For all $H,H'\in R$:
$$
 sR+HsR=sR+(Hs-sH')R. \tag{1}
$$
So $sR+HsR=R$ whenever some commutator $[H,s]=Hs-sH$ is a unit.

**Lemma 2 (graded weights).** Let $R=S[w^{\pm1};\tau]$ with $K=Z(S)$,
$\tau(K)=K$ and $\tau^n|_K\ne\mathrm{id}$ for $n\ne0$. For $s=\sum_iw^is_i$ and
$\varphi\in K$,
$$
 [\varphi,s]=\sum_iw^is_i\lambda_i(\varphi),\qquad
 \lambda_i(\varphi)=\tau^{-i}(\varphi)-\varphi .                     \tag{2}
$$
For $s=s_0+w^ks_k$, $k\ne0$, and $\lambda_k(\varphi)\ne0$:
$$
 sR+\varphi sR=R\iff s_0S+\tau^k(s_k)S=S .                          \tag{3}
$$

**Examples in $R_H$** (single multiplier, unit commutator):

| $s$ | $H$ | $[H,s]$ |
| --- | --- | --- |
| $w-a$, any $a\in S$ | $q_1$ | $q_1(1-q_1q_2)w$ |
| $z-1$ | $w$ | $(q_1q_2-1)zw$ |
| $1+w+w^2$ | $q_1$ | one Euclid step to the unit $q_1(1-q_2)(1-q_2^4)/D$ |

**Obstruction.** For $s=b(1+w)$, $b=1+x+y$, every $\varphi\in K$ gives
$sR+\varphi sR=bR\ne R$. Commutators with scalars cannot reach elements with
nontrivial content. In $R_H$ the identity still holds by
[UM-34](lane-RC14-G-rh-avoidance.md), so the example refutes the mechanism,
not (1).

**Scope.** Lemma 2 needs a grading by an automorphism that moves the centre
of the coefficient ring. A general simple right Noetherian ring has none, so
this is not a route to universal G1. Reopen with a producer of unit
commutators that is not tied to a grading.
