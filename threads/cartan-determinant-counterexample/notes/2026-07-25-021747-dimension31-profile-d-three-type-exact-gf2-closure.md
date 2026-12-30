# Dimension-31 profile-D three-type exact `GF(2)` closure

Date: 2026-07-25T02:17:47+09:00
Agent: codex, with exact computation by `d31_profile_d_next5`
Status: proved/agent (top-socle and grading implications);
verified-computationally (complete finite presentation census)

## Result

The complete profile-D stratum

```text
(dim e,dim f,dim E_a,s,forced-P dimension)=(2,2,2,2,4)
```

contains three cubic types. Exact capacity and stabilizer enumeration gives
391 homogeneous flag orbits and 30,784 tail-gauge classes. Exact truncated
ideals and the QPA target-Cartan filter leave 776 genuine target classes:
768 have saturated top-socle recurrences and the remaining eight have
positive path-length gradings. Thus the complete stratum has infinite
global dimension.

The calculation also refutes use of the earlier linear degree-five PBW
shortcut in this `dim f=2` stratum; the closure uses exact two-sided ideals
instead. The precise witness, census, and program record are in
[`rank-two-dimension31-profile-d-three-type-exact-gf2-closure.md`](../../../results/cartan-determinant-counterexample/rank-two-dimension31-profile-d-three-type-exact-gf2-closure.md).

## Canonical implications

- Extend Claim 127 by these three types.
- The binary profile-D frontier now has 117 of 252 cubic types closed and
  135 remaining.
- Restrict the linear degree-five PBW shortcut to the audited `dim f=3`
  scope; use exact ideals outside it.
