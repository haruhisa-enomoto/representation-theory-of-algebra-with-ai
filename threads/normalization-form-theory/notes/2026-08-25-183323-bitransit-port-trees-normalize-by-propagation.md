# Bitransit port trees normalize by propagation

Date: 2026-08-25T18:33:23+09:00

Agent: codex

## Purpose

Claim 24 separates exponent-one transport from ramified folds.  This note
closes the exponent-one problem on an acyclic carrier.  A bitransit morphism
canonically identifies its two effective endpoint corner rings.  Unit
constraints on a tree therefore solve uniquely after one root value is
chosen.

No representation-theoretic classification enters.  The only possible
compatibility conditions for ordinary transport are competing anchors or
monodromy around a closed walk.

## Canonical unit transport

Let `b:x→y` be bitransit and use the endpoint notation of claim 24.  Put

```text
R_b={r∈E_x:br=0},       L_b={a∈E_y:ab=0}.          (121.1)
```

### Proposition 121 (bitransit quotient-ring isomorphism)

There is a canonical algebra isomorphism

```text
τ_b:E_x/R_b → E_y/L_b                               (121.2)
```

characterized by

```text
br=τ_b(r)b.                                         (121.3)
```

It identifies the quotient unit groups, and every quotient unit lifts to a
unit in the corresponding primitive corner.

#### Proof

Claim 24 constructs the homomorphism `(121.2)` before dividing its source by
the right annihilator.  Bitransitivity makes it surjective, and its kernel is
exactly `R_b`; hence it is an isomorphism.  Both annihilators are proper ideals
of local rings and lie in their radicals.  An element is a unit exactly when
its residue modulo such an ideal is a unit, which proves both unit assertions.
∎

## Tree propagation

Let `T` be a finite tree.  Attach a group `G_v` to every vertex.  For an
oriented edge `e:v→w`, let `φ_e:G_v→G_w` be an isomorphism and choose a
constant `a_e∈G_w`.  Consider the affine transport equations

```text
g_w=a_e φ_e(g_v).                                   (122.1)
```

### Proposition 122 (tree transport has no obstruction)

After prescribing `g_r` at one root vertex, `(122.1)` has a unique solution
on all vertices of `T`.  Without a prescribed root, its solutions are in
bijection with `G_r`.  Thus a tree of bitransit port-unit constraints is
always simultaneously solvable.

#### Proof

Orient the tree away from the root.  Every nonroot vertex has one incoming
edge, whose equation uniquely defines its value from the already defined
value at its predecessor.  Induction on distance from the root gives the
unique solution.  The argument does not require commutativity.  ∎

### Corollary 123 (first ordinary obstruction)

In a connected exponent-one port component, choose the quotient unit groups
and transport isomorphisms from Proposition 121.  Acyclic components
normalize by Proposition 122.  Adding a second prescribed anchor tests one
propagated equality; adding one edge to a spanning tree tests the affine
monodromy around its fundamental cycle.  These generate all ordinary
compatibility conditions.

#### Proof

Propagate from a root along a spanning tree.  Every omitted anchor is one
equation on the propagated root value, and every chord compares its endpoint
value with the value obtained around one closed walk.  No other equations
remain.  ∎

## Campaign consequence

After the path-fibre and port reductions, a large acyclic transport diagram
does not require a normal-form case analysis.  Contract its ramification-one
tree directly.  The live alternatives are now:

1. a zero-product boundary anchor;
2. ordinary monodromy around a closed bitransit walk; or
3. a local ramified/tied fold.

The third alternative is the bicycle-recognition problem.  The second is the
gain/scalar-holonomy problem and must still be shown either trivial or
representation-infinite; the tree lemma alone says nothing about its cycle
monodromy.

## Canonical implications

- Admit exact simultaneous normalization on every acyclic exponent-one port
  component.
- Reduce ordinary compatibility to anchors and fundamental-cycle monodromy.
- Keep scalar monodromy and ramified folded return as separate unresolved
  mechanisms.
