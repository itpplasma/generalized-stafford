# Singular tails over locally finite groups of degrees

Let \(R=\bigoplus_{g\in G}u_g B\) be simple right Noetherian, with
\(G\) locally finite and \(u_1=1\). The units \(u_g\) normalize \(B\)
and preserve a commutative domain \(C\subset Z(B)\) over which \(B\)
is module-finite. Suppose that \(u_g u_h\in u_{gh} k^\times\) for a
field \(k\subset C\cap Z(R)\). Write \(T=\bigoplus_g u_g k\).
The classical right quotient ring is \(Q=M_s(D)\) over a division
ring \(D\). Rank means matrix rank in \(Q\). Put
\[
                         \rho=\min_{0\ne z\in T}\operatorname{rank}(z).
                                                                         \tag{1}
\]
**Theorem.** For every two-sided regular \(d\in R\), arbitrary \(f\in R\)
and \(t\in R\) of rank at least \(\rho\), there exist \(H,U,V\in R\) with
\[
                              1=dU+(f+Ht)V.                             \tag{2}
\]
In particular a rank-one element of \(T\) suffices for the full affine
identity in \(R\), including every singular nonzero tail. The rank-one
element can be nilpotent. Take \(t=ad,\ f=B_0d\) for the prescribed
inputs \(0\ne a\in R,\ B_0\in R\).

Over \(Q\) the tail can be multiplied on both sides to give a fixed
\(z\in T\) of rank \(\rho\). After clearing denominators, we use a sum
of left multiples of \(z\) to separate the few coordinates at which
a regular coefficient vanishes.

**Integral reduction.** Right Ore gives a regular \(b\) with
\(fb=de\) for some \(e\in R\). Choose \(z\) as above. Since
\(\operatorname{rank}(tb)\ge\operatorname{rank}(z)\), row and column
operations over \(D\) give \(P_0(tb)Q_0=z\) for \(P_0,Q_0\in Q\).
Every finite subset of \(Q\) lies in a central localization of a finite
stage \(R_A=\bigoplus_{g\in A}u_g B\) for some finite subgroup \(A\).
Indeed write right fractions and take \(A\) containing numerator and
denominator supports. Each regular denominator has a nonzero right
multiple in \(C\), by finite-dimensional localization as a right
\(C\)-module. Multiplying that coefficient by its other \(A\)-translates
gives a right multiple in \(C^A\), central in \(R_A\) and regular in
\(R\). [Coefficient reduction](lane-W37-L-locally-finite-degrees.md)

Include \(d,t,b,z\) in the same stage. Clear central denominators on
both sides, and take a further central multiple belonging to \(dR_A\).
This gives \(p,q,u\in R_A\) and \(0\ne c\in C^A\) such that
\[
                          p t b q=z c,\qquad c=du .                    \tag{3}
\]
For instance, if \(vP_0,Q_0v\in R_A\) and \(dw=c_0\in C^A\setminus0\),
take \(p=vP_0,\ q=Q_0v c_0,\ c=v^2c_0,\ u=wv^2\).
It suffices to obtain \(1=cU'+H'zcV'\). Equation (2) then has
\(H=H'p,\ V=bqV',\ U=uU'-eqV'\).

**Ranks in the scalar algebra.** For a finite subgroup \(F\), let
\(N=|F|\) and \(T_F=\bigoplus_{g\in F}u_g k\). For every nonzero
\(a\in T_F\), \(\dim_k aT_F\ge N/s\). Indeed simplicity and length
\(s\) of \(Q_Q\) give a regular element which is a sum of at most \(s\)
two-sided multiples of \(a\). In a finite stage containing the factors,
the generic coefficient fibre represents this regular sum by an
invertible matrix. The normalized rank of \(a\) there is
\(\dim_k(aT_F)/N\), by the decomposition into right cosets of \(F\).
[Generic-fibre rank argument](lane-W37-L-locally-finite-degrees.md)

The left regular module of \(T_F\) has length at most \(s\). To see
this, let \(\lambda:T_F\to k\) extract the identity coefficient.
The pairing \((x,y)\mapsto\lambda(xy)\) is nondegenerate by testing
inverse basis units. For left ideals \(I\subsetneq J\) choose a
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
multiplication by \(x\in T_F\) in its group basis.
For sufficiently small \(\epsilon>0\) depending only on \(l,h,s\)
and the scalar field, there exist \(X_i\in T_F\) such that
\[
 \begin{gathered}
 |\operatorname{supp} w_i|\le h\epsilon N,\qquad
 \left|\operatorname{supp}\sum_i w_i M(X_i)M(z)\right|\le\epsilon N\ \Longrightarrow\
                         w_i M(z)=0\quad(1\le i\le l).                 \tag{5}
 \end{gathered}
\]
Here the \(w_i\) are rows over any extension of \(k\). For fixed input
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
of dimension at least \(N/s^2-|J|\), exceeding the entire source
dimension if \((lh+1)\epsilon<1/s^2\).

Over a field of \(q\) elements take the \(X_i\) independently and
uniformly. For each input with some \(a_i z\ne0\) and each specified
output, the probability of that output is at most \(q^{-N/s^2}\).
For any \(0<y<1\), the number of rows of support at most \(\delta N\)
is at most \([y^{-\delta}(1+(q-1)y)]^N\), by the binomial expansion.
Choose \(y\) and then \(\epsilon\) small enough that
\[
          y^{-(lh+1)\epsilon}(1+(q-1)y)^{l+1}<q^{1/s^2}.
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

On the corresponding right coefficient fibre of \(R_F\) use blocks
indexed by \(F\), with common vector space \(B/B\mathfrak m\).
Let \(P_i,Q_i\) represent left multiplication by \(p_i,q_i\), and
let \(D_c\) be the diagonal scalar operator with entries \(c_g\).
The scalar matrices act identically on each coefficient coordinate.
Put \(H'=\sum_i p_i X_i\). A row \(v\) killing \(D_c\) is supported
on its zero blocks. Each \(vP_i\) has at most \(h\epsilon N\) occupied
blocks, since each homogeneous term sends a block into one block.
If \(v\) also kills \(\sum_i P_i M(X_i)M(z)D_c\), apply (5) to
each coefficient coordinate of the rows \(vP_i\). This gives
\(vP_i M(z)=0\) for every \(i\). The identity
\(\sum_i P_i M(z)Q_i=1\) then forces \(v=0\).
The map \((x,y)\mapsto cx+H'zc y\) from \(R_F^2\) to \(R_F\) is
surjective on every fibre. Its cokernel is a finite \(C\)-module and
vanishes by Nakayama's lemma. Lift \(1\) and apply (3).
