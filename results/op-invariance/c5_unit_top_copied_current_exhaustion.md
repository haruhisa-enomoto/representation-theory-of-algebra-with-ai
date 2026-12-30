# Unit-top copied-current exhaustion at corank five

Date: `2026-07-14T19:15:56+09:00`

Command:

```text
uv run python experiments/op-invariance/c5_unit_top_copied_current_exhaustion.py
```

Conventions: right modules over `GF(2)`; FAC uses joint direct-sum traces and SUB uses joint kernels. Both exact Horn systems are regenerated for each control. The fixed genuine AR mesh is used only to decorate Horn-certified pairs, after all deleted masks are checked for Horn/positive-part-ladder agreement. A marked hook requires its middle vertex to be nonprojective.

A unit-top copied-current pair has a full-good five-support `D`, a rank-four face `G` carrying `+[G]`, and a second five-support `E=G+x` with maximum `G` and literal current `K(E)=K(D)-[G]`.

| control | pairs Q/S | singleton translate chains Q/S | marked hooks Q/S | endpoint rank delta | raw rank delta |
|---|---:|---:|---:|---|---|
| `D4_hereditary` | 9/12 | 0/3 | 0/3 | `{'1': '0', '2': '0', '3': '0', '4': '-3/2', '5': '3/2'}` | `{'1': '10', '2': '-18', '3': '6', '4': '2', '5': '0'}` |
| `loop_two_exits` | 9/12 | 2/6 | 0/3 | `{'1': '0', '2': '0', '3': '0', '4': '1/2', '5': '-1/2'}` | `{'1': '11/2', '2': '-19/2', '3': '4', '4': '0', '5': '0'}` |

In both controls the exhaustive pair list consists of exactly nine Q pairs and twelve S pairs, all over the same three arm-cofactor full supports. There are no further pairs satisfying the definition.

The three-support packet has endpoint transfer

```text
rank 4: +1/2,   rank 5: -1/2,
```

and unchanged full/lower raw vector

```text
rank 1: -1/2, rank 2: +3/2, rank 3: -3/2, rank 4: 0.
```

This matches the loop endpoint vector as a candidate local transfer, but the script does not construct a once-only claimant differential.

## Hook-count correction

The earlier `2/6` loop count is correct only for raw singleton translate chains. Its five additional folded chains have projective middles, so they are not marked hooks. The corrected marked-hook counts are `Q=0,S=3` in both controls. This correction changes no Horn family, current, pair count, or rank vector.

## Reproducibility

- Horn/mesh source: `data/op-invariance/ladder_law_full_verification_v1.json`
- Peak recorded RSS: `142808 KiB`
- Scope: every five-support and every candidate replacement in `D4_hereditary` and `loop_two_exits`; all deleted masks checked between Horn closure and the positive-part ladder.
