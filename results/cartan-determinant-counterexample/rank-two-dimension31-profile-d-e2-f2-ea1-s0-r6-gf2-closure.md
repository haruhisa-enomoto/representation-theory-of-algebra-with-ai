# Dimension-31 profile-D `(2,2,1,0,6)` binary bounded closure

Date: 2026-07-25T04:38:31+09:00
Agent: codex, with exact computation by `d31_profile_d_next5`
Status: proved/agent (top-socle and fifth-syzygy implications);
verified-computationally (complete finite census and QPA checks)

## Result and scope

In the binary dimension-31 profile-D frontier of Claim 125, every
presentation in the complete invariant stratum

```text
(dim e,dim f,dim E_a,s,forced-P dimension)=(2,2,1,0,6)
```

has global dimension greater than four. The stratum contains 15 cubic
orbits. This is a bounded exclusion: 735 target classes have infinite global
dimension, while the nine residual target classes are certified only beyond
the active bound.

Together with the previously closed 230 types, this advances the binary
profile-D boundary to 245 of 252 cubic types. Only seven rank-one types
remain.

## Exact census

The complete capacity and stabilizer computation gives

```text
cubic types                                      15
raw quadratic pairs                       6,357,015
pairs containing the forced cubic space       3,357
capacity-valid pairs                           1,291
homogeneous flags                              1,653
homogeneous flag orbits                          366
tail-gauge classes                            28,496
```

The preliminary top-socle partition marks 8,494 classes and leaves 20,002
residual classes. The maintained exact two-sided ideal calculation through
degree five checks all 28,496 classes and leaves

```text
dimension-31 truncated quotients               1,368
marked top-socle quotients                        735
residual quotients                                633
```

Untruncated QPA reconstructs all 1,368 quotients. It finds 744 genuine
target-profile classes: the 735 marked top-socle classes and nine residuals.
The other 624 are admissible and 31-dimensional with Loewy length six, but
have repository Cartan matrix `[[7,5],[10,9]]` instead of the target
`[[6,5],[11,9]]`.

The top-socle recurrence gives infinite global dimension for the 735 marked
target classes. The nine residual target classes are zero-tail algebras in
three cubic types. The maintained bounded right-global-dimension routine
computes a nonzero nonprojective fifth syzygy of simple zero in every case:

```text
right Omega^5 dimension vector    classes
(111,206)                               6
(171,316)                               3
```

Thus every residual has right projective dimension at least five, excluding
global dimension at most four. No PBW shortcut is used.

## Durable computation

The machine-readable evidence has the prefix
`rank-two-dimension31-profile-d-e2-f2-ea1-s0-r6-gf2`:

- `capacity.json`
- `homogeneous.json`
- `top-socle.json`
- `direct-validity.json`
- `qpa-filter.json`
- `bounded-qpa.json`

The bounded driver and cross-artifact verifier are in
[`rank-two-dimension31-profile-d-e2-f2-ea1-s0-r6-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e2-f2-ea1-s0-r6-gf2/).
The earlier maintained capacity, homogeneous, top-socle, exact-ideal, and
QPA-filter programs supply the other stages and are named in the artifact
commands.

The computation uses `GF(2)`, repository left-to-right path translation, the
Python `qpa` binding / `qpa-rust 0.1.0`, and right modules for the bounded
resolution. QPA preflight, Ruff, bytecode compilation, and the complete
cross-artifact audit pass.
