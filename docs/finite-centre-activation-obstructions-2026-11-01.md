# Finite-centre activation: bounded matrices and scalar descent

1 November 2026. Two complete obstructions to proposed activation operations,
with separate model review. They do not refute the affine Stafford statement.
The first strengthens the [fixed scalar-plane example](finite-centre-dimension-width-2026-10-31.md)
to every prescribed bounded matrix size. The second exhibits a successful
source over a finite scalar extension for which every coefficientwise
linear projection fails over the original ring.

## 1. Every prescribed bound on central matrix size can fail

For every finite field k=F_q and integer b>=1, there exist a simple bilateral
Noetherian domain R with centre k and right Krull dimension one, a regular
nonunit d, and f,g,T,L in R with T regular and L=Td, such that

1. I=dR+fdR has R/I simple;
2. Q=dR+gdLR has R/Q of finite length;
3. fdT belongs to dR, hence fdL belongs to dR;
4. (1+I)gdL generates R/I;
5. for EVERY 1<=r<=b and EVERY A,B in M_r(k), writing

       D=d I_r,       F=A(f I_r)+B(g I_r),

   the right ideal

       D M_r(R)+F D M_r(R)

   is proper.

The same d nevertheless has an actual certificate 1=dU+hd with h,U in R.
In particular, Kdim(R/dR)=0 throughout. There is no matrix-size bound
depending only on the quotient's Krull dimension that repairs an arbitrary
valid auxiliary pair by taking central matrix combinations of that pair.

The known finite-head source theorem can ignore this adversarial pair and
choose a different source. The obstruction concerns repairs of the frozen
pair, not all ways to solve an input.

The quantifiers matter: b is fixed BEFORE this example is constructed.
The result does not rule out an input-dependent unbounded matrix size,
new sources outside the span of f and g, or the desired one-source theorem.

### Ring and module facts

Let K be an algebraic closure of k, let sigma(c)=c^q, let theta=sigma^(-1),
and put

    R=K[t,t^(-1);sigma],       tc=sigma(c)t.

Skew division over K, followed by Laurent normalization, shows that every
right and left ideal is principal. Thus R is bilateral Noetherian. Leading
terms show it is a domain. For simplicity, take a nonzero two-sided ideal,
choose an element of least Laurent support width, and normalize its lowest
exponent to zero and constant coefficient to one. Its commutator with any
c in K has smaller width. Unless the chosen element equals 1, a coefficient
at some positive exponent i and a c with sigma^i(c)!=c produce a nonzero
such commutator. This contradicts minimality. Hence R is simple.
Commuting with K excludes every nonzero Laurent exponent in a central
element; commuting with t then gives Z(R)=k.

Every R/sR for s!=0 is finite-dimensional over the right coefficient field
K, by leading- and trailing-term reduction. It therefore has finite
R-module length. Since every nonzero right ideal is principal, every proper
interval between nonzero right ideals has finite length; the strict chain
of powers of t-1 shows Kdim(R)=1.

Let S=K as a right R-module, with its usual K-action and x*t=theta(x).
It is simple and End_R(S)=k. A vector in S^n generates S^n if and only if its
coordinates are k-linearly independent. One proof of sufficiency is the
nonsingularity of the Moore matrix formed from its first n t-translates:
a dependence would give a nonzero q-linearized polynomial of degree at most
q^(n-1) vanishing on a k-space with q^n elements. Necessity follows from a
k-linear coordinate relation, which is an R-module map S^n -> S.

Every nonzero s in R acts surjectively on S. In right-coefficient form,
x*s is a finite sum of theta^j(x)c_j. After applying a sufficiently large
power of sigma, the equation x*s=y becomes a nonconstant polynomial equation
over the algebraically closed field K; the largest distinct exponent has
a nonzero coefficient. Surjectivity holds coordinatewise on S^n as well.

### A block for every closed point of bounded degree

Let P_b be the finite set of monic irreducible polynomials p(z) in k[z] with
1<=deg(p)<=b and p(0)!=0. For p in P_b, put e_p=deg(p), choose a root alpha_p
in K, and put L_p=k(alpha_p). Let ell=lcm(1,...,b), E_0=F_(q^ell), and
h=|P_b|. All L_p lie in E_0. Choose the finite extension

    E=F_(q^(ell*(h+1)))

and an E_0-basis consisting of beta_p (p in P_b) and beta_infinity.
Write c=[E:k]=ell*(h+1), and set

    n=2+sum_(p in P_b) e_p.

Index n coordinates by (p,j), 0<=j<e_p, then infinity, then zero. Define
the first n-1 coordinates of v,u by

    v_(p,j)=-beta_p*alpha_p^(j+1),
    u_(p,j)= beta_p*alpha_p^j,
    v_infinity=beta_infinity,       u_infinity=0,

and put v_zero=0. All these displayed coordinates lie in E. The first n-1
coordinates of v are k-linearly independent: in each p block the powers
alpha_p,...,alpha_p^(e_p) form a k-basis of L_p because alpha_p!=0, and
different beta_p E_0 together with beta_infinity E_0 are in direct sum.

Choose a k-basis eta=(eta_1,...,eta_n) of F_(q^n), and put

    d=t^n-1,       T=t^c-1,       L=Td.

Then eta generates S^n and eta*d=0. The induced map R/dR -> S^n is an
isomorphism: it is onto, and both sides have right K-dimension n. The
element d is a nonunit, since Laurent widths add and its width is n>0.

Choose w in S with w*L=1, and define u_zero=w. The choice exists by the
surjectivity above. Because T annihilates E coordinatewise,

    vT=0,       uL=(0,...,0,1).

Surjectivity of right d on S^n and cyclicity of eta give f,g in R with

    eta*f*d=v,       eta*g*d=u.

These are actual ring elements: choose coordinatewise preimages under d,
then express each preimage as eta times a polynomial of degree less than n
using its invertible Moore matrix.

It follows that I/dR=S^(n-1) direct_sum 0, Q/dR=0^(n-1) direct_sum S,
and fdT belongs to dR. Thus properties 1--4 hold exactly, with R/Q of
length n-1. This is valid direct-descent auxiliary data with a=1 and r=1
in the ordered tail construction: its second source is F_2=gdT and
F_2d=gdL.

### Failure of every central matrix combination of bounded size

Fix 1<=r<=b and A,B in M_r(k). We construct a nonzero row z in the right
M_r(R)-module S^(1 by r) with

    zD=0,       zFD=0.

This proves property 5, since a putative identity I_r=DU+FDV would give
z=zDU+zFDV=0.

For each coordinate j of eta choose a row c_j in k^(1 by r), and put
z=sum_j eta_j c_j. Independence of the eta_j makes z nonzero whenever the
c_j are not all zero. Centrality of k and eta_j*d=0 give

    zD=0,
    zFD=sum_j [v_j c_j A+u_j c_j B].                    (*)

If A is singular, choose a nonzero row c_infinity with c_infinity*A=0
and set all other c_j to zero. Then (*) vanishes. If B is singular, do the
same with a nonzero c_zero satisfying c_zero*B=0.

It remains that A and B are invertible. The polynomial

    det(B-z A)

has degree r and nonzero constant term. Some irreducible factor p belongs
to P_b. At our chosen root alpha_p, the matrix B-alpha_p A is singular.
Choose a nonzero left-kernel row rho in L_p^(1 by r) and expand it uniquely as

    rho=sum_(j=0)^(e_p-1) alpha_p^j c_(p,j),
    c_(p,j) in k^(1 by r).

Set all rows outside this block to zero. Substitution in (*) gives

    beta_p * rho * (B-alpha_p A)=0.

At least one c_(p,j) is nonzero, so z is nonzero. This completes the proof.

### The actual affine target still holds for these inputs

Choose h in R with eta*h*d=eta, using the same surjectivity and cyclicity.
Then 1-hd belongs to dR, so 1=dU+hd for some U. Thus the matrix-pencil
failure is not a counterexample to the terminal theorem. It concerns only
the permitted central matrix combinations of the frozen auxiliary pair.

For b=1, the blocks are exactly the nonzero k-points plus infinity and zero,
so this construction recovers the earlier all-projective-directions example.
For general b, it adds every closed point of degree at most b. The example
also excludes every bounded-size unipotent or triangular parameter pencil,
as those are special cases of A,B above.

## 2. A good extended source with no good linear projection

Use the ring R, d,f,g,v,u,w and finite field E in that construction, for
an arbitrary prescribed bound b. Let k'/k be a finite field extension and
choose alpha in k' of degree greater than b over k. Put R'=R tensor_k k'.
Then

    dR'+(f+alpha*g)dR'=R',                              (1)

but for EVERY k-linear map ell:k' -> k,

    dR+ell_R(f+alpha*g)dR != R,                         (2)

where ell_R=id_R tensor ell. In particular, no trace functional, weighted
trace functional, or normalized weighted trace of this good extended source
gives a base-ring source, even though a base-ring solution outside the frozen
plane exists.

### Proof of genuine solvability upstairs

Recall S=K with End_R(S)=k. For finite k'/k, S'=S tensor_k k' is simple over
R'. Indeed, for a nonzero tensor sum sum_i s_i tensor lambda_i with the s_i
k-linearly independent, Jacobson density supplies r in R sending s_1 to 1
and the other s_i to zero. The resulting tensor 1 tensor lambda_1 generates
S' under R', since lambda_1 is invertible and S is simple. Moreover

    End_(R')(S')=k'.

For this equality, extension/restriction adjunction identifies the endomorphism
space with Hom_R(S,S tensor_k k'); the latter is a finite direct sum of
copies of End_R(S)=k, and the scalar actions already supply all [k':k]
dimensions. Thus a vector in (S')^n generates if its coordinates are
k'-linearly independent, by the finite-vector density theorem.

The coordinates of v+alpha*u have exactly that independence. For each p
block, the k-basis beta_p, beta_p alpha_p,...,beta_p alpha_p^(e_p-1) identifies
its coordinate coefficient matrix with alpha I-C_p, where C_p represents
multiplication by alpha_p. Its determinant is p(alpha), which is nonzero
because deg_k(alpha)>b>=deg(p). The separate beta_p E_0 summands and the
infinity coordinate remain independent after the flat field extension.
The last coordinate is w tensor alpha. It is independent of all the others:
they lie in E tensor_k k', whereas w is not in E, since T annihilates E and
wTd=1. Also alpha!=0.

Consequently v+alpha*u generates (S')^n. Base extension of R/dR=S^n identifies
this vector with (1+dR')(f+alpha*g)d, proving (1). The ring R' is simple,
right Noetherian, d remains regular, and all the ring hypotheses hold: finite
scalar extension preserves Noetherianity, while simplicity follows by the
finite-vector density theorem applied to the simple R-bimodule R, whose
endomorphism ring is k.

### Failure downstairs

For any ell,

    ell_R(f+alpha*g)=ell(1)*f+ell(alpha)*g.

This lies in the failed projective scalar plane. The r=1 case of the frozen
matrix theorem gives (2), including the zero vector. All the multiplication
orders in (1) and (2) are the actual Stafford order.

For a normalized functional ell(1)=1, the source remains in the correct
affine slice f+k g and still fails. Thus normalization of trace does not
repair the problem.

### The exact width forced by separated coefficientwise extraction

Let k'/k be finite of degree m>1 and let ell:k'->k be any nonzero k-linear
functional. The bilinear pairing

    (x,y) |-> ell(xy)

has rank m. For x!=0, choose z with ell(z)!=0 and take y=x^(-1)z; this proves
nondegeneracy. Hence a separated expression

    ell(xy)=sum_(j=1)^r a_j(x)b_j(y)

with k-linear functionals a_j,b_j necessarily has r>=m. Rank m is attained
by any pair of dual bases for this pairing.

Consequently a universal identity of the separated coefficientwise form

    ell_R(H a d V) = sum_(j=1)^r a_(j,R)(H) a d b_(j,R)(V),

where a_(j,R)=id_R tensor a_j and b_(j,R)=id_R tensor b_j, needs r>=m.
To see necessity, take H=1 tensor x, V=1 tensor y and a=d=1; the scalar
identity is the rank-m pairing above. Dual bases attain m terms. This
excludes a one-product formula of this specified kind for m>1. It does not
classify arbitrary linear operations using additional structure inside R,
or nonlinear corrections.

## 3. Shared-cofactor descent and its exact missing premise

There is a valid shared-cofactor descent lemma with the full affine marks.
Suppose k'/k is finite Galois, d is regular in R, a!=0 and B are in R,
q=1+dR (and its scalar extension), and H in R' has the property that some
V in R' satisfies

    q (B+H^sigma a)d V=q       for EVERY sigma in Gal(k'/k).        (3)

The solution set for V is Galois invariant. Choose c in k' with Tr(c)=1;
this exists by separability, with NO restriction on the characteristic or
extension degree. Every tau(V) satisfies all the equations, so the weighted
Galois sum

    V_0=sum_tau tau(cV)=Tr(cV)

belongs to R and still satisfies them: its right-hand side is
sum_tau tau(c)q=q. Now put H_0=Tr(cH). Then H_0 belongs to R and, since
sum_sigma sigma(c)=1,

    q (B+H_0 a)d V_0=q.

Faithful scalar extension gives dR' intersect R=dR, so this supplies an
actual U_0 in R with 1=dU_0+(B+H_0 a)dV_0. This is genuine descent, conditional only
on the simultaneous right-cofactor equation (3).

The existence of V in (3) is not supplied by separate conjugate certificates.
Those only provide V_sigma with q(B+H^sigma a)dV_sigma=q. Replacing them by a
common V is a simultaneous interpolation problem. It fails for the good
extended source in the construction above, with B=f, a=1, and H=alpha*g:
if (3) held, the weighted-trace source B+H_0 a would be f+ell(alpha)g in the
failed scalar plane, contradicting (2). Every separate conjugate source
is good because sigma(alpha) has the same degree greater than b.

Thus this attempted repair has an actual input on which both direct trace
and the stronger common-cofactor premise fail. The unresolved theorem could
still be approached by choosing a different source jointly with its Galois
conjugates; separate solvability is insufficient.

## 4. Evidence and consequences for the search

The construction and annihilating-row proof are exact algebraic arguments.
No finite computation is offered as proof of simplicity or universal
failure. The second model reviewer checked the full frozen matrix and
trace candidates, including the ring and module hypotheses, matrix order,
all bounded-size quantifiers, actual upstairs generation, and the full
affine common-cofactor descent. The controller checked those arguments
and narrowed the trace-rank statement to the separated coefficientwise
formula it proves. No human review, Lean verification or originality claim
is made.

A proposed finite-centre repair must now do more than choose a uniformly
bounded central matrix pencil or linearly project a separately obtained
extension-field source. It can still use an input-dependent matrix size,
a jointly chosen source and conjugate cofactors, or a source outside the
frozen plane. None of these remaining operations is supplied here.
