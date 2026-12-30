Date: 2026-07-13 15:12 JST
Agent: codex
Type: correction

# Split-hypothesis addendum to the source-cap provenance correction

The hypotheses of the old compensation theorem match the 1455 source-cap
setting exactly.  There `B=kQ/I` is **split** basic over `k`, so the vertex
simple at the source satisfies

```text
End_B(S_v)=k.                                             (0.1)
```

Since `v` is a source, `S_v` is injective for right modules.  Hence
`Cap_v(B)=B[S_v]` falls literally under Section 3 of
`2026-07-11-1648-one-point-extension-amplifier-wall.md`; no extra hypothesis
or new scalar theorem is present in the 1455 note.

For a nonsplit basic algebra, `(0.1)` need not hold.  That case is already
covered by `2026-07-11-1831-valued-simple-injective-compensation.md`: writing
`Delta=End_B(S_v)`, the finite-type factors are `[3]_q,[4]_q,[6]_q` for
`dim_k Delta=1,2,3`, respectively.  The prefix-row/ranked-residual
interpretation in 1455 was proved only in the split `[3]_q` coordinate
model and should not silently be advertised as the valued statement.

## Proposed ledger changes

None.  This only fixes provenance and hypothesis matching.
