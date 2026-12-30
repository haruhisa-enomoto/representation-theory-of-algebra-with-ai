# Native construction of the four-shift square

Date: 2026-10-27 14:26:49 JST
Agent: /root/canonical_engineering; promoted by /root
Status: verified-computationally over Q, at α=β=2, in the finite scope below.

The [mathematical construction](../../threads/commutative-auslander-reiten/notes/2026-10-27-142649-four-shift-square-and-complete-resolution.md) defines a ring R=G_α⊗B_β
and matrices T_n of size eight for every integer n. The separate symbolic
argument proves that they form a minimal complete resolution. This finite
certificate verifies its specified algebra and module and two consecutive
zero products; it is not an all-degree Ext computation.

## Input, conventions and output

The program constructs the commutative ring from nine generators and its
quadratic relations. The coefficient and Gorenstein factors are presented
in the mathematical note. The saved T₀,T₁,T₂ are column-convention matrices;
their columns become relation images in QPA right modules. Commutativity
identifies this with the source's left-module convention.

| Invariant | Native result |
|---|---|
| Ring dimension | 96 |
| Ring radical layers | (1,9,28,36,19,3) |
| Ring socle dimension | 3 |
| Products | T₀T₁=T₁T₂=0 |
| M=coker T₁ dimension | 384 |
| Module radical layers | (8,64,160,128,24) |
| Module top and socle dimensions | 8 and 24 |
| Coefficient-module rank | 48 |
| Explicit coefficient basis-map rank | 384 |

The coefficient-freeness check lifts the twelve basis words from each fiber
summand, multiplies by the eight coefficient basis elements, and verifies
the resulting 384-dimensional basis map natively.

## Regeneration and replay

Backend: qpa-rust 0.2.1, using exact rational arithmetic. The engine version
is recorded at runtime; the routine QPA preflight passed. The program reads
no paper source and imports no other experiment.

```bash
uv run python experiments/commutative-auslander-reiten/js_four_shift_square.py --generate data/commutative-auslander-reiten/js-four-shift-square.json
uv run python experiments/commutative-auslander-reiten/js_four_shift_square.py --verify data/commutative-auslander-reiten/js-four-shift-square.json
```

The generator and targeted replay each completed in approximately 133
seconds. Replay compares all three matrix fields against the encoded
parameter recipe, reconstructs the native quotient and cokernel, and
compares every saved mathematical invariant. Changing the first coefficient
of T₁ from 1 to 2 was rejected with `certificate mismatch: D1` before the
costly cokernel construction. Replay uses the same engine; it is a consistency
check, not an independent mathematical implementation.

Local certificate: `data/commutative-auslander-reiten/js-four-shift-square.json`, 1651 bytes.
SHA256: `6aaeb41e917da4d4678468564120f90faa394d805b99c21f94c3b046cd8210ac`.
Schema: `js-four-shift-square-v1`.
The file is ignored by Git; the program supplies deterministic regeneration.

The proved self-Ext value 448 in every degree n≥6 belongs to the separate
agent argument linked by the construction note. It is not a numerical
extrapolation or a result of this finite verification.
