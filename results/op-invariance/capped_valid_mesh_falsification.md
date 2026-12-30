# Capped hostile valid-mesh falsification

Date: 2026-07-16T23:15:22+0900
Command: `uv run python experiments/op-invariance/capped_valid_mesh_falsification.py`

Conventions: right-module mesh columns; unvalued reciprocity is the exact numerical Q/S Hom-matrix criterion on every unimodular `K`; valued reciprocity is deleted-ladder profile versus formal valued reversal; periodic stress uses direct inverse-positive complementary bases for `K` and `K^T`.

## Outcome

Unvalued `n=6`: status `capped`, stop `specimen_cap`; processed 2,000,000 canonical valid translation quivers, including 256,046 unimodular reciprocity checks, with 0 failures. Completed translation classes: 54/65.

Valued fixed sample: 2,000 distinct genuinely valued specimens from 2,442 fixed-seed trials; 0 terminating asymmetries and 0 specimens with nontermination on at least one shore.

Periodic family: 9 invertible full meshes checked, 4 singular full meshes skipped, and 0 transpose-profile mismatches.

A clean cap is falsification evidence only. It is not an exhaustive six-vertex theorem and does not prove OP or valid-mesh reciprocity.

## Frozen caps

- unvalued: 2,000,000 specimens, 1800s, 4 GiB RSS
- valued: seed 20260717, target 2,000, raw cap 300,000, vertex cap 11
- periodic: `Z A_m/<tau^r>`, `m in {2,3,4}`, `1<=r<=6`, `mr<=12`
- whole experiment: 2000s

## Exact unvalued prefix

Stream SHA-256: `6d96e47113e0e4535063a5bdb5ef50e04cc12baf0d4c711a75362ff889807e4b`

Terminal class prefix: `{"class_index": 54, "complete": false, "processed_prefix": 30696, "sigma_components": 21, "stabilizer_size": 4, "tau": {"0": 3, "1": 1, "2": 2}, "tau_domain_size": 3}`.

## Periodic rows

| family | n | det K | status | reciprocal | singular complementary bases |
|---|---:|---:|---|---|---|
| `ZA2/<tau^1>` | 2 | 3 | checked | True | [0, 0] |
| `ZA2/<tau^2>` | 4 | 3 | checked | True | [2, 2] |
| `ZA2/<tau^3>` | 6 | 0 | singular_full_mesh_skipped | n/a | n/a |
| `ZA2/<tau^4>` | 8 | 3 | checked | True | [2, 2] |
| `ZA2/<tau^5>` | 10 | 3 | checked | True | [60, 60] |
| `ZA2/<tau^6>` | 12 | 0 | singular_full_mesh_skipped | n/a | n/a |
| `ZA3/<tau^1>` | 3 | 4 | checked | True | [0, 0] |
| `ZA3/<tau^2>` | 6 | 0 | singular_full_mesh_skipped | n/a | n/a |
| `ZA3/<tau^3>` | 9 | 4 | checked | True | [74, 74] |
| `ZA3/<tau^4>` | 12 | 0 | singular_full_mesh_skipped | n/a | n/a |
| `ZA4/<tau^1>` | 4 | 5 | checked | True | [0, 0] |
| `ZA4/<tau^2>` | 8 | 5 | checked | True | [43, 43] |
| `ZA4/<tau^3>` | 12 | 5 | checked | True | [713, 713] |
