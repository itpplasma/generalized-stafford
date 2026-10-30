# Differential stabilization: a geometric consequence of Stafford compression

Research note — 30 October 2026

## Evidence and scope

This note contains two different kinds of result.

1. **A conditional structural theorem, proved below from explicit inputs.** The inputs are the rank-one splitting and rank-at-least-two cancellation package in the Stafford programme. Their universal validity is not reverified here. Combining them with classical filtered K-theory yields a classification of projective differential-operator modules and a characterization of finite-order differential equivalence of algebraic vector bundles.
2. **An unconditional explicit example.** Polynomial-coefficient differential operators of order at most three give mutually inverse maps between two scalar functions on the real 2-sphere and tangent vector fields. The formulas and their short algebraic proof do not use any universal Stafford theorem. An accompanying exact symbolic checker verifies the operator identities.

Neither result is asserted to be historically new. No Lean verification of this note has been performed. Exact symbolic verification of one certificate does not certify a universal theorem.

## 1. Abstract classification from splitting and cancellation

Let R be a left and right Ore domain, with classical division ring Q. For a finitely generated projective right R-module P, write

    rank(P) = dim_Q(P tensor_R Q).

Assume the following two properties.

**Splitting.** Every finitely generated projective P of positive rank n is isomorphic to R^(n-1) direct_sum I, where I is a projective right ideal of rank one.

**Cancellation.** If P and P' are finitely generated projectives of rank at least two and P direct_sum T is isomorphic to P' direct_sum T for a finitely generated projective T, then P is isomorphic to P'.

The programme derives these properties from the appropriate two-sided same-divisor package. They are stronger inputs than an ordinary numerical generator bound.

### Theorem 1

For each integer r >= 2, the class map is a bijection

    {rank-r finitely generated projective R-modules}/isomorphism
        --> {alpha in K_0(R) : rank(alpha)=r}.

Every rank-one class in K_0(R) is represented by a projective right ideal, although that representative need not be unique. The positive cone is

    K_0(R)^+ = {0} union {alpha : rank(alpha)>0}.

### Proof

Let alpha=[P]-[T] have rank r>=1. Choose a finite projective complement T' with T direct_sum T' isomorphic to R^m. Then

    alpha = [P direct_sum T'] - m[R].

The projective P direct_sum T' has rank r+m. Splitting gives

    P direct_sum T' isomorphic to R^(r+m-1) direct_sum I.

Consequently

    alpha = (r-1)[R]+[I].

This is represented by R^(r-1) direct_sum I, proving existence in every positive rank, including r=1.

If [P]=[P'] in K_0(R), the definition of group completion supplies a finite projective T with P direct_sum T isomorphic to P' direct_sum T. Cancellation proves P isomorphic to P' when their rank is at least two. A rank-zero projective over a domain is zero, since it embeds into a finite free module. This proves the positive-cone statement as well. QED.

**What this does not prove.** It does not classify all modules, determine K_0(R), make every projective free, or classify rank-one ideals by K_0. Those distinctions are essential.

## 2. Differential-operator specialization

Let X be a smooth integral affine variety over a characteristic-zero field k, put A=O(X), and let D=D_k(A) be the algebra of finite-order algebraic differential operators.

The classical filtered K-theory theorem gives a rank-preserving isomorphism induced by extension of scalars:

    K_0(A) --> K_0(D),     [E] |--> [E tensor_A D].

Here K_0(A)=K_0(X). The order filtration has F_0 D=A and gr D=Sym_A Der_k(A), the algebra of functions on the cotangent bundle. Smoothness supplies the regularity and finite Tor-dimension inputs to the filtered theorem.

### Corollary 2 (conditional on the programme's splitting/cancellation package for D)

For every r>=2,

    {rank-r finite projective right D-modules}/isomorphism
       is in bijection with {alpha in K_0(X):rank(alpha)=r}.

Every rank-one virtual class on X is realized by a projective right D-ideal. It need not be realized by a line bundle on X, and its realization as a D-ideal need not be unique.

This is a statement about projective modules of **D-rank**, not finite-rank flat connections. It is not a classification of arbitrary D-modules or representations. The isomorphisms are not required to preserve a filtration.

## 3. Finite-order differential equivalence of vector bundles

For algebraic vector bundles E,F on X, let E_D=Gamma(E) tensor_A D and F_D=Gamma(F) tensor_A D.

An isomorphism E_D --> F_D is precisely a differential operator P:E-->F with a two-sided inverse differential operator Q:F-->E. Both have finite order.

One way to verify this assertion without tensor-order conventions is to write E and F as the images of idempotent matrices e and f over A. Then E_D=eD^n and F_D=fD^m. A right D-module homomorphism is a matrix T in f M_(m,n)(D) e. Acting on sections, this is exactly an algebraic differential operator E-->F. Composition is ordinary matrix multiplication of operators. Thus a pair of inverse module maps gives PQ=1_F and QP=1_E, and conversely.

### Theorem 3 (same conditional scope as Corollary 2)

For rank-r bundles E,F with r>=2, the following are equivalent:

    [E]=[F] in K_0(X);

    there exist finite-order algebraic differential operators
      P:E-->F, Q:F-->E, with QP=1_E and PQ=1_F.

For the forward direction extend to D, use equality of K_0(D) classes and rank-two cancellation, and interpret the inverse module maps as differential operators. The reverse direction follows from the injectivity of K_0(A)-->K_0(D).

Thus stable algebraic bundle data becomes a complete invariant for this larger equivalence relation. This does not say that E and F are isomorphic by pointwise matrices of functions. Positive-order derivatives are allowed, and are the essential change.

## 4. Explicit differential frame for the real two-sphere

This section is independent of the preceding conditional results.

Let

    A=Q[x,y,z]/(x^2+y^2+z^2-1).

All products of differential operators below mean composition, with the rightmost factor acting first. A coordinate such as x denotes multiplication by that coordinate.

Set

    delta=(1-x^2) partial_x - xy partial_y - xz partial_z.

This is tangent to the sphere because

    delta(x^2+y^2+z^2-1)=-2x(x^2+y^2+z^2-1).

It defines an operator on the quotient and on all smooth functions on S^2. Its commutators are

    [delta,x]=1-x^2,  [delta,y]=-xy,  [delta,z]=-xz.

### A two-generator identity

Define, in the indicated order,

    b=y+z delta,
    c=-b+xz,
    u=x+c(z-delta y),
    v=(1-x delta)y+xz.

Then

    z=xc+bx,       y=b-z delta,       xu+bv=1.

Indeed, using [delta,x]=1-x^2 gives

    xc+bx = -xb+x^2z+bx
           = [b,x]+x^2z
           = z(1-x^2)+x^2z=z.

Also v=x(z-delta y)+y, so

    xu+bv
      =x^2+(xc+bx)(z-delta y)+by
      =x^2+z^2-z delta y+(y+z delta)y
      =x^2+y^2+z^2=1.

This is an exact identity in the differential-operator algebra, not a pointwise identity obtained by incorrectly commuting derivatives and functions.

### An invertible 3 by 3 operator matrix

For i!=j, define E_ij(a)=I_3+e_ij a. Its inverse is E_ij(-a).
Set

    U=u(1-z),    V=v(1-z),

    C=E_32(delta) E_13(U) E_23(V) E_31(-x) E_32(-b).

For the row r=(x,y,z), successive right multiplication gives

    (x,y,z) --> (x,b,z) --> (x,b,1) --> (0,b,1) --> (0,0,1),

because xU+bV=1-z. Thus

    r C=(0,0,1).

The inverse is explicitly the reverse product of elementary inverses.

For direct formulas, put w=(U,V,1+delta V)^T. The first two columns of C form the matrix

    Aop = [ e_1 - w x,    e_2 + e_3 delta - w b ].

The first two rows of C^(-1) are

    B0 = [ 1, U delta,       -U ;
           0, 1+V delta,     -V ].

Let n=(x,y,z)^T and Pi=I_3-nr, the ordinary tangent projection. Define

    Bop=B0 Pi.

Then the exact identities are

    r Aop=0,
    Bop Aop=I_2,
    Aop Bop=Pi,
    Bop n=0.

To see the third identity, write C=[Aop,w] and C^(-1)=[B0;r]. Their product gives Aop B0=I_3-wr. Since rn=1,

    Aop Bop=(I_3-wr)(I_3-nr)=I_3-nr.

The other identities follow directly from the inverse matrix and r Aop=0.

Both Aop and Bop have differential order at most three. Specifically, u and U have order at most two, v and V at most one, b at most one, and delta V at most two. The displayed formulas therefore give the claimed bound; multiplication on the right by the order-zero Pi does not increase it.

### Interpretation

The maps

    Aop:C^infinity(S^2,R)^2 --> Gamma(TS^2),
    Bop:Gamma(TS^2) --> C^infinity(S^2,R)^2

are mutually inverse linear differential maps. The same formulas work on polynomial sections. Their coefficients are global polynomials in x,y,z; there are no divisions, local coordinate poles, integrations, or pseudodifferential inverses.

The tangent bundle of S^2 is not trivial, but is stably trivial:

    TS^2 direct_sum trivial_line isomorphic to trivial_rank_three.

The nontriviality rules out a pointwise frame, not a differential frame. These maps are not C^infinity(S^2)-linear. Derivatives of the two scalar inputs can contribute to the value of the tangent field at a point. No statement here contradicts the hairy-ball theorem.

The construction is not SO(3)-equivariant for the ordinary action on scalar pairs. In fact, no invertible map of this form can be equivariant: the two-dimensional space of constant scalar pairs consists of invariant sections, whereas S^2 has no nonzero rotation-invariant tangent field.

### Differential-equation consequence

Let L be any differential operator taking tangent fields to tangent fields. Put

    w=Bop v,    v=Aop w.

Then

    Lv=0  if and only if  (Bop L Aop)w=0.

For a time-independent frame, the smooth evolution equation partial_t v=Lv becomes exactly partial_t w=(Bop L Aop)w. This trades the tangent constraint for two unconstrained scalar unknowns.

It does not establish a numerical speedup. It can increase differential order, need not be unitary, breaks rotational covariance, and is not automatically a bounded isomorphism on equal-order Sobolev spaces. For an operator of order m, the displayed expression has order at most m+6, before possible cancellations.

## 5. Exact verification

Run

    python3 research/verify_sphere_frame.py

with Python 3.10+ and SymPy installed. The checker works over the exact coefficient ring Q[x,y,z]/(x^2+y^2+z^2-1), reducing coefficients by a Groebner basis and multiplying differential operators by the exact Ore rule

    (a_i delta^i)(b_j delta^j)
       = sum_(ell=0)^i binomial(i,ell) a_i delta^ell(b_j) delta^(i-ell+j).

It checks the scalar identity, both matrix inverse identities, the row completion, and all four frame identities. No numerical sampling is used. Expected output reports differential order three for both frame and inverse.

## 6. What is new here, and what remains unestablished

The derivation above connects the programme to a precise classification and an exact differential-coordinate construction. It is not evidence that the consequence is historically new, much less that it is a landmark for all mathematics.

The K-theory comparison is classical. The abstract passage from splitting and cancellation to K_0 classification is elementary. Therefore the mathematical weight of the general theorem lies in the universal low-rank splitting/cancellation inputs, their correctness, and their actual improvement over prior work. This note does not promote the newest ordinary prime-spectrum generator bound into a cancellation theorem.

Coutinho and Holland's 1988 paper already proves three-generation of ideals of D(X) and freeness of stably free D(X)-modules of rank at least three. Consequently the low-rank boundary and exact generality matter, not simply the existence of a K-theoretic connection.

At rank one, K_0 is not a complete invariant in general: the Calogero-Moser description of ideals over differential-operator rings of smooth affine curves gives nontrivial families inside stable classes. The present classification deliberately excludes rank one from its uniqueness assertion.

A remaining quantitative question is to bound the order and coefficient complexity of mutually inverse differential operators in terms of explicit presentations of E,F and a stable equivalence certificate. The sphere example establishes an upper bound of three in one case; it does not prove that three is minimal or provide a uniform bound for arbitrary varieties.

## Sources and provenance

Project input:

- `itpplasma/symplectic-stafford/docs/rank-splitting-and-cancellation-2026-09-07.md`, read on 30 October 2026. It proves the algebraic suffix from the stated same-divisor assumptions, and attributes the mechanism to Stafford and subsequent constructive work. https://github.com/itpplasma/symplectic-stafford/blob/main/docs/rank-splitting-and-cancellation-2026-09-07.md
- `itpplasma/generalized-stafford/PLAN.md`, main commit `258347bcb9b4fb1612ddc988da78f76533534be4`, for current mathematical and verification boundaries. https://github.com/itpplasma/generalized-stafford/blob/258347bcb9b4fb1612ddc988da78f76533534be4/PLAN.md

Primary literature and author lecture notes:

- D. Quillen, Higher algebraic K-theory I, Lecture Notes in Mathematics 341 (1973), filtered-ring theorem. A precise modern statement and its smooth-affine D-module application are recalled in D. Patel, *K-theory of algebraic microdifferential operators and epsilon factors*, introduction and Theorem 3.2.4. https://www.math.purdue.edu/~patel471/Micro_epsilon.pdf
- V. Ginzburg, with V. Baranovsky and S. Evens, *Lectures on D-modules* (1998), Definition 2.1.15 and Exercise 2.1.16, differential operators between locally free sheaves. https://math.berkeley.edu/~nadler/ginzburg.dmodules.pdf
- S. C. Coutinho and M. P. Holland, *Module Structure of Rings of Differential Operators*, Proceedings of the London Mathematical Society 57 (1988), 417-432. DOI: 10.1112/plms/s3-57.3.417. The publisher abstract explicitly states the three-generator and rank-at-least-three stably-free results. https://academic.oup.com/plms/article-abstract/s3-57/3/417/1482350
- Y. Berest and O. Chalykh, with an appendix by G. Wilson, *Ideals of Rings of Differential Operators on Algebraic Curves*, arXiv:0809.3258v2 (2010), for the distinction between stable classes and actual rank-one ideal classes. https://arxiv.org/abs/0809.3258
- B. Conrad, *The C-infinity hairy ball theorem*, Stanford Math 396 handout, for the smooth tangent-field obstruction. https://math.stanford.edu/~conrad/diffgeomPage/handouts/hairyball.pdf

The PDF sources were available as parsed text; the web screenshot endpoint failed during this session. No inaccessible figures were used. The publisher abstract, rather than the full Coutinho-Holland proof, was inspected. The historical search was not exhaustive.
## 7. Additional literature audit and application assessment (30 October 2026)

**Novelty verdict: unresolved.** Searches for exact formulations of rank-two finite-order differential equivalence of stably equivalent bundles and explicit differential frames for the tangent bundle of the 2-sphere did not locate an identical theorem or certificate in the sources inspected. Absence of a search hit is NOT evidence of priority. A complete comparison must include the full Coutinho--Holland paper, Stafford's early splitting/cancellation work, D-module texts and work on differential parametrizations.

### Closest verified precedents

1. Gwyn Bellamy, *Module structure of Weyl algebras*, Journal of the London Mathematical Society 113 (2026), e70373, DOI 10.1112/jlms.70373. Section 3 states Stafford's 1978 rank-at-least-two cancellation and the fact that projective modules over the Weyl algebra are free or rank-one ideals. Therefore **the abstract K_0-classification mechanism is already classical for Weyl algebras**; the new note must not claim novelty on that basis alone.
   https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.70373

2. S. C. Coutinho and M. P. Holland, *Module Structure of Rings of Differential Operators*, Proceedings LMS 57 (1988), 417--432, DOI 10.1112/plms/s3-57.3.417. The publisher abstract confirms three-generated ideals and stably free D(X)-modules of rank at least three are free. The *complete paper* is required to determine whether an equivalent rank-two statement or an alternative cancellation theorem is already embedded in the arguments.
   https://academic.oup.com/plms/article-abstract/s3-57/3/417/1482350

3. Quillen's filtered K-theory comparison is explicitly cited in the literature of differential-operator ideals; Berest and Chalykh's paper on ideals of rings of differential operators on algebraic curves identifies the map K_0(X) -> K_0(D(X)) as the classical Quillen isomorphism. The general K-theoretic link is established, not a new theorem here.
   https://arxiv.org/abs/0809.3258
   https://www.math.purdue.edu/~patel471/Micro_epsilon.pdf

4. Quadrat and Robertz's **Stafford** computational package already implements Weyl-module reductions, projective decompositions and flat-output computations for linear control systems. Thus module compression and differential-system parametrization are established applications; the potential new contribution is dimension-independent rank-two global differential equivalence beyond the classical Weyl case, plus explicit bounded certificates.
   https://chercheurs.lille.inria.fr/aquadrat/Stafford.html

5. The Stacks Project gives the standard affine correspondence between sheaf differential operators and differential operators on global sections, used in interpreting D-module maps as geometric differential operators.
   https://stacks.math.columbia.edu/tag/0G43

6. Landi, *Projective modules of finite type and monopoles over S^2*, Journal of Geometry and Physics 37 (2001), 47--62, studies tangent projectors and projective-module equivalences on S^2. This is related geometric precedent but does not, on its abstract alone, establish the explicit two-scalar inverse differential frame in Section 4.
   https://doi.org/10.1016/S0393-0440(00)00032-2

7. Syed, *The cancellation of projective modules of rank 2 with a trivial determinant* (2019/2021) illustrates the nontriviality of rank-two cancellation in commutative algebraic geometry; it does not settle the corresponding question for the differential-operator ring D(X).
   https://arxiv.org/abs/1902.01130

### Practical interpretation and limitations

- **Exact geometric PDE reparametrization:** invertible finite-order differential transformations can remove a globally nontrivial bundle constraint without local charts or integral inverses. The S^2 frame is an explicit certificate. This is a theoretical method, not a demonstrated performance improvement.
- **Algebraic K-theory and classification:** under the stated splitting/cancellation hypotheses, projective D(X)-modules of D-rank at least two are classified by K_0(X). This is an *unstable refinement* of a classical stable invariant; it is not classification of all D-modules, ordinary vector bundles, or rank-one ideals.
- **Algorithmic frontier:** an effective procedure finding P,Q from a bundle's idempotent matrices, with bounded order and coefficient growth, would be materially more useful than a bare existence equivalence. In the current note only the S^2 certificate is constructive.
- **Analytic restrictions:** finite differential inverses can raise operator order and lose derivatives between fixed Sobolev spaces; they need not preserve boundary conditions, self-adjointness, symplectic/Hamiltonian structure, energy norms or equivariance. In computational physics these properties must be verified separately.
- **Impact level:** the classification is a short algebraic corollary conditional on the programme's stronger splitting/cancellation theorems. In the absence of demonstrated historical novelty or a useful uniform construction, it is not an independent top-journal or landmark claim. The independent explicit sphere example may be a useful illustrative or algorithmic note, but its originality remains unverified.

### Proposed next research tests

1. Audit the full original 1988 Coutinho--Holland article and Stafford's earlier projective-cancellation literature for equivalent rank-two statements, not just phrases matching the current title.
2. Establish independent mathematical and formal proof correspondence for splitting and cancellation over all smooth affine D(X).
3. Develop constructive algorithms and realistic complexity/conditioning benchmarks on nontrivial algebraic bundles in dimension >=3, comparing directly against local frames or differential-algebra software.
4. Test the degree/order-minimality of the S^2 certificate and whether analogous constructions can preserve physically useful symmetry or adjoint structures.
