# Computation: exceptional rank-two representation-finite self-injective cell

Date: 2026-08-07T16:35:01+09:00
Agent: codex
Status: verified-computationally

## Question and exact scope

Exhaust the indecomposable modules for the two non-Nakayama split
representatives of the two-simple representation-finite self-injective type
`(D_6,1/3,1)`:

- the standard representative over `GF(3)`;
- the nonstandard representative over `GF(2)`.

For each explicit algebra, QPA enumerates all indecomposables through length
seven.  The catalog has 20 objects, exactly the 18 stable vertices of
`Z D_6/<tau^3>` plus the two indecomposable projectives.  Self-Ext is computed
through degree six for every nonprojective object.

## Conventions and implementation

- Modules: finite-dimensional right modules.
- QPA path products: written left-to-right.
- Quiver: vertices `v,w`, a loop `beta:v->v`, and arrows
  `a1:v->w`, `a2:w->v`.
- Standard relations over `GF(3)`:

  ```text
  a1*a2 = beta^2,
  a2*a1 = 0,
  a1*a2*beta*a1 = 0,
  a2*beta*a1*a2 = 0.
  ```

- Nonstandard relations over `GF(2)`:

  ```text
  a1*a2 = beta^2,
  a1*a2*a1 = 0,
  a2*a1*a2 = 0,
  a2*a1 = a2*beta*a1.
  ```

- Verifier:
  `experiments/yamdom-counterexample/rfs-rank2-python-qpa/verify_rank2_rfs_obstruction.py`.
- Backend: `qpa-rust` Python package `0.1.0`; Python `3.12.11`.
- Preflight: `tools/research_preflight.py --profile qpa` passed in this
  session.
- Exact command from the repository root:

  ```text
  env UV_CACHE_DIR=/tmp/homological-uv-rank2 uv run python experiments/yamdom-counterexample/rfs-rank2-python-qpa/verify_rank2_rfs_obstruction.py --output data/yamdom-counterexample/rank2-rfs-obstruction.json
  ```

The ignored machine-readable artifact is
`data/yamdom-counterexample/rank2-rfs-obstruction.json`.

## Certified output

Both algebras have dimension 10, Cartan matrix

```text
4 2
2 2
```

and are self-injective with exactly two simples.  For each algebra, the 20
indecomposable modules split as follows:

```text
12 nonprojectives with phi=1,
 6 nonprojectives with phi=2,
 2 projectives.
```

Here `phi(M)` is the first positive degree with nonzero self-Ext.  The exact
six-term self-Ext profiles and multiplicities, identical for the two forms,
are

```text
[0,1,1,0,1,1]  multiplicity 3
[0,2,2,0,2,2]  multiplicity 3
[1,1,1,1,1,1]  multiplicity 6
[2,2,2,2,2,2]  multiplicity 3
[2,3,3,2,3,3]  multiplicity 3.
```

Consequently neither representative has an indecomposable nonprojective
module with even `Ext^1=Ext^2=0`, much less vanishing through degree three.

## Boundary

This computation closes the exceptional non-Nakayama split
representation-finite type.  It does not address representation-infinite
self-injective algebras, nonsplit forms over nonclosed fields, or other module
families outside these two explicit representatives.
