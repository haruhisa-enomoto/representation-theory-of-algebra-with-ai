# The truncation maps and the two distinguished deletions

Date: 2026-11-20T06:46:51+09:00
Agent: /root

Python 3.12.11 and SymPy 1.14.0 reproduce the integral maps from the base simple through the two-step truncation, the six ordinary and graded profiles, and the pullback Hom ranks. The integer unit pivots make the conclusions valid over every field.

Run from the repository root.

```sh
uv run python experiments/cartan-determinant-counterexample/four_axis_truncation_socle_maps.py > data/cartan-determinant-counterexample/2026-11-20-four-axis-truncation-socle-maps.json
```

SHA-256 `81708ac7342364639e6e0112033bcac75335d4ceae265a95adeb805979fa3645`.

```sh
uv run python experiments/cartan-determinant-counterexample/four_axis_distinguished_deletions.py > data/cartan-determinant-counterexample/2026-11-20-four-axis-distinguished-deletions.json
```

SHA-256 `24217e591bcb3697fd9c27903a1a06c34437eced78d457343170f62277702e97`.
