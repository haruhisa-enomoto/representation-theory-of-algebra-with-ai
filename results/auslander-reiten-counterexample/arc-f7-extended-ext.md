# The F_7 witness has a nonzero fifth self-extension

Date: 2026-10-11T18:48:39+09:00
Agent: OpenAI coding agent
Status: verified-computationally over F_7 through self-Ext degree five, including a native basis-returning confirmation of the nonzero group

## Conclusion

Let Lambda_7 and Z_7 be the coefficientwise reductions modulo seven of the
[published rational algebra relations](arc-expanded-bound-quiver.md) and
[published left-module matrices](arc-expanded-witness.md). Their dimensions
are 7708 and 110 respectively. This report assumes familiarity with quivers,
modules, syzygies, and Ext.

The enlarged ordinary-QPA calculation gives:

| Degree n | dim_(F_7) Ext^n_(Lambda_7)(Z_7,Z_7) |
|---|---:|
| 1 | 0 |
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| **5** | **1** |

**The displayed F_7 module is therefore not an ARC witness.** The first
nonzero positive self-Ext occurs in degree five. This resolves the uncertainty
left by the [initial three-degree window](arc-finite-field-ext.md) for this
particular pair, not the existence of other finite-field counterexamples or
other witnesses over Lambda_7.

The intended window was degrees 1–6, with an early stop at the first nonzero
self-Ext. Degree six was not computed: the obstruction was found and confirmed
in degree five. The regular-target groups were not retried, and their values
are not needed to exclude this witness. No finite-field ARC counterexample
has been established.

## Direct computation and confirmation

The backend is Python QPA, qpa-rust 0.2.1, with exact F_7 arithmetic. It
completed the full ordinary quotient Groebner calculation, computed algebra
dimension 7708, accepted the 110-dimensional module in the checked constructor,
and again computed endomorphism-space dimension 13.

Write Omega for the native minimal syzygy operation. The degree-five source
for dimension shifting was the directly constructed module Omega^4 Z_7,
of dimension 3636. The two native calls returned

```python
Omega4_Z7.ext1_dimension(Z7) == 1

extension = Omega4_Z7.ext1(Z7)
extension.dimension == 1
len(extension.basis) == 1
```

Thus the representative-producing route confirms the dimension-only answer.
Its representative is a map Omega^5 Z_7 -> Z_7 modulo maps extending to the
projective cover of Omega^4 Z_7. The log records its basis count, not an
expanded coefficient list for that representative. These are two APIs in the
same engine, not mathematically independent implementations.

All earlier self-Ext values were also computed by the native dimension API.
No special triangular-algebra formula, supplied Groebner basis, precomputed
resolution, or indirect all-degree proof was used. This is a finite
computation, not an independent audit of the rational counterexample argument.

## Module data and conventions

In vertex order L0,L1,L2,L3,U0,U1,U2,U3, the constructed modules have:

| Module | Dimension vector | Total |
|---|---|---:|
| Z_7 | (26,30,40,13,0,0,0,1) | 110 |
| Omega Z_7 | (256,256,400,153,6,2,8,5) | 1086 |
| Omega^2 Z_7 | (422,354,632,285,10,14,16,3) | 1736 |
| Omega^3 Z_7 | (678,610,1024,439,18,22,24,7) | 2822 |
| Omega^4 Z_7 | (870,786,1320,563,30,26,32,9) | 3636 |

The first minimal syzygy is nonzero, so the module remains nonprojective.
Indecomposability was not checked. The supplied coefficient denominators have
LCM 12 and are invertible modulo seven.

The public matrices act on columns and use one-based sparse indices. Paths
multiply in traversal order. The program reverses paths and arrows and
transposes the matrices to realize the left module as a QPA right module over
Lambda_7^op. It retains the original vertex and arrow orders.

Together with the earlier F_5 computation, the displayed witness is now
excluded at both tested primes: its first nonzero positive self-Ext has degree
three at 5 and degree five at 7. No pattern for other primes is asserted, and
the existing infinite-multiplicative-order-field claims are unchanged.

## Resource allowance and timings

The owner requested a larger F_7 window. The program's mathematical calls
were unchanged; resource guards were made configurable. This run used a
900-second alarm per native operation, a 24 GiB address-space guard, disabled
core dumps, and a 5400-second outer safety timeout. The earlier defaults of
180 seconds and 16 GiB remain available and unchanged.

Program-reported stage times:

| Stage | Seconds |
|---|---:|
| Full quotient with Groebner basis | 9.631 |
| Ext^4 self, dimension only | 169.444 |
| Ext^5 self, dimension only | 374.629 |
| Ext^5 self, basis-returning confirmation | 392.033 |

The last successful event was emitted at elapsed 1071.627 seconds. The full
command recorded wall time 19:03.71 and peak RSS 2,968,980 KiB (about 2.83 GiB),
including process setup and teardown in the command measurement. It exited
normally with status zero. No time or memory guard was hit.

## Reproduction and local output manifest

Program: [compute_arc_finite_field_ext.py](../../experiments/auslander-reiten-counterexample/compute_arc_finite_field_ext.py).
The runtime records qpa-rust 0.2.1; Python was 3.12 and the `qpa` preflight
passed. This run used the same local inputs as the previous computations:

- `data/auslander-reiten-counterexample/arc-explicit-presentation.json`, SHA-256
  `e71ae5226be420df18d779bf6169b3cdde3a98975ed92e9934aeaa5c781f4b93`.
- `data/auslander-reiten-counterexample/arc-explicit-witness.json`, SHA-256
  `48b7cf82f8b1d84f7c9fcbcceb8ba8335c2b16fa93253debc18089fc644a97e3`.

Their regeneration is documented in the [algebra manifest](arc-explicit-presentation.md)
and [witness manifest](arc-explicit-witness.md). From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
timeout --signal=TERM --kill-after=10s 5400s /usr/bin/time -v \
  uv run python experiments/auslander-reiten-counterexample/compute_arc_finite_field_ext.py \
  --prime 7 --degrees 6 --stage-timeout 900 --memory-gib 24 --representatives \
  > data/auslander-reiten-counterexample/arc-f7-extended-ext.jsonl \
  2> data/auslander-reiten-counterexample/arc-f7-extended-ext.stderr
```

Local outputs:

- `data/auslander-reiten-counterexample/arc-f7-extended-ext.jsonl` — 43 flushed
  events recording inputs, guards, completed dimensions, syzygies, all five
  self-Ext values, and the one-element degree-five basis. SHA-256:
  `0ad216f1b1051c5cd2adb4921dc1646684dfd8d5022709636cf981641303f889`.
- `data/auslander-reiten-counterexample/arc-f7-extended-ext.stderr` — command,
  resources, and normal exit. SHA-256:
  `d9c3854015941b1eba3dd3a92b2a12084375f30e02c7e2734dd66d623c717f33`.

The final `stopped` event means the requested early stop at a confirmed nonzero
self-Ext, not an operational failure. There is no degree-six result. The saved
outputs were copied unchanged from the run's scratch logs. Timings and memory
readings can change on regeneration. Input and output hashes, the complete
finite result sequence, basis count, exit status, and report links were
checked before recording; no second full discovery run was required.
