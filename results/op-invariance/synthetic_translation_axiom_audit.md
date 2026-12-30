# Synthetic ladder-profile translation-axiom audit

Date: 2026-07-13

## Result

All 68 asymmetric witnesses recorded in the four
`ladder_profile_translation_quivers_ax_seed*.json` files fail the defining
translation-quiver incidence axiom.  None certifies an asymmetric ladder
profile for a translation quiver.

For an unvalued marked translation quiver, with `tau(x)` defined for every
nonprojective `x`, the convention checked is

```text
mult(y -> x) = mult(tau(x) -> y)  for every x,y.
```

The advertised positive-additive 10-vertex witness, seed 101 trial 3644,
already fails at `x=6`, where `tau(6)=4`:

```text
4 -> 7 and 4 -> 9 exist,
7 -> 6 and 9 -> 6 do not.
```

The per-file counts are:

| seed | asymmetric witnesses | valid translation quivers |
|---:|---:|---:|
| 101 | 12 | 0 |
| 202 | 12 | 0 |
| 303 | 21 | 0 |
| 404 | 23 | 0 |
| **total** | **68** | **0** |

## Re-verification

Script:
`experiments/op-invariance/synthetic_translation_axiom_audit.py`

Command:

```bash
bash tools/uv-run python \
  experiments/op-invariance/synthetic_translation_axiom_audit.py
```

Certificate:
`data/op-invariance/synthetic_translation_axiom_audit.json`

The source seed files are read-only inputs to this audit.  The script prints
the conventions, every source scope, the special trial-3644 defects, and the
aggregate verdict.
