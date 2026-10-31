# Exact marked width from coefficient K-theory

31 October 2026. This is a written composition of the existing global affine
comparison and Weyl cancellation theorems with classical filtered K-theory.
Its dependencies are named below; it does not independently reprove those
inputs. The [rank-one Picard obstruction](marked-picard-obstruction-2026-10-31.md)
and its explicit local-two/global-three example have a separate proof using
only primitive-polynomial compression. No historical novelty, human review,
or Lean verification is claimed. All modules are right modules.

## 1. Exact width classification

Here is a broader exact formula using additional, explicitly named inputs.
Let C be a smooth integral finitely generated algebra over a field of
characteristic zero, put R=A_1(C), and let e in M_n(C) be an idempotent of
constant rank 1<=r<=n. Write L=eC^n and define the anchored width by

    w_R(e)=min{m>=1 : I_n=eU_0+sum_(i=1)^(m-1) H_i e U_i},

with all matrices in M_n(R). The first left coefficient is fixed to I_n.
Then

    if r does not divide n:  w_R(e)=ceil(n/r);

    if n=qr:  w_R(e)=q     when q[L]=n[C] in K0(C),
              w_R(e)=q+1   otherwise.                       (1)

Every coefficient localization trivializing L and its specified complement
has width ceil(n/r). Thus the only possible local/global width jump is one,
it occurs at integer rank equality, and (1) identifies its obstruction in
ordinary coefficient K-theory. This K0 class is separate from the Picard
class in the direct line theorem; determinant connects them in the
exceptional rank-one case.

**Proof.** The [global affine comparison theorem](global-projective-comparison.md#1-the-global-comparison-theorem)
applies to A=A_1(k), this C, P=R^n, a=1 and zero offsets. Its hypotheses
hold: A is simple with centre k; the coefficient fibres are Weyl domains;
R is Noetherian with actual symbols C[t,xi] of finite dimension, so its
primitive principal quotients have finite integer dimension. It gives

    ceil(n/r)<=w_R(e)<=floor(n/r)+1.                        (2)

The lower bound is rank over the quotient division ring. Thus (1) follows
immediately when r does not divide n. If n=r, idempotence and full rank
force e=1, so w_R(e)=1 and the K0 equality is automatic.

Suppose n=qr with q>=2 and put M=(1-e)C^n. The same split-surjection and
division-ring argument as in [the direct Picard proof](marked-picard-obstruction-2026-10-31.md#3-proof-of-the-exact-width-formula) proves the marked equality criterion

    w_R(e)=q  iff  M tensor_C R ~= (L tensor_C R)^(q-1).    (3)

The converse extends the quotient isomorphism by the fixed inclusion of
L_R and splits e:R^n->L_R, exactly as in the
[marked-image criterion](projective-anchored-width.md#5-exact-marked-image-criteria-at-integer-equality).

If (q-1)r>=2, the [Weyl cancellation theorem](relative-cancellation-2026-10-31.md#8-stable-bundle-equivalence-after-one-auxiliary-weyl-pair)
identifies isomorphism in (3) with equality of the two classes in K0(R).
Quillen's filtered theorem identifies K0(C) with K0(R), by the inclusion
C->R. Its hypotheses here are explicit: gr R=C[t,xi] is Noetherian and
regular, it is free over C, and C has a length-two Koszul resolution over
C[t,xi]. The precise classical theorem is recalled in
[D. Patel, Theorem 3.2.4, p.18](https://www.math.purdue.edu/~patel471/Micro_epsilon.pdf).
The resulting condition is

    [M]=(q-1)[L],  equivalently  n[C]=q[L] in K0(C).

The only remaining case is (q-1)r=1, hence (n,r)=(2,1). If
2[L]=2[C] in K0(C), the determinant homomorphism gives L^tensor 2~=C.
Conversely, L^tensor 2~=C and C^2=L+L^(-1) give C^2~=L+L,
so the K0 equality holds. The [direct line theorem](marked-picard-obstruction-2026-10-31.md#1-an-exact-global-width-theorem) proves (3) in this case as well.
Together with (2), this proves (1). QED.

The full width classification (1) is a written composition of the cited
comparison, cancellation and K-theory inputs. The elementary surface
counterexample and the direct line theorem do not depend on those broader
inputs or on injectivity of K0 under Weyl extension.

## 2. Exact width of the classical Bott projector

Use the [classical rank-two Bott projector](explicit-bott-ideal-2026-10-31.md#2-the-classical-bott-projector-and-a-quadratic-frame)
e_B in M_4(C), where

    C=complex[x_0,x_1,x_2,x_3,z]/(x_0^2+x_1^2+x_2^2+x_3^2+z^2-1),
    R=A_1(C),       E_B=e_B C^4.

This smooth integral coefficient ring satisfies Section 1. The
[Chern computation](explicit-bott-ideal-2026-10-31.md#5-the-surviving-topological-charge)
gives integral_(S^4)c_2(E_B)=1 on the real sphere; c_1 vanishes there.
If 2[E_B]=4[C] in K0(C), restriction would make E_B direct_sum E_B
stably trivial on S^4. Its second Chern number is two by the Whitney
formula, which contradicts stable triviality. Therefore the integer-rank
obstruction in (1), with n=4,r=2,q=2, is nonzero, and

    w_R(e_B)=3,

while every coefficient chart trivializing E_B and its complement has
width two. This is a second-Chern obstruction to gluing the minimal
marked certificate. It concerns the original coefficient Bott projector,
not the derived rank-one differential projector or a new instanton
connection.

