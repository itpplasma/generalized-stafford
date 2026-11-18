# Singular tails over locally finite groups of degrees

Let \(R=\bigoplus_{g\in G}u_g B\) be simple right Noetherian, with
\(G\) locally finite and \(u_1=1\). The units \(u_g\) normalize \(B\)
and preserve a commutative domain \(C\subset Z(B)\) over which \(B\)
is module-finite. Fix a field \(k\subset C\cap Z(R)\) and a finite-dimensional
unital Frobenius \(k\)-subalgebra \(K\subseteq B\): there is a linear
functional \(\lambda_K\) such that \((x,y)\mapsto\lambda_K(xy)\) is
nondegenerate. Assume the units normalize \(K\) and
\(u_g u_h\in u_{gh} K^\times\). Put \(T=\bigoplus_g u_g K\) and
\(m=\dim_k K\). Scalar twists correspond to \(K=k\).
The classical right quotient ring is \(Q=M_s(D)\) over a division
ring \(D\). Rank means matrix rank in \(Q\). Put
\[
                         \rho=\min_{0\ne z\in T}\operatorname{rank}(z).
                                                                         \tag{1}
\]
**Theorem.** For any nonempty finite list of two-sided regular anchors
\(d_i\in R\), arbitrary offsets \(f_i\in R\), and tails \(t_i\in R\) of
rank at least \(\rho\), there are a common \(H\in R\) and
\(U_i,V_i\in R\) with
\[
                              1=d_iU_i+(f_i+Ht_i)V_i.                             \tag{2}
\]
The ranks of \(H\) and the \(V_i\) can be bounded by \(\rho\). In
particular a rank-one element of \(T\) suffices for the full affine
identity in \(R\), including every singular nonzero tail. The rank-one
element can be nilpotent. Take \(t=ad,\ f=B_0d\) for the prescribed
inputs \(0\ne a\in R,\ B_0\in R\).

Over \(Q\) the tail can be multiplied on both sides to give a fixed
\(z\in T\) of rank \(\rho\). After clearing denominators, we use a sum
of translates of a fullness relation for \(z\) to separate the few coordinates at which
a regular coefficient vanishes.

**Integral reduction.** Right Ore gives regular \(b_i\) and elements
\(e_i\) with \(f_i b_i=d_i e_i\). Fix a rank-\(\rho\) element \(z\in T\).
If \(D\) is finite, \(R\) is finite and the regular anchors are units.
Otherwise choose \(\rho\) rows over \(D\) whose restrictions to each
column image of \(t_i b_i\) are independent. At each choice the
forbidden rows form a finite union of proper left subspaces: restriction
to each image is onto its dual, and the previously chosen rows span
a space of dimension below \(\rho\). Each proper subspace has infinite
additive index, so this union cannot cover the row space.
[Finite coset avoidance, Lemma 3](ideal-exchange-2026-10-31.md)

These rows define a surjection to \(D^\rho\) on every image. Compose
with an isomorphism \(D^\rho\to\operatorname{im}z\) to obtain a single
matrix \(P_0\) of rank \(\rho\). Each \(P_0 t_i b_i\) has image
\(\operatorname{im}z\). Compose a linear section on this image with
\(z\) to get a rank-\(\rho\) matrix \(Q_i\) with \(P_0 t_i b_i Q_i=z\).

Every finite subset of \(Q\) lies in a central localization of a stage
\(R_A=\bigoplus_{g\in A}u_g B\) for some finite subgroup \(A\).
Indeed write right fractions and include all numerator and denominator
supports in \(A\). The \(C\)-torsion in \(B\) extends to a proper two-sided
graded ideal, hence is zero by simplicity. Thus every nonzero member of
\(C\) is regular. Left multiplication by a regular denominator becomes
invertible on the finite right \(C\)-module \(R_A\) after passing to
\(\operatorname{Frac} C\), so it has a nonzero right multiple in \(C\).
The product of its \(A\)-translates is central in \(R_A\) and is still
a right multiple. The units act genuinely on \(C\) because the twists
lie in \(B^\times\). [Coefficient reduction](lane-W37-L-locally-finite-degrees.md)

Take one stage for all the inputs and matrices. Choose \(0\ne v\in C^A\)
clearing \(vP_0,Q_i v\), and a common \(0\ne c_0\in C^A\) with
\(d_i w_i=c_0\), by multiplication of central right multiples. Set
\[
   p=vP_0,\quad q_i=Q_i v c_0,\quad c=v^2c_0=d_i w_i v^2,
                      \qquad p t_i b_i q_i=zc .                        \tag{3}
\]
An identity \(1=cU'+H'zcV'\) now gives (2) with
\(H=H'p,\ V_i=b_i q_iV',\ U_i=w_i v^2U'-e_i q_iV'\). These products
retain the asserted rank bounds.

**Ranks in the finite-dimensional algebra.** For a finite subgroup \(F\),
put \(N=|F|\) and \(T_F=\bigoplus_{g\in F}u_g K\). For every nonzero
\(a\in T_F\) one has \(\dim_k aT_F\ge N/s\).
Indeed simplicity and length \(s\) of \(Q_Q\) give a regular element
which is a sum of at most \(s\) two-sided multiples of \(a\): select
right ideals \(b aQ\) strictly increasing their sum until it is \(Q\),
then clear a common right denominator in an expression for \(1\).
In a finite stage \(E\supset F\) containing the factors, the generic
coefficient fibre represents this regular sum by an invertible matrix.

For either the fraction field or a residue field \(L\) of \(C\), write
\(W=B\otimes_C L\), and choose an \(L\)-basis of this finite nonzero
space, of size \(n\). A residue fibre is nonzero by finiteness,
\(C\hookrightarrow B\) and Nakayama's lemma. The left action of
\(K\otimes_k L\) on \(W\) gives a surjection from \(n\) copies of its
regular module to \(W\), by applying elements to these basis vectors.
Multiplication identifies \(R_E\) with \(T_E\otimes_K B\) by the degree
decomposition. Inducing the preceding surjection gives a degreewise
surjection from \((T_E\otimes_k L)^n\) to \(R_E\otimes_C L\), commuting
with every left action from \(T_E\). On the generic fibre, consequently,
the rank of \(a\) is at most \(n[E:F]\dim_k(aT_F)\), using the copies
\(T_F u_g\) on right cosets. The invertible sum has rank \(n|E|\),
which proves the bound.

The left regular module of \(T_F\) has length at most \(s\). Let
\(\lambda\) apply \(\lambda_K\) to the identity component. The pairing
\((x,y)\mapsto\lambda(xy)\) is nondegenerate: multiplying by an inverse
basis unit brings any selected nonzero component into degree one, and
multiplication by an element of \(K\) then detects it. For left ideals \(I\subsetneq J\) choose a
functional \(\lambda(-y)\) killing \(I\) and nonzero somewhere on \(J\).
Then \(Iy=0\), by testing all left multiples in \(T_F\), and
\(Jy\ne0\). Their right annihilators in \(Q\) are strictly nested.
A chain of left ideals therefore has length at most \(s\).

For \(z\in T_F\), the ideal \(T_F zT_F\) is consequently the sum of
at most \(s\) left ideals \(T_F z q_j\). If \(a z\ne0\), then
\[
      (az)T_F\subseteq\sum_j (a T_F z)q_j,\qquad
                         \dim_k(a T_F z)\ge N/s^2 .                    \tag{4}
\]

**Simultaneous separation.** Fix \(1=\sum_{i=1}^{l}p_i z q_i\) in
\(R\) by simplicity, and let \(h\) be the maximum support size of the
\(p_i\). We use \(F\) containing all these supports, those of the
\(q_i\), and \(A\). Write \(M(x)\) for the scalar matrix of left
multiplication by \(x\in T_F\) in a basis consisting of the group units times a fixed basis of \(K\).
For sufficiently small \(\epsilon>0\) depending only on \(l,h,s,m\)
and the scalar field, there exist \(X_i\in T_F\) such that
\[
 \begin{gathered}
 |\operatorname{supp} w_i|\le h\epsilon N,\qquad
 \left|\operatorname{supp}\sum_i w_i M(X_i)M(z)\right|\le\epsilon N\ \Longrightarrow\
                         w_i M(z)=0\quad(1\le i\le l).                 \tag{5}
 \end{gathered}
\]
Here support counts occupied degree blocks of \(m\) coordinates, and the
\(w_i\) are rows over any extension of \(k\). For fixed input
supports and a fixed allowed output support \(J\), (5) is a kernel
inclusion between linear maps over \(k\), so it suffices to arrange
all these inclusions over \(k\).

Represent each row as \(w_i=\lambda(a_i-)\). If some \(w_i M(z)\ne0\),
then \(a_i z\ne0\), and varying \(X_i\) gives an output space of
dimension at least \(N/s^2\) by (4). Over an infinite field choose
the tuple \((X_i)\) maximizing the rank of each support-restricted
map to coordinates outside \(J\) simultaneously. This is possible
since each maximum is a nonempty open condition in an affine space,
and there are finitely many support patterns. Let \(L\) be such a
maximal-rank map. For every variation \(S\), \(S(\ker L)\subseteq
\operatorname{im}L\): in bases making \(L\) an identity block and
zeros, the coefficients of degree one in the minors of size
\(\operatorname{rank}L+1\) of \(L+xS\) kill the opposite zero block
of \(S\). An input violating (5) in \(\ker L\) would give variations
of dimension at least \(N/s^2-m|J|\), exceeding the entire source
dimension if \(m(lh+1)\epsilon<1/s^2\).

Over a field of \(q\) elements take the \(X_i\) independently and
uniformly. For each input with some \(a_i z\ne0\) and each specified
output, the probability of that output is at most \(q^{-N/s^2}\).
For any \(0<y<1\), the number of rows of support at most \(\delta N\)
is at most \([y^{-\delta}(1+(q^m-1)y)]^N\), by the binomial expansion.
Choose \(y\) and then \(\epsilon\) small enough that
\[
          y^{-(lh+1)\epsilon}(1+(q^m-1)y)^{l+1}<q^{1/s^2}.
\]
The union bound over all allowed inputs and outputs is strictly
less than one. This proves (5) for all fields.

**Right cofactors.** Choose \(F\) large enough that in every residue
field \(C/\mathfrak m\), fewer than \(\epsilon N\) of the coefficients
\(c_g=u_g^{-1}c u_g\) vanish. The regular-element asymptotic
factorization of \(I_r\) through \(cI_b\) with \(r/b>1-\epsilon\) gives
this by taking \(F\) to contain the witnesses. The argument permits
any prescribed finite set of additional degrees.
[Zero-coordinate bound (4)](lane-W37-L-locally-finite-degrees.md)

On the corresponding right coefficient fibre of \(R_F\), let
\(P_i,Q_i,Z\) represent left multiplication by \(p_i,q_i,z\), and
\(D_c\) multiplication by \(c\). Thus \(D_c\) is scalar \(c_g\) in
each degree block. Put \(H'=\sum_i p_i X_i\). A row \(v\) killing
\(D_c\) is supported on its zero blocks. Each \(vP_i\) has at most
\(h\epsilon N\) occupied blocks, since each homogeneous term sends a
block into one block. If \(v\) also kills left multiplication by
\(H'zc\), the row \(v\,L_{H'z}\) is supported on the zero blocks as well.

Pull these rows back along the degreewise surjection constructed above
with \(E=F,\ L=C/\mathfrak m\). On each free copy the pullbacks of
\(vP_i\) satisfy (5), since the surjection intertwines \(X_i,z\)
and pullback preserves the support bounds. It follows that every
\(vP_i Z\) vanishes on the surjection, so it is zero. The identity
\(\sum_i P_i Z Q_i=1\) forces \(v=0\). Thus
\((x,y)\mapsto cx+H'zc y\) is surjective on every fibre. Its cokernel
is a finite \(C\)-module and vanishes by Nakayama's lemma.
Lift \(1\) in \(R_F\) and apply (3).
