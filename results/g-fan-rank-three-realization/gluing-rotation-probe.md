# Gluing and projective-marking diagnostic

Date: 2026-09-09T21:07:22+09:00
Agent: Codex
Status: verified-computationally in the exact scope below.

The [proof note](../../threads/g-fan-rank-three-realization/notes/2026-09-09-210722-gluing-and-half-fan-rotation.md)
separates the general gluing theorem, the literature rotation result, and
the finite comparisons reported here.

## Input, conventions, and commands

Input: `data/g-fan-classification/rank-four-products.json`, field
`rank_three_fans`, reconstructed from the versioned AHIKM III TeX tables.
The previous `data/g-fan-rank-three-realization/subdivision-probe.json`
supplies its already completed 1,710-case transition diagnostic. This run
does not repeat that enumeration. The output embeds all 61 source fans.

Backend: Python 3.12.11 and SymPy 1.14.0. Exact integer and rational fan
operations only; no algebra/module computation, finite-field sampling,
or QPA run. The algebraic interpretation holds over arbitrary fields
under the elementary-algebra hypotheses proved in the note.

Fans retain primitive integral rays, zero-based maximal-cone indices,
and the distinguished projective cone pair. Equivalence is by coordinate
permutations and simultaneous sign reversal.

```sh
uv run python experiments/g-fan-rank-three-realization/gluing_rotation_probe.py --out data/g-fan-rank-three-realization/gluing-rotation-probe.json
uv run python experiments/g-fan-rank-three-realization/gluing_rotation_probe.py --verify data/g-fan-rank-three-realization/gluing-rotation-probe.json
```

Output: `data/g-fan-rank-three-realization/gluing-rotation-probe.json`
(local, ignored). It contains all arrow-fan inputs and outputs, all
192 insertion records, all 610 marking tests, the marking counterexample,
and the connected nonconvex example at m=3.

To regenerate missing source inputs, follow the
[source manifest](../g-fan-classification/rank-four-products.md) and
[preceding subdivision manifest](subdivision-probe.md).

## Arrow insertion

Scope: all `2⁶=64` loopless quivers with at most one arrow in each
ordered pair of distinct vertices. Their algebras are kQ/J². The
sign-decomposition construction uses only coordinate, A₂, and A₃ fork
templates. The fork template is taken from source entry 10, with
coordinate permutations and opposite as needed.

The outputs are 64 distinct labelled fans and 13 classes. Exact source
matches are `1,2,4,5,9,10,14,20,25,26,30,44,59`, proving convexity
against the known source fans. All 192 missing-arrow insertions change
exactly the two prescribed orthants.

Using those 13 classes as starting fans and following only the known
convex-to-convex subdivision edges reaches 44 source classes. The missing
classes are `17,21,23,24,28,29,33,35,41,42,49,54,55,57,58,60,61`.
This is not a general realization theorem for subdivisions.

## Changing the projective cone pair

For each source fan, examine every maximal cone whose negative is also
a maximal cone. Order its primitive vectors by their existing ray
indices and map that basis to the standard basis. Other basis orders
give coordinate-equivalent results, so one order suffices per cone.

| Outcome | Cone choices |
|---|---:|
| Fails sign-coherence | 70 |
| Sign-coherent but fails wall-normal signs | 58 |
| Passes both; matches the convex catalog | 372 |
| Passes both; absent from the convex catalog | 110 |
| Total | 610 |

Choices are not inequivalent-class counts. Convexity, nonsingularity,
flagness, and pairwise positivity are inherited under the integral
linear map. The tests involving the new projective marking are checked
explicitly.

The small counterexample is source entry 14, with old cone indices
`[2,5,7]` and coordinate matrix

```text
−1  0  0
 0  0  1
 1  1  0.
```

The full source fan, image rays and cones, and matrix are embedded in
the output. The small verifier checks the transformation, supporting
planes, mutation relations, wall-normal signs, and failure of exact
comparison with every source class under all allowed symmetries.

The verifier also checks that arrow insertion produces precisely the
fork source fan and that the explicit connected-family fans at
`m=1,2,3,4` have `m+7` rays and `2m+10` cones. The unrestricted family
statement is proved in the note, not inferred from those four cases.

Verification returned:

```json
{
  "remarking_nonrealizable": true,
  "fork_arrow_construction": true,
  "family_ray_and_cone_counts_checked_through_m": 4
}
```
