# Cancellation with matrix residues and arbitrary Azumaya coefficients

Research derivation, 31 October 2026, continuing baseline `23a24b558e82988229e94507261de64016e43a09`. This closes the division-residue, constant-rank restrictions of the earlier relative cancellation argument at the precise scope below. The proof consumes the existing finite-family rank-exchange and relative torsion theorems; it is not an independent audit of those producers. No new Lean verification, external review, or historical priority is asserted.

## 1. Abstract interface and theorem

Let R be a nonzero unital ring, S a bilateral Ore set of elements regular on both sides, and T=R[S^{-1}]. Let X be a nonempty Noetherian topological space with surjections T -> A_x=M_{g_x}(D_x). Fix positive integer weights w_x with w_x g_x bounded. Require:

* The weighted composition ranks of every finite integral matrix have open upper-threshold loci.
* Finite-family rank preservation: for finitely many integral triples (Q_j,u_j,v_j) of compatible sizes there is one h in S with rank_y(Q_j+u_j h v_j)>=rank_y(Q_j) for every y,j.
* Saturation: S consists exactly of the integral elements whose images are units in every A_x.
* Left prescribed torsion compression: for every finitely generated left module L with T tensor_R L=0, every l in L and s in S, some y in L satisfies L=R(l+s y).

Ranks in this note are composition lengths unless explicitly normalized. These are the matrix-residue hypotheses of [Artinian rank exchange](artinian-rank-exchange.md), with bilateral Ore and the opposite-side compression input. Neither exact localized generator counts nor localized freeness of projectives is an additional hypothesis of this proof.

**Theorem.** Let P be a finitely generated projective right R-module such that

    length_(A_x)(P tensor_R A_x) >= 2 g_x   for every x.          (1)

Then every unimodular (a,t) in P direct_sum R admits u in P such that a+u t is unimodular in P. Hence P cancels every common finitely generated projective summand. In particular, two such projectives with the same K0 class are isomorphic. P has a free rank-one direct summand.

Neither the matrix sizes nor the normalized ranks of P need be constant; the ranks need not be integers. Condition (1), rather than constancy, is the actual capacity requirement. The original ring need not be Noetherian.

## 2. The exchange lemma being consumed

Section 3 of [Artinian rank exchange](artinian-rank-exchange.md#3-strict-exchange-and-termination) proves the following from the displayed interface. For an integral matrix Q, suppose at one x there are a kernel vector v, an integral column u outside the image of Q_x, and an integral row b with b_x v != 0. Then an integral correction

    Q -> Q+u r h b,     r in R, h in S,

increases the composition rank at x by one and does not lower it anywhere. One finite family of rank-one separators is chosen before h. This ordering is essential in matrix residues; a nonzero matrix is not assumed invertible.

The closed sets where weighted rank is <=j decrease under exchange. There are finitely many relevant j for a fixed matrix size. Noetherianity of X therefore makes any sequence of strict improvements terminate. We use this lemma only on actual finite integral columns and rows, not on unspecified lifts of residue subspaces.

For projective modules fix a split embedding P in R^N. Its coordinate functionals separate elements of every P_x, since a split embedding remains split after tensoring. This justifies use of those integral columns and rows below.

## 3. An affine column of full free-column rank

Write unimodularity as

    chi(a)+q t=1,    chi:P -> R, q in R.                       (2)

Here t can be singular or zero. Regard a as the column map R -> P. At a point where its image has length <g_x it has a nonzero kernel vector v in A_x. Equation (2) gives t_x v != 0. Its image is a proper submodule of P_x by (1). Some vector in a fixed finite integral generating list p_j of P lies outside it.

Apply the exchange lemma to Q=a, u=p_j and b=t. The update is

    a -> a+p_j r h t.

It stays in a+P t and preserves (2), after adjusting q. Repeating terminates with a'=a+u_0 t whose image has length g_x at every point. Thus the column A_x -> P_x is injective at every x. This is stronger than merely being nonzero.

Now choose an integral functional phi with phi(a') in S. Begin with phi=0. At a deficient point the scalar matrix phi(a') has a nonzero kernel vector v. Injectivity of a'_x makes a'_x v != 0. A coordinate functional theta_j has theta_j(a')_x v != 0. Since the scalar image is a proper right ideal of A_x, it does not contain 1. Exchange with column 1 and row theta_j(a') updates phi to phi+r h theta_j. Termination and saturation give

    s=phi(a') in S.                                          (3)

The localized line a'T splits, with retraction s^{-1}phi_T. Its kernel K=ker(phi_T) is finite projective over T, and its residue length is length(P_x)-g_x >= g_x. No freeness of K is asserted or needed.

## 4. One transverse free column, not a basis of the complement

Choose finitely many T-generators of K and clear their right denominators. This gives integral vectors k_j in P with phi(k_j)=0 and with k_j T generating K. The equality phi(k_j)=0 follows from injectivity R -> T. Their images span every residue of K by right exactness; the split sequence for K identifies that residue as the kernel of phi_x.

Start x_2=0 and increase its column rank to g_x everywhere, staying in the integral span of the k_j. At a deficient point take a nonzero kernel vector v of x_2, choose k_j outside its image, and apply exchange with row 1. Each update x_2 -> x_2+k_j r h remains in ker(phi). Termination gives a column injective at every residue.

The scalar functional construction of Section 3 now gives an integral theta:P -> R with b=theta(x_2) in S. Over T put

    F_2 = theta_T - theta(a') s^{-1} phi_T.

Then F_2(a')=0 and F_2(x_2)=b because phi(x_2)=0. Clear one common LEFT denominator c in S on the values of F_2 at a finite generating list of P. The integral functional phi_2=c F_2 satisfies

    phi(x_2)=0,    phi_2(a')=0,    phi_2(x_2)=d_2=cb in S.     (4)

This is the only use of left denominators. It avoids the previous constant-rank/localized-free-frame requirement entirely.

## 5. Integral correction and cancellation

Put q'=q-chi(u_0). The left module R/Rs is S-torsion. Its cyclic submodule generated by t+Rs is finite and S-torsion. Left prescribed compression, with zero offset and tail d_2, gives h,l_1,l_2 in R with

    t=l_1 s+l_2 d_2 h t.                                     (5)

Indeed its chosen generator has the form d_2 h(t+Rs). This is a statement about a left module; no right factor is commuted.

Set a''=a'+x_2 h t and q''=q'-chi(x_2 h). Equations (3)-(5) show

    phi(a'')=s,       phi_2(a'')=d_2 h t,
    psi=chi+q'' l_1 phi+q'' l_2 phi_2,
    psi(a'')=chi(a'')+q'' t=1.

Thus a''=a+(u_0+x_2 h)t is unimodular. This proves the theorem's correction assertion.

For completeness, if E:P+R -> P'+R is an isomorphism, let (a,t)=E^{-1}(0,1). The shears

    S_1(p,z)=(p+u z,z),          S_2(p,z)=(p,z-t psi(p))

send (a,t) to (a'',0), whereas

    T_1(p,z)=(p+a'' z,z),        T_2(p,z)=(p,z-psi(p))

send (0,1) to (a'',0). Each shear has the inverse obtained by changing its correction sign. Therefore E (S_2 S_1)^{-1}(T_2 T_1) fixes the last free summand. Quotienting yields P isomorphic to P'. Repetition cancels R^m. Adding a finite projective complement to any common finite projective summand reduces to this case. The lower bound (1) persists throughout.

Apply correction to (0,1) to obtain a unimodular vector of P, hence a free summand. More generally, if every normalized residue rank is at least m+1 for an integer m>=0, the same construction successively splits off R^m. At each step before the last split the normalized rank is at least two.

## 6. K0 realization without a constant-rank hypothesis

Assume additionally that every simple T-module is detected by the residues. For alpha in K0(R), let rho_x(alpha) be normalized residue rank, extended additively. If rho_x(alpha)>=1 everywhere, alpha is represented by a finite projective.

Write alpha=[P]-[Q] and choose Q' with Q+Q'=R^m. Then P+Q' has normalized ranks m+rho_x(alpha)>=m+1. Split m free summands by Section 5. The residual represents alpha. If rho_x(alpha)>=2 everywhere, two representatives are isomorphic by cancellation. Consequently

    {projective P with rho_x(P)>=2 for all x}/isomorphism
        -> {alpha in K0(R) with rho_x(alpha)>=2 for all x}

is bijective. No classification of classes with fractional rank between zero and one, rank-one cancellation, or determination of K0(R) is asserted.

## 7. Azumaya Weyl specialization and finite descent

Let C be any nonzero commutative Q-algebra, B an Azumaya C-algebra, and R=A_n(B), n>=1. At a maximal coefficient ideal m, write the classical quotient of A_n(B tensor_C kappa(m)) as Q_m=M_{g_m}(D_m). Use the primitive denominator set from [finite-coefficient descent](finite-coefficient-descent.md). For a finite projective P write

    rho_m(P)=length_(Q_m)(P tensor_R Q_m)/g_m.

**Corollary.** Every finite projective P with rho_m(P)>=2 at all maximal m cancels arbitrary common finite projective summands. Constancy, integral normalized rank, a split Azumaya algebra, and Noetherianity of C are unnecessary.

First let C be finite type. The [graded Azumaya theorem](graded-azumaya-generation.md) supplies the weighted open rank loci and finite-family rank preservation, as well as saturation and the relative right torsion theorem. Apply its same statement to B^op and the Weyl opposite isomorphism (x fixed, partial sent to -partial). Unit conditions in the residue quotient are preserved. This supplies left Ore and left torsion compression. The Azumaya degree bounds the required weighted matrix sizes. Sections 1-5 apply.

For arbitrary C, descend the Azumaya multiplication, its canonical-map inverse and faithfulness witness, idempotents for P,P',Q, and the chosen stable isomorphism and its inverse to a finite-type coefficient model. Use the explicit faithful model of finite-coefficient descent, Section 3, so the model embeds in R. The all-prime normalized rank function of an idempotent is locally constant (both e and 1-e have open upper rank loci), hence the condition rho(P)>=2 is open. It contains the image of every maximal ideal of C, and therefore every prime of C. The good-open forcing argument of that note, Section 4, enlarges the finite model so that ALL of its prime points satisfy the same inequality. This retains all inverse identities. Apply the finite-type cancellation theorem there and extend the resulting inverse maps to C. Flatness of C over the coefficient model is unnecessary.

The splitting and K0-realization assertions descend identically, retaining each relevant finite rank inequality. This is a stronger and simpler descent than trying to assume constant rank on an initial coefficient model. The absolute source-free and rank-one questions remain outside the theorem.

## 8. Exact stable range for Azumaya Weyl algebras

Taking P=R^2 gives left Bass stable range at most two. Applying the proof to the opposite algebra gives right stable range at most two, for every R=A_n(B) above.

The lower bound is independent. Stable range one passes to quotients: if a u+b v=1 modulo an ideal J, choose i in J with a u+b v+i=1. The pair (a,bv+i) is right unimodular. A right-invertible reduction a+(bv+i)h reduces to a+b(vh) modulo J.

Stable range one also passes to corners: for a,b in eRe with au+bv=e, the pair (a+1-e,b) is right unimodular in R. Its reduced element a+1-e+bh is block upper triangular relative to e. A right inverse has zero lower-left block, so its top-left block is a right inverse of a+b(ehe) in eRe.

Now pass from R to a coefficient residue. The central simple algebra B_m is M_h(Delta) for a characteristic-zero division algebra Delta. Therefore the quotient is M_h(A_n(Delta)). If it had stable range one, its diagonal corner A_n(Delta) would too. But the right-unimodular row (x_1,partial_1*x_1) cannot be shortened there: x_1+partial_1*x_1*h has positive Bernstein degree for every h, and nonzero degrees add because the symbol ring is a polynomial domain over Delta. Thus it has no right inverse. This is a contradiction.

Consequently, with the concrete upstream inputs stated above,

    left bsr(A_n(B)) = right bsr(A_n(B)) = 2.                 (6)

This is algebraic Bass stable range, not topological stable rank. The field case is classical Stafford theory; no novelty is claimed from (6) before a precise literature comparison.

## 9. Geometric and research boundaries

Equal K0 classes of projective B-modules whose Weyl extensions have normalized ranks >=2 yield isomorphic A_1(B)-modules. This gives the Azumaya/Brauer-twisted analogue of the earlier one-auxiliary-variable differential stabilization, with no claim about rank-one modules. Matrix factorization does not erase the Brauer class or identify twisted bundles with ordinary bundles.

The proof closes the matrix-residue and varying-capacity cancellation restrictions left in the earlier report. It does NOT close arbitrary-prime torsion absorption, arbitrary-ordinal intrinsic descent, general marked maps with singular images, or all global quantum/Poisson isomorphism questions. A complete source and hypothesis audit of the upstream graded rank-preservation and torsion producers remains essential. This is a new written composition, not independent certification of those sources.
