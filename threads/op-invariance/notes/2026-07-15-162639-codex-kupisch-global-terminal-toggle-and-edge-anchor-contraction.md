Date: 2026-07-15T16:26:39+09:00
Agent: codex
Type: synthesis
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: cubical-branching, fixed-face-ownership, Nakayama-relay

# Kupisch `(2,3,4,3)` has a unique global terminal toggle on each shore

## Outcome

The frozen Kupisch `(2,3,4,3)` certificate has a canonical same-shore
contraction which removes both surviving all-owner cells, including the
previously uncovered cell

```text
C1=[2987;2,4,6].
```

Every one of the 32 Q terminal terms is paired sign-reversingly by coordinate
`7`, and every one of the 28 S terminal terms is paired sign-reversingly by
coordinate `4`.  These are the unique single coordinates with this property.
Equivalently, coordinate `7` is a direction of all nine maximal Q terminal
cubes and coordinate `4` is a direction of all eight maximal S terminal
cubes; the two intersections of all direction sets are exactly `{7}` and
`{4}`.

The coordinates are not unrelated choices:

```text
hat_tau(7)=4.
```

Thus the Q and S terminal currents are separately boundaries of canonical
disjoint edge matchings, and completed translation carries every terminal
edge on which it is defined from the Q matching to the S matching.  Its ten
terminal hits are exactly five such edge pairs.  Removing those five raw
anchor edges leaves 11 Q matching edges and 9 S matching edges, so the
cross-shore residuals still cancel internally.

This resolves terminal charge cancellation on this exact control without
choosing a primary owner or invoking the selected second-step relays.  It does
not prove a universal cyclic theorem.  The finer oriented comparison between
raw and relayed maps of the selected anchor square remains open; it is
unnecessary for the two same-shore charge identities here.

## 1. Exact uniqueness test

Let `T_Q,T_S` be the signed terminal supports recorded in

```text
data/op-invariance/terminal_nakayama_kupisch_2343.json.
```

For a coordinate `x`, count the terminal masks `B` for which

```text
B xor 2^x
```

is terminal on the same shore with opposite charge.  The exact counts of
paired vertices are:

| coordinate | Q paired vertices | S paired vertices |
|---:|---:|---:|
| `1` | 16 | 16 |
| `2` | 20 | 20 |
| `3` | 16 | 0 |
| `4` | 20 | 28 |
| `5` | 8 | 0 |
| `6` | 16 | 16 |
| `7` | 32 | 16 |
| `10` | 0 | 16 |

Every omitted coordinate has count zero.  Hence Q coordinate `7` and S
coordinate `4` are the unique global sign-reversing coordinate involutions.
They give 16 and 14 disjoint edges respectively.

The same conclusion is visible at cell level.  The exact maximal-cell lists
give

```text
intersection of the nine Q direction sets = {7},
intersection of the eight S direction sets = {4}.       (1.1)
```

Because the terminal support is the union of those maximal alternating
cubes, a common direction preserves terminality and reverses the coefficient
on every vertex.  Formula (1.1) therefore proves the global toggle directly,
while the vertex table proves uniqueness even without choosing a particular
maximal-cell decomposition.

For a more detailed terminal check, all 16 Q pairs and all 14 S pairs have one
sink SCC at both endpoints.  On six pairs on each shore, toggling the common
coordinate adds that coordinate to the dead set; on the other pairs the dead
set is unchanged.  Thus the sink/death terminal conditions persist and the
sign change comes from the one-unit change in packet size.

## 2. Canonical edge primitives

Orient a coordinate edge from the mask not containing the coordinate to the
mask containing it.  If `a_Q(B)` and `a_S(C)` are the terminal coefficients,
define

```text
h_Q = - sum_(B in T_Q, 7 notin B) a_Q(B) [B;7],
h_S = - sum_(C in T_S, 4 notin C) a_S(C) [C;4].         (2.1)
```

Since the upper endpoint has the opposite coefficient, cubical boundary gives

```text
partial h_Q = sum_(B in T_Q) a_Q(B)[B],
partial h_S = sum_(C in T_S) a_S(C)[C].                (2.2)
```

Both primitives lie entirely in their terminal cubical supports.  They are
canonical within the coordinate-toggle interface because the uniqueness test
leaves no coordinate choice.  In particular both terminal wall charges are
zero before any shore-to-shore comparison.

The two all-owner S survivors are

```text
C1=[2987;2,4,6],       C2=[3945;2,4,7].                (2.3)
```

Both contain direction `4`, so each source current contracts internally by
the S part of (2.1).  The first cell, which contains no raw positive target or
selected relay endpoint, is therefore not a critical residue: it is four
disjoint coordinate-`4` edges.

## 3. Owner-image contraction

The four nonzero owner-image cubes of (2.3) are

```text
C1, owner P3: [3925;1,5,7],
C1, owner P2: [3928;1,5,7],
C2, owner P2: [3897;1,6,7],
C2, owner P0: [3892;1,6,7].                            (3.1)
```

Every cube in (3.1) has direction `7`.  This is forced by handed transport:
inverse completed translation sends the S contraction direction `4` to Q
direction `7`.  The relevant radical branches are labels `0,3,5`, none equal
to `7`, so the normalized branch maps preserve the contraction edges.  More
conceptually, the already proved cubical branching-chain theorem gives

```text
mathbb B_P partial(h_S|C_i)
  = partial mathbb B_P(h_S|C_i),                        (3.2)
```

and its transported primitive is precisely the coordinate-`7` contraction of
the corresponding cube in (3.1).  Thus every genuine primary-owner image of
both survivors is nonzero as a cube but null as a terminal zero-current.  No
allocation between the two owners is needed for charge cancellation on this
control.

## 4. Raw anchor edges and the residual

Completed translation satisfies `hat_tau(7)=4`.  Its `10/32` terminal hits
therefore come in complete Q coordinate-`7` edges, mapping to complete S
coordinate-`4` edges.  They are exactly the five positive raw anchors together
with their negative toggle partners:

| Q `7`-edge | S `4`-edge |
|---|---|
| `{3895,4023}` | `{3949,3965}` |
| `{3933,4061}` | `{4011,4027}` |
| `{3957,4085}` | `{4073,4089}` |
| `{3959,4087}` | `{4077,4093}` |
| `{3965,4093}` | `{4075,4091}` |

Consequently raw anchor reservation may be performed edgewise rather than
vertexwise.  Removing these five whole edges leaves

```text
16-5=11 Q contraction edges,
14-5= 9 S contraction edges.                           (4.1)
```

The residual currents in (4.1) are still exact by restriction of (2.1).  The
whole first survivor `C1` belongs to the residual and contracts in four
coordinate-`4` edges.  In `C2`, three coordinate-`4` edges are raw anchor
edges and the remaining edge is `{3945,3961}`.  Hence both the anchor part and
the complement are closed under the canonical contraction.

This is stronger than merely checking total or component augmentation: it
exhibits disjoint integral primitives with no vertex reuse.

## 5. The finer orientation square remains open

The independent audit
`2026-07-15-161851-codex-kupisch-2343-independent-audit-square-coherence.md`
identifies the selected source and target squares

```text
Q_square=[3895;6,7],       S_square=[3949;4,7].         (5.1)
```

Relative to the displayed direction orders, raw transport sends

```text
(6,7) -> (7,4),       determinant -1,
```

whereas the selected relay pairing sends

```text
(6,7) -> (4,7),       determinant +1.                  (5.2)
```

Thus, with these orientations, the induced images of the source 2-cell have
opposite signs; their difference is twice the oriented target square, up to
the choice of subtraction order.  The frozen certificate does not supply a
signed no-reuse 3-chain showing that this relative 2-cell difference bounds,
and the `P3` image of `C1` contains the cross-anchor edge `[3959;7]` while the
other owner images are anchor-disjoint.  Therefore the selected-relay
orientation/no-reuse coherence remains a legitimate finer open test.

There is no contradiction with Sections 2--4.  That 2-cell test asks for a
specific comparison between raw and relayed cross-shore maps.  The canonical
same-shore primitives instead prove both charge cancellations before such a
comparison, and raw transport already respects those primitives on its entire
terminal hit locus.  The orientation issue is therefore unnecessary for
terminal charge cancellation on this algebra, though it may remain essential
for a reusable higher-anchor transport theorem.

## Exact status

- Verified from the frozen exact certificate: the toggle-coverage table,
  uniqueness, maximal-cell intersections, five raw edge anchors, and residual
  `11/9` edge counts.
- Proved using normalized cubical boundary and the established branching-chain
  theorem: the canonical primitives (2.1), contraction of both survivor
  currents, and contraction of all four owner-image currents.
- Open: an integral signed no-reuse coherence between the raw and selected
  relay maps of (5.1), and any universal cyclic terminal contraction theorem.
- No terminal-reversal, weak-OP, or OP counterexample is claimed.

## Proposed ledger changes

1. Record for the Kupisch `(2,3,4,3)` discriminator that Q coordinate `7` and
   S coordinate `4` are the unique global sign-reversing terminal toggles;
   they belong to every maximal terminal cell and satisfy `hat_tau(7)=4`.
2. Record that both all-owner survivor currents and all four nonzero owner
   images contract canonically along these directions, so the first uncovered
   cell is not a terminal-charge residue.
3. Record the edge-anchor refinement: the ten raw transport hits are five
   complete matched edges, and their complements are 11 Q and 9 S matched
   edges.  Terminal charge cancellation on this control needs neither owner
   selection nor the selected relay.
4. Retain the raw-versus-relay oriented 2-cell/no-reuse question as a finer
   open coherence test for a reusable higher-anchor theorem, not as an
   obstruction to charge cancellation on this exact control.
