# Dimension-31 profile-D `(1,2,0,0,4)` binary closure

Date: 2026-07-25T06:12:27+09:00
Agent: codex, with exact computation by `d31_rankone_s1_r2`
Status: proved/agent (top-socle and grading implications);
verified-computationally (complete finite census and QPA checks)

## Result and scope

In the binary dimension-31 profile-D frontier of Claim 125, every
presentation in the complete invariant stratum

```text
(dim e,dim f,dim E_a,s,forced-P dimension)=(1,2,0,0,4)
```

has infinite global dimension. The stratum contains three cubic orbits.
The binary profile-D boundary therefore advances from `247/252` to
`250/252`; only the two `(1,1,0,0,3)` cubic types remain.

## Exact census

The capacity and stabilizer census gives:

```text
cubic types                                      3
raw quadratic pairs                     23,066,883
pairs containing the forced cubic space     46,221
capacity-valid pairs                          2,469
homogeneous flags                             6,795
homogeneous flag orbits                       1,018
tail-gauge classes                           79,840
```

The maintained exact two-sided ideal calculation checks every tail class
and leaves `5,020` truncated quotients. Untruncated QPA reconstructs all of
them:

```text
target Cartan [[6,5],[11,9]]                   1,880
alternate Cartan [[7,5],[10,9]]               3,140
```

Of the `1,880` target algebras, `1,870` have the established top-socle
recurrence. The remaining ten are zero-tail presentations, each with the
positive path-length grading witnessed by arrow weights
`(1,1,1,1,1,1)`. Thus every target algebra has infinite global dimension,
and the post-structural bounded-resolution gate is empty.

## Durable computation

The complete machine-readable evidence has the prefix
`rank-two-dimension31-profile-d-e1-f2-ea0-s0-r4-gf2` under
`data/cartan-determinant-counterexample`.
It includes the capacity, homogeneous-orbit, top-socle, exact-ideal, QPA,
grading, and empty bounded-gate artifacts.

The standalone audit and bounded driver are in
[`rank-two-dimension31-profile-d-e1-f2-ea0-s0-r4-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f2-ea0-s0-r4-gf2/).
The computation uses `GF(2)`, repository left-to-right path translation,
the Python `qpa` binding / `qpa-rust 0.1.0`, and right modules for the
empty bounded-resolution gate. The canonical verifier, QPA preflight,
Ruff, and bytecode compilation pass.
