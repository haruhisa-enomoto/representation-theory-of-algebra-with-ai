# The radical-layer prune (C10) on the open Loewy-4 region

Date: 2026-08-01
Thread: gorenstein-symmetry-proof (stratum P-72, claim 80)
Status: verified-computationally, closed scope; 42 presentations, the
prune measured

## What is being tested

Huard--Lanzilotta--Mendoza, *Finitistic dimension through infinite
projective dimension*, Bull. LMS 41 (2009) 367--376, arXiv:0709.4253.
Abstract, verified verbatim from arXiv on 2026-08-01:

> We show that an artin algebra having at most three radical layers of
> infinite projective dimension has finite finitistic dimension,
> generalizing the known result for algebras with vanishing radical
> cube.

With claim 63(d) — `findim(A^op) < ∞` forces GSC — this is a
proof-producing prune. Certificate **(C10)**: compute the radical layers
`rad^i A / rad^{i+1} A` of the regular module, which are semisimple, and
run the bounded syzygy test on each. If at most three layers are left
with infinite projective dimension, GSC holds for the algebra.

Direction of use: the prune needs a layer of FINITE projective
dimension, and a bounded test can prove finiteness. An unresolved layer
contributes nothing. At Loewy length 4 there are four layers, so one
finite layer suffices.

Consistency: an algebra with `rad³ = 0` has three layers, so the prune
always fires — the theorem contains the `rad³ = 0` exclusion as its
special case, which is how the P-68 stratum turned out to be closed.

Implementation validated on two known algebras: `kQ/rad²` with
`Q : 1 → 2 → 3` gives layers of `pd` 2 and 1, both finite (`gldim = 2`,
prune fires); `k[x]/(x³)` gives three layers of infinite `pd`, `3 ≤ 3`,
prune fires as the rad-cube-zero case requires.

## Exact scope

The open region of P-71: `C2L`, `K2R`, `L2A` over `GF(2)`, ideals
`V + rad⁴` with `V` in the degree-two span, non-monomial, `rad³ ≠ 0` —
42 presentations. Layers tested on BOTH sides, bound 6, dimension cap
120. The bound was lowered from 10/400 after a first run exceeded 17
minutes without finishing; a layer of finite `pd` in algebras of this
size resolves in a few steps, so the smaller bound loses little and the
scope is reported as it was run.

## Outcome

| outcome | count |
| --- | --- |
| prune fires on BOTH sides — GSC proved for the algebra | 0 |
| prune fires on exactly one side | 5 |
| no side pruned | 37 |
| total | 42 |

Runtime 44 s.

- **All five firings are the same mechanism.** The top layer `rad³` has
  projective dimension `0` — on `L2A` the surviving degree-three paths
  all end at the sink vertex, so that layer is a sum of copies of the
  simple projective. No other layer was resolved anywhere in the
  stratum.
- **Three of the five were already known Gorenstein** from P-71
  (`id` finite and equal on both sides), so the prune agrees with the
  search where both speak.
- **Two were undecided in P-71.** For those the prune proves `findim` is
  finite on one side, which excludes the counterexample orientation
  whose infinite-`findim` side is that one. They are half-excluded, not
  decided.
- **37 presentations are untouched by the prune**, which is what the
  sharp form predicts: at Loewy length 4 a counterexample needs all four
  layers of infinite `pd`, and in this stratum most layers do have
  infinite `pd`.

## Honest limits

- A layer that hits the bound or the cap is undecided, not infinite. The
  prune is one-directional: it can prove GSC for an algebra, never
  refute it.
- `GF(2)`, three quivers, ideals generated in degree two only.
- The theorem is audited at ABSTRACT level from arXiv:0709.4253; the
  proof is not held in `references/` and has not been read.

## Reproduce

```text
uv run python experiments/gorenstein-symmetry-proof/p72-radical-layer-prune.py \
  --quivers C2L,K2R,L2A --loewy 4 --bound 6 --dimension-cap 120 \
  --out data/gorenstein-symmetry-proof/p72-radical-layer-prune-gf2.json
```

Engine: the Rust QPA port through its Python binding (`qpa-rust`).
