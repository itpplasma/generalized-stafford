# Twisted differential operators: a compact affine adapter

Research derivation, 31 October 2026. This fills the structural adapter left open for twists not induced by an algebraic line bundle. The simplicity/PBW argument below is independent of S1; the Stafford conclusions consume the programme's common filtered theorem. The standard theory of twisted differential operators (TDOs), Picard algebroids and PBW is classical. No historical novelty, new formal verification, or independent review is claimed.

## 1. Exact setting

Let k be a characteristic-zero field and X=Spec A a smooth integral affine k-variety. Let Dcal be an algebraic TDO in the following precise filtered sense:

- F_0 Dcal=O_X, F_-1 Dcal=0, with an exhaustive nonnegative multiplicative order filtration by quasi-coherent O_X-modules;
- [F_i,F_j] is contained in F_(i+j-1), and the first-order anchor is the exact sequence

      0 -> O_X -> F_1 Dcal -> T_X -> 0,

  with [P,f]=anchor(P)(f);
- the actual symbol map identifies gr Dcal with Sym_(O_X) T_X, and its bracket with functions is the canonical contraction bracket.

These are the ordinary PBW properties of a TDO/Picard-algebroid envelope. The conclusion also applies directly to any filtered affine algebra satisfying these properties; no classification of twists is needed.

Put U=Gamma(X,Dcal), with F_i U=Gamma(X,F_i Dcal). Affineness and quasi-coherent exactness give

    F_0 U=A,
    F_1 U -> Der_k(A) surjective,
    gr U=Sym_A Der_k(A).

The last ring is a commutative Noetherian domain of finite Krull dimension: Der_k(A) is finite projective and its symmetric algebra embeds after localization into a polynomial algebra over Frac(A). Exhaustiveness on global sections follows from quasi-compactness and the filtered quasi-coherent union.

## 2. Simplicity without assuming an untwisted realization

**Proposition.** U is a simple bilateral Noetherian domain.

**Proof.** The symbol domain gives that U is a domain, and finite homogeneous generation of every graded one-sided ideal lifts to Noetherianity on each side.

Let J be a nonzero two-sided ideal and choose 0!=P in J of least order m. For every f in A, [P,f] belongs to J and has smaller order, hence is zero. If m>0, the homogeneous symbol s of P is a positive-degree element of Sym_A Der_k(A) with {s,f}=0 for every f in A. Pass to the fraction field K of A. Smoothness identifies Der_k(A) tensor_A K with Der_k(K), and differentials of elements of A span Omega_(K/k). In linear fibre coordinates on Sym_K Der_k(K), contraction with these differentials says that every fibre partial derivative of s is zero. In characteristic zero, a polynomial with all those derivatives zero is constant. Positive homogeneity forces s=0, a contradiction. Thus m=0, so J intersects A nontrivially.

The ideal J intersect A is stable under all k-derivations, since each such derivation lifts to F_1 U. A smooth integral finite-type k-algebra in characteristic zero has no nonzero proper derivation-stable ideal: localize a putative proper ideal at a maximal ideal containing it, take a nonzero element of minimum finite maximal-ideal order, and use a derivation whose tangent value differentiates its nonzero initial homogeneous form to lower that order. Smoothness and the finite separable residue field supply all tangent directions; characteristic zero prevents all derivatives of a positive-degree form from vanishing. Order zero would put a unit in the localized proper ideal. This contradiction proves J intersect A=A, hence J=U. QED.

This proof uses no action of U on A. Such an action is generally unavailable for a nontrivial twist, so the ordinary assertion that a zero-order operator is multiplication by P(1) would not have been a valid replacement for the symbol argument.

For dim X=0, A is a finite separable extension of k, T_X=0 and U=A. Handle it as a field rather than invoking a positive-dimensional argument.

## 3. Stafford consequences

The common filtered theorem now supplies, for every d,a!=0 and every B in U,

    1=d u+(B+H a)d v

with H,u,v in U. Apply it also to U^op: its symbols are the same commutative ring, so its opposite bracket sign poses no problem for the filtered theorem.

Consequently the entire [compact consequence package](compact-corollaries-2026-10-31.md) holds for every such affine TDO algebra:

- finite torsion left/right modules are cyclic;
- every left/right ideal is at most two-generated, retaining a prescribed nonzero ideal element on the appropriate side;
- a finite module of Ore rank r is free iff it needs r generators, otherwise it needs r+1;
- every finite module has a presentation with r+1 generators and at most two relations;
- finite projectives split into a free module plus a rank-one projective ideal;
- stably free modules of rank at least two are free, and rank-at-least-two projectives cancel common finite projective summands;
- GL_2(U) surjects onto stable K1(U).

The same classical filtered K-theory argument gives K0(A) isomorphic to K0(U): gr U is the coordinate algebra of the cotangent bundle, regular Noetherian, flat over A, with A of finite Tor-dimension over gr U through the zero section. Thus the conditional rank-at-least-two K0 classification and rank-one realization extend to these twists as well.

The last statement classifies projectives over U, not flat twisted connections of finite O_X-rank. It does not identify different twists as Morita equivalent.

## 4. An explicit twist beyond the line-bundle adapter

Take A=k[x,x^-1,y,y^-1] and a parameter lambda in k. Let U_lambda be generated by A and p,q with

    [p,x]=x,  [p,y]=0,
    [q,y]=y,  [q,x]=0,
    [p,q]=lambda.

It is an iterated differential Ore extension. First adjoin p with derivation x*d/dx, then q with derivation y*d/dy on A and delta_q(p)=-lambda. This preserves the p-relations and gives a PBW basis p^i q^j over A. Its symbol algebra is A[P,Q], and its first-order anchor is the tangent bundle of the algebraic two-torus. Hence Section 2 proves simplicity, and Section 3 applies for EVERY lambda.

The Picard-algebroid curvature is lambda*dlog(x) wedge dlog(y). A change p -> p+f, q -> q+g with f,g in A changes the curvature coefficient by x*(dg/dx)-y*(df/dy). This expression has zero constant Laurent coefficient. Therefore for lambda!=0 it cannot remove the constant curvature. Since the Laurent polynomial ring has trivial Picard group, this is not the TDO induced by a nontrivial algebraic line bundle; changing a connection on its trivial line bundle likewise changes curvature only by an exact form. This is a statement about the O_X-based filtered twist, not a claim that the abstract rings U_lambda have been classified up to arbitrary isomorphism.

It is an algebraic model of covariant momenta with a central curvature term. No assertion about a positive Hilbert-space realization, flux quantization, or physical gauge equivalence follows from the algebraic result.

## 5. Scope boundaries and applications

The adapter extends the previous Global Stafford statement from ordinary differential operators and line-bundle twists to arbitrary affine PBW TDOs. It does so with one simplicity proof, not another Stafford descent. This is directly relevant to algebraic analysis and the operator algebras used in geometric representation theory.

Affineness is essential to this argument: global sections on a nonaffine space need not preserve the exact first-order anchor or the symbol identification. In particular, it does NOT assert simplicity or torsion cyclicity for arbitrary central reductions of U(g) obtained from projective flag varieties. Nor does an affine-chart result automatically glue generators on a stack. TDOs occur in quantum geometric Langlands theory, but nothing here proves a Langlands equivalence or a global theorem on Bun_G.

## Primary sources

- I. Stanciu, *Towards affinoid Duflo's theorem I: twisted differential operators*, https://arxiv.org/abs/2103.16883, Sections 4-5 and the TDO/Picard-algebroid correspondence. The standard theory is attributed there to Beilinson-Bernstein and subsequent treatments. The argument above uses only the stated PBW interface, in characteristic zero.
- Y. Zhao, *Quantum parameters of the geometric Langlands theory*, Selecta Mathematica 29 (2023), 66, https://doi.org/10.1007/s00029-023-00868-5. This supplies context for TDOs on moduli spaces, not an application of the present affine theorem to those stacks.
- Quillen's filtered K-theory comparison, as recalled in the existing [differential stabilization note](differential-stabilization-2026-10-30.md).

This adapter and its consequences require independent review and exact formal correspondence before any new verification status is claimed.
