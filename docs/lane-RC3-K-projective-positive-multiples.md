# Positive multiples in the projective class group

Let \(R\) be a nonzero simple right Noetherian ring. Modules are right
modules. Write \(K_0(R)^+\) for the classes of finitely generated projective
modules in \(K_0(R)\), and \(\rho:K_0(R)\to\mathbb Q\) for reduced Goldie
rank, normalized by \(\rho([R])=1\). Thus, if the classical right quotient
ring is \(C=M_s(D)\) and \(U\) is its simple right module, then
\(\rho([P])=a/s\) when \(P\otimes_R C\cong U^a\).
For a finitely generated module \(M\), define \(\rho(M)\) by the same
localized composition-length formula; \(\mu_R(M)\) is its least number
of generators, and \(M^n=M^{\oplus n}\) denotes a finite direct sum.

The [asymptotic generator theorem, Section 3.2](source-retaining-compression-2026-11-01.md#32-all-finite-modules-asymptotic-generation-equals-goldie-rank)
gives, for every finitely generated right module \(M\),
\[
                 \lim_{n\to\infty}\frac{\mu_R(M^n)}n=\rho(M).       \tag{1}
\]
It assumes neither a finite Krull dimension nor an infinite centre. The
following deductions identify the information a proposed \(K_0\) obstruction
to two generators must retain; they do not prove two-generation.

## Positive multiples

**Proposition 1.** If \(x\in K_0(R)\) satisfies \(\rho(x)>0\), then
\(nx\in K_0(R)^+\) for every sufficiently large integer \(n\).

*Proof.* Write the class as a difference of projectives and use (1) over
the endomorphism ring of the larger one to obtain a split epimorphism.

Choose finitely generated projectives \(P,A\) with \(x=[P]-[A]\).
The rank inequality implies \(P\ne0\). A nonzero projective over a simple
ring has nonzero trace ideal, hence trace \(R\); thus \(P_R\) is a
progenerator. Put
\[
       S=\operatorname{End}_R(P),\qquad H=\operatorname{Hom}_R(P,A),
\]
where \(H\) is a right \(S\)-module by precomposition. Morita equivalence
makes \(S\) simple right Noetherian, makes \(H_S\) finitely generated
projective, and sends \(S\) to \(P\) and \(H\) to \(A\).

Write \(P_C\cong U^a\) and \(A_C\cong U^b\). Here \(a>b\ge0\).
Localization of the Morita equivalence identifies the classical quotient
of \(S\) with \(\operatorname{End}_C(P_C)\). Its regular module has
composition length \(a\), whereas
\(\operatorname{Hom}_C(P_C,A_C)\) has composition length \(b\).
Consequently
\[
                 \rho_S(H)=\frac ba=\frac{\rho_R(A)}{\rho_R(P)}<1.
\]
Applying (1) to \(H\) over \(S\) shows that \(\mu_S(H^n)\le n\) for
every sufficiently large \(n\). A surjection \(S^n\twoheadrightarrow H^n\)
splits since \(H^n\) is projective. Its kernel is finitely generated
projective. The Morita equivalence carries the split sequence to
\[
                         P^n\cong A^n\oplus B_n
\]
with \(B_n\) finitely generated projective over \(R\). Hence
\(nx=[B_n]\in K_0(R)^+\). This also covers \(A=0\). \(\square\)

## Real-valued additive invariants

**Proposition 2.** If a group homomorphism
\(f:K_0(R)\to\mathbb R\) is nonnegative on \(K_0(R)^+\), then
\[
                       f(x)=f([R])\rho(x)\qquad(x\in K_0(R)).        \tag{2}
\]

*Proof.* Bound a projective and its complement separately by their
asymptotic generator numbers.

Set \(c=f([R])\ge0\). For any finitely generated projective \(P\), a
minimal generating set gives a split surjection
\(R^{\mu_R(P^n)}\twoheadrightarrow P^n\). Positivity on its projective
kernel gives
\[
                         n f([P])\le c\mu_R(P^n).
\]
Divide by \(n\) and use (1) to obtain \(f([P])\le c\rho(P)\).
Choose a projective complement \(A\) with \(P\oplus A\cong R^m\).
Applying the same bound to \(A\) gives
\[
   f([P])=mc-f([A])\ge mc-c\rho(A)=c\rho(P).
\]
Thus equality holds on every projective class, including when \(c=0\),
and additivity proves (2) on the whole group. \(\square\)

## Consequence for the two-generator test

The [projective test](lane-W64-K-k0-filter.md#1-necessary-conditions-on-k_0)
would refute G1 from a projective right ideal \(P\) for which
\[
                           x=2[R]-[P]\notin K_0(R)^+.
\]
Since \(0\le\rho(P)\le1\), this class has \(\rho(x)\ge1\).
Proposition 1 therefore makes \(nx\) a projective class for all sufficiently
large \(n\), even if \(x\) itself is not one. Proposition 2 shows that every
nonnegative real-valued additive invariant takes a nonnegative value on
\(x\), and a strictly positive value if it is normalized at \([R]\).

Accordingly this test needs a failure of positivity before taking large
multiples, or a genuinely nonadditive obstruction. An additive real-valued
invariant that is nonnegative on projectives and not a multiple of rank
cannot exist under the standing hypotheses. The already established
numerical-state obstruction FA-3 treats the matrix-factorization monoid;
Proposition 2 records its corresponding consequence for projective classes.

Neither eventual positivity nor positivity of all these invariants implies
\(x\in K_0(R)^+\). Even membership in that cone is only the stated necessary
test: the equality of classes alone does not cancel a common projective
summand to produce \(P\oplus A\cong R^2\). No such cancellation, universal
generator bound, or counterexample is asserted here.
