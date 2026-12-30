# Dimension-31 profile-D `(1,1,1,1,2)` binary closure

Date: 2026-07-25T05:39:42+09:00
Agent: codex, with exact computation by `d31_rankone_s1_r2`
Status: proved/agent (top-socle implication);
verified-computationally (complete finite census and QPA checks)

## Result and scope

In the binary dimension-31 profile-D frontier of Claim 125, every
presentation in the complete invariant stratum

```text
(dim e,dim f,dim E_a,s,forced-P dimension)=(1,1,1,1,2)
```

has infinite global dimension. The stratum contains one cubic orbit.

Together with the previously closed 246 types, this advances the binary
profile-D boundary to 247 of 252 cubic types. Five rank-one types remain:

```text
(1,1,0,0,3): 2 types
(1,2,0,0,4): 3 types.
```

## Exact census

The complete capacity and stabilizer computation gives:

```text
cubic types                                        1
raw quadratic pairs                       31,499,937
pairs containing the forced cubic space    7,688,961
capacity-valid pairs                           19,705
homogeneous flags                             100,863
homogeneous flag orbits                           714
tail-gauge classes                             68,448
```

The preliminary top-socle partition marks 22,826 classes and leaves 45,622
residual classes. The maintained exact two-sided ideal calculation checks
all 68,448 classes and leaves:

```text
exact truncated quotients                      18,288
marked top-socle quotients                       7,064
residual quotients                              11,224
```

Untruncated QPA reconstructs all 18,288 exact survivors. Exactly two have
dimension 31, Loewy length six, and the target repository Cartan matrix
`[[6,5],[11,9]]`; both are among the marked top-socle classes. Their
representative keys are `(flag 24,q=512,tail=128)` and
`(flag 27,q=512,tail=128)`.

The other 18,286 survivors split as follows:

```text
QPA outcome                                             classes
nonadmissible                                             1,653
dim 31, LL 6, Cartan [[6,6],[10,9]]                       2,325
dim 31, LL 6, Cartan [[7,6],[9,9]]                       11,064
dim 32, LL 7, Cartan [[6,6],[10,10]]                      3,169
dim 32, LL 7, Cartan [[7,6],[10,9]]                          75
```

The top-socle recurrence gives infinite global dimension for both genuine
target algebras. There is therefore no residual target class requiring a
bounded resolution; the bounded-QPA artifact records the exact empty input.

## Durable computation

The machine-readable evidence has the prefix
`rank-two-dimension31-profile-d-e1-f1-ea1-s1-r2-gf2`:

- `capacity.json`
- `homogeneous.json`
- `top-socle.json`
- `direct-validity.json`
- `qpa-filter.json`
- `bounded-qpa.json`

The bounded driver and cross-artifact verifier are in
[`rank-two-dimension31-profile-d-e1-f1-ea1-s1-r2-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e1-f1-ea1-s1-r2-gf2/).
The maintained capacity, homogeneous, top-socle, exact-ideal, and QPA-filter
programs supply the other stages and are named in the artifact commands.

The computation uses `GF(2)`, repository left-to-right path translation, the
Python `qpa` binding / `qpa-rust 0.1.0`, and right modules for the empty
bounded-resolution gate. QPA preflight, Ruff, bytecode compilation, and the
complete cross-artifact audit pass.
