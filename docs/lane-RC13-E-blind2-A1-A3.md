# Blind2 packets A1--A3: Casoratian refutation, endomorphism wall, and two-shift cyclicity

This note executes packets `Blind2 A1`--`Blind2 A3` of
[idea-inbox.md](idea-inbox.md) for the dimension-one G2 normal form
(\(N=cR\subsetneq M\) cyclic essential \(1\)-critical, \(S=M/N=R/J\) simple,
\(\theta:J\to N\) nonsplit).

## 1. Blind2 A1: surjectivity of \(N[a]\) onto \(T=L/\operatorname{rad} L\) (REFUTED)

Blind2 A1's sufficiency argument (when \(N[a]=\{n\in N:na=0\}\) maps onto
\(T=L/\operatorname{rad} L\), choosing \(\Delta\)-independent coordinates
modulo the finite-dimensional extending-value subspace \(W_S+H\) inside the
infinite-dimensional \(\Delta\)-space \(S\)) is valid. However, its premise
fails for *every* \(a\in J\) in a finite-centre simple Noetherian domain.

**Proposition 1 (Casoratian finiteness obstruction in \(R_P\)).** Let
\(R_P=\mathbb{F}_q[u_1^{\pm1},u_2^{\pm1}][w^{\pm1};\sigma]\) be the simple
two-sided Noetherian domain of [DI-86](lane-RC2-A-adaptive-recovery.md) with
hyperbolic \(\sigma\) and centre \(\mathbb{F}_q\), and let
\(N=R_P/(w-1)R_P\cong\mathbb{F}_q[u_1^{\pm1},u_2^{\pm1}]\)
(\(D=\mathbb{F}_q(u_1,u_2)\), \(D^\sigma=\mathbb{F}_q\)). For every
nonzero \(a=\sum_{j=r}^s w^j a_j\in R_P\) (\(a_r,a_s\ne0\)),
\[
  \dim_{\mathbb{F}_q} N[a]\le \dim_{\mathbb{F}_q} D[a]\le s-r<\infty.
\]
Hence \(N[a]\) is finite (\(|N[a]|\le q^{s-r}\)), whereas for every \(a\in J\)
with \(0\ne\theta(a)R\subsetneq N\), the nonzero semisimple quotient
\(T=L/\operatorname{rad} L\) contains a simple \(R_P\)-module \(S\) and is
infinite (since \(R_P\) is simple non-Artinian). Thus \(N[a]\) never maps
onto \(T\) for any \(a\in J\).

*Proof.* Multiplying by the unit \(w^{-r}\) puts \(a=\sum_{j=0}^d w^j a_j\)
(\(d=s-r\), \(a_0,a_d\ne0\)), acting on \(D\) by
\(f\cdot a=\sum_{j=0}^d \tau^j(f)a_j\) (\(\tau=\sigma^{-1}\),
\(D^\tau=\mathbb{F}_q\)). By the standard Casoratian lemma, elements
\(f_1,\dots,f_m\in D\) are \(D^\tau\)-linearly independent iff
\(\det(\tau^j(f_i))_{0\le j<m}\ne0\): a minimal singular relation
\(\tau^j(f_m)=\sum_{i<m}c_i\tau^j(f_i)\) (\(0\le j<m\)) gives
\(\sum_{i<m}\tau^{-1}(\tau(c_i)-c_i)\tau^j(f_i)=0\) (\(0\le j<m-1\)),
forcing \(\tau(c_i)=c_i\in D^\tau\). Thus \(d+1\) solutions in \(D[a]\)
cannot be \(D^\tau\)-independent, giving \(\dim_{\mathbb{F}_q}D[a]\le d\). \(\square\)

## 2. Blind2 A2: stabilized endomorphism \(\bar F:N/U_\infty\to N/U_\infty\) (WALL)

For \(v\in N\) with \(vJ=N\), the ascending chain \(U_0=0\),
\(U_{i+1}=\theta(\{j\in J:vj\in U_i\})\) satisfies \(U_i\subseteq(\theta+v)(J)\)
by induction and stabilizes (since \(U_1=\theta(K)\ne0\) and \(N/U_1\) has
finite length) at \(U_\infty\), inducing a well-defined \(R\)-endomorphism
\(\bar F:N/U_\infty\to N/U_\infty\), \(vj+U_\infty\mapsto\theta(j)+U_\infty\),
with \((\theta+v)(J)/U_\infty=\operatorname{im}(\bar F+\operatorname{id})\).
Hence \(\bar F+\operatorname{id}\) is surjective iff \((\theta+v)(J)=N\)
(exact detector for whether \(y+v\) generates \(M\)).

**Cheapest test and wall.** Under a central unit \(u=\lambda\in Z(R)^\times\),
\(U_\infty\) is unchanged and \(\bar F\) scales to \(\lambda^{-1}\bar F\).
When \(N/U\) is simple and \(|Z(R)|\ge3\), any \(\lambda\ne1\) moves
\(F=-\pi\) to \(-\lambda^{-1}\pi\ne-\pi\); at \(Z(R)=\mathbb{F}_2\),
central units do not move \(v\) at all, and at general \(q=|Z(R)|\) a
finite-length \(N/U_\infty\) can have all of \(\mathbb{F}_q^\times\) as
eigenvalues of \(\bar F\) (`CF-54` / `DI-86`). Noncentral units \(u\in R^\times\)
with \(uJ=J\) need not exist (e.g. when \(R^\times=Z(R)^\times\)), leaving
no producer for \(v\).

## 3. Blind2 A3: two commuting shifts \(R=k[X^{\pm1},Y^{\pm1};\sigma,\tau]\) (REFUTED on testbed family)

Let \(k=\mathbb{F}_p(t_{i,j}\mid (i,j)\in\mathbb{Z}^2)\) with
\(\sigma(t_{i,j})=t_{i+1,j}\), \(\tau(t_{i,j})=t_{i,j+1}\),
\(B=k[Y^{\pm1};\tau]\) (\(Yc=\tau(c)Y\)), \(R=B[X^{\pm1};\sigma]\),
and \(N=R/(X-1)R\cong B\) with \(f\cdot X=\sigma^{-1}(f)\).

**Proposition 2 (Simplicity and cyclicity for \(J=u((X-1)R+h(Y)R)\)).**
Let \(h(Y)\in\mathbb{F}_p[Y]\) satisfy \(\deg h=d\ge1\) and \(h(0)\ne0\).
1. If \(h\) is an irreducible quadratic over \(\mathbb{F}_p\), then
   \(R/((X-1)R+h(Y)R)\cong B/h(Y)B\) is simple: a right divisor \(Y-a\)
   (\(a\in k^\times\)) of \(Y^2+\alpha Y+\beta\) satisfies
   \(\tau(a)=-\alpha-\beta a^{-1}\), impossible for \(a\in\mathbb{F}_p\)
   (irreducibility) and for \(a\in k\setminus\mathbb{F}_p\) (comparing
   maximum \(j\)-index of \(t_{i,j}\)).
2. For *every* \(h(Y)\in\mathbb{F}_p[Y]\) with \(d\ge1,h(0)\ne0\), every
   unit \(u\in R^\times\), and every \(R\)-map \(\theta:u((X-1)R+h(Y)R)\to N\),
   there exists \(n\in N\) with \((\theta+n)(uJ)=N\). Thus no counterexample
   exists in this family.

*Proof of (2).* By bijectivity of \(n\mapsto nu\), set \(u=1\) and
\(c=\theta(h(Y))\in B\). Every nonzero \(\sigma\)-invariant right ideal of
the right Euclidean domain \(B\) has a unique monic lowest-degree generator
\(g(Y)=\sum_{a=0}^s g_a Y^a\) with \(g_0\ne0\), which must satisfy
\(\sigma(g)=g\); since \(k^\sigma=\mathbb{F}_p\), we have
\(g(Y)\in\mathbb{F}_p[Y]\). Choose \(M\in\mathbb{Z}\) strictly greater than
all \(j\)-indices of \(t_{i,j}\) appearing in \(c\), and put \(n=t_{0,M}\).
Suppose a monic \(g(Y)\in\mathbb{F}_p[Y]\) with \(1\le s\le d\) and
\(g_0\ne0\) left-divides \(c_n=c+t_{0,M}h(Y)\). Left-dividing \(c\) and
\(t_{0,M}h(Y)\) by \(g(Y)\in\mathbb{F}_p[Y]\) gives remainders \(r_1\) (free
of \(t_{0,M},\dots,t_{0,M-d}\)) and \(r_2\) (linear in
\(t_{0,M},\dots,t_{0,M-d}\)); hence \(r_1+r_2=0\) forces \(r_2=0\), so
\(t_{0,M}h(Y)=g(Y)q(Y)\) with \(q(Y)=\sum_{b=0}^{d-s}c_b Y^b\). Comparing
\(Y^d\) gives \(c_{d-s}=t_{0,M-s}\). Let \(m_{\min}\le M-s<M\) be the least
\(m\) with \(t_{0,m}\) appearing in some \(c_b\), and let \(b_0\) be the
least \(b\) with \(t_{0,m_{\min}}\) in \(c_b\). In
\(g(Y)q(Y)=\sum_{a,b}g_a\tau^a(c_b)Y^{a+b}\), every \(a>0\) shifts
\(t_{0,m}\) to \(t_{0,m+a}\) with \(m+a>m_{\min}\), so \(t_{0,m_{\min}}\)
survives with nonzero coefficient from \(g_0 c_{b_0}\) at \(Y^{b_0}\),
contradicting that \(t_{0,M}h(Y)\) involves only \(t_{0,M}\). Thus \(g=1\),
so \(c_n R=\sum_{m\in\mathbb{Z}}\sigma^{-m}(c_n)B=B=N\). \(\square\)
