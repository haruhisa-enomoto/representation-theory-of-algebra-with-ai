# Terminal flagged lifts are zero/collision matroid problems

Date: 2026-08-25T13:33:44+09:00
Agent: codex

## Purpose

Claim 10 reduces the annihilator-aware lift to a finite radical filtration.
At the last nonzero layer the categorical radical acts trivially. This note
solves the resulting basis-lifting problem exactly.

The scalar `0/1` functional of Proposition 51 has a vector-valued analogue.
There are only two obstructions:

1. two action columns with the same nonzero quotient output may have different
   correction vectors;
2. the distinct nonzero corrections on quotient-zero columns may satisfy a
   linear dependence.

The second obstruction is a representable-matroid circuit. This formulation
replaces an unspecified terminal case analysis by one exact finite linear
object.

## Radical-trivial flagged modules

Let `𝒞` be a finite Hom-finite Krull–Schmidt `k`-category and let

`0→L→M→^π Q→0`                                      `(59.1)`

be a short exact sequence of finite-dimensional `𝒞`-modules. Assume

`rad 𝒞 · L=0`.                                      `(59.2)`

Fix bases `𝔔_x` of the spaces `Q(x)` and bases `𝔅(x,y)` of the radical
morphism spaces such that

`Q(b)q∈𝔔_y∪{0}`

for every `b∈𝔅(x,y)` and `q∈𝔔_x`. No compatibility of the morphism bases
with category composition is assumed in this local criterion.

Choose arbitrary lifts `q̃∈M(x)` of the vectors `q∈𝔔_x`. For a radical basis
morphism `b:x→y`, define its correction as follows.

- If `Q(b)q=q′≠0`, put

  `δ(b,q)=M(b)q̃-q̃′∈L(y)`.

- If `Q(b)q=0`, put

  `z(b,q)=M(b)q̃∈L(y)`.

Changing the lift of an input `q` does not change either correction, because
`bL(x)=0`. Changing the lift of an output `q′` subtracts one common vector
from all `δ(b,q)` with output `q′`. Consequently:

- every difference `δ(b,q)-δ(d,r)` for two columns with the same nonzero
  output is lift-independent;
- every zero-column vector `z(b,q)` is lift-independent.

Call the first differences **collision vectors**. For each object `y`, let
`Z_y` be the set of distinct nonzero vectors among all `z(b,q)∈L(y)`.

## Exact vector-valued criterion

Call a basis of `(M,L)` **flag-monomial** if it is the union of a basis of
each `L(x)` and lifts of the basis `𝔔_x`, and every radical morphism-basis
element sends every resulting module basis vector to zero or to another
module basis vector.

### Proposition 59 — Terminal zero/collision criterion

A flag-monomial basis exists if and only if:

1. every collision vector is zero;
2. for every object `y`, the set `Z_y` is linearly independent.

If bases of the `L(y)` are prescribed in advance, condition 2 is replaced by
the requirement that every zero-column correction is zero or one of those
prescribed basis vectors.

#### Proof

Suppose first that a flag-monomial basis has been chosen. Two columns with
the same nonzero quotient output must both land on the unique lifted basis
vector over that output, so their collision vector is zero. Every nonzero
zero-column correction must itself be a basis vector of `L(y)`. Distinct such
vectors form a subset of that basis and are therefore linearly independent.

Conversely, assume conditions 1 and 2. For each nonzero quotient basis vector
`q′`, all columns having output `q′` have one common correction `δ_{q′}`.
Replace its chosen lift by

`q̃′+δ_{q′}`.

This clears all corrections on nonzero-output columns. The changes do not
alter outgoing columns because radical morphisms annihilate `L`.

For each `y`, extend the linearly independent set `Z_y` to a basis of
`L(y)`. Every quotient-zero column now lands on zero or on one member of this
basis. Radical morphisms kill all basis vectors in `L`, and identities act
tautologically. The union of the `L`-bases and the cleared quotient lifts is
therefore flag-monomial. The prescribed-basis variant is the same argument
without the basis-extension step. ∎

### Optional partial-injection refinement

If one requires the stronger Roiter–Sergeichuk condition that each basis
morphism act injectively on its nonzero basis support, add the following
condition:

3. for each fixed `b`, two distinct quotient basis vectors on which `Q(b)`
   vanishes never have the same nonzero correction `z(b,q)`.

The nonzero quotient outputs are already distinct when the quotient action
basis is partial-injective, and complement outputs cannot coincide with
vectors in `L`. Thus condition 3 is both necessary and sufficient for the
stronger property. The normalization campaign itself needs only the
flag-monomial form of Proposition 59.

## The obstruction is a matroid circuit

If condition 2 fails, choose an inclusion-minimal dependent subset

`{v₁,…,v_r}⊂Z_y`.

It is a circuit in the linear matroid represented by the terminal correction
vectors. All proper subsets are independent, and the dependence is unique up
to a scalar. Thus a failed terminal lift always has a finite certificate of
one of two forms:

- a nonzero collision vector;
- a represented matroid circuit among quotient-zero corrections.

This is exact but not yet a bounded classification: the circuit size can be
as large as `dim L(y)+1`. A computational exhaustion becomes a proof only
after the constrained-space structure supplies a uniform bound or a direct
band construction from an arbitrary circuit.

## Finite ideal lattices force one-dimensional endpoint layers

The vector-valued obstruction collapses to the scalar one in the original
representation-finite algebra.

### Proposition 60 — Endpoint dimension-one lemma

Let `A` be a basic finite-dimensional algebra over an infinite field and
assume that its two-sided ideal lattice is finite. If a two-sided ideal `J`
satisfies

`rad A·J=0=J·rad A`,

then

`dim_k e_yJe_x≤1`

for every pair of primitive idempotents `e_x,e_y`.

#### Proof

Fix an endpoint component `V=e_yJe_x`. Every vector subspace `U⊂V` is a
two-sided ideal of `A`: the radical kills it on both sides, the two supporting
primitive identities act as identities, and all other primitive identities
act as zero. If `dim V≥2`, its infinitely many one-dimensional subspaces give
infinitely many two-sided ideals, a contradiction. ∎

For a representation-finite algebra over an algebraically closed field, claim
1 supplies the finite ideal lattice. Hence every terminal socle layer has at
most one dimension at each endpoint. At a fixed endpoint, condition 2 of
Proposition 59 then says exactly that all nonzero zero-column corrections are
the same vector. After choosing its generator, this is the scalar `0/1`
condition of Proposition 51; allowing compatible scalar rescaling gives the
holonomy criterion of Proposition 52.

## Application and scope guard

Apply Proposition 59 to the last nonzero layer in the annihilator filtration
of claim 10. It gives a complete terminal lifting criterion and a finite
certificate for failure. However, that filtration lives in the aggregate
`mod B`, equivalently in the Auslander algebra of `B`. The Auslander algebra
need not itself be representation-finite, so Proposition 60 cannot be applied
silently to force its terminal endpoint spaces to be one-dimensional.

The missing representation-theoretic input must therefore come from the
**finitely constrained pair** attached to the original minimal ideal, not
from finite spacing of the faithful quotient alone. Concretely, the next
theorem must show that a nonzero collision vector or a terminal matroid
circuit produces one of:

1. an infinite family of spaces avoiding the old extension subfunctor;
2. a reducible circuit which can be removed at a shallower radical layer; or
3. the isolated order-two loop-square fold.

Only the first and third alternatives should survive after choosing a
support-minimal obstruction; representation-finiteness excludes the first.
This is now the exact finite/band statement required before upward lifting
through the radical filtration.

## Canonical implications

- The terminal flagged basis problem is completely solved by collision
  vanishing and independence of distinct zero corrections.
- Every failure has a finite linear certificate: one collision vector or one
  represented-matroid circuit.
- In a finite-ideal-lattice algebra, radical-trivial endpoint layers are
  automatically one-dimensional, recovering the scalar `0/1` criterion.
- For the `mod B` annihilator filtration, a new constrained-space argument is
  genuinely necessary; finite spacing of `K_ξ` alone cannot justify the
  dimension-one conclusion.
