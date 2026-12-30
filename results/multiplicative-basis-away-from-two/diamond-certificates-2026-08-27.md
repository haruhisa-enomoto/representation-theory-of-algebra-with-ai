# Clean-diamond and overlap certificates

Date: 2026-08-27T10:58:41+09:00
Agent: codex
Status: verified-computationally for the exact finite scopes below

## Scope

Products are written left-to-right.  The programs certify four finite
interfaces used after the human reduction to residual simple contours.

1. For the six-arrow four-object diamond quiver, enumerate every additional
   ordered quiver edge and every pair of individually surviving additional
   edges.  Every rejection now carries an explicit nonnegative integral Tits
   vector of value at most zero.
2. Verify the completed monic presentation

   ```text
   λκ=0,       ab=gd,       bλ=κa
   ```

   has 21 normal paths and a unique one-dimensional minimal two-sided ideal.
3. Enumerate every partial identification of two exact diamond role sets that
   shares an arrow, and every possible third-diamond extension after the
   human common-endpoint exclusion.  Every graph rejection carries an
   explicit nonnegative integral Tits vector of value at most zero.

The separate long-arm certificate verifies the two finite residues obtained
when overlapping four-object windows extend along either kind of contour
arm.  In the directed case it also includes the one supplementary reverse
ray invisible in both windows, imposes the two zero composites forced by the
window corners, and verifies the enlarged coefficient retraction.  It checks
integral Hom-bifunctor retractions and an orbit-dimension or
affine-null-vector certificate.

## Commands and environment

Run from the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/normalization-form-theory/simple_diamond_completion.py
uv run python experiments/normalization-form-theory/simple_diamond_overlap_census.py
uv run python experiments/normalization-form-theory/simple_side_long_arm_obstructions.py
uv run python -m pytest tests/test_normalization_form_exact_cleaving.py -q
```

The QPA profile reported the Python `qpa` binding backed by the source-faithful
Rust port at incidental commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`; its exact `GF(5)` smoke
calculation passed.  QPA over `GF(5)` is used only to cross-check the four
finite presentation dimensions `21,25,26,28`.  The enumerations, normal forms,
Hom retractions, Tits vectors, and minimal-ideal tests are integral and
field-independent.

## Output

```text
QPA {'field': 'GF(5)', 'dimension': 21}
separated-census {
  'single_edge_candidates':
    (('t','t'),('y','z'),('z','y'),('z','z'),('x','t'),('x','x')),
  'candidate_count': 6,
  'compatible_candidate_pairs': 0,
  'nonpositive_tits_certificates': 19,
  'certificate_max_coefficient': 22}
clean-presentation {
  'dimension': 21,
  'hom_slots': 13,
  'two_dimensional_hom_slots': 8,
  'radical_annihilation_checks': 2,
  'minimal_ideal_dimension': 1}
diamond-overlap {
  'raw_arrow_sharing_identifications': 18,
  'dynkin_pair_identifications': 7,
  'identical_embeddings': 1,
  'common_endpoint_embeddings': 2,
  'single_bitransit_pair_embeddings': 4,
  'three_diamond_overlap_extensions': 0,
  'raw_three_diamond_extensions': 210,
  'nonpositive_tits_certificates': 221,
  'certificate_max_coefficient': 27}
QPA {'field': 'GF(5)', 'dimensions': [25, 26, 28]}
directed-long-arm {
  'target_dimension': 25,
  'extended_target_dimension': 26,
  'source_hom_dimension': 23,
  'naturality_equations': 120,
  'extended_naturality_equations': 128,
  'group_dimension': 36,
  'representation_variety_lower_bound': 36,
  'orbit_dimension_upper_bound': 35}
returning-long-arm {
  'target_dimension': 28,
  'source_hom_dimension': 16,
  'naturality_equations': 73,
  'affine_vertices': 6}
4 passed
```

No `data/` artifact is needed: the search spaces are regenerated
deterministically by the tracked programs, and all certificates are checked
in memory by assertions.  The output above is the complete compact manifest.

## Human completeness boundary

The computation does not infer an arbitrary contour theorem.  The human proof
must first show:

- every residual contour has two simple, internally disjoint, segment-full
  arms and every four-object cross-section has the six forced arrows;
- an additional local arrow is exactly one ordered edge between the four role
  objects;
- a longer arm produces one of the two encoded overlapping-window skeletons;
  the sole arrow invisible in both windows is the reverse of their connecting
  arm arrow, and the human proof either excludes it by endpoint-chain
  comparability or reduces it to the isolated square-zero layer checked here;
  and
- two arrow-sharing exact diamonds determine a partial bijection of their
  four role sets with equal induced subquivers.

Only after those reductions do the finite counts above establish
exhaustiveness.
