# Deep fold external obstruction certificate

Date: 2026-08-26
Agent: codex

## Scope

The computation certifies, over every field, that the algebra with objects
`b,x,z`, arrows

```text
r:b→b,  e:b→x,  l:x→b,  d:z→x
```

and left-to-right relations

```text
le=lre=lr²=r²e=r³=dlr²=0,   el=r²
```

has dimension `12` and has an indecomposable module of dimension vector
`(14,11,5)`, hence total dimension `30`.

## Exact command

Run from the repository root:

```text
uv run python \
  experiments/normalization-form-theory/deep_fold_external_obstruction.py
```

The certified run used Python `3.12.11` and SymPy `1.14.0`.  The program is
deterministic and uses only exact integer and rational arithmetic.

## Certificate and expected invariants

The program contains the sparse integral arrow matrices as its compact
machine-readable certificate.  It checks:

- the complete normal basis has `12` elements;
- all seven displayed relations hold on the module;
- the commutant system has shape `483×342`;
- `288` successive unit pivots reduce the system to zero remainder, so its
  rank is `288` over every field;
- an integral `0,±1` kernel basis has `54` private unit coordinates and hence
  remains a basis in every characteristic;
- all `30` diagonal entries of every endomorphism are one common scalar; and
- the `95` possibly nonzero off-diagonal positions form a directed acyclic
  graph, with the three asserted topological orders.

Consequently every endomorphism is a common scalar plus a strictly triangular
matrix.  The scalar-zero endomorphisms form a nilpotent ideal, so the
endomorphism algebra is local and the module is indecomposable over every
field.

The program finally checks

```text
dim module = 30 = max(2 dim algebra,30).
```

For an algebraically closed field, Bongartz's finite-type missing-length
criterion therefore makes the algebra representation-infinite.

## Output

```text
normal_basis_dimension 12
module_dimension_vector (14, 11, 5)
relations_verified ('le', 'lre', 'lr²', 'r²e', 'r³', 'dlr²', 'el-r²')
commutant_equations (483, 342)
integral_kernel_dimension 54
unit_pivots 288
common_diagonal True
allowed_off_diagonal 95
acyclic_support True
finite_type_missing_length 30
```

