# Rank-5 SCD exact-cover census (v1)

- Date: 2026-07-11  Agent: codex  Thread: wide-sperner
- Script: `experiments/wide-sperner/n5_scd_exact_cover_census.py`
- Exact solve: `bash tools/uv-run python experiments/wide-sperner/n5_scd_exact_cover_census.py`
- Independent certificate rerun: `bash tools/uv-run python experiments/wide-sperner/n5_scd_exact_cover_census.py --verify-only`
- Source: `data/wide-sperner/sb_zoo_sweep_v1.json`
- Scope: 183 applet-certified representation-finite quadratic-monomial special-biserial/string algebras with 5 simples
- Result: **183/183 admit an explicit symmetric chain decomposition; 0 failures**
- Full solve runtime: 188.44 seconds

- Optimizer-free fresh verification: **183/183 certificates**, 6.09 seconds

## Exact criterion

For a bounded rank-5 poset with Whitney vector `(1,a,b,b,a,1)`, an SCD is equivalent to a perfect rank-2--rank-3 cover matching with exactly `a` marked matching edges which extend disjointly to cover every rank-1 and rank-4 vertex.  The marked edges give `a` long blocks `rank 1 -> 2 -> 3 -> 4`; the `b-a` unmarked edges give short blocks `rank 2 -> 3`.  Attach bottom and top to one long block.  The resulting forced profile is `1 x length 6, (a-1) x length 4, (b-a) x length 2`.

The script solves the compact binary feasibility formulation and then checks every returned block against exact inclusion of the owner-applet wide-member sets.  `--verify-only` does not invoke the optimizer: it freshly reconstructs all 183 algebras through the applet, checks a canonical poset digest, and re-verifies every chain, cover, rank, vertex-disjointness condition, middle perfect matching, symmetry, and full partition.

## Peck linkages versus the SCD compatibility strengthening

By the symmetric-linkage/LGV criterion, Peckness in height 5 asks only for (i) an `a`-path unit-capacity linkage from rank 1 through ranks 2 and 3 to rank 4, and independently (ii) a `b`-edge perfect matching from rank 2 to rank 3.  The two certificates need not be compatible.  The SCD criterion above is the exact compatibility strengthening: the `a` middle edges used by the outer linkage must extend to the perfect middle matching.  Thus every stored SCD certificate also supplies both exact Peck/LGV linkages, while a future incompatibility would obstruct SCD but not Peckness.

See `threads/wide-sperner/notes/2026-07-11-2348-codex-symmetric-linkage-peck-criterion.md` for the generic edge-variable/Lindstrom--Gessel--Viennot proof.

## NMP failures (priority controls)

- case 83877: Whitney `[1, 35, 148, 148, 35, 1]`; SCD profile `{'2': 113, '4': 34, '6': 1}`; optimizer 1.8445 s.
- case 134102: Whitney `[1, 38, 167, 167, 38, 1]`; SCD profile `{'2': 129, '4': 37, '6': 1}`; optimizer 3.3291 s.
- case 158550: Whitney `[1, 39, 170, 170, 39, 1]`; SCD profile `{'2': 131, '4': 38, '6': 1}`; optimizer 3.9881 s.

## Stress cases

Largest poset: case 37694, 704 wides, Whitney `[1, 62, 289, 289, 62, 1]`, profile `{'2': 227, '4': 61, '6': 1}`.

Slowest exact solve: case 37694, 24.6729 seconds, 4448 binary variables and 2779 constraints.

## Failures

None.
