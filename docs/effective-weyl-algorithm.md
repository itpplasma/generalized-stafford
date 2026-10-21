# An effective Weyl algorithm from polarized charts

Let R=A_n(k), n>=1, over a computable characteristic-zero field: field
operations and equality are effective. Given d,a!=0 and B in R, the algorithm
below returns H,U,V in the original Weyl algebra satisfying

    1=dU+(B+Ha)dV.

It combines [polarized normalization](effective-weyl-normalization.md),
[bounded differential-chart sources](controlled-chart-sources.md), and the
ordinary and activated pencils of [categorical localization](categorical-localization.md).
All modules are right modules. Throughout, dim means Bernstein/GK dimension
of a good graded module, with dim(0)=-infinity; no identification with
Gabriel–Rentschler dimension is used.

## 1. Exact computational primitives

Right Weyl ideal/module Groebner algorithms retain transformations and compute
membership, syzygies, intersections and colons. A Bernstein-compatible filtered
presentation gives gr M, whose commutative module presentation computes dim M.
These operations concern fixed presentations and require no Stafford witnesses.

For COLON(d,G), compute syzygies of [Gd,-d]. Their first coordinates generate
K={s:Gds in dR}; retain second coordinates t_i with Gd s_i=d t_i. Thus
J=dR+FdK has original-ring generators d,Fd s_i. For ORE(Fd,d), intersect the
two nonzero principal right ideals and retain L!=0,C_0 with FdL=dC_0.
Noetherianity and the domain property ensure the Ore intersection is nonzero.
If F=0 use L=1,C_0=0.

For a finitely presented M with dim M=e in [n,2n-1], the polarized normalization
theorem supplies a linear symplectic coordinate change and

    C_e=A_(e-n)(k)[x_1,...,x_s],  s=2n-e,
    D_e=Frac(C_e),  T_e=D_e[partial_1,...,partial_s;delta_j].

The complementary partials commute, x_j are central in D_e, and
delta_i(x_j)=Kronecker(i,j). The returned finite right-D_e model has the
exact detection property, for EVERY subquotient N of M,

    N tensor_R T_e=0  iff  dim N<e.                    (PN)

NORMALIZE is a terminating symbolic procedure: test rational symplectic big-cell
parameters until gr M/(gr C_e)_+gr M is finite-dimensional. The theorem's
nonempty-open argument ensures termination. Quotient bases and reduction
expressions lift to finite C_e-generators by descending filtered reduction.
Compute their R-syzygies from the given presentation and intersect with C_e^b
using a PBW order eliminating the outside partials. The C_e-only Groebner
basis elements generate exactly this intersection, giving a finite
C_e-presentation. Gaussian reduction after localization gives the D_e-basis,
vector coordinates and complementary actions. These steps retain their
transformation data. The [bounded Cayley variant](effective-weyl-bounds.md)
replaces this enumeration by a finite integer grid and bounds coordinate
heights; it can be used for each NORMALIZE call.

Fraction arithmetic in D_e is effective using right common multiples in C_e,
computed by its PBW ideal-intersection algorithm. C_e is itself a Noetherian
domain of solvable PBW type. Common right denominators decide equality;
inversion swaps numerator and denominator. The same algorithms over the
central coefficient field k(t_1,...,t_p) implement generic D_e(t)-rank tests.
For the extended derivations use delta(c^-1)=-c^-1 delta(c)c^-1. Complementary
partial actions satisfy

    (v c)partial_j=(v partial_j)c-v delta_j(c).

Thus the action computations are differential/semilinear, not D_e-linear.
All primitive costs include fraction sizes and their exact PBW computations.

## 2. Finite tests and bounded source choice

A test (T,V,e_0,b,z) stores a finite right-D model of the cyclic T-module
V=e_0 T, an original b!=0, and vector coordinates for e_0,z. It succeeds for
F when (z+e_0 F b)T=V. Discard zero modules. Each chart used here has the
central differential coordinates above. Tests retain their fixed models as
recursion proceeds. The algorithm creates canonical quotient vectors and
original-ring tails; it does not require representations of Gabriel roofs.
An external test list must likewise include its finite models and vectors.

For F=B+Ha set o=z+e_0 B b and p=ab, in this multiplication order. If p has
actual complementary differential order m and dim_D V=r, the bounded-source
theorem constructs

    H=sum_i w_i f_i(x),  |w_i|<=r-1,  deg f_i<=m+r-1,
    deg_B H<=m+2r-2.

Here w_i are actual complementary-partial words and x is a linear combination
of the unpaired coordinates. A linear symplectic change preserves Bernstein
degree; mapping these expressions back gives original-ring elements.
Fractions used to select the basis never become coefficients of H.

For t>=1 simultaneous nonzero tests put

    Rsum=sum_j r_j,  P=sum_j r_j(m_j+r_j),
    D_H=max_j(m_j+2r_j-2).

Use the union of their source monomials, with separate occurrence parameters.
Choose coefficients successively from {0,...,Rsum}, preserving the generic
invertibility of each test matrix. At most P(Rsum+1) JOINT checks suffice;
each checks t matrices, so there are at most tP(Rsum+1) individual generic
square-rank tests. Basis closure and at most sum_j s_j(m_j+1) direction tests
are additional costs. Return H with deg_B H<=D_H. For an empty list take H=0.

Generation of a vector y is decidable: compute the right-D span of y times
partial monomials of total degree <=r-1. There are binomial(s+r-1,s) columns.
The rank is r iff y generates. Indeed closure of a word span under one more
partial either raises dimension or is already a T-submodule, by the
coefficient-moving rule. Starting at dimension one, there are at most r-1
strict increases. For y=0 and V!=0 the answer is immediately negative.

## 3. Dimension bounds and transport between adaptive charts

For FdL=dC_0 define

    I=dR+FdR,  I1=dLR+GdLR,
    K={s:Gds in dR},  J=dR+FdK.

The [exact colon union](categorical-localization.md) gives JT=T whenever
IT=I1T=T, for any actual Ore chart T. It implies the intrinsic inequality

    dim R/J <= max(dim R/I,dim R/I1).                  (CU)

To prove this without fixing chart indices, suppose j=dim R/J exceeds the
right side. Since dR is contained in J, Bernstein's inequality and the
principal-quotient bound give n<=j<=2n-1. Normalize the single direct sum
(R/J) direct_sum (R/I) direct_sum (R/I1) at j. Property (PN) kills the last
two summands but not the first, contradicting the exact colon union. This
proves (CU); the algorithm need not construct this auxiliary chart.

Now suppose dim R/I=e and its normalized chart makes GdL generate (R/I)_T.
The quotient R/(I+GdLR) is killed there, so (PN) gives its dimension <e.
If J is contained in I and dim R/J=e, this quotient is also a quotient of
R/J. Property (PN) in the NEW J-chart therefore kills it. In V=(R/J)_T,
put v=Fd-bar and u=Gd-bar. Then [v,uL] generates V, and vL=0 follows from
FdL=dC_0. These are exactly the activated-pencil hypotheses. Old carried
tests keep their own charts and are preserved by ordinary pencils.

## 4. Recursive construction

For 0<=h<=n define ALG_h(d,a,B,Omega) to return H,F=B+Ha satisfying the finite
test list Omega and

    dim R/(dR+FdR)<=2n-1-h.

The principal ideal dR gives the starting bound 2n-1. A nonzero Weyl module
has dimension at least n, so ALG_n gives dR+FdR=R.

BASE h=0: use Section 2 to satisfy Omega and return H,F=B+Ha.

STEP h+1, with e=2n-1-h:
1. Call ALG_h(d,a,B,Omega), obtaining H,F and I. Compute dim R/I; if it is
   <e, return this pair.
2. Compute L!=0,C_0 with FdL=dC_0. Normalize R/I at e and create the ONE test
   (T,(R/I)_T,1-bar,dL,0), with its finite model.
3. Call ALG_h(dL,a,0,{new test}), obtaining G=H2*a and
   I1=dLR+GdLR of quotient dimension <=e. This call need not carry Omega.
4. Compute K,J by COLON and dim R/J. By (CU) it is <=e. If it is <e, return
   the first H,F, since J is contained in I.
5. Normalize R/J at e. Form v=Fd-bar,u=Gd-bar. Section 3 proves [v,uL]
   generates and vL=0. Choose alpha by Section 5 so v+alpha*u generates
   and all old tests remain successful.
6. Return H'=H+alpha*H2 and F'=F+alpha*G=B+H'*a.

The last chart kills R/(dR+F'dR), a quotient of R/J, so (PN) lowers its
dimension below e. All early returns preserve Omega. Each recursive call
has smaller h; the depth is n and the tree has at most 2^(n+1)-1 nodes.
Each node makes at most two normalization calls and creates one new test.
With empty initial Omega, every recursive test list is empty or a singleton.

## 5. A finite scalar grid

For each old test and the new J-chart module, form the cyclicity matrix
with columns (y0+t*y1)w for all short partial monomials |w|<=r-1. Entries
are affine in the central parameter t. The ordinary or activated pencil
proves full generic rank. One can also justify this implication directly:
a nonzero polynomial left-kernel row, after dividing its maximal common
factor (t-alpha), would specialize to a nonzero kernel at any full-rank
central value alpha, a contradiction.

Gaussian elimination over D(t) selects r independent columns. This square
affine pencil is invertible except at at most r central values, by the
central-grid lemma. For Q=r_new+sum_(old tests) r_j, the grid {0,...,Q}
therefore contains a common successful alpha. At most Q+1 joint candidate
checks, each with one concrete rank test per module, suffice. No simple
quotient, composition series, eigenvalue calculation or ring-word search
is required. The selected columns give finite rank certificates.

## 6. Final witnesses and resource accounting

At the root, right Groebner membership in [d,Fd] returns U,V with
1=dU+FdV. Verify this identity and F=B+Ha by PBW reduction. Intermediate
chart inverses remain in finite models; H,U,V are original-ring elements.
The exact compression and presentation-transfer formulas of
[effective construction](effective-construction.md) then apply.

For a cost schema, let S record the actual encoded PBW inputs and carried
models, including coordinate changes, degrees, coefficient heights and fraction
sizes. For each primitive use its implementation cost C_P(S) and output-size
update Phi_P(S). These must be actual-input functions or independently proved
bounds; they are not supplied by chart rank or coarse degrees alone. SOURCE
includes the joint/individual counts of Section 2. PENCIL includes one generic
cyclicity computation per module and the candidate checks of Section 5. Write
T_h,Phi_h for the recursive cost and size update. Then

    T_0=C_SOURCE;
    T_(h+1)<=T_h(S)+C_DIM(S1)+C_ORE(S1)+C_NORMALIZE(S2)
             +T_h(S_new)+C_COLON(S3)+C_DIM(S4)
             +C_NORMALIZE(S4)+C_PENCIL(S5)+C_PBW(S6).

Here S1=Phi_h(S); S2 additionally records L,C_0; S_new contains dL,a,0 and
the new normalized test; S3 additionally records the second recursive output;
S4,S5,S6 are the subsequent explicit primitive updates. Early exits remove
suffix costs. In particular deg_B(dL)<=deg_B d+deg_B L,
deg_B G<=deg_B H2+deg_B a, and deg_B H'<=max(deg_B H,deg_B H2).
This is a well-founded accounting schema, not a closed global complexity bound.

Once F is fixed, the Aschenbrenner–Leykin membership bound recorded in
[effective construction](effective-construction.md) supplies U,V of degree
at most D(2n,d0), where d0=max(deg_B d,deg_B F+deg_B d) and
D(N,d)=2(d^2/2+d)^(2^(N-1)); omit the zero generator if F=0. The Weyl opposite
anti-isomorphism preserves these degrees. This imported bound controls fixed
membership, not the earlier source or normalization outputs.

The construction specifies a terminating mathematical algorithm; executable
implementation and numerical global bounds for this recursive algorithm's
outputs remain open. The separate [affine baseline](affine-weyl-baseline.md)
already bounds the degrees of certificates produced by a different construction.
For comparison, a supplied constructive Stafford38 S1 routine and Ore matching
give a shorter affine algorithm. Choose b!=0 with Bd b=dC_1 and
ad b=dC_2; for e=ad b and 1=e u+F e v, set
H=F, U=C_2 u-C_1 v, V=bv. Direct expansion gives the same affine identity.
The chart construction supplies a different source mechanism and its stated
local bounds, against which such alternatives can be compared.
