# External-fold Hom-retract certificate

The command

```text
uv run python \
  experiments/multiplicative-basis-characteristic-two/external_fold_hom_retract.py
```

completed under Python `3.12.11` with output

```text
target_normal_basis_dimension 12
source_normal_basis_dimension 24
source_minimal_relations ('epsilon_lambda-rho_squared', 'lambda_epsilon')
dimension_vector (3, 5, 4, 3, 2, 1, 2, 2, 1)
tits_value 0
coordinate_projection_naturality_checks 222
hom_bifunctor_retraction True
```

The calculation is field-independent.  It uses finite path normalization,
integer evaluation of the Tits form, and Boolean coefficient comparisons.
It verifies all left and right naturality identities for the coordinate
projection from the external-fold algebra onto the displayed nine-object
source.
