# Fixed-size families and all-degree vanishing

Date: 2026-10-27T11:17:19+09:00
Agent: /root

Status: proved/agent. Not independently audited or owner-checked. This is a construction criterion, not a resolution.

## A family criterion

Let T be a nonempty Noetherian scheme. Let A be a locally free finite-rank
O_T-algebra and M a locally free finite-rank O_T-module with an A-action.
Assume every fiber A_x is a commutative Artinian local algebra over k(x)
and every M_x is nonfree. For n>=1 set

U_n={x in T : Ext^i_{A_x}(M_x,M_x direct_sum A_x)=0 for 1<=i<=n}.

Then U_n is open. If every U_n is nonempty, some irreducible component
Z of T has generic point eta in every U_n. Thus (A_eta,M_eta) is an ARC
counterexample over the field k(eta). Conversely such a generic-point
counterexample makes every U_n nonempty.

Proof of openness: locally trivialize A and M. The ordinary relative bar
resolution has terms A tensor (A^{tensor i}) tensor M, with all tensors
over O_T. Its fiber is a free A_x-resolution of M_x. Applying Hom_A(-,
M direct_sum A) gives, in each degree i, a finite locally free module
whose differential matrix has entries in O_T. In the fiber, H^i=0
exactly when rank d^{i-1}+rank d^i equals the rank of the degree-i term.
Since d^i d^{i-1}=0, the rank sum is always at most that rank. The locus
where it reaches that rank is the union, over the finitely many possible
rank pairs, of intersections of determinantal open sets. It is open.
Intersect these open sets through degree n.

For the generic point argument, write Z_1,...,Z_c for the finitely many
irreducible components. Any nonempty open U_n meets a component and
therefore contains its generic point. The finite sets
I_n={j : eta_j in U_n} are nonempty and decreasing, so their intersection
is nonempty. A generic point in that intersection has all required Ext
vanishings. Fiber nonfreeness was an explicit hypothesis, not inferred
from a special nonfree fiber.

An arbitrary field-valued point with the prescribed vanishing supplies a
point of U_n: Ext commutes with field extension, since each bar term is
finite free. The points for different n need not have the same residue
field, nor be nested, nor converge.

If T is irreducible, the hypothesis can be weakened further: for each
individual positive i, it is enough to find a fiber where the two
degree-i Ext groups vanish. These witnesses may depend on i. Each such
vanishing is a nonempty open condition and therefore holds at the same
generic point. An inductive family of rank certificates, one in each
degree, would suffice; a single finite collection of computations would
not. For a one-parameter family this seeks a nonzero rank minor in each
degree over k(q), without requiring one algebraic value of q to avoid
every exceptional specialization.

## A universal fixed-size parameter space

Fix integers d,r,t>=1 with r<dt. A finite-type scheme over Z parametrizes
the following based objects over fields:

* an augmented commutative algebra A=k*1 direct_sum J of dimension d,
  with J an ideal satisfying J^d=0;
* a unital A-action on k^r;
* rank(J tensor k^r -> k^r)=r-t.

Indeed, use multiplication and action structure constants, impose unit,
augmentation, commutativity, associativity and module equations, impose
the finitely many length-d nilpotence equations, and take the indicated
determinantal locally closed rank stratum. Every fiber is split local
with radical J. Its module has t minimal generators. A minimal free
surjection A^t -> M has source dimension dt>r, so M is nonfree.

Consequently, if arbitrary-length ARC vanishing windows exist at these
fixed values (d,r,t), even in different characteristics and over
different fields, the family criterion gives a counterexample over a
finitely generated field over its prime field. The latter assertion
uses finite type over Z: the residue field of a component's generic
point is the fraction field of a finite-type domain over Z or F_p.

Equivalently, either this fixed-size stratum has an all-degree witness,
or there is a finite integer b(d,r,t) such that every pair in the stratum
has a nonzero self-Ext or regular-target Ext in degrees 1 through b.
This is a non-effective dichotomy; no numerical bound is supplied.

No restriction on the campaign's final size is imposed by using this
criterion. One may apply it after any finite multistage construction.
It does not convert a sequence with unbounded d or r into an Artinian
counterexample. An ultraproduct with unbounded dimensions need not be
Artinian or have a finite witness. Mixed-characteristic Artinian rings
are not included in this field-algebra parameter space.

## Fixed algebra: rigidity gives a stronger finite alternative

Let A be a finite-dimensional algebra over an algebraically closed field
k, and fix r. There are only finitely many isomorphism classes of
r-dimensional modules M with Ext^1_A(M,M)=0.

For completeness, use the affine representation scheme Rep_r(A).
The tangent space at M is the space of first-order action deformations;
the tangent space to the GL_r-orbit consists of changes of basis.
Their quotient is Ext^1_A(M,M), by the usual splitting of a short exact
sequence as k-vector spaces. If Ext^1 vanishes, these two tangent spaces
are equal. The orbit is smooth: its stabilizer is End_A(M)^times, an open
subset of a vector space. Local dimension is at least the orbit
dimension and at most tangent dimension, so equality holds and the
point is smooth on a unique irreducible component. The orbit is locally
closed of full component dimension and hence open in that component.
Two distinct such orbits cannot belong to one component, since nonempty
open subsets of an irreducible component intersect. There are finitely
many components.

Thus, among nonprojective r-dimensional modules over this fixed A,
arbitrarily long ARC vanishing windows already force one of finitely
many rigid isomorphism classes to be an all-degree witness. If A has no
such witness in dimension r, the first failure degree has a finite
maximum among the rigid nonprojective classes; all other modules fail
in degree one. In particular, continuous changes to a module over a
fixed algebra do not supply infinitely many distinct rigid seeds of
one fixed dimension.

## Canonical modules eliminate the moving module from one search

For a locally free family A over T, set D_T A=Hom_{O_T}(A,O_T), with the
natural A-action. At every field-valued point, D A_x is injective, and
duality gives End_{A_x}(D A_x) isomorphic to A_x^{op}. Hence it is
semidualizing: its positive self-Ext vanishes. For split commutative
local fibers, the number of generators of D A_x equals dim soc A_x.
On a stratum with socle dimension s>1, it is nonfree: both A_x and
D A_x have dimension d, but a free D A_x would have rank one and be
cyclic. Therefore, arbitrary-length vanishings

Ext^i_{A_x}(D A_x,A_x)=0, 1<=i<=n,

inside one fixed-rank, fixed-non-Gorenstein finite-type family suffice
for the generic-point criterion. Constancy of dimension alone is not
enough: the socle-rank stratum prevents the generic fiber from becoming
Gorenstein and making the canonical module free.

No family with arbitrary-length windows has been constructed here.
