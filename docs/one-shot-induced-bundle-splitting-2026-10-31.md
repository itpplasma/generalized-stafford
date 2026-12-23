# One-shot splitting after one Weyl pair

31 October 2026. This is a standalone geometric consequence of [primitive polynomial compression](primitive-polynomial-compression-2026-10-31.md). It avoids the general Stafford theorem, arbitrary-prime TA, relative rank preservation and the finite-coefficient generator theorem. It uses a generic determinant, the explicit polynomial cyclic column, and a split surjection. No historical novelty, independent audit or Lean verification is claimed.

Let C be a nonzero commutative Q-algebra, E a finitely generated projective C-module of constant rank r>=1, and R=A_1(C), with pt-tp=1. All modules are RIGHT modules; matrices act on columns on the left.

**Theorem.** There is a finitely generated projective right ideal I of R such that

    E tensor_C R ~= R^(r-1) direct_sum I,                    (1)

and I contains a primitive polynomial. The ideal has two explicitly specified generators once the finite splitting certificate below is chosen. No Noetherianity, reducedness or dimension bound on C is required.

This asserts splitting and positive-rank K0 REALIZATION for induced bundles. It does not independently prove cancellation, classification of arbitrary projectives over R, or a uniform differential-order bound for the complete construction. Those are different statements.

## 1. A scalar polynomial frame

Choose an idempotent e in M_N(C) with E=eC^N. Introduce independent variables for an N-by-r matrix L and an r-by-N matrix W, and put

    A=W e L,        d=det A,
    P=eL,          Phi=adj(A) W e.

Then, over this commutative polynomial coefficient ring,

    Phi P=d I_r,       P Phi=d e.                            (2)

The first identity is the adjugate identity. To check the second, locally choose e=u v with vu=I_r, put X=Wu and Y=vL, and calculate

    uY adj(XY)Xv
       =uY adj(Y)adj(X)Xv
       =det(Y)det(X)uv=d e.

Since a finite projective module is locally free and the identity is between finite polynomial matrices, these local equalities prove the global identity even when C is nonreduced.

The polynomial d is primitive over C. At any maximal coefficient ideal, the specialized e has rank r, so some constant choices of L,W give W e L=I_r over that residue field. Consequently not every coefficient of d vanishes at that maximal ideal. Thus the coefficient ideal is contained in no maximal ideal and equals C.

Now replace the finitely many independent variables y_j by t^(B^j), choosing B larger than every individual exponent occurring in d (B=2r+1 suffices). Kronecker substitution keeps all monomials of d distinct and therefore preserves its coefficient ideal. We obtain matrices P(t),Phi(t) over C[t] and a primitive d(t) satisfying (2).

The polynomial d is regular, by the primitive-polynomial/McCoy argument. Equation (2) consequently makes Phi:eR^N -> R^r injective. This uses regularity on the ambient free module, not a field of fractions of C. Let D>=max(1,degree d).

## 2. Split all r-1 free summands at once

For r>=2 put

    v=(1,p^D,p^(2D),...,p^((r-1)D))^T,

and let Chi be the (r-1)-by-r matrix whose ith row, 1<=i<r, has -p^(iD) in column one, 1 in column i+1, and zero elsewhere. Then

    ker Chi=vR,        Chi v=0,

and Chi is onto. The explicit cyclic-column theorem states

    R^r=dR^r+vR.

It follows that Chi d:R^r -> R^(r-1) is onto. Since its target is finite free, choose an r-by-(r-1) right inverse K with

    Chi d K=I_(r-1).

Set

    Psi=Chi Phi,       S=P K,       f=e-S Psi.                (3)

The order of every product is as displayed. By (2), Psi S=I_(r-1), eS=S and Psi e=Psi. Therefore

    f^2=f,       eR^N ~= R^(r-1) direct_sum fR^N,              (4)

with explicit maps y |-> (Psi y,fy) and (a,z) |-> Sa+z. This removes r-1 summands in ONE step, rather than repeatedly applying a projective splitting theorem.

For r=1 use f=e, with no Chi, K, Psi or S.

## 3. Identify the remainder as an ideal and give a polynomial anchor

For y in fR^N, Chi Phi y=0, so Phi y=vq for a unique q in R. Its first component is q. The first row Phi_1 of Phi therefore embeds fR^N into R: if q=0, then Phi y=0 and (2) gives dy=0, hence y=0. Define

    I=Phi_1 f R^N.

It is a finitely generated projective right ideal, isomorphic to fR^N. If r=1 the same conclusion follows directly from (2).

This ideal contains an actual primitive polynomial. Put L=(r-1)D+1. By the product rule every entry of v d^L is left divisible by d, so choose a column w over R with

    v d^L=d w.

Take y=P w. Then Phi y=d w=v d^L and Psi y=0, whence fy=y and Phi_1y=d^L. Therefore

    d^L in I.                                               (5)

The finitely many entries w_j of the row Phi_1 f generate I. Let k bound their differential orders. The polynomial packing theorem gives, for B_0>=max(1,D(L+k)),

    I=d^L R+gR,
    g=sum_(j=1)^N w_j p^((j-1)B_0).                          (6)

Indeed w_j d^(L+k) lies in d^L R, so the images of the w_j in I/d^L R have the common primitive polynomial annihilator d^(L+k). The explicit cyclic column packs them into the displayed g. Thus no universal ideal two-generation theorem is used in (6).

Equations (3)-(6) prove (1). The bound ord(g)<=k+(N-1)B_0 is explicit after the chosen right-inverse certificate K is known. Existence of K was proved; its efficient computation and a small universal order bound have NOT been established. For computably presented coefficients, finite PBW witness search is a terminating existence procedure once equality in the coefficient presentation is effectively handled, not a practical complexity result.

## 4. Every positive virtual rank has an actual operator representative

Let alpha in K0(C) have constant rank r>0. Write alpha=[E]-[F], choose F' with F+F'~=C^m, and let E'=E+F'. It has rank r+m. Applying (1) to E' and subtracting m[R] gives

    iota(alpha)=(r-1)[R]+[I],                               (7)

where iota:K0(C)->K0(A_1(C)) is extension of scalars and I is a two-generated projective right ideal containing a primitive polynomial. This realization statement is valid for arbitrary commutative Q-algebras. It does NOT assert that iota is injective or surjective for arbitrary C.

For smooth integral finite-type C in characteristic zero, the classical filtered K-theory comparison makes iota an isomorphism. One checks its hypotheses with the Bernstein filtration F_0=C, gr R=C[t,xi], the regular Noetherian graded ring, freeness over C, and the Koszul resolution for t,xi. Thus every virtual rank-one geometric class is represented by a rank-one operator ideal, whether or not that class is represented by an ordinary line bundle.

The statement is existence of representatives, not classification of rank-one ideals: the explicit nonfree stably free ideal in [the sharp rank-one boundary](sharp-rank-one-boundary-2026-10-31.md) has the same K0 class as R. Higher-rank classification continues to require a cancellation theorem.

## 5. A useful contrast: induced line bundles themselves are rigid

Suppose C is an integral commutative Q-algebra and L,M are invertible C-modules. Then

    L tensor_C A_1(C) ~= M tensor_C A_1(C)
       if and only if L ~= M.                              (8)

An ordinary isomorphism clearly extends. Conversely, trivialize L and M on a common finite principal cover. A right-module isomorphism and its inverse are then multiplication on the LEFT by mutually inverse elements a,b of A_1(C_f). The Bernstein associated graded ring C_f[t,xi] is a domain, so nonzero degrees add. From ab=1 one gets degree a=degree b=0, hence a,b in C_f. These local C-linear isomorphisms obey the same overlap identities as the given operator maps, and therefore glue to L~=M.

Thus rank-one operator ideals carrying higher K0 data are not implicitly ordinary line bundles whose topological distinctions have disappeared. The new realization has changed the kind of rank-one object, not the original geometry's isomorphism relation.

## 6. Geometric interpretation and limitations

For a compact smooth manifold Y, take C=C^infinity(Y,R) or C^infinity(Y,C). A finite-rank smooth bundle has finite projective section module. The theorem splits its extension by ONE auxiliary Weyl pair into all but one free operator summand and a projective operator ideal. Coefficients are smooth on Y, and derivatives act only in the auxiliary variable t. For compact Hausdorff spaces the analogous algebraic statement uses continuous complex coefficients and the classical Serre-Swan correspondence.

This is not an ordinary frame on Y, not a unitary equivalence, not a theorem for arbitrary smooth D(Y), and not a quantitative numerical solver. The explicit central-row result in [commutator completion](commutator-completion-2026-10-31.md) supplies the much stronger uniform order-four bound for the separate case P+C~=C^(r+1).

The Bott example now has two explicit generators, worked out in [two Bott generators](two-bott-generators-2026-10-31.md). Its finite formulas do not require choosing the generic determinant or the cofactor K used here.

## 7. Attribution and evidence

The substantive field input is elementary polynomial-supported cyclicity; the finite-type-to-arbitrary-coefficient step uses the classical Dixmier lemma. The construction uses standard projective idempotents, adjugates, Kronecker substitution and splitting of free-target surjections. Quillen's K-theory comparison is classical. These are attributed ingredients, not claimed discoveries.

Relevant primary references: Bellamy, https://doi.org/10.1112/jlms.70373 ; Etingof et al., *Introduction to Representation Theory*, Problem 2.3.18, https://math.mit.edu/~etingof/reprbook.pdf ; Quillen's filtered theorem as recalled precisely in Patel, Theorem 3.2.4, https://www.math.purdue.edu/~patel471/Micro_epsilon.pdf ; Quadrat--Robertz's constructive Stafford programme, https://chercheurs.lille.inria.fr/aquadrat/Stafford.html . The exact arbitrary-coefficient statement and its one-shot formulation need expert priority comparison.

This standalone proof removes an upstream dependency for induced-bundle splitting and positive-rank realization. It does NOT replace the broader cancellation/family theorems for arbitrary projective operator modules or settle unrestricted C1.