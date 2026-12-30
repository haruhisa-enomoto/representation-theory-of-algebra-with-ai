# Dimension-31 profile-D `(1,1,1,0,3)` binary bounded closure

Date: 2026-07-25T04:58:37+09:00
Agent: codex, with exact computation by `d31_profile_d_next5`
Status: proved/agent (top-socle and fifth-syzygy implications);
verified-computationally (complete finite census and QPA checks)

## Result and scope

In the binary dimension-31 profile-D frontier of Claim 125, every
presentation in the complete invariant stratum

```text
(dim e,dim f,dim E_a,s,forced-P dimension)=(1,1,1,0,3)
```

has global dimension greater than four. The stratum contains one cubic
orbit. This is a bounded exclusion: 980 target classes have infinite global
dimension, while the six residual target classes are certified only beyond
the active bound.

Together with the previously closed 245 types, this advances the binary
profile-D boundary to 246 of 252 cubic types. Six rank-one types remain:

```text
(1,1,0,0,3): 2 types
(1,1,1,1,2): 1 type
(1,2,0,0,4): 3 types.
```

## Exact census

The complete capacity and stabilizer computation gives:

```text
cubic types                                       1
raw quadratic pairs                      31,499,937
pairs containing the forced cubic space     100,905
capacity-valid pairs                           1,505
homogeneous flags                              5,615
homogeneous flag orbits                          510
tail-gauge classes                            47,936
```

The preliminary top-socle partition marks 15,816 classes and leaves 32,120
residual classes. The maintained exact two-sided ideal calculation through
degree five checks all 47,936 classes and leaves:

```text
dimension-31 truncated quotients               4,018
marked top-socle quotients                        980
residual quotients                              3,038
```

Untruncated QPA reconstructs all 4,018 quotients. It finds 986 genuine
target-profile classes: the 980 marked top-socle classes and six residuals.
The other 3,032 are admissible and 31-dimensional with Loewy length six, but
have repository Cartan matrix `[[7,5],[10,9]]` instead of the target
`[[6,5],[11,9]]`.

The top-socle recurrence gives infinite global dimension for the 980 marked
target classes. The maintained bounded right-global-dimension routine
computes a nonzero nonprojective fifth syzygy of simple zero in every
residual:

```text
right Omega^5 dimension vector    classes
(111,206)                               3
(171,316)                               3
```

Thus each residual has right projective dimension at least five, excluding
global dimension at most four. No PBW shortcut is used.

## Durable computation

The machine-readable evidence has the prefix
`rank-two-dimension31-profile-d-e1-f1-ea1-s0-r3-gf2`:

- `capacity.json`
- `homogeneous.json`
- `top-socle.json`
- `direct-validity.json`
- `qpa-filter.json`
- `bounded-qpa.json`

The bounded driver and cross-artifact verifier are in
[`rank-two-dimension31-profile-d-e1-f1-ea1-s0-r3-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea1-s0-r3-gf2/).
The maintained capacity, homogeneous, top-socle, exact-ideal, and QPA-filter
programs supply the other stages and are named in the artifact commands.

The computation uses `GF(2)`, repository left-to-right path translation, the
Python `qpa` binding / `qpa-rust 0.1.0`, and right modules for the bounded
resolution. QPA preflight, Ruff, bytecode compilation, and the complete
cross-artifact audit pass.
