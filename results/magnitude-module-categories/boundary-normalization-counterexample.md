# Terminal boundary-normalization counterexample

Status: verified-computationally

## Scope and conventions

The verifier uses the incidence algebra of the poset

```text
e < u1 < t,    e < u2 < t,    v < t.
```

Equivalently, in QPA's right-module and left-to-right path-composition
conventions, the quiver and relation are

```text
a1:e->u1,  a2:e->u2,  b1:u1->t,  b2:u2->t,  c:v->t,
a1 b1 = a2 b2.
```

The computation is repeated over `GF(2)`, `GF(4)`, `GF(8)`, `GF(3)`,
`GF(9)`, `GF(5)`, and `GF(25)`.  Auslander--Reiten knitting is uncapped and
exhausts in every case.

For an irreducible monomorphism ending at a projective, the
projective-boundary label is its cokernel.  For an irreducible epimorphism
starting at an injective, the injective-boundary label is
`tau^(-1)` of its kernel.  A label is a one-arm label when the almost-split
sequence ending there has one indecomposable middle summand.

## Exact finite-field result

The profile is identical in all seven fields.  The algebra has dimension 11,
Loewy length 3, 18 indecomposable modules, 25 irreducible-arrow occurrences,
and no projective--injective indecomposable.  Its nonprojective meshes have

```text
E1=8,  E2=2,  E3=3,  ell=4.
```

Thus the terminal magnitude target holds with surplus

```text
E1-ell-E3=1,
```

but the proposed signed strengthening is false:

```text
3E3=9 > 8=2(E1-ell).
```

Three of the four projective-boundary labels are one-arm labels.  The fourth
is the simple at `e`, with dimension vector `(1,0,0,0,0)`, and it has
`alpha=2`.  Its almost-split sequence has left term of dimension vector
`(1,1,1,0,0)` and middle summands of dimension vectors

```text
(1,1,0,0,0),  (1,0,1,0,0).
```

All four injective-boundary labels are one-arm labels.  Consequently
`B_P union B_I` is not contained in the one-arm labels.

The three three-arm meshes have local mono--epi types

```text
(3,3),  (1,2),  (0,3).
```

After the colour-specific boundary exclusions, their numbers of distinct
usable signed pairs are `3`, `4`, and `2`.  Hence the proposed local
three-pair assertion also fails.

The corrected two-sided Hall graph has one left vertex for each of the four
finite arrow-translation orbits and each of the three three-arm meshes, and
has the eight one-arm labels on the right.  Its seven left degrees are

```text
1,2,2,2,5,6,6,
```

and it has a matching of size seven.  Thus this witness refutes the signed
strengthening while supporting the sharper sufficient target
`ell+E3<=E1` directly.

The accompanying campaign note gives a field-independent argument over an
algebraically closed field that the algebra is representation-finite and that
the simple at `e` is an `alpha=2` projective-boundary label.  The finite-field
calculation is not used to upgrade its full AR profile to arbitrary fields.

## Reproduction

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/magnitude-module-categories/verify_boundary_normalization_counterexample.py \
  --output data/magnitude-module-categories/boundary-normalization-counterexample.json
```

The run used the source-faithful Rust QPA port through its Python bindings at
commit `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.  The preflight's `GF(5)`
smoke computation passed earlier in the same campaign session.

Program:
[`verify_boundary_normalization_counterexample.py`](../../experiments/magnitude-module-categories/verify_boundary_normalization_counterexample.py)

The local machine-readable output is
`data/magnitude-module-categories/boundary-normalization-counterexample.json`
(126853 bytes).
