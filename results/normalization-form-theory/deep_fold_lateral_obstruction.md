# Deep-fold lateral local obstruction

Date: 2026-08-26T06:08:28+09:00
Agent: codex

## Question and exact scope

Over every field, consider the three-object algebra with arrows

```text
r:b→b,  e:b→x,  l:x→b,  d:z→x,  a:x→z
```

and left-to-right relations

```text
le=lre=lr²=r²e=r³=dlr=ad=da=0,  el=r².
```

The certificate proves that this algebra has dimension `14` and is
representation-infinite over every algebraically closed field, including
characteristic two.

## Deterministic command

From the repository root:

```text
uv run python \
  experiments/normalization-form-theory/deep_fold_lateral_obstruction.py
```

The recorded run used Python `3.12.11` and SymPy `1.14.0`.  The verifier uses
exact integer and rational arithmetic and has no random input.  QPA's Python
binding was used only to discover the sparse module as `TrD⁸(S_b)` and to
cross-check its presentation over `GF(5)`; the promoted proof is the explicit
integral certificate in the tracked program.

## Expected output

```text
normal_basis_dimension 14
module_dimension_vector (13, 11, 7)
relations_verified ('le', 'lre', 'lr²', 'r²e', 'r³', 'dlr', 'ad', 'da', 'el-r²')
commutant_equations (463, 339)
integral_kernel_dimension 62
unit_pivots 277
common_diagonal True
allowed_off_diagonal 98
acyclic_support True
topological_orders {'b': (0, 6, 1, 4, 7, 9, 10, 12, 2, 3, 5, 8, 11), 'x': (3, 0, 4, 1, 5, 8, 2, 9, 10, 6, 7), 'z': (2, 6, 3, 0, 4, 1, 5)}
finite_type_missing_length 30
```

## Certificate interpretation

- The completed word normalizer gives a fourteen-element basis.
- The five sparse integral action matrices have dimension vector
  `(13,11,7)` and satisfy every defining relation.
- Their commutant is the kernel of a `463×339` integral system.  Integral
  elimination has `277` unit pivots and zero remainder.  A complete
  `62`-element kernel basis has coefficients in `{0,±1}` and private unit
  coordinates, so it remains a basis over every field.
- Every endomorphism has one common diagonal scalar.  The `98` possible
  off-diagonal positions form a directed acyclic graph, so the scalar-zero
  kernel is nilpotent.  The module is indecomposable in every characteristic.
- Its length is `31`.  Bongartz's smaller-length theorem supplies an
  indecomposable of length `30`; a finite-type algebra of dimension `14`
  has no indecomposable of length `max(2·14,30)=30`.  Hence the algebra is
  representation-infinite.

No untracked data file is produced.
