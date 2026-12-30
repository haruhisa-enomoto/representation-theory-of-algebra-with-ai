# Asymmetric boundary truncation: first post-global/post-transport control

Date: 2026-07-15T18:42:45+09:00
Command: `uv run python experiments/op-invariance/terminal_asymmetric_boundary_truncation.py`

Scope: one mechanism-guided candidate over `GF(2)`, with every killed packet on both exact 19-object QPA shores; not a census.

## Exact algebra and module certificate

The bound quiver is `1 <-> 2 <-> 3` with relations `aA=0`, `BbB=0`, and `Aa=bB`. It is the one-sided length-three boundary truncation selected to break the colored anti-isomorphism of the 21-module Auslander `k[x]/(x^3)` control.

QPA knitting terminates with exactly 19 indecomposables. The JSON records every dimension, top, and socle vector, the full split AR mesh, all AR arrows, and the projective/injective flags. The AR arrow graph is cyclic, both shores satisfy exact translation incidence, and neither shore has a graph source. Matching projective tops to unique injective socles derives `nu={0:3,1:4,2:1}`; this is not a guessed predecessor-label completion.

## Existing exact-corpus gate

| control | Q/S terms | Q/S global toggles | colored anti-isomorphisms | exclusion |
|---|---:|---|---:|---|
| `lollipop_dual` | 6/2 | `[0]` / `[4]` | 0 | global contraction on both shores |
| `kx4` | 0/0 | `[]` / `[]` | 1 | empty terminal family |
| `kx5` | 0/0 | `[]` / `[]` | 1 | empty terminal family |
| `nak2c3` | 4/4 | `[]` / `[]` | 2 | two special colored transports |
| `loop_two_exits` | 192/8 | `[1, 2]` / `[4, 5, 6]` | 0 | global contraction on both shores |

Thus none of the established nonempty cyclic controls reaches the post-global/post-special-transport gate.

## Terminal mechanism audit

The candidate has `3174/3160` Q/S terminal packets, charge `0/0`, no global sign-reversing coordinate, and no colored TQ anti-isomorphism. Completed translation sends 2865 Q terms to charge-preserving S terms, but is neither onto nor a terminal-family bijection. Among 1587 positive Q terms, 1433 have positive raw images; none has a unique canonical second-step relay, so the anchor-relative complement is the whole terminal family.
The relay ambiguity is uniform rather than sporadic: the 1433 raw anchors have respectively `4,5,6,7` valid second steps with multiplicities `64,73,562,734`.

| shore | mandatory frame `(a,x,z,b)` | frame edges/matching | unmatched signs | all Hamming edges/matching |
|---|---|---:|---:|---:|
| Q | `(8,3,16,11)` | 1560/1560 | 27+/27- | 17625/1587 |
| S | `(8,0,13,12)` | 1560/1560 | 20+/20- | 17609/1580 |

The signs in the `unmatched` column mean one list for each sign, not an orientation. The named mandatory-frame theorem therefore leaves 27 Q pairs and 20 S pairs outside its frame slice. This is a genuine structural-frame residual, but not a noncontractible terminal current: the full Hamming-one sign graph has a perfect matching on each shore. Those additional edges use a mask-dependent mixture of coordinates; the certificate does not promote that arbitrary matching to a natural chain mechanism.

For the explicitly ordered Hopcroft--Karp matching recorded by the verifier, the Q toggle-frequency histogram is `{'0': 812, '1': 240, '2': 172, '3': 58, '5': 44, '6': 44, '7': 32, '9': 47, '12': 14, '14': 38, '15': 32, '18': 54}`; only `58/1587` selected edges are certified Q-frame edges. The S histogram is `{'0': 1560, '3': 10, '5': 10}`; `1560/1580` selected edges are certified S-frame edges. The JSON further classifies every selected edge by coordinate and frame status. These frequencies depend on the chosen maximum matching; they are a priority-rule diagnostic, not a canonical invariant.

## Retired directed extension

The single chiral one-point extension of the charge-one `BA=0` preprojective-A3 quotient is included in the same verifier. Add `d:1->4` and impose `aA=Bb=BA=Ad=0`, `Aa=bB`. QPA knitting terminates with 16 indecomposables; its Q/S wall families have 224/50 terms, charge 0/0, and no colored TQ anti-isomorphism. But module coordinate 3 is a Q graph source and globally reverses all 224 Q terminal signs. The extension is therefore retired at the global-source gate.

## Exact OP check

Fac(A), Sub(A), and Fac(Aop) have the identical profile

`[1, 3, 7, 14, 22, 33, 44, 53, 61, 64, 62, 57, 49, 38, 28, 19, 11, 6, 3, 1]`

of total size `576`. Hence this candidate is neither an OP nor a weak-OP mismatch.

## Boundary reached

This is the first nonempty exact control in the audited set to survive global coordinates, colored TQ transport, completed-total transport, and the canonical anchor relay. It isolates a sharp next discriminator: either make the mask-dependent Hamming matching natural, or find a chiral actual AR sector whose sign graph itself has a Hall defect or nonzero component augmentation. No such genuinely noncontractible sector is claimed here.
