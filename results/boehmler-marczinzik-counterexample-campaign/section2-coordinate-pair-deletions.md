# Section 2 coordinate-pair deletion census

Status: verified-computationally
Scope: all nine quotients `R/(x_i,y_i)` of the `GF(2)` Section 2 specialization

## Verifier

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/boehmler-marczinzik-counterexample-campaign/probe_cluster_candidates.py section2-pair-deletions --prime 2 --output data/boehmler-marczinzik-counterexample-campaign/section2-pair-deletions.json
```

The maintained verifier uses Python 3.12.11, `qpa` 0.1.0, right modules, and
the exact arXiv:2608.09701v1 TeX with SHA-256
`f392d335883016ee8ea07323a5ad867167f03fca82b3fc4454c313baf8e4ee3f`.

## Result

The nine algebra dimensions are

```text
(26,26,30,28,25,26,25,27,26),
```

their socle dimensions are

```text
(9,9,13,11,8,9,8,10,9),
```

and the exact dimensions of `Ext_R^1(DR,R)` are

```text
(1008,1008,2288,1584,768,1008,768,1280,1008).
```

Thus no case preserves dual-Ext vanishing.  The complete Hom-dimension
certificates and interpretation are in
[`coordinate-pair deletions`](../../threads/boehmler-marczinzik-counterexample-campaign/notes/2026-08-11-212300-coordinate-pair-deletions.md).

## Local data

The checkpointed machine-readable output is

```text
data/boehmler-marczinzik-counterexample-campaign/section2-pair-deletions.json
```

The `data/` tree is intentionally ignored.
