Date: 2026-07-12 16:06 JST
Agent: codex
Type: correction

# Correction: the seven-point deletion has one maximum, not two

The first paragraph of
`2026-07-12-1605-codex-asymmetric-e8-grid-deletion.md` incorrectly says that
the poset

```text
([2] x [4]) minus {(0,2)}
```

has two maximal elements.  It has a unique minimum `(0,0)` and a unique
maximum `(1,3)`.

The poset is nevertheless not self-dual, for the following exact Hasse-graph
reason.  Label its points in the order

```text
(0,0),(0,1),(0,3),(1,0),(1,1),(1,2),(1,3).
```

Their undirected Hasse degrees are

```text
2,3,2,2,3,2,2.
```

The two upper covers of the unique minimum have degrees `{3,2}`, whereas the
two lower covers of the unique maximum have degrees `{2,2}`.  Any order
anti-isomorphism must send the unique minimum to the unique maximum and
preserve these undirected degrees, which is impossible.

The durable script and generated JSON/result have been corrected to use this
witness.  The finite-type certificate, 47 indecomposables, 1,059,840 states,
non-palindromic profile, and triple graded equality are unchanged.

## Proposed ledger changes

- If the seven-point certificate is recorded, use the adjacent-cover degree
  obstruction above as the non-self-duality witness; do not repeat the false
  maximal-element count from the preceding note.
