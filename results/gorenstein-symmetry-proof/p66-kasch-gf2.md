# How often the Kasch pruning row fires, over 140 GF(2) presentations

Date: 2026-08-01
Thread: gorenstein-symmetry-proof (stratum P-66, claim 73)
Status: verified-computationally, closed scope; 140 presentations,
12 cases of the theorem's hypothesis, 12 confirmations, 0 failures

## What was computed

For each presentation, in the engine's own side convention (QPA modules
are right modules):

- the socle support of the right regular module, hence the KASCH flag
  ("every simple right module embeds in `A_A`");
- `id(A_A)`, through the thread's standard test
  `bounded_pd_by_syzygy_termination(dual_regular_module(A^op), 10,
  dimension_cap=400)`, the same call P-56 and P-59 use;
- whether `A_A` is injective.

Theorem P65-4 (mirrored to this side) predicts

```text
Kasch  and  id(A_A) < infinity   =>   A is self-injective .
```

## Exact scope

All seven quivers of the P-56 stratum, every subset of the degree-two
paths together with all degree-`L` paths, for `L = 3` and `L = 4`, over
`GF(2)`. Degree-two path counts per quiver: `L1` 1, `L2` 4, `C2` 2,
`LA` 2, `AL` 2, `C2L` 5, `C3` 3 — so `70` presentations per Loewy
length, `140` in all. (This is not identical to the 92-presentation
stratum of P-56, which restricts the Loewy-4 half to five quivers; the
scope here is the full seven at both lengths.)

| Loewy | presentations | Kasch | `id(A_A) < inf` | self-injective | Kasch and finite id | confirmed | failures |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | 70 | 52 | 13 | 6 | 6 | 6 | 0 |
| 4 | 70 | 49 | 18 | 6 | 6 | 6 | 0 |
| total | 140 | 101 | 31 | 12 | 12 | 12 | 0 |

Runtime 200 s and 228 s.

## Outcome

- **The theorem holds on the whole stratum**: every presentation that
  is Kasch with finite `id(A_A)` is self-injective. 12 for 12, no
  failures.
- **The pruning row is strong**: `101` of `140` presentations (72%) are
  Kasch, so a single socle computation excludes them from the
  counterexample hunt outright. The socle test is by far the cheapest
  filter in the P-63 sheet.
- The residual set — finite `id` and NOT Kasch — is `19` presentations
  (7 at Loewy 3, 12 at Loewy 4). Those are the only ones where the row
  fails to decide; all are monomial, so claim 59 covers them anyway.
- Cross-check: the Loewy-3 finite-`id` count `13` agrees with P-59's
  independent run on the same 70 presentations (13 tested, 57 not
  finite).

## Reproduce

```text
uv run python experiments/gorenstein-symmetry-proof/p66-kasch-over-the-closed-gf2-stratum.py \
  --loewy 3 --bound 10 --dimension-cap 400 \
  --out data/gorenstein-symmetry-proof/p66-kasch-loewy3-gf2.json
uv run python experiments/gorenstein-symmetry-proof/p66-kasch-over-the-closed-gf2-stratum.py \
  --loewy 4 --bound 10 --dimension-cap 400 \
  --out data/gorenstein-symmetry-proof/p66-kasch-loewy4-gf2.json
```

Engine: the Rust QPA port through its Python binding (`qpa-rust`).
