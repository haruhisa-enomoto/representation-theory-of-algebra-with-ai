# Minimal lateral fold occurrence certificate

Date: 2026-08-26
Agent: codex

## Scope

The computation certifies a twelve-dimensional three-object algebra and a
cleaving nine-occurrence bound category.  Products are written
left-to-right.  The normal form, Hom retraction, and null-vector dimension
count are integral and valid over every coefficient field.  QPA over `GF(5)`
is used only to sanity-check the target presentation dimension.

## Command and software

```text
uv run python \
  experiments/normalization-form-theory/deep_fold_lateral_minimal_obstruction.py
```

The recorded run used Python `3.12.11` and the `qpa` Python binding to the
source-faithful Rust QPA port at
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.  The QPA smoke preflight had
passed in the same campaign session.

## Expected output

```text
QPA {'field': 'GF(5)', 'dimension': 12}
lateral-occurrence {'target_dimension': 12, 'source_hom_dimension': 22, 'naturality_equations': 237, 'group_dimension': 73, 'representation_variety_lower_bound': 73, 'orbit_dimension_upper_bound': 72}
```

At the displayed positive dimension vector the source representation variety
has dimension at least `73`, while every base-change orbit has dimension at
most `72`.  Thus the source is representation-infinite over every
algebraically closed field, and the integral Hom-bifunctor retraction transfers
that conclusion to the target.
