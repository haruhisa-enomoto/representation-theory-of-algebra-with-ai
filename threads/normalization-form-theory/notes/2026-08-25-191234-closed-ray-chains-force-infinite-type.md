# Closed ray chains force infinite representation type

Date: 2026-08-25T19:12:34+09:00
Agent: codex
Status: proved/agent (Lean checked)

## The exact result admitted here

Let `k` be an algebraically closed infinite field, let `A` be a
finite-dimensional `k`-algebra, and choose a complete split-basic family of
primitive idempotents `S`. If `A` is representation-finite, then its concrete
primitive-projective ray category has no infinite alternating ray chain.

Here one alternating step from a nonzero ray `ρᵢ` to a nonzero ray `ρᵢ₊₁`
means that there is a nonzero ray `σᵢ` such that `ρᵢ` and `σᵢ` are
incomparable under target factorization, while `σᵢ` and `ρᵢ₊₁` are
incomparable under source factorization. Thus an infinite chain is a zigzag

`ρ₀, σ₀, ρ₁, σ₁, ρ₂, …`

with the two indicated incomparabilities at every step. A closed chain is a
finite such zigzag of at least three steps whose first and last `ρ` states,
including source, target, and ray, agree.

The public Lean endpoint is

```text
CartanDeterminant.SplitBasicIdempotents.RayCategory.
  hasNoInfiniteRayChain_of_isRepresentationFinite
```

in

```text
formalization/cartan_determinant/CartanDeterminant/
  RepresentationTheory/ClosedRayChain/ConcreteRetraction.lean:75-94.
```

The current declaration gives the carriers of `k` and `A` the same Lean
universe. This is an interface restriction of the concrete supplement
producer, not a mathematical restriction on the theorem used in the bounded
algebra campaign.

## Why this is not a forbidden BGRS black box

The formal development does not assume the BGRS conclusion that a closed
chain forces infinite type. It reconstructs the argument. Its load-bearing
steps are as follows.

1. A closed chain gives an alternating finite zigzag source. Stable
   representatives of its rays define a faithful linear functor from that
   source to the primitive-projective category.
2. Local radical-power filtrations and the two ray incomparabilities separate
   each chosen landing vector from the neighboring composition ranges. Exact
   finite-dimensional linear algebra chooses sparse supplements and assembles
   a two-variable retraction of the Hom bifunctor.
3. The retraction splits the unit after extending a source representation by
   the balanced coend. Hence every member of an explicit thin family over the
   zigzag is a retract of the restriction of a genuine finite-dimensional
   `A`-module.
4. The zigzag family has infinitely many pairwise nonisomorphic
   indecomposables with local endomorphism rings. Projective realization,
   finite Krull–Schmidt decomposition, and finite retract spectra therefore
   extract infinitely many pairwise nonisomorphic finite-dimensional
   indecomposable `A`-modules.
5. This contradicts representation-finiteness. Since the ray category has
   finitely many ray states, any infinite alternating chain repeats a state;
   choosing a repetition with gap at least three produces a closed chain.

The concrete closed-chain contradiction is

```text
CartanDeterminant.ClosedZigzagTransfer.
  not_isRepresentationFinite_of_concreteRayClosedChain
```

at `ConcreteRetraction.lean:47-61`. The coend consumer before insertion of the
concrete retraction is

```text
CartanDeterminant.ClosedZigzagCrossUniverse.
  not_isRepresentationFinite_of_rayClosedChain
```

and the same-universe precursor is documented in
`ClosedRayChain/Assembly.lean:273-306`.

The construction occupies the tracked
`formalization/cartan_determinant/CartanDeterminant/RepresentationTheory/ClosedRayChain/`
directory. The names retain “BGRS” where they encode the conventional ray
definitions; that naming does not hide a postulated structure theorem.

## Fresh verification

At repository commit
`9544271435b579ea6952aed1a361964541078129`, with Lake 5.0.0 and Lean
4.32.0, the command

```text
lake build \
  CartanDeterminant.RepresentationTheory.ClosedRayChain.ConcreteRetraction \
  CartanDeterminant.AxiomAudit
```

completed successfully with 3,567 jobs. A separate three-line audit importing
`ConcreteRetraction` and applying `#print axioms` to the concrete
Hom-bifunctor retraction, the closed-chain contradiction, and the public
no-infinite-chain theorem reported exactly

```text
[propext, Classical.choice, Quot.sound]
```

for each declaration. A source scan of the closed-chain directory found no
`sorry`, `admit`, project axiom, or unsafe declaration; matches of the word
“axiom” occurred only in explanatory comments.

## Campaign consequence and remaining bridge

For ordinary port monodromy, it is no longer necessary to synchronize every
port occurrence into one Jans ideal-cover layer. It is enough to prove the
intrinsic bridge

`support-minimal nonfolded port circuit ⇒ closed alternating ray chain`.

The theorem in this note then excludes that circuit directly. The folded
alternative is not excluded: it is precisely where a ray state or input is
identified before a genuine closed chain is obtained, and it remains the
candidate order-two bicycle mechanism.

This note does not prove that port-circuit bridge, recognize the bicycle
cross-relations, or solve global normalization.

## Canonical implications

- Representation-finiteness now excludes closed and infinite alternating ray
  chains by an internally reconstructed, machine-checked proof.
- Jans's ideal-layer theorem remains useful for valency and double-branching
  obstructions, but its unresolved ideal-layer synchronization is no longer
  required for the ordinary port-circuit route.
- The next nonfolded target is the direct port-circuit-to-ray-chain bridge;
  the folded target remains recognition of the exact bicycle quotient.
