# Elementary separated-quiver obstructions

Date: 2026-08-27T00:20:21+09:00
Agent: codex
Status: proved/agent

## Result

Let `B` be a basic finite-dimensional algebra over an algebraically closed
field with `rad²B=0`.  Form its separated quiver: for every vertex `v` take a
top copy `v⁺` and a socle copy `v⁻`, and replace an arrow `a:v→w` by

```text
aˢ:v⁺→w⁻.
```

If the underlying separated graph contains either

1. an undirected cycle, or
2. a vertex incident with four distinct edges,

then `B` is representation-infinite.  In both cases an explicit
one-parameter family is given below.  Consequently the separated graph of
the radical-square-zero quotient of a representation-finite algebra is a
forest of maximum degree at most three.

This replaces the two most frequent appeals to “the affine separated graph”
by direct modules.  No Dynkin classification or general theorem about Tits
forms is used.

## 1. Top--socle realization

Let `V` be a representation of the separated quiver.  Define a `B`-module
`E(V)` by

```text
E(V)(v)=V(v⁺)⊕V(v⁻),
```

where an arrow `a:v→w` acts as `V(aˢ)` from `V(v⁺)` to `V(w⁻)` and kills
`V(v⁻)`.  All products of two arrows act as zero, so this is a `B`-module.

For the families below, every chosen plus-space has zero common kernel under
its outgoing maps and every chosen minus-space is spanned by incoming images.
Therefore

```text
top E(V)=⊕_v V(v⁺),          rad E(V)=soc E(V)=⊕_v V(v⁻).   (1.1)
```

Every module homomorphism preserves `(1.1)` and induces an endomorphism of
the separated representation `V`.  The kernel of

```text
End_B(E(V))→End(V)                                            (1.2)
```

consists of maps from the top to the socle which kill the socle; its square
is zero.  Hence `End(V)=k` implies that `End_B(E(V))` is local and `E(V)` is
indecomposable.  Moreover, an isomorphism `E(V)≅E(W)` induces an isomorphism
`V≅W`.

## 2. A cycle gives a monodromy parameter

Choose a chordless cycle in the separated graph.  It is even because the
graph is bipartite.  Give every vertex on it the one-dimensional space `k`,
put zero at all other separated vertices, and make every selected edge map
nonzero.  After rescaling vertex bases, all edge maps but one can be made
equal to `1`; write the remaining map as `q∈k×`.  Call the resulting
representation `V_q`.

An endomorphism assigns a scalar to every one-dimensional vertex space.
Every nonzero edge forces its endpoint scalars to agree, and connectedness of
the cycle gives

```text
End(V_q)=k.                                                (2.1)
```

For an isomorphism, vertex rescalings cancel around the cycle.  The alternating
product of edge scalars around the bipartite cycle is therefore invariant, and
for the chosen normal form it is `q`.  Thus

```text
V_q≅V_q'       ⇔       q=q'.                              (2.2)
```

Equations `(1.2)`, `(2.1)`, and `(2.2)` give infinitely many pairwise
nonisomorphic indecomposable `B`-modules.

The two-loop, two-cross-arrow family in Claim 2 is the four-cycle instance of
this construction.

## 3. Four incident edges give a cross-ratio parameter

If two arrows have the same separated source and target, put `k` at those two
vertices and use the arrow maps `(1,q)`, with all other spaces and arrows zero.
The same vertex-rescaling calculation as in Section 2 gives pairwise
nonisomorphic Schur representations indexed by `q∈k`; their top--socle
realizations already prove infinite type.  We may therefore assume that the
four incident edges have distinct neighbours.

Choose four such edges at one separated vertex.  Suppose first that their common
vertex is a plus-vertex.  Put `k²` there and `k` at the four minus-neighbours.
Choose the four maps `k²→k` to have kernels

```text
⟨e₁⟩,       ⟨e₂⟩,       ⟨e₁+e₂⟩,       ⟨e₁+q e₂⟩,        (3.1)
```

where `q∈k∖{0,1}`.  Put zero at all other separated vertices and on all
other arrows.  Denote this representation by `W_q`.

An endomorphism of the central `k²` must preserve the four labelled lines in
`(3.1)`.  Preserving the first three already forces it to be scalar, and the
edge equations force the same scalar on the four leaves.  Hence

```text
End(W_q)=k.                                                (3.2)
```

An isomorphism between two such labelled configurations induces a projective
linear transformation fixing the first three lines, hence the identity.  It
must therefore carry the fourth line to itself, which says

```text
W_q≅W_q'       ⇔       q=q'.                              (3.3)
```

If the common vertex is a minus-vertex, use four injections `k→k²` with the
four image lines `(3.1)`; the same proof applies.  The common kernel condition
and incoming spanning condition in `(1.1)` hold because the first two lines
are transverse.  Thus `E(W_q)` is again an infinite family of pairwise
nonisomorphic indecomposable `B`-modules.

## 4. Passage from an arbitrary algebra

For a finite-dimensional algebra `A`, the quotient

```text
A/rad²A
```

is radical-square-zero.  A module supported on the displayed separated
subgraph is obtained by setting every unused vertex space and every unused
arrow map to zero; extra arrows create no relation because all length-two
products already vanish.  Hence either graph configuration above makes
`A/rad²A`, and therefore `A`, representation-infinite.

The same argument applies after passing to a full idempotent corner and then
to its radical-square-zero quotient.  Both operations preserve
representation-finiteness in the contrapositive direction used here.

## Canonical implications

- A representation-finite relative quiver has no separated cycle and no
  separated vertex of degree four.
- Future local exclusions may cite the explicit monodromy or cross-ratio
  family rather than an affine-Dynkin classification theorem.
- More complicated trivalent affine trees still require separate explicit
  certificates; this theorem intentionally does not classify all separated
  graphs.
