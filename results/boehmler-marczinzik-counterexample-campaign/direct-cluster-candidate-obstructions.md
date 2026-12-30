# Direct cluster-candidate computation record

Date: 2026-08-11T19:06:13+09:00
Agent: codex

## Question and scope

This computation tests the two generator-cogenerators obtained directly from
Sections 2 and 3 of Böhmler--Marczinzik, arXiv:2608.09701v1, against the
Marczinzik--Owens conjecture on cluster-tilting modules over commutative local
algebras.  Its exact scope is the Section 2 algebra specialized to `GF(101)`
and the Section 3 algebra over `GF(2)`; all modules are right modules.

## Software, inputs, and commands

- Engine: Python package `qpa` 0.1.0.
- Python: 3.12.11.
- Source: arXiv:2608.09701v1 TeX, SHA-256
  `f392d335883016ee8ea07323a5ad867167f03fca82b3fc4454c313baf8e4ee3f`.
- Deterministic; no seed.

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/boehmler-marczinzik-counterexample-campaign/probe_cluster_candidates.py section2-direct --output data/boehmler-marczinzik-counterexample-campaign/section2-direct.json
uv run python experiments/boehmler-marczinzik-counterexample-campaign/probe_cluster_candidates.py section3-direct --output data/boehmler-marczinzik-counterexample-campaign/section3-direct.json
uv run python experiments/boehmler-marczinzik-counterexample-campaign/probe_cluster_candidates.py section2-tau2 --prime 2 --output data/boehmler-marczinzik-counterexample-campaign/section2-tau2-first-dimension.json
```

## Exact results

For the Section 2 sum `R+DR`, QPA gives endomorphism-algebra dimension 193
and Cartan matrix `[[48,48],[49,48]]`, of determinant `-48`.  Its exact
endomorphism quiver has 12 crossing arrows and no loops.  Nonunimodularity of
the Cartan matrix proves infinite global dimension.

For the Section 3 sum `R+M`, QPA gives endomorphism-algebra dimension 139 and
an exact quiver with 42 arrows, including 36 loops.  The strong no-loop
consequence proves infinite global dimension.

Neither direct sum is cluster tilting.  Full mathematical interpretation,
literature locators, and the next route are in
[`target selection and direct candidate obstructions`](../../threads/boehmler-marczinzik-counterexample-campaign/notes/2026-08-11-190613-target-selection-and-direct-candidate-obstructions.md).

For the valid `GF(2)` specialization of Section 2, the first higher
Auslander--Reiten translate has exact dimension
`dim tau_2(DR)=5663`; see
[`small fields and first tau_2 growth`](../../threads/boehmler-marczinzik-counterexample-campaign/notes/2026-08-11-195948-section2-small-fields-and-tau2-growth.md).

## Local data

When regenerated, the machine-readable outputs are

```text
data/boehmler-marczinzik-counterexample-campaign/section2-direct.json
data/boehmler-marczinzik-counterexample-campaign/section3-direct.json
data/boehmler-marczinzik-counterexample-campaign/section2-tau2-first-dimension.json
```

The `data/` tree is intentionally ignored.  This tracked record contains all
load-bearing numerical invariants even when those local files are absent.
