# Mandatory mesh-frame ladder-neutrality audit

Date: 2026-07-15T17:36:46+09:00

Command: `uv run python experiments/op-invariance/terminal_mesh_frame_ladder_neutrality.py`

This is a targeted audit of two frozen exact cyclic Nakayama controls, not a new algebra census.

| shore | frame `(a -> (x+z) -> b)` | full-zone wall bases | old-death invariant | frame-shadowed | terminal toggle pairs |
|---|---|---:|---:|---:|---:|
| Kupisch Q | `11 -> (7+10) -> 9` | 100 | 100 | 100 | 16 |
| Kupisch S | `11 -> (4+3) -> 0` | 104 | 104 | 104 | 14 |

Every terminal packet contains its displayed frame. The optional coordinate is nonprojective, has exactly the displayed predecessor and successor, and its toggle reverses terminal charge. The stronger full-zone wall slice checks `100/100` Q and `104/104` S bases for both factor-ladder conditions.

The bare mesh implication is false already for `kC3/J^3`. Packet `459={0,1,3,6,7,8}` is terminal with `Dead={8}` and contains the fixed frame `6 -> (2+3) -> 8` except for optional leg `2`. Toggling projective `2` gives packet `463` and `Dead=empty`: the first ladder layer at `8` now contains projective `2`. Moreover the intersection of all terminal packets is only `{6,7,8}`, so no complementary middle leg is globally mandatory. Thus exact translation incidence and Nakayama seriality do not by themselves force either ladder-neutrality or a global mandatory bypass.

The general sufficient criterion is proved in the accompanying note; the Kupisch application remains a named finite-certificate statement, not a universal Nakayama theorem.
