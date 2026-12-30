Date: 2026-07-15T12:00:54+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: marked-boundary-relay, wall-Hall-matching

# The Nakayama wall matching is canonically reachable, and the boundary relay has a handed inverse

## Outcome

The abstract projective-to-injective Hall theorem can be sharpened at actual
module-category scope.  The genuine Nakayama bijection itself is always a
directed-reachability perfect matching.  Thus no Hall choice is needed once
the algebra, rather than only its marked translation quiver, is retained.

There is also a handedness qualification for the second-step relay in
`2026-07-15-115739-codex-nakayama-second-step-boundary-relay.md`.  The forward
coordinate operation is

```text
rho_Q=tau_Q circ hat_tau_Q,                                 (0.1)
```

on the three certified residual edges.  Its inverse is

```text
rho_Q^(-1)=hat_tau_Q^(-1) circ tau_Q^(-1)
           =hat_tau_(Q^op) circ tau_(Q^op),                 (0.2)
```

with the order reversed.  One must not apply the same handed composition in
both directions.  On lollipop this inverse is precisely the dual
projective-top boundary passage `4->2->0`.

## 1. Canonical Nakayama reachability

### Theorem 1.1

Let `A` be a basic representation-finite finite-dimensional algebra over a
field, and let `Gamma_A` be its AR quiver.  For every indecomposable projective
right module `P`, there is a directed path in `Gamma_A` from `P` to `nu P`,
where a length-zero path is allowed.  Consequently

```text
nu : {projective vertices} -> {injective vertices}          (1.1)
```

is a canonical perfect matching inside the wall reachability graph.

### Proof

Write `P=eA` for a primitive idempotent `e`.  The Nakayama functor gives

```text
nu P = D Hom_A(eA,A) = D(Ae).                              (1.2)
```

Evaluation at `e` gives

```text
Hom_A(eA,D(Ae)) = D(Ae)e = D(eAe) != 0.                   (1.3)
```

The last space is nonzero because it contains the dual of the identity
element `e` of `eAe`.

If `P` is isomorphic to `nu P`, use the length-zero path.  Otherwise every
map `P->nu P` is radical.  Since `A` is representation-finite, the radical
ideal of `add(ind A)` is nilpotent.  Choose a nonzero map and its last nonzero
radical layer.  The associated graded radical is generated in degree one by

```text
rad(X,Y)/rad^2(X,Y),                                       (1.4)
```

whose nonzero indecomposable-to-indecomposable classes are represented by
irreducible maps.  A nonzero summand in the chosen graded factor therefore
supplies a composable string of irreducible maps from `P` to `nu P`.  Their
vertices form a directed path in `Gamma_A`.  Finally, Nakayama is an
equivalence from projectives to injectives, so (1.1) is bijective.  QED.

This theorem is field-independent at the stated finite-dimensional basic
scope.  It does not say that the path is unique or that its composite is
nonzero; reachability only asks for the arrows.

### Relation to the abstract Hall theorem

The wall reachability Hall theorem remains useful for exact translation
quivers with no algebra or Nakayama functor attached.  Theorem 1.1 adds
strictly module-theoretic information: it singles out one of those perfect
matchings canonically.

The exact controls illustrate the distinction.  The reachability graphs have
respectively `2,2,6` perfect matchings for two-cycle Nakayama, lollipop, and
loop-two-exits.  Shortest distance selects `nu` only in the first; lollipop's
two and the loop's six matchings tie, and all strict top/socle defects are
one.  Nevertheless Theorem 1.1 selects the stored genuine Nakayama maps

```text
nak2c3:          0->0, 1->1,
lollipop_dual:   0->2, 1->3,
loop_two_exits:  0->3, 1->4, 2->5.                         (1.5)
```

This does not turn an accidental TQ anti-isomorphism into canonical data.
The maps (1.5) come from the Nakayama functor.

## 2. The inverse relay is dual-handed

Assume `hat_tau_Q` is a total bijection and a residual source edge differs in
coordinate `x`.  The forward relay coordinate is

```text
r=tau_Q(hat_tau_Q(x)).                                     (2.1)
```

Whenever both displayed operations are invertible on this coordinate,

```text
x=hat_tau_Q^(-1)(tau_Q^(-1)(r)),                           (2.2)
```

which proves (0.2).  For reversal,
`tau_(Q^op)=tau_Q^(-1)` on the appropriate partial domain and the genuine
opposite Nakayama completion is `hat_tau_(Q^op)=hat_tau_Q^(-1)`.

On the lollipop edge, forward transport is

```text
x=0 -> hat_tau_Q(0)=2 -> tau_Q(2)=4=r.                     (2.3)
```

Here `2->4` is the unique injective-socle boundary arrow.  On the reverse
quiver, the inverse is

```text
r=4 -> tau_(Q^op)(4)=2 -> hat_tau_(Q^op)(2)=0=x.           (2.4)
```

The first arrow is the unique projective-top boundary entrance and the second
is the opposite Nakayama wall passage.  Thus the strict socle and top
identities control opposite ends of the same strip.  Formula (2.4), not a
second application of `tau_(Q^op) circ hat_tau_(Q^op)`, is the inverse chain
map.

For `nak2c3`, (2.1)--(2.2) run around the internal tau two-cycles and give the
same two certified residual intervals.  The loop control has empty residue,
so no inverse relay coordinate is required there.

## 3. Exact remaining gap

Theorem 1.1 removes wall-pairing choice from actual module categories, but it
does not prove terminal transport.  A directed path from `P` to `nu P` need
not control factor-ladder death or packet signs.  More importantly, an
injective boundary can have several summands in `I/soc I`; the lollipop's
unique strip is the unary case.  The next theorem must replace (2.1) by a
linear, multiplicity-aware boundary operator and prove that its noncritical
summands cancel before applying the dual-handed inverse.

## Status

- `proved/agent`: Theorem 1.1 and the handed inverse formula (0.2).
- `verified-computationally`: the three control matching counts, distance
  ties, boundary defects, and maps (1.5), through the paired artifact cited in
  the parent note.
- `open`: multiplicity-aware branching boundary relay, compatible terminal
  Morse contraction, arbitrary cyclic wall-charge reversal, weak OP, and OP.

## Proposed ledger changes

1. Strengthen row 70's wall Hall package at actual module-category scope:
   the canonical Nakayama bijection `P->nu P` itself lies in the reachability
   graph, because `Hom(P,nu P)` is nonzero and radical nilpotence produces an
   oriented AR path.
2. Qualify the second-step relay as handed.  Its inverse is
   `hat_tau^(-1) circ tau^(-1)`, not the same ordered composition on the
   reverse shore; lollipop realizes the socle/top dual boundary strip exactly.
3. Keep the universal signed packet transport open at the branching,
   multiplicity-aware boundary operator and same-shore contraction gates.
