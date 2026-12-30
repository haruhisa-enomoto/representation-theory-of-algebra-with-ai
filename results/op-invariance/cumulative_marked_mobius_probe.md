# Cumulative marked-wall Möbius probe

Date: `2026-07-15T08:35:39+09:00`

Command: `uv run python experiments/op-invariance/cumulative_marked_mobius_probe.py`

## Conventions

Finite-dimensional right modules. A packet B is the killed set, and the bigrading is q^{|B|} t^{|sigma_B|}. For R subset B, the plus marked wall in the common final factor A/[B] is the surviving old projective wall together with tau^-R; the minus test is computed on the opposite translation quiver. Factor meshes use Iyama ideal deletion: when the old translate survives but the whole old AR middle is killed, the target is a new intrinsic cut projective. Hom support is computed by the finite positive-part radical-layer recurrence.

## Summary

| case | n | admissible + / - | principal failures + / - | pointwise admissibility | marked polynomial | same-B mark-size mismatches | naive shell-slide failures |
|---|---:|---:|---:|---|---|---:|---:|
| A2 | 3 | 7 / 7 | 0 / 0 | True | True | 2 | 0 / 1 |
| A3_fork | 6 | 42 / 42 | 0 / 0 | True | True | 23 | 8 / 18 |
| D4_star | 12 | 1390 / 1390 | 0 / 0 | True | True | 917 | 882 / 1198 |
| lollipop_dual | 7 | 54 / 54 | 0 / 0 | True | True | 29 | 15 / 34 |
| crossing | 13 | 2983 / 2983 | 0 / 0 | True | True | 1828 | 1766 / 2479 |
| uncrossed_double_fork | 19 | 99879 / 99879 | 0 / 0 | True | True | 69708 | 84897 / 96159 |

For every case, every admissible prefix function is principal: its Boolean Möbius transform is a single `+1` at the mandatory packet. The transform was enumerated independently for every packet when `n <= 13`; the 19-object double fork used the equivalent singleton-edge principal criterion on every packet.

## A2

Source: `hand mesh S -> P -> T, tau(T)=S`.

The coefficient of `q^r` in the common marked polynomial is:

| r | polynomial in t |
|---:|---|
| 0 | `1` |
| 1 | `2` |
| 2 | `2 + 1t` |
| 3 | `1` |

The `t=0` plus profile is `[1, 2, 2, 1]`. There are `2` admissible packets for which the plus and minus mandatory-mark sizes differ on that same packet. The bare simultaneous shell slide fails on `0` of `1` nonempty plus-marked packets.

## A3_fork

Source: `data/op-invariance/ladder_law_full_verification_v1.json#mesh_data/A3_fork`.

The coefficient of `q^r` in the common marked polynomial is:

| r | polynomial in t |
|---:|---|
| 0 | `1` |
| 1 | `3` |
| 2 | `5 + 2t` |
| 3 | `6 + 5t + 1t^2` |
| 4 | `5 + 6t + 1t^2` |
| 5 | `3 + 3t` |
| 6 | `1` |

The `t=0` plus profile is `[1, 3, 5, 6, 5, 3, 1]`. There are `23` admissible packets for which the plus and minus mandatory-mark sizes differ on that same packet. The bare simultaneous shell slide fails on `8` of `18` nonempty plus-marked packets.

## D4_star

Source: `data/op-invariance/ladder_law_full_verification_v1.json#mesh_data/D4_star`.

The coefficient of `q^r` in the common marked polynomial is:

| r | polynomial in t |
|---:|---|
| 0 | `1` |
| 1 | `4` |
| 2 | `9 + 3t` |
| 3 | `16 + 15t + 3t^2` |
| 4 | `23 + 38t + 15t^2 + 2t^3` |
| 5 | `28 + 76t + 54t^2 + 12t^3` |
| 6 | `30 + 123t + 102t^2 + 22t^3` |
| 7 | `28 + 147t + 117t^2 + 28t^3` |
| 8 | `23 + 126t + 93t^2 + 24t^3 + 1t^4` |
| 9 | `16 + 78t + 51t^2 + 11t^3` |
| 10 | `9 + 34t + 15t^2` |
| 11 | `4 + 8t` |
| 12 | `1` |

The `t=0` plus profile is `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]`. There are `917` admissible packets for which the plus and minus mandatory-mark sizes differ on that same packet. The bare simultaneous shell slide fails on `882` of `1198` nonempty plus-marked packets.

## lollipop_dual

Source: `data/op-invariance/ladder_law_full_verification_v1.json#mesh_data/lollipop_dual`.

The coefficient of `q^r` in the common marked polynomial is:

| r | polynomial in t |
|---:|---|
| 0 | `1` |
| 1 | `2` |
| 2 | `3 + 1t` |
| 3 | `4 + 3t + 1t^2` |
| 4 | `4 + 8t + 3t^2` |
| 5 | `3 + 9t + 4t^2` |
| 6 | `2 + 5t` |
| 7 | `1` |

The `t=0` plus profile is `[1, 2, 3, 4, 4, 3, 2, 1]`. There are `29` admissible packets for which the plus and minus mandatory-mark sizes differ on that same packet. The bare simultaneous shell slide fails on `15` of `34` nonempty plus-marked packets.

## crossing

Source: `data/op-invariance/ladder_law_full_verification_v1.json#mesh_data/crossing`.

The coefficient of `q^r` in the common marked polynomial is:

| r | polynomial in t |
|---:|---|
| 0 | `1` |
| 1 | `5` |
| 2 | `14 + 4t` |
| 3 | `30 + 28t + 4t^2` |
| 4 | `51 + 86t + 18t^2` |
| 5 | `71 + 172t + 58t^2 + 5t^3` |
| 6 | `83 + 256t + 126t^2 + 22t^3 + 1t^4` |
| 7 | `82 + 298t + 192t^2 + 44t^3 + 3t^4` |
| 8 | `69 + 274t + 206t^2 + 48t^3 + 3t^4` |
| 9 | `49 + 199t + 151t^2 + 30t^3 + 1t^4` |
| 10 | `29 + 110t + 68t^2 + 8t^3` |
| 11 | `14 + 41t + 15t^2` |
| 12 | `5 + 8t` |
| 13 | `1` |

The `t=0` plus profile is `[1, 5, 14, 30, 51, 71, 83, 82, 69, 49, 29, 14, 5, 1]`. There are `1828` admissible packets for which the plus and minus mandatory-mark sizes differ on that same packet. The bare simultaneous shell slide fails on `1766` of `2479` nonempty plus-marked packets.

## uncrossed_double_fork

Source: `data/op-invariance/uncrossed_double_fork_nerve_counterexample.json`.

The coefficient of `q^r` in the common marked polynomial is:

| r | polynomial in t |
|---:|---|
| 0 | `1` |
| 1 | `6` |
| 2 | `20 + 5t` |
| 3 | `49 + 36t + 4t^2` |
| 4 | `99 + 151t + 51t^2 + 4t^3` |
| 5 | `172 + 437t + 253t^2 + 29t^3` |
| 6 | `262 + 966t + 805t^2 + 151t^3 + 7t^4` |
| 7 | `355 + 1731t + 1898t^2 + 550t^3 + 58t^4 + 2t^5` |
| 8 | `432 + 2602t + 3542t^2 + 1425t^3 + 243t^4 + 20t^5 + 1t^6` |
| 9 | `475 + 3347t + 5387t^2 + 2784t^3 + 650t^4 + 67t^5 + 2t^6` |
| 10 | `473 + 3727t + 6793t^2 + 4219t^3 + 1166t^4 + 120t^5 + 2t^6` |
| 11 | `427 + 3612t + 7167t^2 + 4995t^3 + 1472t^4 + 141t^5` |
| 12 | `349 + 3047t + 6315t^2 + 4587t^3 + 1305t^4 + 109t^5 + 1t^6` |
| 13 | `257 + 2226t + 4577t^2 + 3194t^3 + 795t^4 + 57t^5 + 1t^6` |
| 14 | `169 + 1389t + 2648t^2 + 1612t^3 + 309t^4 + 14t^5` |
| 15 | `98 + 719t + 1160t^2 + 536t^3 + 57t^4` |
| 16 | `49 + 292t + 348t^2 + 88t^3` |
| 17 | `20 + 84t + 54t^2` |
| 18 | `6 + 13t` |
| 19 | `1` |

The `t=0` plus profile is `[1, 6, 20, 49, 99, 172, 262, 355, 432, 475, 473, 427, 349, 257, 169, 98, 49, 20, 6, 1]`. There are `69708` admissible packets for which the plus and minus mandatory-mark sizes differ on that same packet. The bare simultaneous shell slide fails on `84897` of `96159` nonempty plus-marked packets.

## Checks

- Every principal-failure count is zero.
- Plus and minus full admissibility agree packet-by-packet.
- The aggregate plus and minus marked polynomials agree coefficientwise.
- The double-fork `t=0` profile agrees with its independent stored   quotient-closure profile.
