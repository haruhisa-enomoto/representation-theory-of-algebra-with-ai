# Sigma-orbit B4 counterexample v1

- Date: 2026-07-12
- Script: `experiments/op-invariance/sigma_orbit_b4_counterexample.py`
- Certificate: `data/op-invariance/sigma_orbit_b4_counterexample_v1.json`
- Command: `bash tools/uv-run python experiments/op-invariance/sigma_orbit_b4_counterexample.py`
- Conventions: arrows are `[tail,head]`; `tau: V\\P -> V\\I`; `B4` counts rooted four-sets with exactly two single-fed tau-return hook witnesses.

The certified nine-vertex quiver is finite, loop-free, multiplicity-free,
satisfies the translation mesh axiom, has no sectional bypass (hence no
transitive triangle), and every 2-cycle has a tau-fixed member.  Nevertheless

```text
B4_Q = 0,   B4_S = 1,
```

with the reversed-side double set `{0,2,6,8}`.  Thus Lemma T4 as stated for
arbitrary finite translation quivers is false.  The certificate is not
asserted to be the AR quiver of a representation-finite algebra; an
additional AR-realizability argument could still prove the algebra-specific
identity.
