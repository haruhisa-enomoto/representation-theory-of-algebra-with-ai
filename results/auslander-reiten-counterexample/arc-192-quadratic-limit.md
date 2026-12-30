# The quadratic limit of the six-vertex rational algebra

Date: 2026-12-05
Agent: OpenAI Codex
Status: verified-computationally over ℚ for the finite calculations below.

Use the [six-vertex bound quiver](arc-192-presentation.md). Replace its only inhomogeneous relation by its quadratic part, keeping all arrow matrices of the mark N. The [replay](../../experiments/auslander-reiten-counterexample/present_arc_192.py) constructs both quotient algebras and marked modules over ℚ with qpa-rust 0.2.1. Writing Pᵢ for the indecomposable at vertex i in presentation order gives the following data.

| Quantity | Quadratic algebra | Original algebra |
|---|---|---|
| Algebra dimension | 192 | 192 |
| Dimension vector of N | (2,2,1,1,1,1) | (2,2,1,1,1,1) |
| Positive self-Ext dimensions checked in order | 0,1,1,1,1,1 | 0,0 |
| Dimensions at vertex 4 of P₀,…,P₅ | 0,0,0,0,4,4 | 0,0,0,0,4,4 |
| Dimension vector of D Ext²(N,A) | (2,2,1,1,2,2) | (2,2,1,1,2,2) |
| Dimension of Hom(N,D Ext²(N,A)) | 0 | 0 |

The program takes the kernel of the Nakayama image of the inclusion of the second syzygy to obtain D Ext²(N,A). The full Cartan vectors agree for the two algebras and give 4[N]=−[P₀]+[P₁]+[P₂]+[P₄]. The [filtered deformation theorem](../../threads/auslander-reiten-counterexample/notes/2026-12-05-212508-a-degree-two-test-for-filtered-deformations-of-the-six-vertex-arc-example.md) gives the all-degree conclusions.

The local certificate has SHA-256 `f4534894d7e2081bc887fe7843b6cdaa5bcce7f1f5eac6354d8ae25be934f746`. Replay it from the repository root with

```sh
uv run python experiments/auslander-reiten-counterexample/present_arc_192.py --quadratic-limit --check --output data/auslander-reiten-counterexample/arc-192-quadratic-limit.json
```
