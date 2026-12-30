# Rank-4 SCD flow census (v1)

- Date: 2026-07-11  Agent: codex  Thread: wide-sperner
- Script: `experiments/wide-sperner/n4_scd_flow_census.py`
- Command: `bash tools/uv-run python experiments/wide-sperner/n4_scd_flow_census.py`
- Source: `data/wide-sperner/sb_zoo_sweep_v1.json`
- Scope: 654 applet-certified representation-finite quadratic-monomial special-biserial/string algebras with 4 simples
- Result: **654/654 admit an explicit symmetric chain decomposition; 0 failures**
- Runtime: 11.51 seconds

## Criterion and certificate

For Whitney vector `(1,a,b,a,1)`, the script builds the unit-capacity layered network rank 1 -> rank 2 -> rank 3.  Flow value `a` is equivalent to `a` vertex-disjoint saturated 3-vertex paths covering ranks 1 and 3.  Attaching bottom/top to one path gives chain profile `1 x length 5, (a-1) x length 3, (b-a) x length 1`, hence an SCD.  Every stored path certificate is rechecked against exact inclusion of the applet wide-member sets on rerun.

## Size stress

Largest case: idx 4416, 184 wides, Whitney `[1, 39, 104, 39, 1]`, flow 39/39.

## Failures

None.
