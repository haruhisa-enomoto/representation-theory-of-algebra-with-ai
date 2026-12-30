# Markov-fiber criterion and the first exact bound-algebra census

Date: 2026-08-11T11:40:09+09:00
Agent: codex
Type: proof and certified computation
Campaign: grothendieck-monoid-cancellation

## Setup

Let `A` be a representation-finite finite-dimensional algebra and let `F` be a
torsion-free class in `mod A`.  Give `F` the induced exact structure.  Since
ambient composition length strictly decreases along every proper admissible
subobject, `F` is a length exact category.  Write

`S_1, ..., S_r`

for its relative simple objects and let `d_i` be their ambient dimension
vectors.  Let

`D : N^r -> N^n,  u |-> sum_i u_i d_i`.

For `u in N^r`, write `S^u := direct_sum_i S_i^(u_i)`.

## The Markov-fiber criterion

Choose a Markov basis `B` for the nonnegative fibers of `D`.  Thus each element
of `B` is an integer-kernel vector `b=b^+-b^-`, and the pairs
`(b^+,b^-)` generate the kernel congruence of `D` on `N^r`.

Then the following are equivalent:

1. `M(F)` is cancellative.
2. The ambient dimension-vector map identifies `M(F)` with `D(N^r)`.
3. `[S^(b^+)]=[S^(b^-)]` in `M(F)` for every `b in B`.

### Proof

Because `F` is a length exact category, its relative simples generate its
Grothendieck monoid.  Hence there is a surjection

`p : N^r -> M(F),  u |-> [S^u]`.

Every conflation preserves ambient dimension, so `ker(p)` is contained in the
kernel congruence of `D`.

If (3) holds, `ker(p)` contains every Markov generator and therefore contains
the full kernel congruence of `D`.  The two congruences are equal, which gives
`M(F) ~= D(N^r)` and proves (2), hence (1).

Conversely, every torsion-free class in representation-finite type is
functorially finite.  After factoring out its annihilator, it is an
Ext-perpendicular category for a cotilting module of finite injective dimension.
The natural map from its Grothendieck group to the ambient dimension-vector
group is injective (indeed an isomorphism onto the supported coordinates), as
in Enomoto's perpendicular realization.  If `M(F)` is cancellative, it embeds
in its Grothendieck group.  Therefore equal ambient dimension vectors give
equal elements of `M(F)`, in particular for every Markov pair.  This proves
(1) implies (3).

The same statement applies to torsion classes after the standard duality
between `mod A` and `mod A^op`.

Status: `proved/agent`.

## Finite equality test in one dimension fiber

Fix an ambient dimension vector `d`.  Form a graph `G_d(F)` as follows.

- Its vertices are the isomorphism classes of all objects of `F` of dimension
  `d`.
- For every conflation `0 -> X -> Y -> Z -> 0` in `F`, and every direct-sum
  context needed to keep total dimension `d`, join `Y` to `X direct_sum Z`.

Two vertices have the same class in `M(F)` if and only if they lie in the same
connected component.  One implication is immediate from the defining
relations.  Conversely, every use of a defining monoid relation in a context
is itself the direct sum of a conflation with a split conflation, hence is an
edge of this graph.

Representation-finiteness makes every fixed-dimension fiber finite: enumerate
all Krull--Schmidt multiplicity vectors of dimension `d`, and then all
submodules of each representative.  Consequently, the Markov criterion is a
finite complete decision procedure for each fixed representation-finite
algebra and torsion-free class.  A connected Markov fiber has a short exact-path
certificate.  A disconnected Markov fiber is a complete noncancellation
certificate, using the injectivity of the ambient map on `K_0(F)` above.

Status: `proved/agent`.

## Certified GF(2) census

The durable program applies the criterion to a closed battery of 36 named
representation-finite algebras over `GF(2)`.  It checks both `A` and `A^op` for
the non-Brauer cases and one side for seven mirror-self-opposite Brauer tree
presentations.  Thus torsion classes and torsion-free classes are both covered.

Exact totals:

- 65 algebra sides;
- 8,652 torsion-free-class/side pairs;
- 1,822 pairs with a nonempty Markov basis;
- 2,664 Markov moves;
- 4,282 exact-path steps;
- largest checked fiber: 9 object isomorphism classes;
- longest exact path: 4 steps.

Every Markov move is connected.  Hence every torsion or torsion-free class in
the recorded battery has cancellative Grothendieck monoid.  The battery includes
the representation-finite algebra underlying the paper's finite
noncancellative extension-closed example, the nonstandard RFS algebra
`Lambda(2)`, two cluster-tilted `A5` algebras, seven Brauer tree algebras,
commutative-square/grid relation algebras, cyclic and loop examples, and all 23
shared FL1 presentations.

The independent verifier successfully rebuilt all 65 sides, recomputed all
torsion-free classes and Markov bases, and checked all recorded exact sequences.

Status: `verified-computationally` over exactly the recorded `GF(2)` battery.

Evidence:

- `experiments/grothendieck-monoid-cancellation/markov_fiber_census.py`
- `data/grothendieck-monoid-cancellation/markov_fiber_census_f2.json`
- `results/grothendieck-monoid-cancellation/markov_fiber_census_f2.md`

## Limit of the result

The Markov criterion is general in representation-finite type, but the census
is only a finite family over `GF(2)`.  Its uniformly positive outcome is not a
universal proof.  The remaining problem is to prove that Markov moves are
always realized in torsion(-free) classes, or to find a representation-finite
bound algebra with a disconnected Markov fiber.

## Canonical implications

1. The vague finite-presentation route is replaced by a complete and checkable
   Markov-basis criterion.
2. The first certified bound-algebra search boundary is positive on 36 algebras
   and both torsion sides.
3. The universal representation-finite question remains open; the next search
   should target algebra families structurally outside this battery rather than
   increasing an arbitrary object-length bound.
