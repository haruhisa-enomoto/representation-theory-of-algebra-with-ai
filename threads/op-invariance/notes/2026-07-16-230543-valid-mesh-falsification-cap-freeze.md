Date: 2026-07-16T23:05:43+09:00
Agent: codex
Type: correction
Campaign: merged-op-mechanism-selection
Strand: valid-mesh-falsification
Related strands: principal-pivot reciprocity, LCP literature

# Valid-mesh falsification cap frozen before the run

## Read-only benchmark

The completed exhaustive unvalued run through five vertices processed
`687,004` valid isomorphism classes and checked reciprocity on `125,069`
unimodular mesh matrices in `234` seconds.  The former implementation cannot
be extended literally to six vertices: its pair-mask orbit bitset would
allocate `2^36` bits already in the empty-translation class.

The installed nauty tools give a streaming symmetry-reduced replacement for
that class.  Count-only benchmarks found `1,540,944` loopless directed graphs
and `96,928,992` directed graphs with loops up to isomorphism on six vertices.
A read-only end-to-end prefix benchmark on the first `10,000` loop-decorated
classes, including exact determinants and all `64` complementary-basis tests
on every unimodular case, took `5.88` seconds and found `726` unimodular cases.
No permanent campaign data were written by these benchmarks.

## Immutable cap and deterministic order

The six-vertex attempt stops at the first of:

- `2,000,000` canonical valid unvalued translation quivers processed;
- `1,800` wall-clock seconds for the six-vertex sector;
- `4 GiB` maximum resident memory.

Injective-partial-translation classes are ordered by decreasing translation
domain size and then by their canonical translation mask, so the empty-
translation generic-digraph class is last.  Within a class the orbit/canonical
stream order is deterministic.  The artifact must report every completed
translation class and the exact terminal prefix, including hashes.  A
counterexample stops immediately.  The cap will not be enlarged and there is
no seven-vertex run.

## Fixed valued and periodic sectors

The valued sample uses seed `20260717` and stops after exactly `2,000` distinct
accepted, genuinely non-unit-valued translation quivers (or after `300,000`
raw knitted trials, whichever occurs first), with vertex cap `11` and
valuation entries in `{1,2,3}` after symmetrizer compatibility.  Every
specimen is structurally revalidated and its profile is compared with formal
valued reversal.

The periodic family is the repetition-quiver family

```text
Z A_m / <tau^r>,   m in {2,3,4},   1 <= r <= 6,   mr <= 12.
```

All complementary matrices are tested directly for `K` and `K^T`; singular
complementary bases are recorded.  Singular full mesh matrices are recorded
and skipped.  This sector is explicitly non-realizable/periodic stress data,
not evidence at the representation-directed algebra scope.

The whole support experiment has a further `2,000`-second wall-clock cap.
A clean capped result closes only this support strand.  Intermediate output
does not start a theory-development route.

## Coordination correction

The independently created later draft
`2026-07-16-225627-codex-mechanism-selection-campaign-mandate.md` is preserved
as an append-only audit record, but it appeared after the synchronized merged
mandate and before coordination ownership had settled.  Where it differs,
the canonical mandate and `ACTIVE.md` control: codex owns this computation,
and the cap is the benchmarked cap above rather than an unbenchmarked promise
of complete six-vertex exhaustion.

## Proposed ledger changes

- At the next mathematical synchronization, advance the cutoff past the
  duplicate draft and this cap-freeze correction.
- Do not change a durable mathematical claim until the paired computation
  artifacts have been produced and audited.
