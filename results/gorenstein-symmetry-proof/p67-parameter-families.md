# How `id` varies in a one-parameter family over GF(2^m)

Date: 2026-08-01
Thread: gorenstein-symmetry-proof (stratum P-67, claim 74(i))
Status: verified-computationally, closed scope; 4 families x 4 fields
= 16 cells, 60 parameter values, 0 cells contradicting the prediction

## What is being tested

Theorem P67-1 reduces GSC to finite base fields with two specialisation
steps of opposite type:

- `pd = ∞` at the generic point is a decreasing family of CLOSED
  conditions and propagates to every point (Lemma P67-2);
- `pd ≤ n` at the generic point is an OPEN condition and survives on a
  dense open only (Lemma P67-3).

A finite field has no generic point, so the visible shadow is: in a
family defined over the prime field, the parameters with finite `id`
are the points of a FIXED Zariski open subset of the parameter line, so
the exceptional class must stay BOUNDED as the field grows while the
majority class scales with `2^m`. An exceptional class growing with the
field would contradict the semicontinuity the theorem rests on.

## Exact scope

Four parameterised presentations, every scalar `q ∈ GF(2^m)` including
`q = 0` (the degenerate member is where an open condition is allowed to
fail, so it is the predicted location of the exception), for
`m = 1,2,3,4`. `id(_AA)` and `id(A_A)` through the thread's standard
test `bounded_pd_by_syzygy_termination(dual_regular_module(·), 6,
dimension_cap=150)`; `None` means not shown finite within that bound.

| family | relations (plus all paths of length 3) | dim |
| --- | --- | --- |
| `quantum-exterior` | `x²`, `y²`, `xy + q·yx` | 4 |
| `loops-xx-minus-yx` | `x² + q·yx`, `y²`, `xy` | 4 |
| `cycle-with-loop` | `ab + q·x²` | 9 |
| `cycle-with-loop-plus-ba` | `ab + q·x²`, `ba` | 8 |

| family | GF(2) | GF(4) | GF(8) | GF(16) | exceptional class |
| --- | --- | --- | --- | --- | --- |
| `quantum-exterior` | 1 finite, 1 not | 3, 1 | 7, 1 | 15, 1 | `{q = 0}`, size 1 at every field |
| `loops-xx-minus-yx` | 0 finite | 0 | 0 | 0 | none |
| `cycle-with-loop` | 0 finite | 0 | 0 | 0 | none |
| `cycle-with-loop-plus-ba` | 0 finite | 0 | 0 | 0 | none |

Runtime 50.2 s for all 16 cells.

## Outcome

- **The prediction holds where it has content.** In the quantum
  exterior family the finite-`id` class is exactly `GF(2^m) \ {0}` —
  size `1, 3, 7, 15` — and the exceptional class is the single point
  `q = 0` at every field size. That is the shape Lemma P67-3 forces: a
  fixed open subset of the parameter line, cut out by `q ≠ 0`.
- **The exceptional member is provably infinite, not merely capped.**
  At `q = 0` the algebra is `k⟨x,y⟩/(x²,y²,xy)`, local of dimension 4
  with two-dimensional socle against a simple top, hence not
  self-injective; Theorem P65-2 then gives `id(_AA) = ∞` outright. So
  the `None` in that cell is a proof, not a bound.
- **The other three families are constant in `q`**, so they neither
  confirm nor contradict; they are reported to keep the scope exact.
- **No cell shows an exceptional class growing with `2^m`.** 60 of 60
  parameter values behave as the theorem requires.

## Honest limits

- This is a consistency check, not evidence for Theorem P67-1: the
  theorem is proved in the note, and no finite-field computation can
  see a generic point. What a run of this shape COULD have done is
  falsify the semicontinuity — it did not.
- Two further families in the script (`ringel-zhang`, `loops-xy-only`)
  were dropped from the extension-field scan on cost: the engine's
  arithmetic over `GF(2^m)`, `m ≥ 2`, runs about two orders of
  magnitude slower than over `GF(2)`, and the six-dimensional local
  algebras with growing syzygies need ~29 s per parameter over `GF(4)`
  alone. Their `GF(2)` values were measured and agree with claim 49(c)
  (`id = ∞` on both sides).
- `GF(2)` has only two parameter values, so "majority" there is a tie;
  the per-parameter profile in the JSON is the unambiguous record.

## Reproduce

```text
uv run python experiments/gorenstein-symmetry-proof/p67-specialisation-of-injective-dimension.py \
  --degrees 1,2,3,4 \
  --families quantum-exterior,loops-xx-minus-yx,cycle-with-loop,cycle-with-loop-plus-ba \
  --bound 6 --dimension-cap 150 \
  --out data/gorenstein-symmetry-proof/p67-parameter-families-gf2.json
```

Engine: the Rust QPA port through its Python binding (`qpa-rust`).
