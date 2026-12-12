# Singular toolkit for the test rings

`stafford.lib` computes exactly in the simple right Noetherian test rings with
centre F_p: the double shift ring (ii), K[u^{±1};σ] over F_p(t_i), the DI-86
domain and R_P. It needs Singular 4.4 and no other software.

Tests (about 1 s):

```sh
cd research/singular && Singular -q test_stafford.sing
```

The script prints one `PASS`/`FAIL` line per check and ends with an error if
any check fails.

## Procedures

Conventions: right modules; a skew polynomial Σ a_i x^i has left coefficients
and x a = σ(a) x. Field elements are kept as polynomials wherever the ideal
allows it (right ideals are unchanged by nonzero right scalars). Variable
families t_i, s_i are truncated; a shift leaving the truncation raises an
error instead of returning a wrong result.

| Procedure | Computes |
| --- | --- |
| `stFirstIrreducible(p,d)` | first monic irreducible of degree d over F_p (Sage order) |
| `stSkMul`, `stAut` | product in K[x;σ], σ^n of a coefficient |
| `stRightPseudoDiv(a,b,D)` | a c = b q + r, deg r < deg b, c a scalar (right division) |
| `stLeftPseudoDiv(a,b,D)` | c a = q b + r (left division) |
| `stGcld`, `stGcrd` | generator of Σ g_i K[x^{±1};σ] (right ideal), of Σ K[x^{±1};σ] g_i (left ideal) |
| `stInRightIdeal`, `stInLeftIdeal` | membership in a principal right or left ideal |
| `stDoubleShiftRing(p,nt,ns,off)` | ring (ii) R = K[u^{±1},v^{±1};σ,τ], K = F_p(t_i,s_i), with certificate `stCert` |
| `stShiftLaurentRing(p,nt,off)` | K[u^{±1};σ] over F_p(t_i), with certificate |
| `stN2Act(y,e)` | y·(Σ u^i e_i) on N = R/(u-1)R = K[v^{±1};τ] |
| `stN2Generates(y)` | whether y generates N, certified both ways: unit gcld, or σ-stable proper gcld |
| `stShiftWindow(basis,f,D)` | Moore/companion window: z with the companion action of f on the span, and an annihilator e of the window |
| `stN2WindowCount(g,basis)` | number of the p^d candidates g + w, w in the window, that do not generate N |
| `stDI86Init(p,variant)`, `stDI86Certificate` | rings for the DI-86 domain or R_P; simplicity, centre and coverage text |
| `stDI86Sigma`, `stDI86AlphaNum` | σ^n on C = k0[u_1^{±1},u_2^{±1}], α^n on k0 = F_p(μ_1,μ_2) |
| `stDI86WindowBasis`, `stDI86Zeta`, `stDI86FZeta` | window of lane RC13-G, ζ = Σ a_i w^i with the companion action, f(ζ) |
| `stDI86X`, `stDI86XFF` | x' = σ^c((u_1-1)·f(ζ)); `XFF` uses factored denominators and is the fast path |
| `stDI86Closure(x,lo,hi)` | α-closure I_x of xC as a standard basis over k0, certified by equal vdim of two nested shift ranges |
| `stDI86Top(I)` | maximal ideals over I_x, radical test, points μ^A with A in Z[P], and the number of maximal submodules of K/xR |
| `stDI86TypeCount(p,d,which,c)` | the whole type count of lane RC13-G §3 |
| `stDI86Kernel(beta,bm,bu)` | F_p-kernel of h ↦ Σ σ^{-i}(h) β_i on a finite ansatz in C, and the width bound |
| `stTorusWitness(P,Pinv,q)` | α-stable proper ideal of F_p[u^{±1}] for a monomial twist: the skew Laurent ring is not simple |
| `stSpecRing(p,k,W)`, `stSpecRand` | F_q[X(0..W-1),t], q = p^k (table field GF(q) for q ≤ 2^14), random element |
| `stSpecOrbit(m1,m2,lo,hi)` | orbit μ(s) = Φ^s(μ_0), Φ(μ) = (μ_1^2μ_2, μ_1μ_2), of a specialisation μ_0 ∈ F_q^2 |
| `stSpecFZeta(d,which,f,O)` | coefficients of f(ζ) evaluated along the orbit (pointwise Moore solve and Horner) |
| `stSpecFibre(d,which,m1,m2,N)` | fibre of V(I_x) over μ_0 in the coordinates χ_n = u^{P^n e_1}: recurrence f(ζ) on χ plus χ_{n+1}χ_{n-1} = χ_n^3 (2N shifts) |
| `stSpecPoints(G,O,lo,B)` | closed points of a fibre by degree over F_q, and the monomial points μ^m, \|m_i\| ≤ B |
| `stSpecCount(p,d,which,k,n,N)` | fibres over n random μ_0: vdim, geometric points, F_q-points, monomial points |

The top count is exact (`exact = 1`) when I_x is radical and every point is a
rational α-fixed point μ^A; then K/xR is the direct sum of the pairwise
non-isomorphic S_c with Hom(K,S_c) = F_p (lane RC13-G §3). Otherwise the
count of α-orbits is returned as a lower bound.

The closure avoids Buchberger over F_p(μ_1,μ_2) on the raw shifts, which
takes 20 to 30 s already at d = 2. It adds h_1 in I_x ∩ k0[u_1] and h_2 in I_x ∩ k0[u_2],
gcds of resultants of the shifts; the k0[u_i] are principal ideal domains, so
the gcds stay in I_x. The Gröbner computation then runs in a quotient of
dimension at most deg h_1 · deg h_2.

The specialised fibres (lane RC13-P) replace the exact closure for d ≥ 3.
In the coordinates χ_n the system is cubic in W + 1 = d(d-1) + 1 variables
and free of the Fibonacci exponent growth. A larger margin N gives more
equations and a faster standard basis (d = 4: 290 s at N = 12, 2 s at
N = 40). For μ_0 outside a proper closed set the fibre has the generic vdim
and number of points; the specialisations are random, not certified.

## Checks in `test_stafford.sing`

| Check | Recorded value | Source |
| --- | --- | --- |
| F_2[u^{±1}][w^{±1};α], α(u^m) = u^{Pm}, not simple | α-stable proper ideal exists | AGENTS.md, lane L4 §1.3 |
| skew Euclid identities and gcld/gcrd in K[u^{±1};σ] | exact identities | – |
| Fable 2 table, ring (ii), p = 2, d = 2, 3, 4, three g | one bad candidate of 2^d in all 9 cases; ge = 0 in 5 of 9 | lane RC13-I §2 (d), (e) |
| DI-86, d = 2, generic window | 1 maximal submodule, I_x = m_1 | lane RC13-G §3 table |
| DI-86, d = 2, adversarial window | 2 maximal submodules, points μ^0, μ^I | lane RC13-G §3 table |
| DI-86, d = 2, specialised fibres (3 over F_{2^14}, 2 over F_{2^20}) | vdim = points = monomial points = 1 (gen), 2 (adv: m = 0, e_1) | lane RC13-G §3 table, lane RC13-P |
| DI-86 kernels | dim K[w(u_1-1)-(u_1u_2^{-1}-1)] = 1 = width, spanned by u_1-1; dim ker f(ζ) on k0 = 2 = width (V' = V at d = 2) | lane RC2-A Lemma 4, RC13-G §3 |

## Benchmark: DI-86 type count at d = 3, 4

```sh
cd research/singular && D=3 W=gen timeout 1200 Singular -q bench_di86.sing
```

Machine: 32 cores, 94 GB; Singular 4.4.1; p = 2, f = first irreducible
(t^3+t+1, t^4+t+1); windows `gen` = 1, (1+μ_1+μ_2^2)^j + μ_1μ_2^{j+1} and
`adv` = 1, μ_1^j of lane RC13-G; x' = σ^c(g f(ζ)) with c = d(d-1)/2. The four
cases ran as independent processes, one core each, cap 20 min, memory cap
40 GB.

Stage 1, monomials μ^m in V' = ker f(ζ) on k0 for |m_i| ≤ 20
(`stDI86MonomialScan`, 3 points of F_{2^24}): a nonzero value excludes m
exactly, and every surviving m lies in the window V, so the lists are exact.

| d | window | time | monomials in V', \|m_i\| ≤ 20 | rational types of top(K/xR) |
| --- | --- | --- | --- | --- |
| 2 | gen | < 1 s | 1 | 1 |
| 2 | adv | < 1 s | 1, μ_1 | 2 |
| 3 | gen | 1 s | 1 | 1 |
| 3 | adv | 1 s | 1, μ_1, μ_1^2 | 3 |
| 4 | gen | 2 s | 1 | 1 |
| 4 | adv | 2 s | 1, μ_1, μ_1^2, μ_1^3 | 4 |

Each monomial gives one maximal submodule of K/xR (lane RC13-G §3), so these
are lower bounds for the count, all below 2^d. Rational types outside the box
and types from non-rational α-periodic points are not decided.

Stage 2, exact closure I_x and top count:

| d | window | x' = σ^c(g f(ζ)) | x' size | closure | result |
| --- | --- | --- | --- | --- | --- |
| 2 | gen | < 1 s | 3 u-terms, u-degree 3 | < 1 s, vdim 1 | 1 maximal submodule, exact |
| 2 | adv | < 1 s | 3 u-terms, u-degree 3 | < 1 s, vdim 2 | 2, exact |
| 3 | gen | 68 s (f(ζ) 4 s, shifts 15 s, content gcd 48 s) | 7 u-terms, u-degree 28, μ-degree 493, 138142 terms | first resultant unfinished after 18 min, 10 GB | none |
| 3 | adv | 1 s | 7 u-terms, u-degree 28, μ-degree 176, 8312 terms | first resultant unfinished after 19 min, 2.8 GB | none |
| 4 | gen | unfinished: Horner step 3 of 4 cancelling after 18 min | – | not reached | none |
| 4 | adv | unfinished: 40 GB cap hit after 10 min | – | not reached | none |

Where it blows up:

- d = 3: the first resultant Res_{u_2}(x', σx') of polynomials of u-degree 28
  and 57 has u_1-degree up to 28·57 = 1596 and μ-degree up to about
  57·176 + 28·421 ≈ 2.2·10^4 (adv; about 5·10^4 for gen). The Sage attempt
  ran Buchberger over F_2(μ_1,μ_2) on shifts of the same size.
- d = 4: f(ζ) itself, width 12. Horner step 3 of 4 produces numerators of
  573700 terms after 68 s (gen), step 4 numerators of 334862 terms after
  21 s (adv). The exact trial division by the base factors then did not
  finish in 18 min (gen) and exhausted 40 GB (adv). The products take
  seconds; the cancellation is the expensive part.

The bottleneck is the size of exact intermediate objects, not interpreter
overhead: all inner operations (maps, products, resultants, gcds, standard
bases) are Singular kernel calls, so a C module would not change the
picture. Parallelism inside one case does not apply; independent cases run
as separate processes.

## Benchmark: specialised fibres, d = 2 to 6

```sh
cd research/singular && D=4 W=gen K=14 NS=5 N=40 timeout 1200 Singular -q bench_spec.sing
```

One core per run, p = 2, data of lane RC13-G. In every run vdim = number of
geometric points = number of monomial points μ^m, so I_x is radical and every
type is rational (lane RC13-P).

| d | W | variables | N | q | runs per window | time per fibre | vdim gen / adv |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 2 | 3 | 4 | 2^14, 2^20 | 5 + 3 | < 1 s | 1 / 2 |
| 3 | 6 | 7 | 12 | 2^14, 2^20 | 5 + 3 | < 1 s, 2 s | 1 / 3 |
| 4 | 12 | 13 | 40 | 2^14, 2^20 | 5 + 2 or 3 | 5 s, 4-5 min | 1 / 4 |
| 5 | 20 | 21 | 300, 400 | 2^14 | 6 | 28-37 s | 1 / 5 |
| 6 | 30 | 31 | 700 | 2^14 | 1 | 350 s | 1 / 6 |

The table field GF(2^14) is about 50 times faster than F_2(a) with a
minimal polynomial of degree 20.

## R_H (Heisenberg test ring)

`rh.lib` gives the exact normal form of R_H = S_H[w^{±1};τ_H] from
`docs/test-ring-catalogue.md` §3: elements are sums of c·x^a y^b z^c w^n with c a
Laurent polynomial in q1, q2 (a1 = 1/q1, a2 = 1/q2, in a qring over F_p).
`rhRing(p)` sets up the ring; `rhMono`, `rhAdd`, `rhSub`, `rhScale`, `rhMul`,
`rhEq`, `rhStr` do arithmetic. Multiplication normalises words with the
relations xz = q1 zx, yz = q2 zy, xy = zyx and applies τ^n (and τ^{-n}, with
τ^{-1}(x) = y^{-1}x, τ^{-1}(y) = q2^{-2} x^{-1}y^2 z, τ^{-1}(z) = q2^{-1} z) to
the right factor. `Singular -q test_rh.sing` checks the defining relations,
w w^{-1} = 1, associativity on 40 random products and the identity
(z−1)(w−y) = (w−y)(q2^{-1}z−1); it runs in under a second. Not yet available:
right-ideal membership (no Gröbner basis theory for R_H).
