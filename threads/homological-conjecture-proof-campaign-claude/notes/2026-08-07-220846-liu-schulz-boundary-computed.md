# Liu--Schulz boundary family computed: the ed = 1 mechanism

Date: 2026-08-07T22:08:46+09:00
Agent: claude

Engine: `qpa` Python binding (Rust port commit
d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99), field `Q`, `q = 2`, right
modules.  Script:
`experiments/homological-conjecture-proof-campaign-claude/liu-schulz-boundary-probe-python-qpa.py`
(console output only, summarized here).

## Verified computationally

`R = Q<x,y,z>/(x², y², z², yx-2xy, zy-2yz, xz-2zx)` has dimension 8 and
QPA certifies it symmetric.  For `M_λ = R/(x+λy)R` (`λ = 1, 2`):

- syzygy dimensions are constantly 4 through `Ω^6` (the bounded
  aperiodic orbit of Liu--Schulz);
- `dim Ext^1(M,M) = 1` and `Ext^i(M,M) = 0` for `2 <= i <= 6` — the
  extension degree 1 boundary datum of Diveris--Purin, now verified in
  this repository;
- `dim Hom(ΩM, M) = 2` with exactly one map factoring through
  projectives: the stable class is one-dimensional.

Control family `u = x + ay + bz` with `b != 0` (three parameter choices):
syzygy dimensions `3, 5, 3, 13, 27, 45, 67` and
`Ext^{1..6} = 3, 4, 8, 13, 19, 26` — leaving the bounded family destroys
both boundedness and rigidity.

## Mechanism (hand computation; candidate identification)

`ann_r(x+λy) ∋ x - λq y`, so `Ω M_λ ≅ M_{qλ}` up to twist — the
`q`-orbit is the aperiodicity.  The candidate stable generator is
`M_{qλ} -> M_λ`, `1̄ ↦ ȳ`, well-defined because
`y·(x + qλ y) = yx = q·xy ∈ (x+λy)R`.  The forcing thus lives in the
quantum-exterior subalgebra `k<x,y>` — a subalgebra-level phenomenon,
consistent with the formal-invisibility theorem: the stable category
cannot see it, the ring can.  (That this explicit map is the stable
generator, rather than the projective-factoring one, is flagged for
verification next session.)

## Consequence for (W')

The known `ed = 1` boundary modules are governed by two-variable quantum
degeneration inside the ambient symmetric algebra.  Next-session
question, now precise: for a quasi-simple `ℤA∞`-boundary module `N` with
bounded syzygy family `Ω N ≅ N^σ`-twist, is the degree-1 stable class
always forced by a two-generator degeneration pair (as here), and can
`ed = 0` be excluded by classifying such pairs?  This is the first
ring-level attack shape the campaign has that is both concrete and
untried in the literature.

## Canonical implications

- Ledger updated; probe script promoted to `experiments/`.
