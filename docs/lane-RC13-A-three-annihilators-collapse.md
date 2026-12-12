# Collapse of the three-annihilator partition to a two-annihilator comaximal pair

Let \(R\) be a nonzero unital ring, let \(M\) be a right \(R\)-module, and let
\(t\in R\). This note executes Packets 4 and 5 of
[idea-inbox.md](idea-inbox.md#4-three-annihilators):

1. Packet 4's equal-value partition ansatz \(a+b+c=1\) with \(w=uc=vb\)
   collapses unconditionally to a two-annihilator comaximal pair \((x,d)\)
   ([UM-24](lane-RC8-G2-comaximal-first-gap.md)) that already generates \(M\)
   as \((x+d)R=M\).
2. Packet 5's independent-multiplier variant avoids that immediate collapse,
   but still requires constructing a comaximal pair \((U',V')\) inside \(M\)
   (\(\operatorname{ann}_R(U')+\operatorname{ann}_R(V')=R\), cyclicity of
   \(U'R\oplus V'R\)) from a non-submodule additive variation confined to
   \((U+K_p)\times(V+K_q)\).

## 1. Packet 4: exact collapse to a comaximal pair

Fix \(x\in Mt\), \(a\in\operatorname{ann}_R(x)\), and \(r,h\in R\). Put
\[
 b=(1-a)r+h,\qquad c=1-a-b=(1-a)(1-r)-h. \tag{1}
\]
Suppose \(u,v\in Mt\) satisfy
\[
 ub=0,\qquad vc=0,\qquad uc=vb=:w. \tag{2}
\]

**Proposition 1 (Collapse to a comaximal pair).** Under (1) and (2), put
\(d=v-u\in Mt\). Then:
1. \(da=d\) (equivalently \(1-a\in\operatorname{ann}_R(d)\), so
   \(\operatorname{ann}_R(x)+\operatorname{ann}_R(d)=R\)).
2. \(w=dh\in dR\).
3. \((x+d)R=xR+dR\supseteq xR+wR\). In particular, if \(xR+wR=M\), then
   \((x+d)R=M\) already holds with \(x+d\in Mt\).

**Proof.** From (1) and (2),
\[
 w=uc=u(1-a-b)=u(1-a)-ub=u(1-a),
\]
and likewise
\[
 w=vb=v(1-a-c)=v(1-a)-vc=v(1-a).
\]
Subtracting gives \(d(1-a)=(v-u)(1-a)=w-w=0\), hence \(da=d\), proving (1).

Substituting \(w=u(1-a)\) into \(0=ub=u(1-a)r+uh\) gives \(wr=-uh\), and
substituting \(w=v(1-a)\) into \(0=vc=v(1-a)(1-r)-vh\) gives \(w(1-r)=vh\).
Adding gives \(w=wr+w(1-r)=(v-u)h=dh\in dR\), proving (2).

Finally, since \(xa=0\) and \(da=d\),
\[
 (x+d)a=d,\qquad (x+d)(1-a)=x.
\]
Hence \((x+d)R=xR+dR\supseteq xR+dhR=xR+wR\), proving (3). \(\square\)

## 2. Packet 5: independent return multipliers and the comaximal-pair wall

Packet 5 of [idea-inbox.md](idea-inbox.md#5-independent-return-multipliers)
avoids \(uc=vb\) by taking \(b=(1-a)r\), \(c=(1-a)(1-r)\), \(U=u(1-a)\),
\(V=v(1-a)\), and requiring
\[
 Ur=0,\qquad Vr=V,\qquad Up=Vq\text{ generates }M/xR \tag{3}
\]
for independent multipliers \(p,q\in R\), then varying \(a\mapsto a+d\) over
\[
 \mathcal{D}=\{d\in\operatorname{ann}_R(x):udp=0,\ vdq=0\}.
\]

**Proposition 2 (Reduction to a comaximal pair and variation-space bound).**

1. For fixed \(U,V\in M\), existence of \(r\in R\) with \(Ur=0\) and \(Vr=V\)
   is equivalent to \(\operatorname{ann}_R(U)+\operatorname{ann}_R(V)=R\)
   (equivalently, \((U,V)R=UR\oplus VR\) is cyclic,
   [UM-24 Lemma 3](lane-RC8-G2-comaximal-first-gap.md)).
2. Put \(K_p=\{m\in M:mp=0\}\) and \(K_q=\{m\in M:mq=0\}\). As \(d\) ranges
   over \(\mathcal{D}\), the shifted pair \((U',V')=(U-ud,V-vd)\) stays inside
   \((U+K_p)\times(V+K_q)\). In particular:
   - if \(K_p=K_q=0\), \((U,V)\) is invariant;
   - in the simple two-sided Noetherian centre-\(\mathbb{F}_p\) domain of
     [DI-86](lane-RC2-A-adaptive-recovery.md), first-order non-injective
     multipliers \(p,q\) have \(|K_p|=|K_q|=p\) (Lemma 2 there), so
     \((U',V')\) takes at most \(p^2\) values;
   - in any commutative ring, no nonzero \(U',V'\) in a uniform module \(M\)
     satisfy \(\operatorname{ann}_R(U')+\operatorname{ann}_R(V')=R\) (UM-24 Lemma 3(3)).

**Proof.** For (1), \(Ur=0\) and \(Vr=V\) say \(r\in\operatorname{ann}_R(U)\)
and \(1-r\in\operatorname{ann}_R(V)\), which is equivalent to
\(\operatorname{ann}_R(U)+\operatorname{ann}_R(V)=R\). For (2), \(udp=0\)
and \(vdq=0\) mean \(ud\in K_p\) and \(vd\in K_q\); the three bullets follow
directly from the definitions and the cited lemmas. \(\square\)

**Wall.** Packet 5 does not collapse directly to \((x+d)R=M\), but solving
(3) requires constructing a comaximal pair \((U',V')\) of nonzero elements in
\(M\) (cyclicity of the length-\(2\) critical direct sum \(U'R\oplus V'R\)),
while the \(a\mapsto a+d\) variation is confined to the non-submodule additive
set \((U+K_p)\times(V+K_q)\) (finite of size \(\le p^2\) for first-order
multipliers in DI-86) and supplies no mechanism forcing
\(\operatorname{ann}_R(U')+\operatorname{ann}_R(V')=R\).
