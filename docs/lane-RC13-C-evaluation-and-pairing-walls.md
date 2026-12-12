# Evaluation domains, connecting maps, finite orbits and two-term pairings

This note executes Packets 6--9 of [idea-inbox.md](idea-inbox.md) for a
simple right Noetherian ring \(R\) with centre \(k=Z(R)\) and a cyclic
critical Goldie-torsion right module \(M\).

## 1. Packet 6: cyclic images and extendible maps (REFUTED)

Let \(A\supseteq tR\) be maximal among right ideals with \(xA\ne M\) for all
\(x\in M\), and set \(N=R/A\). For any nonzero submodule \(L=B/A\subseteq N\)
(\(B\supsetneq A\)), maximality of \(A\) supplies \(m\in M\) with \(mB=M\),
while \(mA\ne M\). Choosing any maximal submodule \(K\subsetneq M\) with
\(mA\subseteq K\) and setting \(S=M/K\) gives a nonzero extendible map
\(\psi_{m,\varphi}:N\twoheadrightarrow M/mA\twoheadrightarrow S\) satisfying
\(\psi_{m,\varphi}(L)=S\ne0\).

**Proposition 1 (No invisible submodule).** The common kernel of all maps
\(\psi_{m,\varphi}:N\to S\) induced by surjections \(\varphi:M\twoheadrightarrow S\)
and elements \(m\in M\) with \(mA\subseteq\ker\varphi\) is **zero**, and
\(\operatorname{rad}(N)=0\).

**Proof.** Every nonzero submodule \(L\subseteq N\) admits a pair
\((m,\varphi)\) with \(\psi_{m,\varphi}(L)=S\ne0\), so no nonzero element
of \(N\) lies in the intersection of all \(\ker\psi_{m,\varphi}\). \(\square\)

Thus Packet 6's first unproved implication (finding a nonzero submodule
invisible to these extendible maps) is self-contradicted, and
\(\operatorname{rad}(N)=0\) already holds at \(N=M\) with
\(A=\operatorname{ann}_R(m_0)\).

## 2. Packet 7: maximal evaluation and the connecting map (WALL)

Let \(A\ne0\) be maximal failing as above, and choose \(m\in M\) maximizing
\(L=mA\) by inclusion (by Noetherianity of \(M\)). Set \(Q=M/L\).

**Proposition 2 (Injectivity of the connecting map).** For every \(a\in A\)
with \(m\in M(1-a)\) (in particular every \(a\in A\cap\operatorname{ann}_R(m)\)),
the additive connecting map
\[
 \partial_a:\ker_Q(1-a)\longrightarrow L/L(1-a),\qquad
 \bar v\longmapsto v(1-a)+L(1-a)
\]
is injective. Equivalently, no \(v\in M\setminus L\) satisfies \(va=v\).

**Proof.** Pick \(y\in M\) with \(y(1-a)=m\). Since \(A\) is a right ideal
and \(a\in A\), \((1-a)A\subseteq A\), so \(L=mA=y(1-a)A\subseteq yA\),
forcing \(yA=L\) by maximality of \(L\). If \(\bar v\in\ker\partial_a\),
write \(v(1-a)=\ell(1-a)\) with \(\ell\in L\) and put \(v'=v-\ell\), so
\(v'(1-a)=0\). Then \((y+v')(1-a)=m\), so \((y+v')A=L\) as well. Hence
\(v'=v'a\in(y+v')A+yA=L\), giving \(\bar v=0\). \(\square\)

**Wall.** Producing \(a\in A\cap\operatorname{ann}_R(m)\) with
\(\ker\partial_a\ne0\) is equivalent to producing \(v\in M\setminus L\) with
\(va=v\), i.e. the open comaximal-pair problem
[UM-24](lane-RC8-G2-comaximal-first-gap.md). Prescribing a large fixed space
\(\ker_Q(1-a)\) on \(Q\) by density does not bound
\(\dim_k(L/L(1-a))\) from above (which can be infinite), so a large fixed
space alone cannot force a kernel of \(\partial_a\).

## 3. Packet 8: finite orbits and unilateral-shift obstruction (WALL)

Let \(0\ne L\subsetneq M\) and let \(I\ne0\) be a right ideal.

**Proposition 3 (Finite-orbit projector).** If \(a\in I\) and \(v\in M\)
satisfy \(va^j\notin L\) for arbitrarily large \(j\) and
\(\dim_k\sum_{j<n}kva^j<n\) for some \(n\), then some \(p(a)\in I\) fixes a
vector outside \(L\).

**Proof.** On the finite-dimensional \(k\)-space \(E=\sum_{j<n}kva^j\), the
Fitting decomposition \(E=E_{\mathrm{nil}}\oplus E_{\mathrm{inv}}\) under
right multiplication by \(a\) has \(E_{\mathrm{inv}}\not\subseteq L\)
(since \(va^j\notin L\) for arbitrarily large \(j\)). By the Chinese remainder
theorem in \(k[t]\), the projector onto \(E_{\mathrm{inv}}\) is given by a
polynomial \(p(a)\in a k[a]\subseteq I\), which fixes every
\(v_0\in E_{\mathrm{inv}}\setminus L\). \(\square\)

**Wall.** Fixing \(v(a-1)=w\in L\) and varying \(a\mapsto a+b\) with
\(b\in B_j=I\cap\operatorname{ann}_R(v)\cap\bigcap_{i=0}^{j-1}\operatorname{ann}_R(wa^i)\)
keeps \((v,w,wa,\dots,wa^j)\) fixed and shifts \((wa^j)a\) by \((wa^j)b\).
Trapping \(w\) in \(\sum_{i\le j}kwa^i\) requires the \((j+1)\)-dimensional
affine \(k\)-space \(-wa^{j+1}+\sum_{i\le j}kwa^i\) to meet the submodule
\((wa^j)B_j\). Because \(B_j\) is an intersection of \(j+1\) annihilators,
the \(k\)-codimension of \((wa^j)B_j\) in \(L\) is uncontrolled (and can
already be infinite in a simple quotient of \(L\), or grow exponentially
\(\ge q^j\) over \(\mathbb{F}_q\) by UM-26), so the affine space can miss
\((wa^j)B_j\) at every \(j\).

## 4. Packet 9: two terms in a full ideal (REFUTED homogeneous / WALL)

Let \(1=\sum_{i=1}^n a_i d b_i\) be a shortest identity for regular \(d\in R\)
(\(n>2\)). If \(\sum_{i<n}a_i d r_i=a_n h\), \(\sum_{i<n}s_i d b_i=k b_n\)
and \(h+k+\sum_{i<n}s_i d r_i=d\), then
\(\sum_{i<n}(a_i+a_n s_i)d(b_i+r_i b_n)=1\), compressing \(n\) to \(n-1\).

**Proposition 4 (Homogeneous pairing obstruction at \(n=3\)).** Over a two-sided
Ore domain \(R\) with principal one-sided ideals and fraction division ring
\(Q\), let \((r_1^0,r_2^0)^T\) and \((s_1^0,s_2^0)\) generate the homogeneous
kernels \(a_1 d r_1+a_2 d r_2=0\) and \(s_1 d b_1+s_2 d b_2=0\). Then
\[
 \Delta_0 := s_1^0 d r_1^0 + s_2^0 d r_2^0
 = s_2^0 d b_2 (a_1 d b_1)^{-1}(1-a_3 d b_3)b_2^{-1} r_2^0 \in R.
\]
With \(h=k=0\), compression requires \(v\Delta_0 u=d\) for a single pair
\(u,v\in R\). In any domain with a degree function where \(d\) is an atom
(such as \(d=x\) in \(A_1(\mathbb{C})\)), this fails whenever
\(\deg\Delta_0>\deg d\).

**Proof.** Solving \(r_1^0=-(a_1 d)^{-1}(a_2 d)r_2^0\) and
\(s_1^0=-s_2^0(db_2)(db_1)^{-1}\) in \(Q\) gives
\[
 s_1^0 d r_1^0 + s_2^0 d r_2^0
 = s_2^0 d b_2 (a_1 d b_1)^{-1}(a_1 d b_1+a_2 d b_2)b_2^{-1}r_2^0
 = s_2^0 d b_2 (a_1 d b_1)^{-1}(1-a_3 d b_3)b_2^{-1}r_2^0.
\]
Every homogeneous pair has \((r,s)=((r^0)u,\ v(s^0))\), so
\(\sum s_i d r_i=v\Delta_0 u\). \(\square\)

**Wall.** The homogeneous pairing (\(h=k=0\)) is refuted by degree/atom
obstructions, and the inhomogeneous equation \(h+k+\sum s_i d r_i=d\) coupled
to \(\sum a_i d r_i\in a_3 R\), \(\sum s_i d b_i\in R b_3\) supplies no
mechanism producing an integral solution in \(R\).
