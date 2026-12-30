# Specialization preserves determinant-unit filtrations

Date: 2026-10-24T07:34:46+09:00
Agent: /root
Recorded by: /root; constructing provenance retained.

Status: proved/agent; not independently audited or owner-checked.
The direct filtration and discrete-valuation statements hold over arbitrary
fields. The law-space statement concerns geometric existence, meaning
existence after passing to an algebraic closure of the residue field.

Let A be split basic, E=k^n its fixed primitive-idempotent subalgebra, and
J=rad A. A positive filtration is finite, decreasing and multiplicative,
with F^0 A=A and F^1 A=J. Write U(A) when some such F satisfies

    det C_(gr_F A)(t)=1 in Z[t].

No finite-global-dimension hypothesis is included in U. Its universal
existence on finite-global-dimension sources remains open.

## 1. Transfer to any associated graded algebra

Let F and G be any two positive filtrations of A, and put B=gr_G A.
For p>=0 define a filtration on B by

    F'^p B = direct_sum_q
      ((F^p A intersect G^q A)+G^(q+1) A)/G^(q+1) A.       (1)

The summand is viewed inside G^q A/G^(q+1) A. Multiplicativity follows
by choosing representatives in F^p intersect G^q: products of two
representatives lie in F^(p+p') intersect G^(q+q'). Thus (1) is finite
and multiplicative. Its degree-zero semisimple part is E, and F'^1 B
is exactly rad B, since G^1 A=F^1 A=J.

For each Peirce block and each p, the dimensions in (1) telescope:

    dim e_i F'^p B e_j = dim e_i F^p A e_j.               (2)

Here one takes the associated graded of the G-filtration restricted to
F^p A, which preserves its vector-space dimension. Taking successive
p-differences proves the equality of ENTIRE graded Cartan matrices

    C_(gr_(F') B)(t)=C_(gr_F A)(t).                       (3)

In particular U(A) implies U(gr_G A) for every positive G. No assertion
about finite global dimension of either new associated graded algebra
is made. The result transfers the determinant certificate, not the
source projective resolutions.

If A is already positively graded, apply this to its degree filtration
and identify gr_G A with A. Any successful filtration can then be
replaced by one consisting of homogeneous subspaces for the original
grading, with exactly the same graded Cartan matrix. If each original
homogeneous Peirce block is one-dimensional, this reduces the existence
test to weights on that fixed homogeneous basis. Higher-dimensional
homogeneous blocks still require choices of subspaces.

## 2. Transfer over a discrete valuation ring

Let O be a discrete valuation ring, with fraction field K and residue
field k. Suppose A_O=E_O direct_sum J_O is finite free, E_O=O^n, the
Peirce blocks of J_O are free, and J_O is a nilpotent ideal. Both fibres
then have radical the corresponding fibre of J_O.

Given a positive filtration F_K of A_K, define

    F_O^p = A_O intersect F_K^p                         (4)

inside A_K. Each F_O^p is saturated in A_O. Its quotient and all its
successive filtration quotients are finitely generated torsion-free
O-modules, hence free. Multiplication preserves (4), and F_O^1=J_O.
Reducing modulo the maximal ideal gives a positive filtration F_k on
A_k. All Peirce ranks and all successive quotient ranks are unchanged,
so

    C_(gr_(F_k) A_k)(t)=C_(gr_(F_K) A_K)(t).             (5)

This proves specialization of a given K-rational certificate without
assuming algebraic closure or using a weight bound. A certificate
available only after a finite extension of K can be specialized over a
valuation ring above O; the residue certificate can likewise require a
field extension. Geometric existence is the appropriate general claim.

## 3. A closed locus in the space of radical algebra laws

Fix n and radical Peirce dimensions d_ij; put d=sum d_ij and D=n+d.
Over Z fix E_Z=Z^n and a free E_Z-bimodule J_Z with these block ranks.
Let X be the affine finite-type scheme of associative E_Z-bilinear
products on J_Z for which all D-fold products vanish. Its field-valued
points are the split basic algebras with this fixed radical dimension
pattern and chosen bases, as in Claim 95.

If d=0, every point has U. Assume d>0 and set

    W=ceil(max(6,2n)^(d/2)).                            (6)

Claim 97 says that every successful filtration has a representative
with weights at most W, preserving its determinant-unit identity.
This is the constructing-agent input used here, not a new audit of it.

A bounded weight profile consists of integers h_(ij,r)>=0, 1<=r<=W,
with sum_r h_(ij,r)=d_ij. There are finitely many profiles. Retain only
those for which the integer polynomial matrix

    H_h(t)_ij=delta_ij+sum_r h_(ij,r)t^r

has determinant exactly one in Z[t]. This is a combinatorial test
independent of the characteristic; reduction modulo a prime is not
an adequate substitute.

For one retained profile take, in each block J_ij, a partial flag with

    rank F^p_ij=sum_(r>=p) h_(ij,r).

The product P_h of these flag schemes is projective over Z. It can be
constructed as a closed incidence subscheme of a product of Grassmannians;
repeated ranks simply omit redundant flag steps. Its universal subbundles
will again be denoted F^p_ij.

Inside X times P_h impose the vanishing of all bundle maps

    F^p_ij tensor F^q_jl -> J_il/F^(p+q)_il,             (7)

induced by the universal multiplication. Use p,q>=1 up to W and put
F^r=0 for r>W. These are closed equations. They express exactly
multiplicativity of the flag filtration; the fixed E-actions already
supply the cases where one factor has degree zero. Denote this closed
incidence scheme by Y_h. Its projection to X is projective, hence its
image on underlying topological spaces is closed.

Let U_X be the union of these finitely many images. A geometric point
x belongs to U_X exactly when its algebra has U: an incidence point
supplies the filtration, and Claim 97 supplies a bounded profile for any
successful filtration. Consequently U_X is closed.

The membership description commutes with arbitrary base change when
interpreted on geometric points, since a fibre of Y_h is nonempty if
and only if it remains nonempty after passing to an algebraic closure.
No assertion that a particular scheme-theoretic image commutes with
nonflat base change is required. In particular this does not assert
that a filtration descends to a nonclosed residue field.

The construction is effective for geometric membership over a computable
field, including Q and finite fields. Enumerate the finitely many profiles
and standard affine flag charts; on each chart (7) is a finite polynomial
system. The fibre is geometrically empty exactly when every chart ideal
contains one, decidable by Groebner bases. This tests existence over an
algebraic closure. Claim 97's finite-basis enumeration instead decides
existence over the finite field itself; the two questions differ.

## 4. Consequences for the proof strategy

The group of Peirce basis changes preserves U_X. Since U_X is closed,
every point in the orbit closure of a U-algebra is again geometrically U.
This covers arbitrary algebraic degenerations in the fixed radical-law
space, not only the associated-graded degenerations of Section 1.
The converse is not asserted: a successful special fibre does not
supply a successful generic fibre.

Let V_g be the open locus gldim A<=g. Its openness follows directly
from rank conditions on degrees g+1 and g+2 of the normalized relative
bar complex, as constructed in Claim 95. Then

    V_g minus U_X                                      (8)

is open. In a fixed irreducible component Z meeting V_g, generic U
implies U everywhere on Z. Conversely, if Z contains even one point
outside U_X, then its nonempty open non-U locus intersects V_g. Thus
that component contains finite-global-dimension sources lacking U.
This is a method for either proving an entire component successful or
refuting the universal filtration route. It is not itself either result.

In particular, an open orbit represented by a finite-global-dimension
U-algebra has its whole orbit closure in U. Finding a no-U algebra with
the same Cartan matrix alone is insufficient: the two laws might belong
to different components. The [faithful-corner example](2026-10-24-073446-faithful-corners-obstruct-unit-filtrations-with-realizable-cartan-matrices.md)
exhibits precisely that distinction.

The geometric U problem also spreads across characteristic. If (8) has
a characteristic-zero point, it has a closed point over a number field.
Indeed it is a nonempty open subset of a finite-type Q-scheme, and any
nonempty affine open has a maximal ideal with finite residue extension.
Spread that point to the ring of integers of the number field with
finitely many elements inverted. After excluding finitely many rational
primes, every remaining prime has a residue fibre of global dimension
at most g and outside U_X. Closedness of U_X ensures that geometric
nonexistence, not just failure to find rational flags, is preserved.
Thus a characteristic-zero failure of the universal U route would give
failures over algebraic closures of every sufficiently large prime field.

For a fixed dimension D, the primes admitting a geometric finite-global-
dimension no-U source form a finite or cofinite set. There are finitely
many Peirce patterns; on each one the finite-global-dimension locus is
open, and the complement of U_X is open. Their union is a finite-type
scheme over Z. Chevalley's theorem makes its image constructible in
Spec Z, hence finite if it omits the generic point and cofinite if it
contains it. There is no uniform exceptional-prime bound as D varies,
and no field-wide CDC theorem follows.

## 5. Scope and source locators

The filtration transfers and the application of bounded flag incidence
are constructing arguments here. Their inputs are Claim 97's effective
weight compression and Claim 95's explicit radical-law/bar-complex setup.
The geometric facts used are standard:

- Partial flags are projective over Z by their closed Grassmannian
  incidence construction; see U. Gortz's course notes, Algebraic Geometry 3,
  section 5.4, Proposition/Definition 5.16:
  [Grassmannians and flag varieties](https://math.ug/alggeom3-ws2324/sect0004.html).
- Projective morphisms are proper and proper morphisms are universally
  closed: Stacks Project, Tags 01W7 and 01W0,
  [projective morphisms](https://stacks.math.columbia.edu/tag/01W7) and
  [proper morphisms](https://stacks.math.columbia.edu/tag/01W0).
- Chevalley's theorem, Stacks Project, Tag 054K,
  [Chevalley's theorem](https://stacks.math.columbia.edu/tag/054K).

The local reference catalog was checked before the focused source lookup.
No module calculation or data output is used. These statements supply
specialization tools and a geometric formulation of the remaining
existence problem, not universal nonemptiness or a proof of CDC.

## Canonical implications

Claim 98 records specialization of successful filtrations, the closed geometric
existence locus, and its effective geometric membership test. The active
route now distinguishes generic component existence from tests of a
prescribed filtration; universal nonemptiness remains open.
