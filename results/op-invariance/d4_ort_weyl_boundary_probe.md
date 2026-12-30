# Outward D4 ORT/Weyl boundary pairing

Date: `2026-07-11T20:05:56+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/d4_ort_weyl_boundary_probe.py`

Scope: exact outward hereditary `D4`, reconstructed from the certified Horn
rules in `data/op-invariance/leaf_boundary_rotation_probe.json`.  Right-module convention.  On both
sides the ORT label is the missing-set label, so
`closed-set size = 12 - ell(w)`.

Let `0` be the central node and `1,2,3` the arms.  The outward ORT Coxeter
word and its opposite are

`c_Q=s1 s2 s3 s0`,  `c_S=c_Q^-1=s0 s3 s2 s1`.

The module slots in `c_Q^3` are

`[1,2,3,0 | 9,10,11,8 | 5,6,7,4]`;

the `c_S^3` slots are their literal reverse.

For arm `r`, let `u_r` be the ordered product of the five `c_Q^3` positions
whose modules are active on that arrow.  The calculation gives

| arm | active Q positions | `u_r` | active S positions | S threshold |
|---:|---|---|---|---|
| 1 | `3,5,6,7,8` | `s0 s2 s3 s0 s1` | `3,4,5,6,8` | `u_1^-1` |
| 2 | `3,4,6,7,9` | `s0 s1 s3 s0 s2` | `2,4,5,7,8` | `u_2^-1` |
| 3 | `3,4,5,7,10` | `s0 s1 s2 s0 s3` | `1,4,6,7,8` | `u_3^-1` |

Each threshold has length five.  Exactly:

`arm r is not hit by Q_w  iff  u_r <=_Bruhat w`,

`arm r is not hit by S_y  iff  u_r^-1 <=_Bruhat y`.

Every interval has 48 elements and relative-length profile
`[1,4,8,11,11,8,4,1]`, the `A3 disjoint-union A1` Poincare profile.

Since inversion preserves Coxeter length and Bruhat order, the canonical map

`Q_w -> S_(w^-1)`

preserves rank and the complete labelled three-bit arm-hit vector on all 192
Weyl elements.  It therefore preserves every exact Boolean hit pattern,
including the all-three-arms-hit locus.

In ORT's direct subclosed coordinate `x -> C(Pi/I_x)`, the same target is
`x=w w0`.  This uses direct-side size `ell(x)`; multiplication by `w0` must
not be mistaken for a rank-preserving map when both sides use missing-set
coordinates.

Controls: identity fails the hit vector on 80 of 192 elements, and
`w0`-conjugation is identity because `w0=-1` is central.  Conjugation by any
simple reflection changes length on 88 elements.  The successful inversion
pairing is global and necessarily nonmonotone; it is not a composition of
three leaf rotations.

Inversion intertwines left multiplication on Q labels with right
multiplication on S labels: `(s_i w)^-1=w^-1 s_i`.  Thus Coxeter braid
relations survive on the ambient 192 labels, but the generators change rank
and can change arm-hit bits, so they do not act on the rank-and-hit refined
boundary itself.
