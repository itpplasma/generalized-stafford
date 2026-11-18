# Singular tails over locally finite groups of degrees

Let \(R=\bigoplus_{g\in G}u_g B\) be simple right Noetherian, with
\(G\) locally finite and \(u_1=1\). The units \(u_g\) normalize \(B\)
and preserve a commutative domain \(C\subset Z(B)\) over which \(B\)
is module-finite. Fix a field \(k\subset C\cap Z(R)\) and a finite-dimensional
unital \(k\)-subalgebra \(K\subseteq B\). Assume the units normalize \(K\) and
\(u_g u_h\in u_{gh} K^\times\). Put \(T=\bigoplus_g u_g K\) and
\(m=\dim_k K\). Scalar twists are included by taking \(K=k\).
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
                              1=d_iU_i+(f_i+Ht_i)V_i.                      \tag{2}
\]
The ranks of \(H\) and the \(V_i\) can be bounded by \(\rho\). In
particular a rank-one element of \(T\) suffices for the full affine
identity in \(R\), including every singular nonzero tail. The rank-one
element can be nilpotent. Take \(t=ad,\ f=B_0d\) for the prescribed
inputs \(0\ne a\in R,\ B_0\in R\).

Over \(Q\) the tail can be multiplied on both sides to give a fixed
\(z\in T\) of rank \(\rho\). After clearing denominators, we use a sum
of left multiples of \(z\) to separate the few coordinates at which a regular
coefficient vanishes.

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

**Dimensions of the simple modules.** For a finite subgroup \(F\) put
\(N=|F|\) and \(T_F=\bigoplus_{g\in F}u_g K\). Every simple right or left
\(T_F\)-module has \(k\)-dimension at least \(N/s\). We prove this first
for right modules by removing the radical of \(K\) from the generic
coefficient representation.

Put \(L=\operatorname{Frac} C\), \(W=B\otimes_C L\), \(n=\dim_L W\) and
\(S_E=\bigoplus_{g\in E}u_g W\) for a finite subgroup \(E\). The central
localizations above identify \(Q=\bigcup_E S_E\). Let \(J\) be the
Jacobson radical of \(K\), which is nilpotent and preserved by the
units. Filter the right \(Q\)-module \(Q\) by the right ideals \(J^iQ\),
starting at \(i=0\). Write \(Y=\bigoplus_i J^iQ/J^{i+1}Q\) for the sum
of successive quotients. Since \(Q\) is semisimple, \(Y\cong Q_Q\).
Left multiplication on \(Y\) embeds
\(\bar T=\bigoplus_g u_g(K/J)\), where the units denote their images.
Indeed, in degree \(g\) the filtration is exactly \(u_g J^iW\). If an
element acts as zero on \(Y\), each of its coefficients sends every
\(J^iW\) into \(J^{i+1}W\). The elements of \(K\) doing this form a
nilpotent ideal because \(W\) is faithful. This ideal is exactly \(J\).

Let \(Y_E=\bigoplus_i J^i S_E/J^{i+1}S_E\), embedded in \(Y\) by the degree
decomposition. For nonzero \(a\in\bar T_F=\bigoplus_{g\in F}u_g(K/J)\),
there are at most \(s\) pairs of right \(Q\)-linear maps \(P_j,Q_j\) on
\(Y\) with \(\sum_j P_j a Q_j=1\), by matrix rank in
\(\operatorname{End}_Q(Y)\cong M_s(D)\).
They preserve \(Y_E\) for some finite \(E\supseteq F\): place their
values on bases over \(k\) of the finitely many \(J^i/J^{i+1}\), viewed
in the corresponding layers, in \(Y_E\). Those images of bases
generate the layers as right \(S_E\)-modules, including the layer at
\(i=0\). Hence the restricted maps are right \(L\)-linear and
\(s\operatorname{rank}_L(a|Y_E)\ge n|E|\).

On the other hand \(Y_E\) is, degree by degree, induced from the left
\(K/J\)-module \(\bigoplus_i J^iW/J^{i+1}W\) of \(L\)-dimension \(n\).
Applying elements of \((K/J)\otimes_k L\) to an \(L\)-basis surjects
from \(n\) regular copies onto this module. Induction gives a surjection
from \((\bar T_E\otimes_k L)^n\) onto \(Y_E\). The right cosets of \(F\)
split \(\bar T_E\) into left regular copies \(\bar T_F u_g\), giving
\[
 n|E|\le s\operatorname{rank}_L(a|Y_E)
           \le sn[E:F]\dim_k(a\bar T_F).
\]

Every simple right \(T_F\)-module factors through \(\bar T_F\), since
\(JT_F\) is nilpotent. The finite-dimensional semisimple algebra \(K/J\)
has a nondegenerate multiplication pairing: on each matrix factor
compose matrix trace with a nonzero functional on its division algebra.
Apply the resulting functional to the identity coefficient on \(\bar T_F\).
Inverse basis units and multiplication in \(K/J\) detect any nonzero
component on either side, so the new pairing is nondegenerate as well.
A simple right module embeds in the dual of \(\bar T_F\) by
\(v\mapsto(x\mapsto f(vx))\) for any nonzero linear functional \(f\).
The pairing identifies this dual with the right regular module.
Thus the bound on \(a\bar T_F\) applies to every simple right module.
Dualizing simple modules gives the same lower bound on the left.

In particular the left regular module of \(T_F\) has length at most
\(ms\), by its dimension \(mN\). The ideal \(T_F z T_F\) is therefore
the sum of at most \(ms\) left ideals \(T_F z r_j\). For a row \(w\) on
\(T_F\), use the right action \((wx)(y)=w(xy)\). If \(wz\ne0\), the
module \((wz)T_F\) contains a simple submodule. Consequently
\[
     (wz)T_F\subseteq\sum_j(wT_Fz)r_j,\qquad
                            \dim_k(wT_Fz)\ge N/(ms^2).                 \tag{4}
\]

**Simultaneous separation.** Fix \(1=\sum_{i=1}^{l}r_i z s_i\) in
\(R\) by simplicity, and let \(h\) be the maximum support size of the
\(r_i\). We use \(F\) containing all these supports, those of the
\(s_i\), and \(A\). Write \(M(x)\) for the scalar matrix of left
multiplication by \(x\in T_F\) in the group units times a fixed basis of \(K\).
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

If some \(w_i M(z)\ne0\), varying \(X_i\) gives an output space of
dimension at least \(N/(ms^2)\) by (4). Over an infinite field choose
the tuple \((X_i)\) maximizing the rank of each support-restricted
map to coordinates outside \(J\) simultaneously. This is possible
since each maximum is a nonempty open condition in an affine space,
and there are finitely many support patterns. Let \(L\) be such a
maximal-rank map. For every variation \(S\), \(S(\ker L)\subseteq
\operatorname{im}L\): in bases making \(L\) an identity block and
zeros, the coefficients of degree one in the minors of size
\(\operatorname{rank}L+1\) of \(L+xS\) kill the opposite zero block
of \(S\). An input violating (5) in \(\ker L\) would give variations
of dimension at least \(N/(ms^2)-m|J|\), exceeding the entire source
dimension if \(m(lh+1)\epsilon<1/(ms^2)\).

Over a field of \(q\) elements take the \(X_i\) independently and
uniformly. For each input with some \(w_i z\ne0\) and each specified
output, the probability of that output is at most \(q^{-N/(ms^2)}\).
For any \(0<y<1\), the number of rows of support at most \(\delta N\)
is at most \([y^{-\delta}(1+(q^m-1)y)]^N\), by the binomial expansion.
Choose \(y\) and then \(\epsilon\) small enough that
\[
          y^{-(lh+1)\epsilon}(1+(q^m-1)y)^{l+1}<q^{1/(ms^2)}.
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
\(P_i,Q_i,Z\) represent left multiplication by \(r_i,s_i,z\), and
\(D_c\) multiplication by \(c\). Thus \(D_c\) is scalar \(c_g\) in
each degree block. Put \(H'=\sum_i r_i X_i\). A row \(v\) killing
\(D_c\) is supported on its zero blocks. Each \(vP_i\) has at most
\(h\epsilon N\) occupied blocks, since each homogeneous term sends a
block into one block. If \(v\) also kills left multiplication by
\(H'zc\), the row \(v\,L_{H'z}\) is supported on the zero blocks as well.

Let \(L'=C/\mathfrak m\), \(W'=B\otimes_C L'\). Applying elements
of \(K\otimes_k L'\) to a basis of \(W'\) gives, after induction, a
degreewise surjection from \((T_F\otimes_k L')^{\dim W'}\) to this
fibre. In degree \(g\) this is the same surjection prefixed by
\(u_g\). It intertwines left multiplication by \(T_F\).
Pull back the rows \(vP_i\) along this surjection. On each free copy
they satisfy (5), by the intertwining and the support bounds.
Thus every \(vP_i Z\) vanishes on the surjection, so it is zero.
The identity \(\sum_i P_i Z Q_i=1\) forces \(v=0\).
It follows that \((x,y)\mapsto cx+H'zc y\) is surjective on
every fibre. Its cokernel is a finite \(C\)-module and vanishes by
Nakayama's lemma. Lift \(1\) in \(R_F\) and apply (3).
