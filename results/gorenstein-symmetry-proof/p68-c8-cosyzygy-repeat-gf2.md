# How often the cosyzygy-repeat certificate (C8) fires

Date: 2026-08-01
Thread: gorenstein-symmetry-proof (stratum P-68, claim 75(c))
Status: verified-computationally, closed scope; 140 presentations,
31 terminations, 26 repeats, 0 contradictions

## What is being tested

Claim 75(c): over a finite field, if the cosyzygy sequence of the RIGHT
regular module repeats a nonzero module, `Σ^i ≅ Σ^j ≠ 0`, then
`id(_AA) = ∞` and the algebra is not a GSC candidate. Since
`Σ^i(A_A) = D(Ω^i({}_AD(A)))`, the walk is the syzygy sequence of
`dual_regular_module(A^op)` with an isomorphism test against the modules
already seen. Four outcomes per presentation:

| verdict | meaning |
| --- | --- |
| `terminated` | a syzygy is projective or zero: `id(_AA) < ∞` |
| `repeat` | (C8) fires: `id(_AA) = ∞`, candidate dead |
| `cap` | dimensions exceeded the cap: the growing shape of claim 75(d) |
| `budget` | neither happened within the step budget |

## Exact scope

The closed stratum of P-56/P-66: all seven quivers over `GF(2)`, every
subset of the degree-two paths plus all degree-`L` paths, `L ∈ {3,4}`,
`70` presentations per Loewy length. Step budget 12, dimension cap 400.

| Loewy | presentations | terminated | repeat | cap | budget |
| --- | --- | --- | --- | --- | --- |
| 3 | 70 | 13 | 14 | 36 | 7 |
| 4 | 70 | 18 | 12 | 34 | 6 |
| total | 140 | 31 | 26 | 70 | 13 |

Runtime 168 s and 161 s.

## Outcome

- **Cross-check, exact.** `terminated` counts `13` and `18` agree with
  the finite-`id` counts of P-59 and P-66 on the same stratum — three
  independent computations, same numbers.
- **(C8) is a real filter.** It proves `id(_AA) = ∞` for `26` of the
  `109` presentations with infinite `id` (24%), with no `Ext` and no
  module search.
- **It fires immediately.** Every repeat occurred at step `2`, `3` or
  `4`, matching a module seen at index `1`, `2` or `3`. So the test
  costs a handful of syzygies when it works.
- **More steps do not help.** Raising the budget from 8 to 12 moved
  presentations from `budget` to `cap` but left the repeat count at
  `14` (Loewy 3) unchanged. The presentations it does not kill are
  genuinely of the growing kind, not slow repeaters.
- **The residue is the predicted shape.** `70` presentations hit the
  dimension cap, i.e. their cosyzygy dimensions grow — up to `1344`
  (Loewy 3) and `1680` (Loewy 4) within 12 steps. Claim 75(d) says a
  counterexample must look exactly like this, so these are the ones a
  hunt has to examine, and (C8) has removed the rest.

## Honest limits

- `cap` and `budget` verdicts are not proofs of `id(_AA) = ∞`; they are
  the undecided residue. Only `terminated` and `repeat` are decisions.
- The stratum is `GF(2)` only; by claim 74(k) the coefficient field must
  range over all finite fields for the quiver shape to be general.

## Reproduce

```text
uv run python experiments/gorenstein-symmetry-proof/p68-cosyzygy-repeat-certificate.py \
  --loewy 3 --steps 12 --dimension-cap 400 \
  --out data/gorenstein-symmetry-proof/p68-c8-loewy3-gf2.json
uv run python experiments/gorenstein-symmetry-proof/p68-cosyzygy-repeat-certificate.py \
  --loewy 4 --steps 12 --dimension-cap 400 \
  --out data/gorenstein-symmetry-proof/p68-c8-loewy4-gf2.json
```

Engine: the Rust QPA port through its Python binding (`qpa-rust`).
