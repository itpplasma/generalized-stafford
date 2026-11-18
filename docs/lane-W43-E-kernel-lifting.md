# Uniform lifting of matrix kernels in simple right Noetherian rings

Let \(R\) be a nonzero simple right Noetherian ring and \(Q\) its
classical right quotient ring. Finite matrices act on columns by left
multiplication. Consider matrices over \(R\)
\[
 R^s\xrightarrow{B}R^q\xrightarrow{C}R^p,\qquad CB=0,
 \qquad \operatorname{im}B_Q=\ker C_Q.                                 \tag{1}
\]
The last equality is for right \(Q\)-modules. For a unital subring
\(R_0\subseteq R\) and a unital representation
\(\rho:R_0\to M_n(F)\) over a field \(F\), with \(n\ge1\), let \(B_\rho,C_\rho\)
denote the expanded block matrices over \(F\).

**Theorem.** For every \(\epsilon>0\) there is a finite subset of \(R\)
containing the matrix entries in (1) such that every representation
of every unital subring containing this subset satisfies
\[
  0\le \dim_F\bigl(\ker C_\rho/\operatorname{im} B_\rho\bigr)
                                                        <\epsilon n.    \tag{2}
\]
For any given \(C\), one may take the columns of \(B\) to be a finite
generating set of its kernel over \(R\). Every vector in
\(\operatorname{im}B_\rho\) lifts to a solution of the same equations
for *every* lift of \(\rho\) along a surjective homomorphism of
coefficient rings onto \(F\).

*Proof.* Complete the image of the two boundary maps, taken together,
to a free module over \(Q\), then clear the denominators on the right.
The ring \(Q\) is simple Artinian. Splitting (1) over \(Q\) shows
\(\operatorname{im}B_Q\oplus\operatorname{im}C_Q\cong Q^q\).
Consequently the block diagonal matrix
\[
             M=\operatorname{diag}(B,C):R^{s+q}\to R^{q+p}
\]
has image over \(Q\) with a complement isomorphic to \(Q^p\).
Indeed, finite modules over a simple Artinian ring are determined
by their multiplicity of its unique simple module. Choose \(p\)
columns spanning this complement. Clearing their finitely many
right denominators gives a matrix \(P\) over \(R\) with the same
column span over \(Q\). Then \([M\mid P]\) is onto over \(Q\).
Clear a common right denominator of the entries of a right inverse
to get a matrix \(Z\) over \(R\) and a two-sided regular \(a\in R\)
with
\[
                         [M\mid P]Z=a I_{q+p}.                           \tag{3}
\]
If \(q+p=0\) the conclusion is immediate.

Choose positive integers \(u,v\) and matrices over \(R\) with
\(I_u=L(aI_v)J\) and \(u/v>1-\epsilon/(q+p)\). These exist by
[amplified fullness, Proposition 1](lane-W33-F-amplified-fullness.md).
Include all entries of this identity and (3) in the finite subset.
Every indicated representation has
\(\operatorname{rank}\rho(a)\ge nu/v\). Equation (3) gives
\[
 \begin{aligned}
 (q+p)\operatorname{rank}\rho(a)
    &\le \operatorname{rank}[M_\rho\mid P_\rho] \\
    &\le \operatorname{rank} B_\rho+\operatorname{rank} C_\rho+pn.
 \end{aligned}                                                          \tag{4}
\]
Subtracting the last two boundary ranks from \(qn\) gives (2).
No denominators on the left are needed.

Right Noetherianity supplies a finite generating list of
\(\ker C\subseteq R^q\). Every rational solution over \(Q\) has
a common regular right denominator and hence is a right multiple
over \(Q\) of an integral solution. This proves (1) for that choice
of \(B\). If \(x=B_\rho y\), lift the entries of \(y\) to the
coefficient ring of any indicated lift \(\tilde\rho\).
Then \(B_{\tilde\rho}\tilde y\) reduces to \(x\) and is killed by
\(C_{\tilde\rho}\), since \(CB=0\).

**First-order obstruction.** In particular consider lifts to the
dual numbers \(F[\eta]/(\eta^2)\) with
\(C_{\tilde\rho}=C_\rho+\eta D_{\tilde\rho}\). A kernel vector
\(x\) lifts for that representation precisely when
\(D_{\tilde\rho}x\in\operatorname{im}C_\rho\): this is the equation
for the coefficient of \(\eta\) in
\((C_\rho+\eta D_{\tilde\rho})(x+\eta y)=0\).
Thus, simultaneously for any family of such lifts, the space
\[
 \{x\in\ker C_\rho:
    D_{\tilde\rho}x\in\operatorname{im}C_\rho
                    \text{ for every lift in the family}\}             \tag{5}
\]
has codimension less than \(\epsilon n\) in \(\ker C_\rho\).

In the [Ore-denominator construction](lane-W43-O-ore-denominators.md),
use \(C=[d\mid -hd]\) and the points and lifts of (6)–(7) there
with \(b=Y\). A common liftable vector \((x,y)\) in the fibre
kernel must satisfy \(ry=0\) for every row \(r\), by (7) applied
to the lifted equation. Hence \(y=0\) and \(Dx=0\), leaving
dimension at most two. The fibre kernel of this \(n\)-by-\(2n\)
matrix has dimension at least \(n\). The lost dimension is
therefore at least \(n-2\). For each fixed identity size, the scalar
factorizations of the two nonzero word entries hold at all
sufficiently large stages as in [equation (6)](lane-W42-F-three-powers.md).
Their limiting width ratios equal one in the ultraproduct. These
point evaluations and lifts are on the finite stages.

By comparison, consider a fixed complex (1) over \(k[d]\), where
\(k=\mathbb F_p\), exact after passing to \(k(d)\). Apply the
completion and denominator clearing in (3) over this polynomial ring.
The resulting \(a\) is a nonzero polynomial. At every geometric fibre
of every sufficiently large stage, condition (2a) of the same
construction gives \(\operatorname{corank}a(D)\le r(a)\), twice the total
number of occurrences of the variable in its distinct monomials.
Then (4) bounds the middle homology dimension by \((q+p)r(a)\),
independently of the stage size and point. Thus these tests restricted
to \(k[d]\) all satisfy (2) as the stage size increases.
