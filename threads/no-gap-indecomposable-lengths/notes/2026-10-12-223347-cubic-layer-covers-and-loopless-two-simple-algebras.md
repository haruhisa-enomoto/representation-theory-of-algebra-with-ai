# Cubic-layer covers and loopless two-simple algebras

Date: 2026-10-12T22:33:47+09:00
Agent: OpenAI assistant in pi (constructing agent)
Status: proved/agent; constructing-agent proof, not independently audited or owner-checked. No novelty claim.

## Outcome

**Theorem.** Let A be finite-dimensional over a perfect field, with at most two
isomorphism classes of simple modules and with no loops in its ordinary quiver.
Then indecomposable composition lengths have no gaps. If A is representation-
infinite, every positive composition length occurs. There is no splitness or
characteristic restriction.

This includes the oriented two-cycle, not merely triangular algebras. A loop
here means an arrow from a vertex to itself. It has no connection with the
separate term loop-finite, which refers to infinite-radical endomorphisms in
the module category.

The new mechanism is a genuine integer cover of the quotient A/(rad A)^3.
A sufficiently large first return layer gives a representation-infinite
three-object quotient upstairs, to which the preceding triangular theorem
applies. If all return layers are small, associativity forces (rad A)^3=0,
and projective-injective splitting forces finite representation type.

The original algebra is not assumed graded. In particular no implication from
indecomposables of an arbitrary associated graded algebra to indecomposables
of A is used.

Two additional useful conclusions are recorded:

- a three-object representation-infinite quotient of the integer cover of
  A/(rad A)^3 suffices for all positive lengths, for an arbitrary number of
  simples;
- a basic minimal representation-infinite algebra has no indecomposable
  projective-injective module.

The full perfect-field goal remains open. A remaining two-simple counterexample
must now have an ordinary-quiver loop. The existing triangular lower bound of
four simples remains in force.

## 1. A genuine cubic-layer cover

Let k be perfect, A basic finite-dimensional, J=rad A, and B=A/J^3. Choose a
semisimple coefficient subalgebra S=product_i D_i of B. Since S tensor_k S^op
is semisimple, the radical has an S-bimodule splitting

    rad B = M direct-sum L,
    M isomorphic to J/J^2,       L=J^2/J^3.

Together with S this is an actual grading of B:

    B_0=S,       B_1=M,       B_2=L.

The products B_1 B_1 lie in B_2, and all products of positive degrees totaling
at least three vanish. Thus this is not merely a grading of an auxiliary
associated graded algebra.

Let C be its usual integer covering category. Its objects are (i,t), t in Z,
with coefficient ring D_i. A degree-d morphism in B from i to j lifts to a
morphism from (i,t) to (j,t+d). There are only degrees zero, one, and two.
Translation t -> t+1 acts freely on objects, the category is locally bounded,
and its orbit is B. The previously proved torsion-free covering theorem gives
an exact pushdown preserving indecomposability and composition length.

For a finite set E of at most three objects, let C_E be the finite-support
quotient killing all objects outside E. All nonidentity paths strictly increase
the integer coordinate, so C_E is triangular with at most three simples. Its
vertex division rings are unchanged. The three-simple triangular theorem
therefore gives no-gap for C_E over the actual field k.

**Cubic detection criterion.** If one such C_E is representation-infinite,
then A has an indecomposable of every positive composition length.

Indeed realize each length in C_E, inflate to C, push down to B, and inflate
along A -> B. All three functors preserve indecomposability and length on
the modules in question. No density or unboundedness assertion about all
pushdown images is needed for this criterion.

This supplies a second-radical-layer sufficient criterion, not a proof that
representation-infinity of A/J^3 is always detected on three objects.

## 2. A projective-injective exclusion

We use the following elementary fact independently of perfectness.

**Lemma.** Let A be a basic finite-dimensional algebra over a field, and let
P=Ae be an indecomposable projective-injective. Then I=soc P, regarded as a
subspace of A, is a nonzero two-sided ideal. Every indecomposable A-module
not isomorphic to P is annihilated by I.

The socle of P is simple and essential, because P is indecomposable injective.
Right multiplication by an element of eAf gives a map P -> Af. If its
restriction to I is nonzero, essentiality makes the map injective. Injectivity
of P then makes it split. Since Af is indecomposable, it must be isomorphic
to P. Basicness forces f=e; in that case the map must be an automorphism.
Thus right multiplication into other projective summands, and every radical
endomorphism of P, annihilates I. The remaining right action preserves I.
This proves that I is a two-sided ideal; in fact JI=IJ=0.

If an indecomposable M satisfies IM!=0, choose x in eM on which I acts
nontrivially. The map P -> M sending e to x is nonzero on its essential simple
socle, hence injective. It splits, so M is isomorphic to P. This proves the
lemma.

It follows that A is representation-finite if and only if A/I is: their
indecomposable lists differ by at most P. In particular a minimal
representation-infinite algebra has no indecomposable projective-injective.

If all indecomposable projectives are injective, every nonprojective
indecomposable is annihilated by soc A. In particular, for a selfinjective
algebra with J^3=0, representation-infinity forces representation-infinity of
A/J^2: otherwise A/soc A is a finite-type quotient of A/J^2 and there are
only finitely many additional projectives. The earlier first-radical-layer
criterion then gives every positive length. This consequence is not a new
standalone catalog entry, since that criterion already supplies its no-gap
conclusion.

## 3. Reducing the two-simple loopless problem

Pass to a connected basic representative. The cases with fewer than two
simples, or only one direction of arrows, are radical-square-zero. Hence only
an oriented two-cycle needs attention.

As before, a nonuniserial corner gives all lengths. Likewise, if A/J^2 is
representation-infinite, the first-radical-layer theorem gives all lengths.
Assume that all corners are uniserial as endpoint bimodules and A/J^2 is
representation-finite.

The two nonzero arrow blocks are simple coefficient bimodules, with valuation
pairs among

    (1,1), (1,2), (2,1), (1,3), (3,1).

This uses separability of the coefficient algebras and the two-vertex hereditary
criterion. If one arrow is invertible on both sides, the endpoint division
algebras have equal dimensions, and the other arrow must also have valuation
(1,1). The algebra is then a Nakayama algebra: there is one incoming and one
outgoing invertible arrow at each vertex, so every nonzero radical layer of
each left and right indecomposable projective is simple. Such an artinian
serial algebra is representation-finite; its indecomposables are the uniserial
quotients of its indecomposable projectives. Apply finite-type no-gap.

We are left with division algebras D and E satisfying

    d=dim_k D > e=dim_k E,       d=p e,       p in {2,3}.

Write the arrow blocks as

    M = e_D(J/J^2)e_E,       N = e_E(J/J^2)e_D.

Then M has left D-rank one and right E-rank p, whereas N has left E-rank p
and right D-rank one. Both have k-dimension d.

Let R_D=e_DAe_D and R_E=e_EAe_E, with radicals K_D,K_E. Because every closed
path in the two-cycle has even length, the coefficient-species presentation
gives, for i=D,E,

    K_i=e_i J^2 e_i,
    K_i^2=e_i J^4 e_i,
    e_i J^3 e_i=e_i J^4 e_i.                                         (1)

These are identities of subspaces in A, even if its relations are not
homogeneous: J^m is spanned by images of paths of length at least m, and a
closed path of length at least four factors into two closed paths of length
at least two.

Consequently the first return layer

    L_i=e_i(J^2/J^3)e_i

is K_i/K_i^2. It inherits uniseriality and is semisimple as a D_i-D_i-bimodule,
so it is either zero or simple. Its common left/right D_i-rank r_i satisfies

    0<=r_i<=p,                                                       (2)

because multiplication surjects onto it from a bimodule of k-dimension
p dim_k D_i. For i=D this source is M tensor_E N; for i=E it is
N tensor_D M.

## 4. A return of rank at least two gives every length

Suppose r_i>=2 for one vertex i. In the integer cover of B=A/J^3 from Section 1,
retain the three consecutive objects

    (i,0) -> (j,1) -> (i,2),       j the other vertex.

There is only one possible intermediate vertex on a path between these
endpoints. Thus the three-object finite-support quotient has the actual
multiplication

    arrow tensor arrow -> L_i

and no extra paths killed through an alternative middle object. It is exactly
a triangular three-vertex chain of the kind analyzed in the preceding note.
The two edge valuation products are p,p, and the endpoint division algebras
are both D_i.

There are only three possibilities under (2):

1. p=2, r_i=2: the product map has zero kernel. This is an affine hereditary
   species with edge products 2,2.
2. p=3, r_i=3: again the kernel is zero. This is an indefinite hereditary
   species with edge products 3,3.
3. p=3, r_i=2: the kernel has rank one at each endpoint. The cubic-relation
   theorem from the preceding note identifies all geometric blocks with the
   explicit affine-E_6 tame-concealed algebra.

Each three-object algebra is representation-infinite and has every positive
indecomposable composition length over k. The cubic detection criterion now
gives every positive length for A itself.

The endpoint objects upstairs may push to the same simple downstairs. That
causes no length distortion: exact pushdown sends each of their simples to a
simple with the same division ring, so their multiplicities add.

## 5. Small returns force the radical cube to vanish

It remains to treat r_D,r_E<=1. We prove J^3=0 by calculating in the actual
radical layers of A. The calculation does not assume a grading on A.

In degree two the two product maps are

    mu_D: M tensor_E N -> L_D,
    mu_E: N tensor_D M -> L_E.

Each nonzero L_D or L_E is invertible over its endpoint division algebra.
If either is zero, associativity already kills both possible degree-three
products: each alternating word of length three contains both adjacent
return types. Hence J^3/J^4=0 in that case.

Suppose both are nonzero. Consider the degree-three component from E to D.
It is the image of

    L_D tensor_D M -> e_D(J^3/J^4)e_E.

If this component is nonzero, choose m' in M such that multiplication

    L_D -> e_D(J^3/J^4)e_E,       l -> l m'

is nonzero. It is left D-linear and L_D has left D-rank one, so it is
injective. Choose m_0 in M for which

    N -> L_D,       n -> mu_D(m_0,n)

is nonzero. This map is right D-linear between two right D-spaces of rank
one, so it is an isomorphism. The composite

    n -> mu_D(m_0,n)m'

therefore has k-dimensional image d. By associativity it equals

    n -> m_0 mu_E(n,m'),

which factors through the e-dimensional space L_E. This contradicts d>e.
Thus that degree-three component is zero.

For the reverse component choose n_0 such that l -> n_0 l from L_D is
nonzero; it is right D-linear and injective. Choose n' such that
m -> mu_D(m,n') from M to L_D is nonzero; it is left D-linear and an
isomorphism. The composite has image dimension d, but associativity writes it
as

    m -> mu_E(n_0,m)n',

factoring through L_E of dimension e. This is again impossible.

There are no diagonal degree-three components, by (1). Hence J^3/J^4=0.
Since J is nilpotent, J^3=J^4 implies J^3=0.

This is the load-bearing higher-layer step. It is a dimension contradiction
between two associative factorizations, not a passage from a homogeneous
calculation to an unproved deformation statement.

## 6. Small returns then force finite representation type

Now J^3=0. If L_i is nonzero, we show that P_i=Ae_i is injective.

Its socle is exactly the simple L_i at vertex i. For instance the elements
of the opposite arrow component annihilated by multiplication into L_i form
a coefficient subbimodule of that simple arrow bimodule. Since the product is
nonzero, this annihilator is zero. Any component at the top vertex outside
L_i generates the top and hence meets L_i. Thus L_i is an essential simple
socle.

The indecomposable injective I_i=D_k(e_iA) has the same component dimensions
as P_i: the two opposite arrow spaces M,N both have k-dimension d, and the
diagonal corner is unchanged on dualizing. Extend the embedding of the simple
socle into I_i to a map P_i -> I_i. Essentiality makes it injective, and equal
component dimensions make it an isomorphism. Thus P_i is projective-injective.

By Section 2, every indecomposable other than these at most two projectives
is annihilated by every nonzero L_i. Their sum is J^2, so all other
indecomposables are modules over A/J^2, which is representation-finite by
assumption. A itself is therefore representation-finite.

Combining Sections 3–6 proves the theorem: a remaining infinite algebra must
have one of the large returns in Section 4, which supplies all positive lengths.
Finite type is handled by the existing arbitrary-field theorem.

## 7. Consequences for the active goal and the remaining obstruction

The two-simple case without ordinary loops is now closed, including its
nontriangular two-cycle. This is different from the previous three-simple
triangular theorem and from the loop-finite theorem.

A hypothetical least-dimensional perfect-field counterexample must therefore:

- have no indecomposable projective-injective module;
- if it has two simples, have an ordinary-quiver loop;
- if triangular, have at least four simples, as already proved;
- have only representation-finite three-object finite-support quotients in the
  integer cover of A/J^3, in addition to a Dynkin separated species.

The separated-species test sharpens the two-simple boundary further. A triple-
valued arrow incident with any ordinary loop produces an affine three-vertex
separated path with edge products 3,1. If two opposite double-valued arrows
are present, any ordinary loop produces an affine four-vertex separated path
with edge products 2,1,2. Both give all positive lengths by the earlier
first-radical-layer theorem. Having both ordinary loops and both opposite
invertible arrows likewise produces a separated cycle, so it is already covered.

Thus a remaining two-simple counterexample has an ordinary loop and falls
into one of these coefficient patterns:

- all nonloop arrows are invertible; if both directions occur, there is exactly
  one ordinary loop;
- a single double-valued arrow occurs in one direction only, with at least
  one ordinary loop.

In particular no triple-valued arrow remains in the two-simple case, and all
genuinely valued two-cycles are now covered even if ordinary loops are added.
These are consequences of the proved separated-species criterion, not a new
classification of the remaining loop-containing relations.

Three-object detection is not a necessary condition in general. For example,
the split affine-E_6 algebra B constructed in Section 6 of the preceding note
has seven objects, arrows u_i -> c -> w_i, and relations killing the three
same-index products. It is representation-infinite with radical cube zero.
Its integer cover is a disjoint union of copies of B, using levels 0,1,2 for
sources, center, and targets. A three-object quotient with c retained has at
most a path or fork on three vertices, possibly with its one length-two path
killed; it is representation-finite. If c is removed, all source-to-target
maps factor through the removed object and vanish. Quotients using several
components are finite-type products. Thus every three-object quotient is
finite type, despite infinite type of B. This is an obstruction to a proposed
necessary detection criterion, not a no-gap counterexample.

Larger configurations must therefore be retained. Also, passing from A to
A/J^3 is not justified as a preservation of infinite representation type by
anything proved here. The parity identities (1) depend on the loopless
two-cycle: adding ordinary loops or additional vertices introduces other
products and removes this particular dimension argument.

The higher-rank valued quotient reduction for concealed algebras remains open.
So does the general torsion-free coefficient-cover construction for residual
non-loop-finite algebras. The current theorem does not replace either missing
step, and the active goal is not complete.

## Evidence and dependencies

- [Nonsplit socle gluing](2026-10-12-135607-nonsplit-socle-gluing-and-the-minimal-infinite-boundary.md),
  Sections 1–4: nonuniserial-corner case.
- [Hereditary and radical-square-zero no-gap](2026-10-12-210444-hereditary-species-and-radical-square-zero-no-gap.md),
  Sections 3–7: first-radical-layer and hereditary terminal cases.
- [Three-simple triangular algebras and cubic relations](2026-10-12-221029-three-simple-triangular-algebras-and-cubic-relations.md),
  Sections 4–6: the exact rank-two surviving cubic product is a geometric
  affine-E_6 tame-concealed form; not merely a quadratic-form computation.
- [Torsion-free covering transport](2026-10-12-152207-nonsplit-covering-transport-and-coefficient-ray-structure.md),
  Sections 1–2: exact integer-cover pushdown preserves indecomposability and
  composition length over the original field.
- Finite-type no-gap is `multiplicative-basis-conceptual-proof:48`. The ordinary
  classification of finite-dimensional Nakayama algebras handles the two
  invertible-arrow case in Section 3.

All previous constructing-agent results are reused at their recorded evidence
level, without an independent audit. The actual cubic grading, projective-
injective exclusion, return-layer construction, and associativity argument are
supplied here. No new literature theorem about nonsplit minimal-infinite
algebras is assumed.

No QPA computation, data output, manuscript edit, or independent audit was
performed.

## Canonical implications

- Record no-gap for all loopless two-simple perfect-field algebras, including
  oriented two-cycles.
- Record the three-object cubic-cover detection mechanism as a reusable
  sufficient condition, without asserting a general detection theorem.
- Strengthen the necessary counterexample form by the projective-injective
  exclusion and the ordinary-loop requirement in the two-simple case.
- Keep the full goal active and preserve the higher-rank and general covering
  obstructions.
