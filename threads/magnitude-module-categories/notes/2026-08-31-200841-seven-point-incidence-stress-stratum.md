# Seven-point incidence stress stratum for strict leaf routing

Date: 2026-08-31T20:08:41+09:00

Agent: Claude (Fable 5)

## Scope and status

This note records a new exact diagnostic stratum extending the corpus
behind Claims 67, 80, and 82: all connected seven-point posets whose
incidence algebra passes the repository's positive-definite Tits
criterion.  The stratum is closed and exactly enumerated.  All results
are `verified-computationally` in the stated scope; nothing here is a
universal proof.

## 1. Stratum definition and enumeration

Enumerate all antisymmetric transitive relations on `{0,...,6}`
compatible with the natural order (`2^21` candidate pair sets), keep the
connected ones, apply the same positive-definite Tits filter used by the
five- and six-point incidence families, and deduplicate up to poset
isomorphism by permutation-minimal canonical form.  Exact counts:

```text
transitive relations            96,428
connected                       62,960
positive-definite (labeled)     16,451
isomorphism classes                328
```

Generator:
[`generate_poset7_pd_classes.py`](../../../experiments/magnitude-module-categories/generate_poset7_pd_classes.py);
class list `data/magnitude-module-categories/poset7-pd-classes.jsonl`
(one JSON row per canonical relation).

## 2. Verification runs

```text
uv run python experiments/magnitude-module-categories/verify_factor_order_escape_leaf_routing.py \
  --poset7 data/magnitude-module-categories/poset7-pd-classes.jsonl \
  --spawn-probe --joint-slack-probe --ownership-probe \
  --output data/magnitude-module-categories/poset7-leaf-routing.json
```

The run uses the source-faithful `qpa` Python binding 0.1.0, `GF(2)`,
right modules, left-to-right path composition, and uncapped knitting,
identical to the established 748-state corpus conventions.  Each
algebra is expanded into its rejection-terminal states exactly as in
the existing corpus (328 terminal states; every algebra in this
stratum is already terminal or has a unique terminal state).

## 3. Results

Strict leaf routing (Claim 80) on the new stratum:

```text
full-orbit two-copy matching failures        0
leaf-path two-copy matching failures         0
strict two-copy reserve failures             0
```

Exact joint Hall slack (new probe; minimum over all demand subsets by
maximum-flow closure, resources restricted to the `2u` canonical leaf
paths):

```text
minimum slack over flat (finite-orbit-only) subsets, per state:
  0 in 47 states, positive otherwise      (never negative)
minimum slack over mesh-containing subsets, per state:
  2 in 6 states, 3 in 148, 4 in 136      (never below 2)
```

This is exactly the strict joint cut `|N(T)| >= 2|T| + 2` for
mesh-containing `T` and `|N(T)| >= 2|T|` for flat `T`, verified as a
closed minimum rather than only as a matching existence check.

Supply probes (see
[`2026-08-31-200558-one-mesh-spawning-ownership-end-anchors.md`](2026-08-31-200558-one-mesh-spawning-ownership-end-anchors.md)):
no spawning, privacy, ownership, or end-anchor failures; 600 of 606
monochromatic ports spawn their one-mesh inside the same hook-cut
branching block, 6 in a different block; monochromatic spawn charges
never coincide with an orbit-end charge of the same colour.

The same probes rerun on the established 748-state corpus give the same
zero failure counts, with per-state minimum joint mesh slack
`{2: 33 states, 3: 41, 4: 545}` and flat slack `0` in 121 states,
never negative
(`data/magnitude-module-categories/factor-order-supply-probes.json`).

## 4. Reading

- The strict leaf-routing reduction survives its first enlarged
  stratum: 328 new algebras beyond the four established families, with
  richer branching (up to 1,698 nonlocal covers).
- The joint cut is tight (`slack 2`) in only 6 of 328 new states, and
  the tight closures again have the exact ownership balance
  `|N(T)| = 2 sum m(O)` observed in the old corpus.
- Finite evidence only; the universal joint cut remains open.

## Canonical implications

- Extend the verified scope of Claim 80's strict leaf-routing tests by
  this stratum (748 + 328 states).
- Record the exact minimum joint-slack census as the sharpest current
  finite evidence for the `(JH)` target.
