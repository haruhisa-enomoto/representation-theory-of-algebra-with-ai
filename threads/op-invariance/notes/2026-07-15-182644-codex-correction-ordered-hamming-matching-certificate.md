Date: 2026-07-15T18:26:44+09:00
Agent: codex
Type: correction
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: mandatory-bypass-frame, canonical-nakayama-relay

# Correction: use explicitly ordered Hamming matching certificates

## Corrected scope

This note corrects only the selected-maximum-matching digests, coordinate
histograms, and frame-coverage counts in
`2026-07-15-182201-codex-asymmetric-boundary-first-post-transport-terminal-control.md`.
All invariant conclusions there remain unchanged:

```text
Q/S terminal terms                       3174/3160
Q/S terminal charge                      0/0
mandatory-frame matching                 1560/1560 on each shore
unmatched masks of each sign after frame 27 Q, 20 S
full Hamming edges                       17625/17609
full Hamming maximum matching            1587/1580, perfect on both shores
```

## Why a correction was needed

The first implementation asked NetworkX for a maximum matching on string-tagged
tuple nodes.  Its set traversal was hash-salted, so different Python processes
could select different maximum matchings.  Replacing those nodes by integer
masks made two consecutive runs agree, but did not remove the library's
set-based augmenting-path choice as a matter of algorithmic specification.
Those earlier selected-matching diagnostics were therefore reproducible in the
tested processes but not sufficiently canonical for permanent evidence.

The permanent verifier now implements Hopcroft--Karp directly.  It uses:

1. left masks in increasing integer order;
2. each adjacency list in increasing toggle-coordinate order;
3. ordered BFS queue insertion; and
4. ordered DFS neighbor traversal.

No set or hash iteration selects an augmenting path.  Two complete fresh runs
of the final verifier produced identical JSON digests and coordinate
histograms.

## Final ordered certificates

The selected matching digests are

```text
Q  c2448d0a6b6529ef2c8bd146beca49e28cfac525c5f2a1c1a997475f7aecc169
S  94ab62f156955e52845a109c7a8ad6fbb4d7ca20193c2eb04023dbd5422f8ccc
```

and the coordinate histograms are

```text
Q  {0:812,1:240,2:172,3:58,5:44,6:44,7:32,9:47,12:14,14:38,15:32,18:54}
S  {0:1560,3:10,5:10}.
```

Exactly 58 of the selected Q edges and 1560 of the selected S edges are in the
respective mandatory-frame edge sets.  The JSON classifies every selected edge
by coordinate and frame status.

These data still describe one explicitly ordered maximum matching, not a
canonical invariant of the sign graph.  The invariant content is the perfect
matching size.  The histogram remains only a priority-Morse diagnostic.

## Directed extension provenance

The final permanent verifier also recomputes the 16-indecomposable chiral
one-point extension recorded in the earlier note.  Its presentation, raw QPA AR
mesh, all AR arrows, terminal-family digests, counts `224/50`, charges `0/0`,
global coordinates `[3]/[]`, zero colored TQ anti-isomorphisms, and perfect
Hamming matchings are now stored under
`retired_directed_chiral_extension` in
`data/op-invariance/terminal_asymmetric_boundary_truncation.json`.  Thus that
negative is no longer carried only by a scratch calculation.

## Proposed ledger changes

1. Use this note's ordered digests, histograms, and frame-selected counts in any
   synchronization; the corresponding lines of the earlier note are
   superseded.
2. Keep all invariant terminal counts, the perfect-matching conclusion, the
   relay-ambiguity result, and the exact OP profile from the earlier note.
3. Treat the matching histogram only as noncanonical mechanism leverage.
