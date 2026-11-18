# The full idealizer can still have unbounded submodule generators

Task RC2-P / DISCOVER. This is an obstruction to transferring
Noetherianity from the endomorphism ring to the full idealizer. It does
not refute ordinary width two.

All modules are right modules. Endomorphisms multiply by composition.
Products of subgroups mean finite sums of products.
Write \(\mu_T(N)\) for the least number of generators of the right
\(T\)-module \(N\).

## 1. The exact submodules controlled by the endomorphism ring

Let \(R\) be simple right Noetherian, let \(d\) be regular, and put

\[
 A=dR,\qquad T=\{t\in R:tA\subseteq A\},\qquad
 M=R/A,\qquad E=T/A=\operatorname{End}_R(M).
\]

For a right ideal \(U\subseteq R\), define

\[
 S_U=\{r\in R:rd\in U\}.
\]

**Proposition 1.** The right \(T\)-submodules \(X\subseteq R\) satisfying
\(XA=U\) are exactly the inverse images of the right \(E\)-submodules of

\[
 S_U/U\ \cong\ \operatorname{Hom}_R(M,R/U).                 \tag{1}
\]

The right action on the Hom group is precomposition. Consequently,

\[
 T\text{ is right Noetherian}
 \quad\Longleftrightarrow\quad
 \operatorname{Hom}_R(M,R/U)_E\text{ is Noetherian for every }U\leq R_R.
                                                               \tag{2}
\]

*Proof.* Classify the submodules over each right ideal, then apply ACC
to the ideals and their fibres separately.

Simplicity gives \(RA=R\), so \(A^2=A\) and \(UA=U\) for
every right \(R\)-ideal \(U\). If \(X\subseteq R_T\), then \(XA=XdR\)
is a right \(R\)-ideal. Thus \(XA=U\) implies

\[
                       U\subseteq X\subseteq S_U.             \tag{3}
\]

Conversely, every right \(T\)-submodule between these two bounds has
product with \(A\) equal to \(U\). The set \(S_U\) is a right
\(T\)-submodule: for \(r\in S_U\) and \(t\in T\), write \(td=ds\);
then \((rt)d=rds\in U\). The quotient \(S_U/U\) is killed by
\(A\). Sending \(r+U\) to the map \(1+A\mapsto r+U\) gives (1): its
well-definedness is exactly \(rd\in U\). Precomposing with the
endomorphism represented by \(t+A\) sends \(r+U\) to \(rt+U\), so the
displayed isomorphism respects the stated right action.

The [projective fullness theorem](lane-RC1-N-projective-fullness.md)
and \(R_T\cong A_T\), via \(r\mapsto dr\), show that \(R_T\) is
finitely generated projective. Hence \(T\) is right Noetherian if and
only if \(R_T\) is Noetherian: one direction uses finite generation,
and the other uses \(T\subseteq R_T\). Necessity in (2) follows since
\(S_U/U\) is a subquotient of \(R_T\). For sufficiency, in an ascending
chain of right \(T\)-submodules \(X_i\subseteq R\), the right ideals
\(X_iA\) stabilize by Noetherianity of \(R_R\). Equation (3) then puts
the remainder of the chain in one Noetherian module (1). \(\square\)

The unitization criterion in [the rank-one note, Proposition
3](lane-W32-R-rank-one-domain.md) tests vector-space dimension over
the central field. Proposition 1 instead keeps the entire action of
\(E=\operatorname{End}_R(R/dR)\). In particular the choice \(U=A\)
already requires \(E_E\) to be Noetherian. This requirement can fail.
The idealizer Noetherianity criterion itself is classical: Reynolds,
Proposition 2.13, p. 6 in the author manuscript cited below, states it
for Noetherian domains using targets \(R/U\) with \(U\supseteq A\),
and attributes that version to Rogalski. The direct proof here keeps
all saturation fibres and only right Noetherianity of the ambient
simple ring; no novelty is claimed for the criterion.

## 2. A full-idealizer obstruction with all endomorphism hypotheses

Let

\[
 R=A_3(\mathbb C),\qquad
 d=x_1^3+x_2^3+x_3^3,\qquad
 A=dR,\qquad T=\mathbb I_R(dR).                              \tag{4}
\]

Here \([\partial_i,x_j]=\delta_{ij}\). Write
\(B=\mathbb C[x_1,x_2,x_3]/(d)\), let \(D=D(B)\) be its ring of
algebraic differential operators, and put

\[
                    e=\sum_{i=1}^3 x_i\partial_i\in D.
\]

**Theorem 2.** In (4), \(A_T\) is faithful finitely generated projective,
its trace ideal is \(A\), and

\[
 \operatorname{End}_T(A)\cong R,\qquad
 \mu_T(A)=2,\qquad
 \lim_{j\to\infty}\frac{\mu_T(A^j)}j=1.                     \tag{5}
\]

Nevertheless \(T\) is neither right nor left Noetherian. More
precisely, there is an ascending sequence of finitely generated right
\(T\)-submodules \(X_q\subseteq A\), for \(q\geq1\), such that

\[
 X_qA=d^2R,\qquad
 q\leq\mu_T(X_q)\leq q+2.                                  \tag{6}
\]

Thus even the full idealizer has finitely generated submodules of the
two-generated projective \(A\) with arbitrarily large generator
number, all lying over one fixed submodule in the correspondence (1).

*Proof.* The obstruction is in the idealizer quotient; its degree-one
operators then give the quantitative statement.

The Weyl algebra \(R\) is a simple Noetherian domain, and \(d\) is
regular. The projective fullness theorem gives the projective, trace
and endomorphism assertions. In
\(S=\mathbb C[x_1,x_2,x_3][\partial_1;\partial/\partial x_1]\subseteq R\),
we have \(\partial^3d/\partial x_1^3=6\). The [coefficient-jet
criterion](lane-W47-J-coefficient-jets.md) therefore gives

\[
                  dS+\partial_1^3dS=S.                     \tag{7}
\]

This is an ordinary two-term fullness identity. Hence \(A_T\) has
generators \(d,d\partial_1^3\). A one-term identity \(adb=1\) is
impossible: Bernstein degree is additive on nonzero products and
\(\deg d=3\). This proves the middle assertion of (5). The last is
the [asymptotic fullness theorem](lane-W33-F-amplified-fullness.md).

The idealizer description of differential operators on a closed
subvariety gives

\[
                           T/A\cong D.                     \tag{8}
\]

The hypotheses here are a smooth ambient affine three-space and its
closed hypersurface \((d)\); no smoothness of that hypersurface is
assumed. The ring and right-ideal convention in (8) is stated in
Reynolds, Proposition 1.7, p. 3 of the cited author manuscript.

Bernstein--Gel'fand--Gel'fand, Theorem 1, p. 169, states that \(D\)
is not Noetherian. Their deduction from Proposition 1 on p. 170
exhibits strictly increasing **two-sided** ideals, so it excludes
both right and left Noetherianity. Therefore (8) excludes both for
\(T\). The following use of their Proposition 1 also proves (6).

Grade \(D=\bigoplus_{i\in\mathbb Z}D^i\) by the degree change on the
graded coordinate ring \(B\), and write \(D_m^i\) for operators of
order at most \(m\) and degree \(i\). Their Proposition 1 gives

\[
 D^i=0\ (i<0),\qquad D^0=\mathbb C[e],\qquad
 \frac{D_m^1}{D_{m-1}^1+eD_{m-1}^1}\cong\mathbb C^3
 \quad(m\geq0),                                          \tag{9}
\]

where \(D_{-1}^1=0\). The identity \([e,\theta]=\theta\) for
\(\theta\in D^1\) identifies \(eD^1=D^1(e+1)\).
Also

\[
                    D_m^1\cap eD^1=eD_{m-1}^1.             \tag{10}
\]

Indeed differential operators extend to the function field \(K\) of
the integral surface; see also Reynolds, Lemma 2.1, p. 3. This field
is finite separable over \(\mathbb C(x_1,x_2)\). Extend the two
coordinate derivations to \(K\). The order filtration on \(D(K)\)
has associated graded ring \(K[\xi_1,\xi_2]\), and the symbol of
\(e\) is \(x_1\xi_1+x_2\xi_2\ne0\). Thus
\(\operatorname{ord}(e\theta)=1+\operatorname{ord}(\theta)\)
for nonzero \(\theta\). Localization preserves order: a nonzero
highest iterated commutator remains nonzero. This proves (10).

It follows from (9)--(10) that

\[
                        W=D^1/D^1(e+1)                    \tag{11}
\]

has infinite complex dimension: its induced order filtration has
successive quotients of dimension three. Choose
\(\theta_1,\theta_2,\ldots\in D^1\) whose classes in \(W\) are
linearly independent, and set

\[
                       L_q=\sum_{i=1}^q\theta_iD.
\]

We claim \(\mu_D(L_q)=q\). Every element of \(L_q\) has positive
degree. Projecting its degree-one component to \(W\) gives a map
\(\psi:L_q\to W\) such that

\[
 \psi(uv)=\psi(u)\chi(v),\qquad
 \chi(v)=v_0(-1),                                         \tag{12}
\]

where \(v_0\in D^0=\mathbb C[e]\) is the degree-zero component.
Nonnegative grading makes \(\chi:D\to\mathbb C\) a ring map. The
image in (12) has dimension \(q\), by the choice of the
\(\theta_i\). It is a quotient of \(L_q\) on which \(D\) acts by
scalars, so \(L_q\) needs at least \(q\) generators. Its displayed
generating list proves equality.

Let \(\pi:T\to D\) be (8), put \(K_q=\pi^{-1}(L_q)\), and define
\(X_q=dK_q\subseteq A\). The ideal \(A_T\) has two generators, so
lifts of the \(q\) displayed generators of \(L_q\), together with
these two, generate \(K_q\). Conversely any generating list of
\(K_q\) surjects onto one of \(L_q\). Left multiplication by the
regular element \(d\) is a right \(T\)-module isomorphism
\(K_q\to X_q\); this proves the bounds in (6). Finally
\(A\subseteq K_q\subseteq T\) and \(A^2=A\) imply \(K_qA=A\),
whence \(X_qA=dA=d^2R\). Independence in (11) also makes the
sequences \(L_q,K_q,X_q\) strictly ascending. \(\square\)

## 3. Sources, scope and remaining gap

- I. N. Bernstein, I. M. Gel'fand and S. I. Gel'fand,
  *Differential operators on a cubic cone*, Russian Mathematical
  Surveys **27** (1972), 169--174: Theorem 1 on p. 169;
  Proposition 1 and the two-sided ascending chain on p. 170.
  [Author-hosted primary text](https://www.math.tau.ac.il/~bernstei/Publication_list/publication_texts/BGG-Op-Cubic-cone-Usp.pdf).
- R. Reynolds, *Idealizers in the second Weyl algebra*, Journal of
  Algebra **610** (2022), 793--817: Proposition 1.7, p. 3 in the
  [author manuscript](https://discovery.ucl.ac.uk/id/eprint/10156995/1/Idealizers_in_the_Second_Weyl_Algebra___Draft.pdf),
  states the ambient-smooth idealizer quotient used in (8). Its
  statement applies in every ambient dimension. Lemma 2.1, p. 3,
  states localization of differential operators, and Proposition
  2.13, p. 6, records the classical idealizer Noetherianity criterion.

The defeated implication is

\[
 \operatorname{End}_T(A)\text{ simple right Noetherian and }T=P_d
       \quad\Longrightarrow\quad T\text{ or }A_T\text{ Noetherian}.
\]

The example retains all hypotheses of the projective formulation,
including the asymptotic ratio one, and has ordinary width exactly
two. Thus it supplies no counterexample to G1, G2, or G3. It does not
settle whether a general scalar extraction can use the Noetherian
endomorphism ring directly. In the submodule approach the remaining
input must act on the right \(R\)-ideals \(XA\) or control the Hom
fibres in (1); maximality of the idealizer supplies neither ordinary
submodule ACC nor a uniform bound on their generator numbers.

The sound conditional suffix remains: a proof of
\(\mu_{P_d}(dR)\leq2\) for every regular \(d\) in every simple right
Noetherian ring yields G1 by the [ordinary two-term
reduction](lane-W32-G-ordinary-fullness.md). That implication does not
give the prescribed coefficient required by G3.
