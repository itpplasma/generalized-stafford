# Candidate general filtered same-divisor theorem

This is the initial mathematical outline, retained for development and audit.
It is **not a complete audited written proof**. Claims below identify the
proposed route and intended applications; their open obligations are in
[PLAN.md](../PLAN.md) and [proof.md](proof.md). An isolated predecessor Lean
experiment passed verification, while the renamed formal checkout still needs
its own replay. Neither fact establishes the concrete applications or originality.

## Candidate theorem and proposed change

**Candidate theorem.** Let \(k\) be an infinite field and \(U\) a nonzero simple unital \(k\)-algebra. Suppose \(U\) has an increasing exhaustive filtration by \(k\)-subspaces
\[
0=F_{-1}U\subseteq F_0U\subseteq F_1U\subseteq\cdots,
\qquad 1\in F_0U,\qquad
F_iU\,F_jU\subseteq F_{i+j}U.
\]
Assume its actual associated graded \(k\)-algebra \(G=\operatorname{gr}_F U\) is a commutative Noetherian domain of finite Krull dimension. Then, for every \(d,a\in U\setminus\{0\}\) and \(B\in U\), there exist \(H,R,S\in U\) such that
\[
\boxed{1=dR+(B+Ha)dS.}
\]
The opposite filtration gives the corresponding left-handed identity.

The change from the existing abstract core is precisely the removal of \(F_0U=k\) and finite-dimensionality of every \(F_nU\), retaining \(1\in F_0U\). The core already used an infinite field, Noetherian \(G\), and finite Krull dimension; characteristic zero and affine finite generation were stronger hypotheses supplied by the released Challenge. Their absence from the generalized statement is therefore not a further change to the core proof. A separate domain hypothesis on \(U\) is unnecessary: its leading symbols prove it.

The generalization changes the filtration structure, terminal extraction, and opposite construction. The source provenance and exact dependency pins are recorded in [provenance.md](provenance.md). The imported endpoint is `GeneralizedStafford.universalStatement`; concrete applications need written structural proofs and Lean instantiations.

## Proposed proof route

Commutativity of \(G\) makes commutators lower filtered degree; its domain condition makes degrees additive on nonzero products. Noetherianity supplies finite homogeneous generators for graded right ideals. Lifting those generators and descending on the nonnegative filtration degree proves the required good-filtration and Artin–Rees statements. Finite-dimensional \(k\)-pieces never enter this argument. ([Filtration engine](https://github.com/itpplasma/generalized-stafford-formal/blob/main/GeneralizedStafford/Setting.lean))

For a prime \(\mathfrak p\subset G\), invert the elements whose nonzero principal symbols avoid \(\mathfrak p\). Artin–Rees and the commutator estimate establish the right Ore condition. The resulting actual fraction ring \(T_{\mathfrak p}\) is a simple domain. Negative-degree fractions make \(1-y\) invertible by replacing a denominator \(s\) with \(s-a\), which has the same leading symbol. Together with finite Nakayama elimination this proves survival of saturated inclusions. At minimal support primes the localized graded quotient is Artinian, giving finite-length cyclic test modules over \(T_{\mathfrak p}\). No inverse of an arbitrary degree-zero element is asserted. ([Localization engine](https://github.com/itpplasma/generalized-stafford-formal/blob/main/GeneralizedStafford/Localization.lean))

Simplicity and the nondivision condition at those support primes supply density and the absence of finite-rank traps. Division-ring pencils then give only finitely many exceptional central scalars for each finite-length test. Infinitude of \(k\) permits simultaneous avoidance while keeping the source in the required affine set \(B+Ua\). The finite dimensions here are over Schur division rings of simple modules; they are unrelated to dimensions of filtration pieces. ([Source selection](https://github.com/itpplasma/generalized-stafford-formal/blob/main/GeneralizedStafford/SourceSelection.lean))

Put \(I_d(F)=dU+FdU\), and measure its graded support dimension, assigning \(-1\) to the zero quotient. The strengthened induction carries finitely many tests and achieves dimension at most \(\dim G-h\). Each successor uses two recursive calls, the second on a changed divisor \(dL\). A common colon ideal controls the union of their supports; a central pencil removes its generic components and preserves carried tests. The dimension drops strictly. At \(h=\dim G+1\), the graded ideal is all of \(G\). ([Two-call induction](https://github.com/itpplasma/generalized-stafford-formal/blob/main/GeneralizedStafford/Induction.lean))

The terminal extraction needs one repair. If \(\operatorname{gr} I=G\), lift its homogeneous unit to \(u\in I\cap F_0U\) with \(\sigma_0(u)=1\). Unitality gives \(\sigma_0(1)=1\); the degree-zero symbol kernel is \(F_{-1}U=0\). Hence \(\sigma_0(u-1)=0\) implies \(u=1\in I\). This replaces the old scalar-inverse argument. Monotonicity supplies \(1\in F_nU\), and subspace closure supplies the scalars. The remaining localization, source-selection and induction proofs are unchanged. Thus the producer imports neither Weyl S38 nor Global Stafford.

## Intended specializations to establish

| Setting | Filtration and associated graded algebra | Application status |
| --- | --- | --- |
| Weyl algebra \(A_n(k)\), characteristic zero | Bernstein filtration; polynomial ring in \(2n\) variables | Structural comparison pending; stronger fixed-source theorem remains additional |
| Original Symplectic setting | Connected, locally finite filtration; commutative affine graded domain | Proposed immediate specialization; exact interface comparison pending |
| \(D_k(A)\), \(A\) smooth integral affine, characteristic zero | Differential order; \(\operatorname{Sym}_A\operatorname{Der}_k(A)\) | Candidate adapter outline; full written audit and global Lean adapter pending |

For the differential-operator row, smooth PBW identifies the actual associated graded algebra. The tangent module is finite projective. Each symmetric power is torsion-free over the domain \(A\), so its symmetric algebra injects into the polynomial algebra over \(\operatorname{Frac}(A)\). It is therefore a domain, and finite type gives Noetherianity and finite Krull dimension. Structural simplicity of \(D_k(A)\), valid over arbitrary characteristic-zero fields, supplies the remaining hypothesis independently of Stafford. The zero-dimensional case is a finite separable field extension and is immediate. ([Bavula, Theorems 3.4 and 3.7](https://arxiv.org/abs/math/0504475v2))

If these obligations close, one source-construction proof would yield the affine identity for every ring covered by Global Stafford, without its coefficient-chart source descent. Existing chart normal forms offer formal building blocks, but a global PBW identification and simplicity instance still need Lean proofs. The original nonscalar-unit obstruction disappears because the new theorem permits \(F_0=A\). Stafford38’s prescribed source \(F=\ell^{\deg d}\), with \(\ell\) a symplectic linear coordinate, remains a stronger separate conclusion.

## A Laurent–Euler algebra lies beyond both old classes

Let
\[
A=\mathbb C[x^{\pm1},y^{\pm1}],\qquad
\delta=x\partial_x+\sqrt2\,y\partial_y,\qquad
U=A[D;\delta],\qquad Da=aD+\delta(a).
\]
This belongs to McConnell’s family of simple differential Ore extensions. Its admissibility can be checked directly, without using any Stafford conclusion. ([Gupta–Sarkar, introduction](https://arxiv.org/html/1612.05303v2))

The Laurent monomials are \(\delta\)-eigenvectors with distinct eigenvalues \(m+\sqrt2\,n\). Polynomial interpolation on the finite support of a nonzero element in a \(\delta\)-stable ideal isolates a monomial, which is a unit. Thus \(A\) is \(\delta\)-simple. In a nonzero two-sided ideal of \(U\), choose an element of minimal \(D\)-degree. If that degree is \(r>0\), its commutator with \(x\) has degree \(r-1\) and nonzero leading coefficient \(r a_r x\), a contradiction. The ideal therefore meets \(A\) nontrivially; \(\delta\)-simplicity makes it the whole ring.

The \(D\)-order filtration has
\[
F_0U=A,\qquad
\operatorname{gr}U=\mathbb C[x^{\pm1},y^{\pm1},\xi],
\qquad \dim\operatorname{gr}U=3.
\]
These calculations are proposed admissibility arguments for the candidate theorem and require audit. Its nonscalar units exclude every connected filtration with domain associated graded, since additive degree forces all units into \(F_0=\mathbb C\) in that older setting. PBW monomials \(x^m y^nD^j\) of word length \(|m|+|n|+j\le N\) number \(\Theta(N^3)\), so \(\operatorname{GKdim}U=3\). Smooth affine complex differential-operator rings have GK dimension \(2\dim X\); hence \(U\) is not such a \(D(X)\), including any Weyl algebra. Its graded Poisson bracket has rank two in dimension three, so symplectic nondegeneracy is unnecessary. ([differential-operator dimension theorem](https://arxiv.org/abs/math/0504475v2))

The graded-domain hypothesis remains substantive. For \(M_3(k)\), take \(F_0=kI\) and \(F_n=M_3(k)\) for \(n\ge1\). Its graded ring is commutative, Noetherian, square-zero above degree zero, and has Krull dimension zero. Yet rank-one \(d\) makes \(dR+FdS=I_3\) impossible by rank. Finite Krull dimension also remains in the theorem: the two-call support induction does not directly become a descending-chain argument. Neither reduced associated graded rings nor arbitrary simple Noetherian Ore domains are settled by this result.

The resulting theory also has an elementary overring closure. Suppose a unital inclusion \(R\subseteq S\) satisfies: every nonzero \(d\in S\) has a right multiple \(e=dy\in R\setminus\{0\}\). An S38 certificate \(1=eu+Fev\) in \(R\) becomes
\[
1=d(yu)+Fd(yv)
\]
in \(S\). This includes actual Ore localizations. A separate domain-Morita transport argument, developed in the predecessor research, concerns actual Morita equivalences between Ore-domain endpoints; its formalization is pending and it is not part of this library. These closures transport the unrestricted identity. An affine conclusion additionally uses the appropriate Ore-domain hypotheses.

After the complete written proof and application audit, a formal step is the geometric \(D_k(A)\) adapter, using structural PBW and simplicity rather than a Stafford endpoint. A separate mathematical frontier is to replace the graded-domain or finite-dimensional-support hypotheses with a proof that still controls both recursive calls. The intended abstract result would unify the existing main identities at the level of one source construction; no categorical existence assumption is inserted.
