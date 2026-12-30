Date: 2026-08-25T04:06:06+09:00
Agent: codex
Type: theory

# Canonical upper labels and the remaining occurrence-source check

## Setup

Fix a positive grade excess `Delta`.  Contract all half-edge/unit gates,
expand every path expression into binary circuits, insert every proper
factorization comparison, and use the core-wall matching reduction.  Let
`Z` be one unbranched oriented surface obtained from a support-minimal dual
cycle in the resulting integral gate complex.

A stable triangular tile has cellular boundary

```text
u + v - s,                    s=uv!=0 in P,                (1)
```

with a face omitted only when the corresponding action on the lower mark is
zero.  All such omitted-face tiles have already been unit-contracted, so the
tiles of `Z` have all three faces.  A core wall tile has boundary

```text
alpha + beta,                 alpha beta=0 in P,           (2)
```

for an isolated critical arrow pair.  Its one-face cases were likewise unit
pivots and are absent.

The symbols in (1)--(2) are correction columns, but at fixed `Delta` each
has a unique upper-ray label.  Indeed a column over `s` has lower label
`omega` of grade `gr(s)+Delta`, and there is at most one such parallel ray.
Thus the upper labels of the cellular edges of `Z` are unambiguous.  This is
the point at which the grade-excess splitting is essential.

## The candidate occurrence category

Construct a finite bound-quiver category `D_Z` as follows.

1. Give every occurrence of a cellular vertex an object.
2. Label an edge by its upper ray in `P`.  If that ray is composite, replace
   the edge by one chosen irreducible path representing it.  The inserted
   vertices have valency two.
3. For a stable tile impose the path equality representing `uv=s` in (1).
   For a wall tile impose the zero relation representing
   `alpha beta=0` in (2).
4. Whenever the circuit or comparison saturation inserted an auxiliary
   gate, insert the corresponding edge and relation in `D_Z` as well.

Subdividing an edge adds one vertex and one edge.  A circuit/comparison gate
adds a cancelling edge--relation pair.  Hence these operations preserve

```text
#objects - #arrows + #primitive relations = chi(Z).        (3)
```

Mapping every occurrence arrow to its irreducible ray label is intended to
define a functor

```text
F_Z : D_Z -> P.                                            (4)
```

The relations in (1)--(2) show that all *cellular* relations are respected.
There is, however, a further check at a cellular vertex.  Two occurrence
arrows belonging to different adjacent cells may become composable in the
source although their length-two path was not a face of the gate complex.  If
their image is zero in `P`, zero reflection requires an additional source
relation.  Adding every such relation changes the final term in (3), while
splitting the vertex changes the first term.  Thus the equality (3) cannot be
used until these cross-corner paths have been controlled.

## Cleaving lemma

### Conditional lemma

Assume, in addition to support-minimality, comparison saturation, and absence
of folded faces, that every source path whose image is zero contains a wall
relation already represented by a cell of `Z`.  Then `F_Z` is cleaving.

### Proof

Under the additional hypothesis, `F_Z` reflects zero.  Suppose a nonzero source path had zero image and
choose a minimal such subpath.  Its image is a singular path in `P`, hence
contains its unique critical adjacent pair.  Saturation inserted the
corresponding occurrence of the wall relation (2), so the source subpath was
already zero, a contradiction.

No source arrow maps to an identity, because all composite labels were
subdivided into nonidentity irreducible rays.

It remains to check factor lifting.  Let `a` be a source arrow and suppose
that the image of a nonzero source path `w` factors through `F_Z(a)` although
`w` does not factor through `a` in `D_Z`.  In the appropriate uniserial Hom
flag, the two context rays are comparable.  Their proper comparison is
exactly a factorization chord.  By comparison saturation its binary circuit
gate occurs in `D_Z`, and the unit relation at that gate makes `w` factor
through `a`, contrary to the assumption.  Equality of the two context rays
would identify two face germs and is the excluded fold.  The dual argument
checks factorizations at sinks.  These are the cleaving conditions.

The same argument also shows that parallel nonzero source paths with the
same image are identified by stable equality gates; hence the source may be
taken schurian without adding relations not already present in the reduced
cellulation.

Evidence status: **proved/agent conditional on the displayed zero-reflection
hypothesis**, using the isolated-critical-pair theorem, uniserial Hom flags,
and the previously proved unit circuit/comparison stabilization.  The
hypothesis is automatic for paths which lie in one circuit cell; it is open
for cross-corner paths in the glued surface.

## Exclusion of nonpositive Euler surfaces

If the zero-reflection hypothesis holds and `chi(Z)<=0`, formula (3) and the
all-ones representation-variety count show that `D_Z` is
representation-infinite.  The conditional cleaving lemma would then force
`P` to be representation-infinite, contrary to the campaign hypothesis.
Thus, conditionally:

> No comparison-saturated unbranched surface of nonpositive Euler
> characteristic occurs in a representation-finite fixed-excess gate.

For a rational dual cycle, the unfolding surfaces are oriented.  For a
cycle in odd characteristic, every ordinary surface component is also
oriented; failure of opposite-orientation pairing is recorded separately as
a `p`-fold branch.  Consequently the only unbranched surface not excluded by
the preceding argument is `S^2`.  The projective-plane alternative belongs
only to characteristic two.

The conditional reduction is compatible with the Smith-`3` regression block.  Its
mod-three dual cycle has a threefold singular edge, so it lies in the branch
case rather than contradicting the surface exclusion.

## Remaining positive-Euler/branch lemma

Once the occurrence-source check is supplied, the global campaign is reduced
further to two terminal topologies.

1. **Spherical core.**  Show that a comparison-saturated labeled `S^2` is
   stably null, or contains a cyclic sequence of wall ports which reduces to
   a terminal return.
2. **Odd branch.**  Show that a group of `p>=3` equally oriented occurrences
   along one marked column either has a comparison chord/cleaving fork or is
   a genuine power return.  The latter is excluded by the higher-bicycle
   residue once the composite-return cleaving check is included.

No contour shape is classified in this proposed reduction.  The source is
constructed directly from the dual gate cellulation, and the only local
alternatives used in factor lifting are a comparison chord and a folded
face.  The unresolved cross-corner zero paths are now the exact obstruction
to completing the construction.

## Canonical implications

- Fixed grade excess gives every surface edge a canonical upper-ray label;
  composite labels can be subdivided without changing Euler characteristic.
- Conditional on zero reflection at cross corners, all nonpositive-Euler
  surfaces are excluded by one uniform cleaving-source count.
- The next attack is to show that a cross-corner zero path supplies its
  missing critical wall or a comparison/fold; only then may the sphere and
  odd-branch residues be treated as the final cases.
