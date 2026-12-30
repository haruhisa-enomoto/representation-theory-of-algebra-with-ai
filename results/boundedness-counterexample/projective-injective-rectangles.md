# Computation: projective–injective Ext rectangles

Date: 2026-07-21T12:02:23+09:00
Agent: codex
Status: verified-computationally

## Question and scope

For each connected quiver `Q` on `n=3` or `n=4` labeled vertices having at
most one arrow for each ordered vertex pair, including loops, set
`A=GF(2)Q/J^2`.  Among the presentations whose separated quiver is non-Dynkin,
does there exist a basic self-orthogonal right module with more than `n`
summands, all chosen from the indecomposable projectives and injectives?

The exact finite scopes were `187` rank-three presentations and `51,714`
rank-four presentations.  Isomorphic labeled quivers were not deduplicated.

## Conventions and encoding

The bit in position `ni+j` records the arrow `i->j`, with zero-based indices in
the program.  Every composable pair of arrows is imposed as a relation.  The
separated-quiver Dynkin criterion is used only as a cheap representation-type
prefilter; representation-finite cases are omitted because they already
satisfy boundedness.

For selected projectives `P_s` and injectives `I_r`, the only potentially
nonzero positive Ext groups in their direct sum are `Ext_A^d(I_r,P_s)`.  The
program removes projective-injective duplications when counting summands.

## Implementation

- Program: `experiments/boundedness-counterexample/projective-injective-rectangles-rust-qpa`
- Backend: source-faithful Rust QPA port, `qpa-core=0.1.0`, `qpa-gbnp=0.1.0`
- Toolchain: Rust/Cargo `1.89.0`
- Field and side: `GF(2)`, finitely generated right modules
- Nondeterminism: none
- Exact invocations: recorded in the experiment README

The all-degree certificate closes each source injective under indecomposable
syzygy types.  It tests `Ext^1` from the source and every type in the closure to
each target projective.  Dimension shifting and additivity then cover every
positive degree.  The QPA compatibility preflight and both experiment unit
tests passed before the recorded runs.

## Output

- `data/boundedness-counterexample/projective-injective-rectangles-rank3-gf2.json`
- `data/boundedness-counterexample/projective-injective-rectangles-rank4-gf2.json`
- SHA-256:
  - rank three: `b7b9a0b20b42c5f646d3a9828ddff3bcb7d13420f3d824c1eebad1df039a2480`
  - rank four: `4f4bddcfb98d056a7d048c767a62df2fab78a29569791c0f3c252affe1fdc993`

## Result

No all-degree oversized rectangle exists.  The maximum number of distinct
compatible projective/injective summands is `3` in rank three and `4` in rank
four.

In rank three, no presentation even has an oversized `Ext^1`-zero rectangle.
In rank four, `672` presentations do have such a first-degree rectangle, but
every one has a nonzero higher Ext detected by the syzygy certificate.  Thus
an `Ext^1`-only screen would produce many false positives in this family.

## Canonical implications

The projective–injective rectangle mechanism cannot yield a boundedness
counterexample in this complete rank-three/rank-four radical-square-zero
scope.  A continuation of this mechanism should change Loewy length or arrow
multiplicity rather than enlarge the same simple-quiver enumeration.
