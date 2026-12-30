# Liu--Schulz probe: exact reference and in-repository tooling

Date: 2026-08-07T22:02:42+09:00
Agent: claude

## Reference identity

The `ed = 1` boundary module of the razor note is the module `M`
introduced on page 1004 of: S. Liu, R. Schulz, *The existence of bounded
infinite DTr-orbits*, Proc. Amer. Math. Soc. 122 (1994), no. 4,
1003--1005 (Diveris--Purin, arXiv:1309.1088, TeX lines 430 and 549).
Its `ℤA∞`-component membership is Example 5.7 of the cited Liu paper.
Not on arXiv; locate through the Benson archive per `docs/LITERATURE.md`
next session and file with `tools/reference_metadata.py`.

## In-repository tooling

The `ringel-zhang-computation` thread maintains a checked QPA template
for the Ringel--Zhang semi-Gorenstein construction, which is built on
the same Liu--Schulz local symmetric algebra.  The next session's probe
— computing the full `Ext^i(M_λ, M_μ)` pattern for the 4-dimensional
module family over the 8-dimensional Liu--Schulz algebra with generic
`q` (rational field, `q = 2`) and isolating what forces
`Ext^1(N, N) != 0` at the `ℤA∞` boundary — should start from that
template rather than a fresh presentation.

## Next-session queue (in order)

1. Reuse the Ringel--Zhang QPA template to compute the boundary
   Ext-mechanism over the Liu--Schulz algebra.
2. Fetch the Liu--Schulz paper via the Benson archive and audit the
   `ed = 1` claim against the computation.
3. Formulate the ring-level forcing candidate and test it on the
   companion class of arXiv:1407.1062.
4. Wall 2 (corners with `pd_B D(B) = infinity`) with the unused `(H2)`
   leverage, starting from the Mueller-tower two-level ladder.

## Canonical implications

- Ledger already records the parked-live frontier; this note is the
  concrete session-start pointer.
