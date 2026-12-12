# Collapse of the three-annihilator partition to a two-annihilator comaximal pair

Let \(R\) be a nonzero unital ring, let \(M\) be a right \(R\)-module, and let
\(t\in R\). This note executes Packet 4 of
[idea-inbox.md](idea-inbox.md#4-three-annihilators) and shows that its
partition-of-unity ansatz \(a+b+c=1\) with common value \(w=uc=vb\) collapses
unconditionally to a two-annihilator comaximal pair \((x,d)\)
([UM-24](lane-RC8-G2-comaximal-first-gap.md)) that already generates \(M\)
as \((x+d)R=M\).

## 1. Exact collapse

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

## 2. Conclusion

In Packet 4, requiring \(w=uc=vb\) to escape \(xR\) (or cover \(M/xR\))
already forces \(d=v-u\in Mt\setminus xR\) with \(da=d\) and \(xa=0\), which
is the exact two-annihilator comaximal pair of
[UM-24](lane-RC8-G2-comaximal-first-gap.md) and directly yields \((x+d)R=M\).
The three-annihilator ansatz with a single common value \(uc=vb\) therefore
provides no reduction beyond the comaximal-pair gap; any genuine three-annihilator
construction must avoid setting \(uc=vb\) (for instance using distinct
witnesses in \(ucR\cap vbR\) rather than a single element \(uc=vb\)).
