# Signed terrain decimation breaks by secondary cancellation

Date: 2026-08-13T08:51:15+09:00
Agent: codex
Type: computational refutation and corrected route
Strand: QNEG

## Summary

The proposed signed even-vertex decimation formula is false. Its first
failure occurs immediately beyond the old verified range: two odd fibers at
`m=9` have values `-1,+1`, and four non-right-covered even fibers at `m=10`
have values `-1,+1,+1,-1`. In both ranks the corrections cancel in pairs
after toggling the projection edge `{1,4}`. Hence the known global q-Gandhi
evaluations survive, but not because every projection fiber separately
collapses to a right-covered graph.

This changes the structural target. Right-covered terrain graphs remain a
canonical positive Genocchi core, with their proved q-Gandhi grading and
sparse lifts. Beginning at `m=9`, however, they are accompanied by signed
correction fibers which require a second matching on the projection graphs.
The next problem is to describe this induced signed valuation and its
secondary cancellation, not to prove the refuted fiberwise delta formula.

## 1. Refuted statement

For `G in TLbar_m`, let `delta_m(G)` be its compressed induced graph on the
one-based even vertices, and put

```text
Z_m(H)=sum_(delta_m(G)=H)(-1)^|E(G)|.
```

The refuted conjecture asserted

```text
Z_(2r+1)(H)=0,

Z_(2r)(H)=(-1)^(r-1) if H is right-covered,
            0          otherwise.
```

It remains verified-computationally for `2<=m<=8`, but does not extend to all
rank.

## 2. First odd failure

The complete `m=9` computation has `56` fibers and signed-value distribution

```text
{-1:1, 0:54, 1:1}.
```

The two nonzero fibers are

```text
Z_9(empty)=-1,             Z_9({{1,4}})=1.             (1)
```

Thus the empty projection itself is a counterexample. The two terms in (1)
cancel under the base-edge toggle `{1,4}`, explaining why the global odd
sum is still zero.

## 3. First even corrections

At `m=10`, all `155` right-covered terrain graphs on `[5]` still have fiber
value `1`. They are not the complete support. The four additional nonzero
fibers are

```text
{{1,5},{2,5}}                              -1,
{{1,4},{1,5},{2,5}}                        +1,
{{1,5},{2,5},{4,5}}                        +1,
{{1,4},{1,5},{2,5},{4,5}}                  -1.          (2)
```

The full signed-value distribution is

```text
{-1:2, 0:449, 1:157}.
```

Again (2) splits into two sign-opposite pairs by toggling `{1,4}`. Their
total contribution is zero, leaving the global value

```text
sum_H Z_10(H)=155=G_10.
```

The four complete exceptional fiber rank polynomials were independently
obtained by direct enumeration of both deleted rows.

## 4. Exact computation

Every calculation uses the closed set of all `42271` path-edge-free terrain
cores on eight vertices.

- For `m=9`, the last-row choices are the ideals of the proved ancestor
  forest; their full rank polynomials give all `726734` terrain cores.
- For `m=10`, deleting the first two vertices gives an exact two-row transfer.
  The second row has prescribed old-even neighbors and alternating old-odd
  neighbors; the first-row sum uses the proved interval-downset recursion.
- For each exceptional `m=10` fiber, direct enumeration of all choices in the
  two new rows verifies the transfer value and records the full fiber rank
  polynomial.

The durable verifier and output are:

- `experiments/type-a-pretorsion-combinatorics/terrain_decimation_breakdown.py`;
- `data/type-a-pretorsion-combinatorics/terrain_decimation_breakdown_v1.json`;
- `results/type-a-pretorsion-combinatorics/terrain_decimation_breakdown_v1.md`.

Status: `verified-computationally` for every projection fiber at `m=9,10`.

## 5. Corrected combinatorial picture

Claims 3--4 remain intact. The terrain Boolean cubes still explain the
universal `(1+q)` factors, and right-covered terrain graphs still form an
explicit ordinary-Genocchi class with first-kind q-Gandhi edge grading. What
fails is only the stronger assertion that this class is already the complete
support after one even-vertex decimation.

The data instead suggests a two-level cancellation:

```text
terrain cores
  -> signed decimation fibers Z_m(H)
  -> secondary sign-reversing matching among projection graphs H
  -> right-covered Genocchi survivors.
```

The first secondary matching edge is `{1,4}`. A useful all-rank theory must
identify which projection edges become available at later levels and why the
uncancelled base graphs are exactly the right-covered ones (or another
canonically equinumerous class).

## Canonical implications

1. Mark signed even-vertex decimation as refuted, with first counterexample
   `Z_9(empty)=-1`.
2. Replace the former QNEG opportunity by the induced secondary-cancellation
   problem for the signed valuation `H |-> Z_m(H)`.
3. Preserve the right-covered terrain q-Gandhi theorem and sparse lifts as the
   positive core, not as a complete fiber-support theorem.
