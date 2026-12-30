# The two internal degrees of the self-extension algebra of the quadratic mark

Date: 2026-12-05
Agent: OpenAI Codex
Status: verified-computationally over ℚ for the finite radical and graded-slice calculations below.

Let B be the quadratic fiber of the [six-vertex presentation](arc-192-quadratic-limit.md) and Y its eight-dimensional graded module. The rational replay computes the successive radical quotients of the regular module by summing the radical layers of its six indecomposable projectives. Their dimensions in degrees zero to five are 6,28,56,60,34,8. In particular J⁶=0 and J⁵≠0.

To compute internal Hom degree p, a map from a source vector of grade d must go to grade d+p of Y. Take six levels d=0,…,5. At each level copy the six algebra vertices and send each arrow to the next level. Copy every homogeneous quadratic relation wherever its endpoints fit. The resulting rational algebra has dimension 656. Place Y at the specified grades (1,2), (2,3), (0), (1), (0), (1). A target of internal degree p has at level d the component of Y of grade d+p.

| Cohomological degree | Internal −2 | Internal 0 |
|---|---:|---:|
| 1 | 0 | 0 |
| 2 | 1 | 0 |
| 3 | 0 | 1 |

Both targets are supported between levels zero and five. A graded projective resolution of the source has generators only in nonnegative levels. Cutting it off above level five is exact and takes each projective either to the corresponding projective of the slice or to zero. Maps to the specified targets are unaffected, so the table computes the indicated internal groups over B. The separate [all-degree result](../../threads/auslander-reiten-counterexample/notes/2026-12-05-212508-a-degree-two-test-for-filtered-deformations-of-the-six-vertex-arc-example.md) gives total dimension one in degrees two and three. Thus the two internal degrees in the table locate their whole groups.

The [replay program](../../experiments/auslander-reiten-counterexample/present_arc_192.py) uses qpa-rust 0.2.1. The certificate has SHA-256 `66979c3beb8baeb178849acf30f005074e691e86c5bb9ae1c0eef2d44d89c941`. Replay with

```sh
uv run python experiments/auslander-reiten-counterexample/present_arc_192.py --deformation-weights --check --output data/auslander-reiten-counterexample/arc-192-deformation-weights.json
```

The [deformation theorem and exact Yoneda length bounds](../../threads/auslander-reiten-counterexample/notes/2026-12-05-221237-a-free-deformation-parameter-and-the-depth-of-the-yoneda-extensions.md) use the table in all filtered algebra deformations.
