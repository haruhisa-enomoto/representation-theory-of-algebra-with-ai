Date: 2026-08-24T23:15:09+09:00
Agent: codex
Type: theory

# Multiplicative base form and sparse all-morphism gauge

## Scope and imported theorem

This note changes the route to characteristic-not-two standardness.  It uses
the existence of a normed multiplicative basis as an established input, but
does not use BGRS standardness, the classification of non-deep contours, or
the disjointness theorem.

The input is the following part of R. Bautista, P. Gabriel, A. V. Roiter and
L. Salmeron, *Representation-finite algebras and multiplicative bases*,
Invent. Math. 81 (1985), 217--285.  Every representation-finite algebra has a
normed multiplicative basis: the basis contains the primitive identities,
meets every power of the radical in a basis, and the product of two basis
elements is again a basis element or zero.  The precise statement is in the
introduction of the local derivative
`references/derived/text/bgrs-representation-finite-multiplicative-bases.ocr.txt`,
lines 28--70.  Section 9 gives the all-characteristic construction; in
particular Theorem 9.5 and its continuation are in
`references/derived/text/bgrs-representation-finite-multiplicative-bases-section8.ocr.txt`,
lines 1365--1480.  This is `proved/literature` only for the cited existence
claim.  The reductions below are `proved/agent`.

## The multiplicative base category

Let `A` be basic and distributive, and let `P=vec(A)`.  Choose a normed
multiplicative basis `B`.  The uniserial radical flags in each `A(x,y)` show
that `B intersect A(x,y)` contains exactly one representative `b_rho` of each
nonzero ray `rho:x -> y`: a filtered basis of a finite uniserial space has one
element in every nonzero successive radical layer.  Rescale representatives
once, if necessary, so that identities are the primitive idempotents.

Define a finite category `L` with the same objects as `P`, with one nonzero
morphism `[rho]` for every nonzero ray, and with multiplication given by the
multiplication table of `B`.  Then

```text
A is isomorphic to kL
```

by `[rho] |-> b_rho`.  Moreover `L` and `P` have the same underlying pointed
sets of morphisms.  Their products have the following exact relation.

* If the ray product `rho sigma` is nonzero, multiplicativity gives
  `[rho][sigma]=[rho sigma]` in `L`.
* If the ray product is zero, the product in `L` is either zero or a basis
  ray lying strictly deeper in the appropriate radical flag.  Indeed this is
  exactly the exceptional clause in the definition of ray composition: the
  product is declared zero when it factors through a nonunit radical element
  at the common object.

Consequently, under the common ray-indexed vector-space identification,

```text
m_L = m_P + terms of strictly positive radical depth.
```

The normed property makes this a finite multiplicative filtration.  Thus the
finite filtered conjugacy criterion applies: it is enough, layer by layer, to
remove the first nonzero defect by a filtration-lowering one-cochain.  Unlike
an arrow-presentation argument, the allowed unitriangular change of basis may
correct every basis morphism independently.  No algebra homomorphism condition
is imposed on that linear change before conjugating the multiplication.

## First-layer equation

Use left-to-right notation: if `u:x -> y` and `v:y -> z`, write their product
as `uv:x -> z`.  Fix a first nonzero depth and one output ray
`omega:x -> z` in that depth.  Write `c(u,v)` for the coefficient of `omega`
in the current multiplication defect.  For a lowering one-cochain `h`, the
coefficient of `omega` in the Hochschild--Mitchell coboundary is

```text
(dh)(u,v) = h(u)v + u h(v) - h(uv).
```

The last term is absent when `uv=0` in `P`.  Products that fall beyond the
fixed depth do not enter this layer.  Associativity of the current
multiplication says `dc=0` at the first nonzero depth, while solving
`c=dh` removes the layer.

An elementary correction column is a specified coefficient

```text
h(s) = s',
```

where `s'` is a strictly deeper ray parallel to `s`.  At fixed output
`omega`, this column has three possible kinds of incidence:

```text
right outer incidence:   s' v = omega,
left outer incidence:    u s' = omega,
output incidence:        uv=s and s'=omega.
```

The signs are respectively `+1,+1,-1` with the displayed convention.

## Cancellation sparsity

For a fixed elementary correction `h(s)=s'`, there is at most one right outer
incidence and at most one left outer incidence.

Indeed, if `s'v_1=s'v_2=omega` is nonzero, cancellation for rays gives
`v_1=v_2`.  Dually, `u_1s'=u_2s'=omega` implies `u_1=u_2`.  Hence every
non-output correction column occurs in at most two rows, once on each side.

The only columns of unbounded valency are output columns `h(s)=omega`.  Such a
column occurs with coefficient `-1` in every row `(u,v)` for which `uv=s`.
For one fixed output projection, after passing from arrow corrections to
all-morphism gauge, the correction matrix consists of:

* outer links or half-edges of valency at most two; and
* output stars joining all factorizations of one ray.

This is an exact sparsity theorem, not yet a surjectivity theorem.  The same
coefficient `h(s)=s'` occurs in other output projections after multiplication
by other contexts, so the projected matrices cannot be solved independently;
see the later fixed-output coupling correction.

## The remaining splitter-cycle problem

Consider a left-kernel weighting of the rows.  An outer link identifies two
row weights up to sign, while an outer half-edge kills one weight.  An output
star imposes that the signed sum of the weights on all factorizations of its
ray is zero.  A row incident with outer corrections on both sides can split
transport; geometrically it is precisely an opposing left/right cyclicity
switch.  The chord-or-thin transit lemma says that a chordless wide switch
would cleave an oriented `tilde D_4` or a seven-vertex double fork, so every
surviving splitter is thin on at least one side.

What is not proved here is the global assembly statement.  It must show that
a minimal dependency built from output stars and thin splitters either has a
unit factorization chord, cleaves a representation-infinite fork, or closes as
a single power fold.  The nonbranching closed folds should yield the signed
`+/-1` cycles and order-`q` bicycle blocks already analyzed.  Associativity
must also be used to kill the one scalar compatibility condition on a balanced
cycle.  Until that splitter-cycle lemma is proved, this note does not establish
standardness.

## Canonical implications

The preferred proof route now begins with the established all-characteristic
normed multiplicative-basis theorem and proves standardness by filtered
conjugacy.  The all-morphism sparsity statement is an exact resolution of the
arrow-context system, but shared cochain coefficients still couple its output
projections.  Eliminating output columns recovers the preferred-factorization
Fox matrix.  Hence the coupled transport problem remains; the signed-incidence
and bicycle calculations remain the expected terminal linear algebra.
