# Affine generation over locally finite groups of degrees

Let \(R\) be a nonzero simple right Noetherian ring. Suppose it has a
crossed product presentation \(R=\bigoplus_{g\in G}u_g B\), where \(G\) is
a locally finite group (every finite subset generates a finite subgroup),
the \(u_g\) are units normalizing \(B\), and \(u_1=1\). Assume that
\(B\) is module-finite over a commutative domain \(C\subseteq Z(B)\)
preserved by these units. Fix a field \(k\subseteq C\cap Z(R)\) such that
\[
                        u_g u_h=u_{gh}\alpha(g,h),\qquad
                         \alpha(g,h)\in k^\times .                     \tag{1}
\]
Let \(T=\bigoplus_g u_g k\).

**Theorem.** For any finite list of two-sided regular \(d_i,t_i\in R\)
and arbitrary \(f_i\in R\), one element \(H\in T\) and elements
\(U_i,V_i\in R\) satisfy
\[
                     1=d_i U_i+(f_i+H t_i)V_i\quad\text{for every }i.  \tag{2}
\]
Every finitely generated Goldie-torsion right module over \(R\) is cyclic,
and every right ideal has at most two generators. Here Goldie-torsion
means that each element has a regular right annihilator. If \(R\) is a
domain, (2) gives the unrestricted affine identity at every nonzero
\(d,a\) and every \(B_0\in R\), by taking \(t=ad,\ f=B_0d\).

We reduce the list to one coefficient \(c\in C\). In a finite group of
degrees, the zero diagonal entries of \(c\) occupy a small fraction of
the coordinates in every residue field. One matrix over \(k\) sends
every nonzero row supported there to a row with a nonzero entry outside them.

**Reduction to one coefficient.** The right Ore condition for regular
elements gives a regular \(b_i\) with \(f_i b_i=d_i e_i\) for some
\(e_i\in R\). Every regular \(x\in R\) has a nonzero right multiple in
\(C\). Indeed put its support in a finite subgroup \(F\). The subring
\(R_F=\bigoplus_{g\in F}u_g B\) is a finite right \(C\)-module. Left
multiplication by \(x\) is injective. Tensoring with \(\operatorname{Frac} C\)
makes it an injective, hence surjective, linear map in finite dimension.
Clearing a denominator in the image equation for \(1\) gives \(xv=c_x\)
with \(v\in R_F\) and \(0\ne c_x\in C\), including when localization
requires a further denominator to lift the equality. Multiply the
coefficients for all \(d_i,t_i b_i\) in \(C\). Their nonzero product
\(c\) satisfies
\[
                        c=d_i p_i=t_i b_i q_i\quad\text{for every }i.  \tag{3}
\]
If \(1=cP+HcQ\), substitution gives (2) with
\(U_i=p_iP-e_i q_iQ\) and \(V_i=b_i q_iQ\).

The elements of \(C\setminus\{0\}\) are regular in \(R\). To see this
even if \(B\) has \(C\)-torsion, let \(J\subset B\) consist of the elements
killed by some nonzero element of \(C\). Centrality makes \(J\) an ideal,
normalization makes it \(G\)-stable, and \(1\notin J\). Then \(JR=RJ\)
is a proper two-sided ideal, by its degree zero part. Simplicity gives
\(J=0\). The direct sum and normalization now give regularity on both sides.

**Few zero coordinates.** Fix \(\epsilon\in(0,1/2)\).
For each \(r\), let \(w_c(r)\) be the least \(b\) such that
\(I_r=A(cI_b)D\) over \(R\). Simple right Noetherian rings satisfy
\(w_c(r)/r\to1\) for regular \(c\). Choose witnesses with
\(r/b>1-\epsilon\) and take a finite subgroup \(F\) containing their
supports. Put \(N=|F|\) and \(c_g=u_g^{-1}cu_g\).
[Asymptotic generation, Proposition 1](lane-W33-F-amplified-fullness.md)

On the right \(C\)-module \(R_F\), left multiplication by \(c\) has
diagonal entries \(c_g\) on the summands \(u_gB\). At each maximal
ideal \(\mathfrak m\) of \(C\), the vector space \(B/ B\mathfrak m\)
over \(C/\mathfrak m\) is nonzero by finiteness, Nakayama's lemma
and \(C\hookrightarrow B\). Applying the matrix identity to the
fibre and cancelling its common positive block dimension gives
\[
    Z(\mathfrak m)=\{g:c_g\in\mathfrak m\},\qquad
             rN\le b(N-|Z(\mathfrak m)|),\qquad |Z(\mathfrak m)|<\epsilon N.
                                                                         \tag{4}
\]

**A matrix for all small supports.** For \(H=\sum_{x\in F}u_x a_x\),
\(a_x\in k\), the matrix of left multiplication in the group basis
has scalar entries
\[
                    M_{g,h}=a_{gh^{-1}}\alpha(gh^{-1},h).              \tag{5}
\]
We choose \(H\) so that no nonzero row \(v\) and its product \(vM\)
both have at most \(\epsilon N\) nonzero coordinates. This property
persists over all extension fields of \(k\): for all such supports
\(I,J\), it says \(M_{I,F\setminus J}\) has full row rank.

If \(k\) is infinite, every square minor of (5) is a nonzero polynomial
in independent variables \(a_x\). Order the variables and take all
occurrences of the first in the chosen rows and columns. They use
distinct rows and columns and extend to a permutation. Maximizing its
exponent forces every such occurrence. Delete their rows and columns
and repeat. The lexicographically largest monomial thus comes from just
one permutation and has nonzero coefficient by (1). Choose \((a_x)\)
avoiding the zeros of the finite product of minors. Any \(\epsilon<1/2\)
works in (4).

Suppose now that \(k\) has \(q\) elements. Write the classical right
quotient of \(R\) as \(M_s(D_0)\), with \(D_0\) a division ring.
For every finite subgroup \(F\) and nonzero \(b\in T_F=\bigoplus_{h\in F}u_h k\),
the rank of left multiplication by \(b\) on \(T_F\) is at least \(N/s\).

Indeed \(RbR=R\), so the right ideals \(abR\), \(a\in R\), span the
quotient ring after localization. Its right regular module has length
\(s\), so at most \(s\) of them suffice there: choose a new summand
strictly increasing the localized sum until it is full. Their sum in
\(R\) contains a regular \(x=\sum_{j=1}^s a_j b v_j\), by clearing
right denominators in a representation of \(1\) in the localized sum.
For any \(\delta>0\) choose witnesses \(I_l=A(x I_m)D\) with
\(l/m>1-\delta\). Enlarge \(F\) to a finite subgroup \(E\) containing
all the supports. In a fibre of \(R_E\) as above, the rank of \(x\)
divided by the fibre dimension is at least \(l/m\). It is at most
\(s\) times the corresponding fraction for \(b\). That fraction equals
\(\operatorname{rank}_k M_F(b)/N\): the scalar matrix acts identically
on each coefficient coordinate, and \(T_E\) as a left \(T_F\)-module
is the direct sum of copies \(T_F u_h\) on the right cosets of \(F\).
Letting \(\delta\) decrease proves the bound.

Let \(\lambda:T_F\to k\) take the identity coefficient. Every row on
\(T_F\) is uniquely \(v(x)=\lambda(bx)\). The pairing is nondegenerate
since multiplying a nonzero homogeneous component by its inverse
degree tests exactly that coefficient. Thus \(vM(H)\) corresponds to
\(bH\). For nonzero \(v\), each fibre of \(H\mapsto vM(H)\) has at most
\(q^{N-N/s}\) elements by the rank bound.

Choose \(\epsilon\) in (4) so that for every \(N\) the number \(L_N\)
of vectors of support size at most \(\epsilon N\) satisfies
\(L_N^2<q^{N/s}\). For \(0<z<1\) the binomial expansion gives
\[
                         L_N\le[z^{-\epsilon}(1+(q-1)z)]^N .            \tag{6}
\]
Choose \(z\) with \(1+(q-1)z<q^{1/(2s)}\), then choose \(\epsilon\)
small enough to keep the bracket below \(q^{1/(2s)}\). Counting pairs
of small-support vectors excludes at most
\((L_N-1)L_N q^{N-N/s}<q^N\) choices for \(H\). This supplies (5)
over every finite field.

**Integral right cofactors.** On a fibre from (4), write
\(D_c=\operatorname{diag}(c_g\bmod\mathfrak m)\). If a row annihilates
\([D_c\mid M D_c]\), both it and its product with \(M\) are supported
on \(Z(\mathfrak m)\). The chosen matrix forces the row to vanish.
Thus the block row has full row rank. Tensoring it with the identity
on \(B/B\mathfrak m\) shows that \((x,y)\mapsto cx+Hcy\) on
\(R_F^2\to R_F\) is onto in every fibre. Its finite \(C\)-module
cokernel vanishes by Nakayama's lemma. Lifting \(1\) gives
\(1=cP+HcQ\) in \(R_F\), and (3) gives (2).
For two elements \(x,y\) of a Goldie-torsion module, choose a common
regular right annihilator \(s\). With \(d=t=s,\ f=0\), (2) gives
\(1=sU+HsV\). Thus \((x+yH)sV=y\), and \(x+yH\) generates
\(xR+yR\). Iteration proves cyclicity. Every right ideal then has at
most two generators by the complement argument for simple right
Noetherian rings. [Complement argument, Part A, Theorem A](unmarked-cyclicity-2026-11-01.md)
