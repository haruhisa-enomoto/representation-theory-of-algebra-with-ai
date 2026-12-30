# Non-distributivity detected cornerwise

Date: 2026-09-10T20:37:56+09:00
Agent: GPT-6
Status: proved/agent

## Result

Let B be a split basic finite-dimensional algebra over any field k whose
lattice of two-sided ideals is not distributive. Then B has a quotient
C=B/K, with K contained in (rad B)^2, and independent elements

    s,t in e_x(rad C)e_y,
    (rad C)s=s(rad C)=(rad C)t=t(rad C)=0.

The primitive idempotents survive and C remains split basic. The implication
from non-distributivity to a nonuniserial corner has a direct two-paragraph
proof. Combining it with finite radical iteration makes this normal-form
reduction independent of a structural literature theorem.

As a consequence, every non-distributive split basic finite-dimensional
algebra B over any field has modules of every infinite dimension kappa
with residue endomorphism algebra k and radical exponent at most the
Loewy length of B. This corollary uses the already audited existence of
large Kronecker bricks; the normal-form reduction itself uses no literature
input. No novelty is asserted.

## 1. The ideal lattice is determined by its corners

For this step B need not be split basic. Fix any finite complete set of
orthogonal idempotents e_1,...,e_r. A two-sided ideal I has the direct-sum
decomposition

    I = direct-sum_(x,y) e_x I e_y.

Each e_x I e_y is a subbimodule of e_xBe_y over the two corner algebras
e_xBe_x and e_yBe_y. The tuple of corners determines I, and taking
corners preserves both sums and intersections:

    e_x(I+J)e_y = e_x I e_y + e_x J e_y,
    e_x(I intersect J)e_y = e_x I e_y intersect e_x J e_y.

Suppose every corner bimodule e_xBe_y is uniserial, meaning that its
subbimodules form a chain. In each corner the subbimodules arising from
ideals therefore lie in a chain. Both distributive identities hold in a
chain. Apply them to the corners of any three ideals and use the displayed
equalities. The resulting ideals have the same corners and hence are equal.
Thus the ideal lattice of B is distributive.

By contraposition, if B is non-distributive, at least one e_xBe_y is not
uniserial. This is exactly the direction required in the large-module
proof. The converse characterization is neither used nor claimed here.

## 2. From that corner to the socle pair

Now assume B is split basic and the e_i are primitive. Write J=rad B,
choose a nonuniserial corner e_xBe_y, and define

    D_0=e_xBe_y,
    D_(i+1)=(e_xJe_x)D_i+D_i(e_yJe_y).

These subbimodules vanish eventually since D_i is contained in J^i.
Some layer D_i/D_(i+1) has dimension at least two. Indeed, if all layers
had dimension at most one, for any nonzero subbimodule U choose the
largest i with U contained in D_i. Then D_i=U+D_(i+1). Multiplication by
the two corner radicals and substitution give successively
D_i=U+D_(i+2), D_i=U+D_(i+3), and eventually D_i=U. All subbimodules
would therefore be members of the chain (D_i), a contradiction.

Fix a layer of dimension at least two and put L=D_i. Then L is contained
in J: for x!=y already e_xBe_y is contained in J, while for x=y the
zeroth layer is k, so i>=1. Set

    T=BLB,    K=JT+TJ,    C=B/K.

The corner identities are

    e_xTe_y=L,
    e_xKe_y=(e_xJe_x)L+L(e_yJe_y)=D_(i+1).

They follow by inserting L=e_xLe_y and using stability under its corner
algebras, together with JB=BJ=J. Thus e_x(T/K)e_y identifies with
L/D_(i+1), of dimension at least two. Since T is contained in J and
K is contained in J^2, C is split basic with the same primitive
idempotents and rad C=J/K. The ideal T/K is annihilated on both sides by
rad C. Two independent elements in its (x,y)-corner are the required s,t.

This is the finite-iteration argument from the
[socle normal-form note](2026-09-10-202545-socle-normal-form-by-finite-radical-iteration.md),
included here to exhibit the complete elementary reduction from the
ideal-lattice hypothesis.

## 3. The large-module consequence over any field

Let J^n=0 and let kappa be infinite. Take a Kronecker brick
T=(V,W;a,b) with dim V=dim W=kappa from the audited Goebel--Simson input.
Its joint kernel is zero: a nonzero map V -> ker a intersect ker b,
paired with zero on W, would be a nonscalar endomorphism of T.

Apply the socle-quotient construction over C. The
[intrinsic relation argument](2026-09-10-202439-recover-kronecker-relations-without-lifting.md)
gives a C-module M of dimension kappa with

    End_C(M)/rad End_C(M)=k,
    (rad End_C(M))^n=0,

because (rad C)^n=0. Inflation along B -> C leaves the vector space
and its endomorphism algebra unchanged. This proves the asserted
arbitrary-field corollary for non-distributive split basic algebras.

## Canonical implications

This is an agent proof, not owner-checked. It removes the separate cited
implication from non-distributivity to a nonuniserial corner from the
proof of Claim 1. The non-distributive reduction now consists entirely
of corners of ideals, finite radical iteration, and the socle quotient.
Only the large Kronecker brick is external to this branch's construction.
The distributive alternatives still use the existing structural literature.

The arbitrary-field corollary is restricted to split basic non-distributive
algebras and does not resolve the general arbitrary-field conjecture.
It follows by combining this normal form with Claim 3. No new catalog
entry is needed for the internal corner argument, and the statements
of Claims 1--3 remain unchanged.

No new literature search, computation, manuscript edit or writing-state
change is made.
