# Explicit sharp rank-width certificates over the first Weyl algebra

This explicit family attains the strict-rank target for every matrix size
and rank. The proof has a model audit and exact bounded PBW checks.
Let A=A_1(k), char k=0, [partial,x]=1. Indices start at zero. Matrix products
use composition/multiplication in the displayed order. Denominator claims
refer to the rational coefficients of these formulas, embedded in k.

## 1. A rectangular right inverse with original-ring reconstruction

Fix SIZE n>=1. For 0<=i,j<n put

    p_i=partial^(i+1)x,
    E=x partial,
    v_j=x^j/(j+1)! product_(k=1)^(n-1-j)(1-E/k).

The x^j is on the LEFT of the Euler projector. An empty product is 1.
Then delta_ij-p_i v_j belongs to the actual right ideal xA. Define U_ij
by unique PBW left-coefficient division

    xU_ij=delta_ij-p_i v_j.

In particular U_ij is a polynomial Weyl element, not a fraction. With p the
n-by-1 column and v the 1-by-n row, this gives

    (x I_n)U+p v=I_n,
    [x I_n | p] [U;v]=I_n.

Proof. The right module A/xA is exactly k[t] with
w partial=tw and wx=w'. Its right Weyl relation is positive:
(tw)'-t w'=w. The quotient identification sends partial^i to t^i;
normal PBW reduction modulo xA is an explicit vector-space isomorphism.
Thus p_i maps to (i+1)t^i. The initial x^j in v_j differentiates j times.
If i<j the result is zero. If i=j, division by (j+1)! gives 1. If i>j,
the remaining polynomial is a multiple of t^(i-j), and E acts as tD, so
the projector kills it because 1<=i-j<=n-1-j. This proves p_i v_j=delta_ij
in the quotient. Its kernel is exactly xA, giving the asserted original-ring
U_ij and the matrix identity without localization or denominator clearing.

## 2. Grouping columns gives every rank 1<=r<=n

Let d=diag(xI_r,0) in M_n(A) and put m=floor(n/r)+1=ceil((n+1)/r).
Write the n+1 columns of [xI_n | p] as z_j=h_j x, where h_j=e_j for
0<=j<n and h_n=(partial,partial^2,...,partial^n)^transpose. Let W_j be row
j of [U;v], so W_j=U_j for j<n and W_n=v. The rectangular identity is

    I_n=sum_(j=0)^n h_j x W_j.

Partition indices 0,...,n into consecutive blocks of size r, padding the
last block by zeros. The first block is 0,...,r-1. Let V_0 have its first
r rows W_0,...,W_(r-1), with remaining rows zero. Then dV_0 is the sum of
the first block. For each later block i, let H_i have its first r columns
the corresponding h_j, and V_i its first r rows the corresponding W_j;
put zero in all other columns/rows and padded positions. Then exactly

    I_n=dV_0+sum_(i=1)^(m-1) H_i d V_i.

Every factor belongs to M_n(A). The equality H_i d V_i=sum h_j x W_j
uses the fixed multiplication order and no commutation of coefficients.
It gives ANCHORED WIDTH m=floor(n/r)+1 for every n,r in the indicated range.
For r=1 this is the n+1-term row-by-row construction. Replacing every scalar
entry by a times I_s also tensors any such certificate to larger block size.

## 3. Degrees and the exact common denominator of this construction

The Bernstein degrees satisfy

    deg v_j=2n-2-j,
    deg U_ij=i+2n-1-j,
    max deg H_i=n,    max deg V_i=3n-2.

For v_j its highest PBW term is a nonzero scalar times
x^(n-1)partial^(n-1-j). Since the highest term of p_i is x partial^(i+1),
the highest term of U_ij is a nonzero scalar times
x^(n-1)partial^(i+n-j). The constant delta_ij cannot cancel it. These give
the asserted exact degrees, including n=1. A later block contains h_n and
some block contains U_(n-1,0), so both maxima are attained, for EVERY r.
Tensoring by I_s changes neither degrees nor coefficient denominators.

Write L=n-1-j. The denominator of v_j divides (j+1)!L!, since the numerator
x^j product_(k=1)^L(k-E) has integer Weyl coefficients. The two factorial
arguments sum to n, so (j+1)!L! divides n!. The p_i have integer coefficients;
subtracting delta_ij and PBW division by the left x preserve denominator n!.
Thus n! is a common denominator for every entry of every H_i,V_i and U,v.
It is EXACT for the displayed family: v_(n-1)=x^(n-1)/n! has coefficient
1/n!, and this entry occurs in the last grouped V. In particular the looser
n!(n-1)! bound also holds. All degree bounds use SIZE n, not floor(n/r).

## 4. Sharp lower bound for this matrix family

Over the quotient division ring Q of A, each H_i d V_i has rank <=r. Thus
at least ceil(n/r) terms are necessary. If r does not divide n, this already
equals floor(n/r)+1, proving optimality of the displayed anchored width.

If n=qr, a sum of q terms H_i dV_i still cannot be I_n, even without the
anchored restriction. Let P be the n-by-r inclusion into the first block,
so d=P(xI_r)P^transpose. Concatenate H_i P into a square X and stack
P^transpose V_i into a square Y. The equality would be

    X(xI_n)Y=I_n.

Over M_n(Q), all three square factors are invertible, so
YX=(xI_n)^(-1). But YX has entries in A, forcing x^(-1) to lie in A,
impossible by PBW form (or Bernstein degree). Fewer terms are already ruled
out by rank. Hence the exact anchored width is floor(n/r)+1 in ALL cases.
This lower bound concerns the displayed family d, not arbitrary rank-r inputs.

## 5. Bounded exact oracle

An ignored exact PBW oracle checks sizes n=1,...,5 and every 1<=r<=n, using
exact Fraction coefficients and direct PBW contraction multiplication. It
checks U_ij divisions, rectangular identities, grouped anchored products,
I_2 tensors, exact degree formulas, denominator n!, and reversed-projector
controls. The proof above establishes all n,r; these finite tests check its
formulas. Original oracle scripts are not imported or modified. This tests
the rank-width mechanism and reconstruction, not a general matrix-certificate
algorithm or globally optimal coefficient cost.

The general hereditary-base theorem in [matrix anchored width](matrix-anchored-width.md)
still gives ceil(n/r)+1 for arbitrary inputs; the improvement here uses the
displayed diagonal family. No general strict-rank bound is inferred.
