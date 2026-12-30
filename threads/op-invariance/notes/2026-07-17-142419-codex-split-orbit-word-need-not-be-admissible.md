Date: 2026-07-17T14:24:19+09:00
Agent: codex
Type: correction
Campaign: representation-directed-zero-flux
Strand: representation-directed Coxeter sorting
Related strands: killed-Green duality, Hom--Schur criterion

# Splitting at deleted vertices does not produce an admissible sink word

## Correction

The reflection-functor route proposed in
`2026-07-17-141613-codex-split-orbit-reflection-functor-route.md` contains a
false step.  The proved parts of that note survive:

1. if a selected set `D` spells a reduced word and `x,tau x` lie in `D`,
   then at least one middle of the mesh ending at `x` lies in `D`;
2. after restricting the translation to `D`, the resulting mesh matrix is
   exactly `K_(D,D)`.

What fails is the assertion that the orbit word of this restricted
translation quiver is a `(+)-admissible` sink sequence for its orbit graph.
Orbit intervals can have different endpoints.  Once one neighboring orbit
ends, later occurrences on the surviving orbit no longer alternate with that
neighbor, although the edge remains in the orbit graph.

## Small exact witness

For the representation-directed algebra `k A_4/rad^2`, the AR quiver is the
chain

```text
S4 -> P3 -> S3 -> P2 -> S2 -> P1 -> S1
```

with orbit word

```text
0 1 0 2 0 3 0
```

on the `D4` star whose center is `0`.  This full word is reduced and its mesh
matrix inverse is the nonnegative Hom matrix.  Nevertheless, on the edge
`0--1` its two-letter projection is

```text
0 1 0 0 0,
```

so the word is not an admissible sequence of sinks: after the singleton
`1`-orbit ends, the center is selected repeatedly without reflecting the
neighbor `1`.  Taking `D` to be every vertex means that no deleted-vertex
splitting occurs, so the proposed split construction already fails in the
base case.

Splitting the center whenever an adjacent orbit ends would make the word
admissible, but it would also delete the `+1` entries joining consecutive
center occurrences.  Its mesh matrix would no longer be `K_(D,D)`.  Hence
ordinary BGP/Kleiner--Pelley reflection functors do not directly prove
`G_D=(K_(D,D))^(-1)>=0`.

The random tests performed while exploring the proposal used globally
admissible ambient words; they therefore checked a proper stronger-boundary
subclass and give no evidence for the general AR-mesh statement.

## Consequence

The split-orbit reducedness lemma is not the right missing statement, because
the split word need not even be admissible.  The useful surviving
interpretation is only

```text
K_(D,D) = mesh matrix of the induced selected translation quiver.
```

Any reflection proof must allow vertices or incident edges to disappear at
projective/injective walls and must retain the resulting τ-entries.  That is a
wall-truncated or rejective-chain reflection theory, not classical BGP on one
fixed quiver.  Absent such a theorem, the direct row-transport/GAP1 approach
of `2026-07-17-135033-claude-g3-referee-pass-row-transport-and-three-gaps.md`
is the honest current route to gamma1.

## Proposed ledger changes

- Retain the reduced-set nonempty-mesh lemma and the principal-mesh-minor
  identity from the preceding note.
- Retract the assertion that the split word is an admissible sink sequence
  and remove the split-orbit reducedness lemma as a route to gamma1.
- Do not invoke Kleiner--Pelley for general representation-directed mesh
  minors; it applies only after an admissibility hypothesis not present here.
- Keep gamma1 and representation-directed graded OP open.
