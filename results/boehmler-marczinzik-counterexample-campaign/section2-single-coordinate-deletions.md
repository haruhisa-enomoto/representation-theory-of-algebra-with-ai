# Section 2 single-coordinate deletion census

Status: verified-computationally
Scope: all 18 single-generator quotients of the `GF(2)` Section 2 specialization

## Verifier

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/boehmler-marczinzik-counterexample-campaign/probe_cluster_candidates.py section2-single-deletions --prime 2 --output data/boehmler-marczinzik-counterexample-campaign/section2-single-deletions.json
```

The maintained verifier uses Python 3.12.11, `qpa` 0.1.0, right modules, and
the exact arXiv:2608.09701v1 TeX with SHA-256
`f392d335883016ee8ea07323a5ad867167f03fca82b3fc4454c313baf8e4ee3f`.

## Result

In source order `x_1,y_1,...,x_9,y_9`, the algebra dimensions are

```text
(32,30,32,32,34,34,32,34,31,33,32,31,33,30,33,34,31,33),
```

the socle dimensions are

```text
(14,12,14,14,16,16,14,16,13,15,14,13,15,12,15,16,13,15),
```

and the exact dimensions of `Ext_A^1(DA,A)` are

```text
(2856,2040,2856,2856,3808,3808,2856,3808,2431,3315,2856,2431,3315,2040,3315,3808,2431,3315).
```

All 18 algebras are local, non-self-injective, and radical-cube-zero.  None
preserves dual-Ext vanishing.  The complete Hom certificates, proof of the
general short-local lower bound, and interpretation are in
[`short-local Ext bound and single deletions`](../../threads/boehmler-marczinzik-counterexample-campaign/notes/2026-08-11-225319-short-local-ext-bound-and-single-deletions.md).

## Local data

The checkpointed machine-readable output is

```text
data/boehmler-marczinzik-counterexample-campaign/section2-single-deletions.json
```

The `data/` tree is intentionally ignored.
