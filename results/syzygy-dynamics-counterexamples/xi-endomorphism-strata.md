# Xi relative-endomorphism strata

Status: verified-computationally

## Command

```text
uv run python -u experiments/syzygy-dynamics-counterexamples/verify_xi_endomorphism_strata.py
```

The machine-readable output is
`data/syzygy-dynamics-counterexamples/xi-endomorphism-strata.json`.

## Corner and scope

The field is `Q`. Let `B=A_F^op` for `F(T)=T^2+1`; explicitly, `B` is the
six-dimensional local algebra on loops `x0,x1,x2` with relations

```text
x1*x0=x1^2=x1*x2=x2^2=0,
x0^2=x2*x0,
x0*x1=x2*x1-x2*x0,
x0*x2=-x2*x1.
```

The verifier takes cyclic right `B`-modules cut out by radical elements whose
coordinates in

```text
(x0,x1,x2,x2*x0,x2*x1)
```

lie in `{-1,0,1}`, normalized up to sign. It deduplicates the principal
quotients and principal ideals up to isomorphism. It also takes all 155
two-dimensional binary subspaces of the same five-coordinate radical
skeleton and forms the corresponding two-generator quotient modules.

For each target module `U`, it constructs the ordinary algebra
`Gamma=End_B(B direct-sum U)`, reads the number of loops at the `U` vertex,
and resolves the associated simple right `Gamma`-module through degree five.

## Outcome

- Principal quotients give 17 module isomorphism classes. Eight target
  vertices have no loop and nine have one loop.
- Principal ideals give five module isomorphism classes. Four target vertices
  have no loop and one has one loop.
- Among the 155 two-generator presentations, 77 target vertices have no loop
  and 78 have one. The looped cases reduce to 11 module isomorphism classes.
- Every looped target has one of the two marked profiles

  ```text
  1,1,2,4,8,16,
  1,1,2,2,2,2.
  ```

  No marked disappearance occurs through degree five in this scope.

This is an exact bounded result for the stated coefficient skeleton, not a
classification of all `B`-modules or all relative endomorphism algebras. It
shows that replacing Xi--Zhang's quotient module by the first natural cyclic
modules can create a non-square-zero loop, but the corresponding simple has
recurrent rather than disappearing self-extensions.
