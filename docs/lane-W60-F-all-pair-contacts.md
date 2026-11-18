# A three-dimensional coefficient ring with infinitely many directions at every pair of translates

There is a simple Noetherian domain \(R=C*\mathbb Z^2\) with centre
\(k=\mathbb F_5\), where \(C\) is a commutative domain of dimension
three, with the following property. One prime element \(b\in C\) has
trivial stabilizer up to association. For every nonzero lattice shift
\(s\), the intersection \(V(b,\sigma_s b)\) contains maximal primes
whose stabilizers span every rational line outside a finite set depending
on \(s\). Here \(V\) is the set of coefficient primes containing the
displayed elements. Thus the first finite set of prime orbits in the
[surface proof](lane-W59-S-two-shifts-over-surfaces.md) need not exist
for any choice of its first exponent.

*Construction.* At each lattice direction identify variables along
each of several parallel lines, keeping the values on different lines
independent. Two translated plane curves can then meet even when the
two sets of indices reduce to independent variables.

Write \(G=\mathbb Z^2\). For a primitive rank-one subgroup \(D\)
let \(h_D\) be a primitive generator and put
\(R_D=\lfloor\sqrt{\|h_D\|}\rfloor\), using the Euclidean norm.
Take the finite set of cosets of \(D\) meeting the closed disk of
radius \(R_D\) about zero. Use every translate of this collection,
counting identical collections once. Call each resulting collection
\(S\). Its stabilizer is precisely \(D\), since a nonempty finite
subset of \(G/D\simeq\mathbb Z\) has trivial translation stabilizer.

Over \(k\) take independent variables \(y_i,z_i,t_i\) for \(i\in G\).
Put \(X=y_0\), \(Y=z_0\), \(\beta_i=y_i-y_0\), \(\gamma_i=z_i-z_0\),
\[
 K=k(\beta_i,\gamma_i,t_j:i\ne0,\ j\in G),\qquad
 L=K(X,Y)=k(y_i,z_i,t_i:i\in G).
\]
For each line of \(S\), choose a base point on that line and use the
differences of the other \(y\)-variables from its base variable as
transverse variables. Do the same for \(z\). Use all other variables
as independent coefficient variables. Least total degree in the
transverse variables gives a discrete valuation on \(L\), extended
from polynomials by subtraction on fractions. Linear changes of base
point preserve its degree filtration. Restrict it to \(K\) and write
it as \(\nu_S\). Translations permute these valuations.

A rational function in finitely many indices has order zero unless
two distinct indices of one variable type lie on the same line of
\(S\). Their difference determines \(D\). For fixed \(D\) a given
line lies in only finitely many translated collections, one for
each member of the original finite collection. This gives finite
valuation support. To isolate \(S\), take a nonzero difference
\(y_i-y_{i+h_D}\) on each of its lines. All these differences have
positive valuation at a collection precisely when it has the same
direction and contains all the same lines, hence equals \(S\).
Their sum with distinct independent \(t_j\) as coefficients has the
minimum of the orders, giving an element \(p_S\) of order one at
\(S\) and zero everywhere else.

Let \(B\) be the intersection in \(K\) of these valuation rings.
As in the [single-line proof](lane-W59-F-one-coefficient-all-slopes.md),
finite factorization using the \(p_S\) and a fresh transcendental
\(t_j\) in the Bézout relation make \(B\) a principal ideal domain
with fraction field \(K\) and nonzero primes \((p_S)\). Each has
infinite orbit, so \(B\) has no nontrivial invariant ideal.
Set \(C=B[X,Y]\). Translation sends \(X,Y\) to
\(X+\beta_s,Y+\gamma_s\), respectively. Every nonzero shift has
fixed field \(k\) in \(L\), since its large powers move any prescribed
finite support off itself. In \(K[X,Y]\), a nonzero ideal invariant
under such a shift contains a monic polynomial with smallest possible
leading monomial in graded lexicographic order. Translation preserves
its leading monomial and coefficient. Subtraction therefore shows
the polynomial is fixed, hence a nonzero scalar. In particular
\(K[X,Y]\) has no nontrivial invariant ideal under the full group.
Clearing coefficient denominators gives the same assertion for \(C\)
using the simplicity of the action on \(B\). The action on \(C\)
is faithful. The least-support commutator proof from the single-line
construction makes the untwisted crossed product \(R=C*G\) simple
with centre \(k\). Its skew Laurent presentation makes it a Noetherian
domain, and \(\dim C=3\) by the polynomial dimension theorem.

**The two translated curves.** Take \(b=XY-1\). Its quotient is
\(B[X,X^{-1}]\), a domain. Comparison of the coefficients of \(XY,X,Y\)
shows that no nonzero shift preserves its principal ideal. Fix \(s\ne0\).
For all but finitely many \(D\), we have \(R_D\ge\|s\|\) and \(s\notin D\).
For the collection \(S\) centered at the origin the lines \(D\) and
\(s+D\) are distinct members. Over the field \(B/(p_S))\), the residues
\(\beta=\overline{\beta_s}\) and \(\gamma=\overline{\gamma_s}\) are nonzero,
because reduction identifies indices only within each separate line.
The equations of the two curves become
\[
            XY=1,\qquad \gamma X^2+\beta\gamma X+\beta=0.                \tag{1}
\]
The quadratic has a nonzero root in an algebraic closure, so the
intersection consists of a finite nonempty set of closed points.
The subgroup \(D\) fixes the residues of \(X,Y\) as variables and
fixes \(\beta,\gamma\): points translated by \(D\) within either
selected line have equal residues. Thus \(D\) permutes the finitely
many primes defined by (1). Each stabilizer contains a finite-index
subgroup of \(D\) and is contained in \(D\) by contraction to
\((p_S)\). This proves the assertion for every \(s\).
