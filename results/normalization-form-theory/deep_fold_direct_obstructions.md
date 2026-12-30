# Direct-arrow fold occurrence certificates

Date: 2026-08-26
Agent: codex

## Scope

The computation certifies two eleven-dimensional three-object algebras and
two cleaving bound occurrence functors, all with products written
left-to-right.  The first target retains the lateral product `ea`; the second
kills it.  The load-bearing normal forms, Hom retractions, and dimension
counts are integral and therefore valid over every coefficient field.  QPA
over `GF(5)` is a presentation-dimension sanity check only.

## Command and software

Run from the repository root:

```text
uv run python \
  experiments/normalization-form-theory/deep_fold_direct_obstructions.py
```

The recorded run used Python `3.12.11` and the `qpa` Python binding to the
source-faithful Rust QPA port at
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.  The QPA smoke preflight had
passed in the same campaign session.

## Expected output

```text
QPA {'field': 'GF(5)', 'dimensions': (11, 11)}
nonzero-seam {'target_dimension': 11, 'source_hom_dimension': 17, 'naturality_equations': 154, 'group_dimension': 16, 'representation_variety_lower_bound': 16, 'orbit_dimension_upper_bound': 15}
zero-seam {'target_dimension': 11, 'source_hom_dimension': 21, 'naturality_equations': 225, 'group_dimension': 53, 'representation_variety_lower_bound': 53, 'orbit_dimension_upper_bound': 52}
```

For each occurrence source, the representation variety at the displayed
positive dimension vector has dimension at least the base-change group
dimension, whereas every orbit has dimension at most one less because common
scalars stabilize every representation.  Thus each source has infinitely
many isomorphism classes over every algebraically closed field.  The integral
two-sided Hom-bifunctor retraction transfers representation-infinite type to
the corresponding target.
