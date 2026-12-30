# Dimension-31 profile-D `(2,2,0,0,6)` binary closure

Date: 2026-07-25T04:21:58+09:00
Agent: codex, with exact computation by `d31_profile_d_next5`
Status: proved/agent (top-socle implication);
verified-computationally (complete finite census and QPA target checks)

## Result and scope

In the binary dimension-31 profile-D frontier of Claim 125, every
presentation in the complete invariant stratum

```text
(dim e,dim f,dim E_a,s,forced-P dimension)=(2,2,0,0,6)
```

has infinite global dimension. The stratum contains 32 cubic orbits.

Together with the previously closed 198 types, this advances the profile-D
boundary to 230 of 252 cubic types. The remaining 22 consist of the 15 types
in `(2,2,1,0,6)` and seven rank-one types.

## Exact census

For a forced cubic space `W`, containment

```text
W <= (E tensor X) intersect (X tensor F)
```

is equivalent to requiring the left-factor contractions of `W` to lie in
`E` and the right-factor contractions to lie in `F`. The capacity program
uses these least required factor spaces and then enumerates every compatible
quadratic pair. Its output is

```text
cubic types                                      32
raw quadratic pairs                      13,561,632
pairs containing the forced cubic space         550
capacity-valid pairs                             546
homogeneous flags                              1,554
homogeneous flag orbits                          362
tail-gauge classes                            21,824
```

There are 28 flag orbits with 16 tail classes and 334 with 64. The
preliminary top-socle partition marks 6,372 classes and leaves 15,452
residual classes.

The maintained exact two-sided ideal calculation through degree five checks
all 21,824 classes and leaves

```text
dimension-31 truncated quotients               2,864
marked top-socle quotients                        224
residual quotients                              2,640
```

Untruncated QPA reconstructs all 2,864 quotients. Exactly the 224 marked
classes have the target repository Cartan matrix `[[6,5],[11,9]]`. Every
one of the other 2,640 is admissible, has dimension 31 and Loewy length six,
but has repository Cartan matrix `[[7,5],[10,9]]`, so it lies outside
profile D.

The top-socle recurrence splits a simple from a second syzygy over the
algebra or its opposite. Hence all 224 genuine target-profile algebras have
infinite global dimension. No PBW shortcut or bounded-resolution inference
is used.

## Durable computation

The machine-readable evidence has the prefix
`rank-two-dimension31-profile-d-e2-f2-ea0-s0-r6-gf2`:

- `capacity.json`
- `homogeneous.json`
- `top-socle.json`
- `direct-validity.json`
- `qpa-filter.json`

The stratum capacity program and cross-artifact verifier are in
[`rank-two-dimension31-profile-d-e2-f2-ea0-s0-r6-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e2-f2-ea0-s0-r6-gf2/).
The middle stages reuse the maintained homogeneous, top-socle, exact-ideal,
and QPA-filter programs named in the artifact commands.

The QPA gate uses the Python `qpa` package backed by `qpa-rust 0.1.0` over
`GF(2)`, with repository left-to-right path translation; it performs
quotient and Cartan checks, not module computations. QPA preflight, Ruff,
bytecode compilation, and the complete cross-artifact verifier pass.
