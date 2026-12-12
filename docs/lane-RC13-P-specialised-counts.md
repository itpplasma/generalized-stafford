# Specialised fibres: the DI-86 type count is 1 and d, with no non-rational types

Ledger row `DI-123`. Scout computation for
[DI-111](lane-RC13-G-orbit-window.md) and DI-117. Result, as evidence from
random specialisations of the scalars and not as proof: for the lane RC13-G
datum, \(K/xR\) has exactly 1 (generic window) and \(d\) (adversarial window)
maximal submodules for \(d=2,\dots,6\), against \(2^d\). Every type is a rational
point \(\mu^A\). There are no non-rational periodic points, and \(I_x\) is
radical.

## Question

Notation of [lane RC13-G §3](lane-RC13-G-orbit-window.md#3-test-in-the-di-86-domain):
\(p=2\), \(k_0=\mathbb F_2(\mu_1,\mu_2)\), \(C=k_0[u^{\pm1}]\),
\(\alpha(\mu^m)=\mu^{Pm}\), \(\sigma|_C\) acts by \(P=\begin{psmallmatrix}2&1\\1&1\end{psmallmatrix}\) on the exponents of
\(\mu\) and \(u\), \(x=g f(\zeta)\) with \(g=u_1-1\), \(f\) the first
irreducible of degree \(d\), \(I_x=\sum_j\sigma^j(x)C\). The question is how the
number of maximal submodules of \(K/xR=T/I_xT\) grows with \(d\). The exact
closure over \(k_0\) blows up at \(d=3\) (README benchmark).

## Model in recurrence coordinates

Let \(f(\zeta)=\sum_{j=0}^{W}\varphi_jw^j\) with \(W=d(d-1)\) and
\(\varphi_j\in k_0\). Set \(\Phi(\mu)=(\mu_1^2\mu_2,\mu_1\mu_2)\), so that
\(\alpha^s(h)(\mu)=h(\Phi^s\mu)\), and \(\chi_n(u)=u^{P^ne_1}\). Then

\[
\sigma^{m-c}(x')(\mu,u)=\sum_{j=0}^{W}\varphi_j(\Phi^{m-j}\mu)\,
  \bigl(\chi_{m-j}(u)-1\bigr)=\sum_{j=0}^{W}\varphi_j(\Phi^{m-j}\mu)\,\chi_{m-j}(u)
\tag{1}
\]

because \(1\cdot f(\zeta)=\sum_j\alpha^{-j}(\varphi_j)=0\). The exponents satisfy
\(P^{n+1}e_1+P^{n-1}e_1=3P^ne_1\), hence

\[
\chi_{n+1}\chi_{n-1}=\chi_n^3 .
\tag{2}
\]

Conversely, a sequence with \(\chi_0\chi_1\ne0\) and (2) is \(\chi_n(u)\) for
\(u=(\chi_0,\chi_1\chi_0^{-2})\). Since \(\varphi_0=f(a_0)\ne0\) and
\(\varphi_W\ne0\), (1) is a recurrence of order \(W\) in both directions. So
\(V(I_x)\) is isomorphic to the scheme of sequences that solve (1) for all
\(m\) and (2) for all \(n\). With unknowns \(X_n=\chi_n\), \(0\le n<W\),
extended by (1) to \(-N\le n<W+N\), this is the ideal

\[
E_N=\bigl(\chi_{n+1}\chi_{n-1}-\chi_n^3:\ -N<n<W-1+N\bigr)+(t\chi_0\chi_1-1)
\tag{3}
\]

in \(W+1\) variables of degree 3. \(E_N\) is the ideal of \(2N\) consecutive
shifts of \(x\). The exponent growth \(F_{2n}\) of (1) in \(u\) disappears.

**Specialisation.** \(\mu\mapsto\mu_0\in(\mathbb F_q^*)^2\), \(q=2^k\), maps
the \(\varphi_j(\Phi^s\mu)\) to values along the orbit \(\Phi^s\mu_0\). These
values are computed pointwise: Moore system for \(\zeta\), then Horner for
\(f(\zeta)\). For \(\mu_0\) outside a proper Zariski-closed set, the fibre
\(E_N(\mu_0)\) has the \(\mathbb F_q\)-dimension and the number of geometric
points of the generic fibre. Points are counted from the minimal polynomial
\(h\) of a random linear form and from \(\gcd(h,T^{q^e}-T)\), which works over
\(\overline{\mathbb F}_q\) and therefore sees non-rational points. A degree-1
point is called monomial if \(\chi_n=(\Phi^n\mu_0)^m\) for some
\(|m_i|\le20\): this is the specialised rational point \(\mu^A\) with
\(Ae_1=m\).

Validation: at \(d=2\) the fibres reproduce the exact closure, vdim 1 with point
\(\mu^0\) and vdim 2 with points \(\mu^0,\mu^I\). At \(d=2,3\) the specialised
\(u\)-shift ideal \((\sigma^i(x')(\mu_0,u))_{|i|\le1}\), a computation without
(2), gives the same vdim (1 and 3). Positive control: at \(d=3\), \(N=1\) (two
shifts) gives 370 geometric points, almost all of them non-rational. From
\(N=2\) on, the count drops to the closure value. Stability in \(N\): at
\(d=4\) the vdim is the same for \(N=12,20,30,40\), at \(d=5\) for \(N=300,400\).

## Results

Fields \(\mathbb F_{2^{14}}\) (table field) and \(\mathbb F_{2^{20}}\); one
core per run; `bench_spec.sing`. A row holds for every specialisation run.

| \(d\) | window | specialisations | \(N\) | vdim \(=\) geometric points | rational \(\mu^m\) | non-rational | maximal submodules | \(2^d\) | time per fibre |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | gen | 5 + 3 | 4 | 1 | \(m=0\) | 0 | 1 | 4 | < 1 s |
| 2 | adv | 5 + 3 | 4 | 2 | \(m=0,e_1\) | 0 | 2 | 4 | < 1 s |
| 3 | gen | 5 + 3 | 12 | 1 | \(m=0\) | 0 | 1 | 8 | < 1 s (2 s at \(q=2^{20}\)) |
| 3 | adv | 5 + 3 | 12 | 3 | \(m=0,e_1,2e_1\) | 0 | 3 | 8 | < 1 s (2 s) |
| 4 | gen | 5 + 3 | 40 | 1 | \(m=0\) | 0 | 1 | 16 | 5 s (4-5 min) |
| 4 | adv | 5 + 2 | 40 | 4 | \(m=ie_1,\ 0\le i<4\) | 0 | 4 | 16 | 5 s (4-5 min) |
| 5 | gen | 6 + 0 | 300, 400 | 1 | \(m=0\) | 0 | 1 | 32 | 30-37 s |
| 5 | adv | 6 + 0 | 300, 400 | 5 | \(m=ie_1,\ 0\le i<5\) | 0 | 5 | 32 | 28-36 s |
| 6 | gen | 1 + 0 | 700 | 1 | \(m=0\) | 0 | 1 | 64 | 350 s |
| 6 | adv | 1 + 0 | 700 | 6 | \(m=ie_1,\ 0\le i<6\) | 0 | 6 | 64 | 350 s |

Specialisations "a + b" means a over \(\mathbb F_{2^{14}}\) and b over
\(\mathbb F_{2^{20}}\). With vdim equal to the number of geometric points and
every point a monomial \(\mu^A\), \(I_x\) is radical and every point is an
\(\alpha\)-fixed rational point, so the maximal submodules of \(K/xR\) are the
kernels of \(K/xR\to S_{\mu^A}\), one for each point
([RC13-G §3](lane-RC13-G-orbit-window.md#3-test-in-the-di-86-domain)). The
types are exactly the monomials of the window \(V\): \(V'=\ker f(\zeta)\) adds
no rational point, and no non-rational periodic point occurs.

## Judgement

- The type count is polynomial, in fact at most \(d\): 1 for the generic window
  and \(d\) for the adversarial window, against \(2^d\). Specialisation
  artefacts did not occur in any run. All specialisations agree, and the
  count at \(\mathbb F_{2^{20}}\) equals the count at \(\mathbb F_{2^{14}}\).
- This supports the counting route of DI-111 in the DI-86 domain for this
  datum, through \(d=6\). Every \(\lambda\) except at most \(d\) gives a generator
  \(g+\lambda(\zeta)\) of \(K\) (Proposition A). The DI-86 domain is covered
  by PR-139, so this tests the mechanism, not the conjecture.
- Strength: numerical evidence. The specialisations are random and not
  certified generic, and the closure is detected by stability in \(N\), not
  by \(\alpha\)-stability over \(k_0\).

## Open

- A proof that \(V(I_x)\) consists of the monomials of \(V\). For example: a
  solution of (1) and (2) lies in \(V'\) and is multiplicative, and
  multiplicative elements of \(V'\) are monomials.
- Other data: other \(g\), windows with non-monomial elements of \(V'\setminus V\),
  \(p>2\). Modules other than \(K\) are not touched.
