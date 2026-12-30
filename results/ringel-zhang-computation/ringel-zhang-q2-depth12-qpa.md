# Computation: Ringel--Zhang semi-Gorenstein template over Q

Date: 2026-07-21T21:35:45+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Reproduce the Ringel--Zhang algebra `Lambda(q)` and module `M(q)` with the
source-faithful QPA engine, checking both the semi-Gorenstein-projective
syzygy pattern and the obstruction to Gorenstein-projectivity.

The durable run uses `k=Q`, `q=2`, and checks Ext degrees `1` through `12`
on both the paper's left-module side and the algebra-dual right-module side.
It also checks the next syzygy at degree `12`, so each recorded prefix has
thirteen pairwise non-isomorphic three-dimensional syzygies.

This finite computation does not prove all-degree vanishing. Ringel--Zhang's
parameter-shift sequences supply that unrestricted proof.

## Conventions and encoding

The paper uses finitely generated left modules over

```text
Lambda(q) = Q<x,y,z> /
  (x^2, y^2, z^2, yz, xy+q*yx, zx-xz, zy-xz).
```

QPA represents right modules by row-action matrices. The program therefore
encodes the paper's left modules as right modules over

```text
Lambda(q)^op = Q<x,y,z> /
  (x^2, y^2, z^2, zy, yx+q*xy, xz-zx, yz-zx).
```

For the basis `(v,v',v'')`, the matrices are the transposes of the paper's
left actions `xv=alpha*v'`, `yv=v'`, and `zv=v''`. Algebra dual `M*` means
`Hom_Lambda(M,Lambda)` and is computed by QPA's `star()` operation, not by
the vector-space dual.

## Implementation

- Reusable construction: `lib/ringel_zhang_qpa.py`
- Verification program:
  `experiments/ringel-zhang-computation/verify-template-qpa.py`
- Regression tests: `tests/test_ringel_zhang_qpa.py`
- Backend and version: `qpa-rust 0.1.0`, through its Python binding
- Python: `3.12.11`
- Field: exact rationals
- Module side: right modules over `Lambda(q)^op`, encoding the paper's left
  modules
- Exact command from the repository root:

  ```bash
  UV_CACHE_DIR=/tmp/homological-uv-cache uv run python \
    experiments/ringel-zhang-computation/verify-template-qpa.py
  ```

- Seed or nondeterminism: none

## Output

- Machine-readable artifact:
  `data/ringel-zhang-computation/ringel-zhang-q2-depth12-qpa.json`
- Certificate/verifier:
  `experiments/ringel-zhang-computation/verify-template-qpa.py`
- SHA-256:
  `cce4575bc76045a6936b7f0e64982d054e1f91496935cec9b5be9b25d2be3d9e`

The verifier reconstructs every object rather than trusting stored matrices
and stops with a specific error if any decisive invariant changes.

## Result

QPA verified:

- `dim_Q Lambda(2)=6`, `dim M(2)=3`, and `M(2)` is indecomposable;
- `dim Hom(M(2),Lambda(2))=3`, while the intersection of the kernels of all
  these homomorphisms is one-dimensional;
- the evaluation map `M(2) -> M(2)**` has one-dimensional kernel and
  two-dimensional image, so `M(2)` is not torsionless;
- `M(2)**` is isomorphic both to `Omega M(1)` and to the direct sum of the
  two-dimensional evaluation image with the one-dimensional simple module;
- for `1 <= n <= 12`, `Omega^(n-1) M(2)` is the expected module `M(2^n)`,
  is three-dimensional and indecomposable, and has zero `Ext^1` into the
  regular module; equivalently the computed prefix has
  `Ext^n(M(2),Lambda(2))=0`;
- the corresponding algebra-dual syzygies are the expected
  `M(2^(2-n))*`, remain three-dimensional and indecomposable, and give
  `Ext^n(M(2)*,Lambda(2)_right)=0` through degree `12`; and
- the thirteen syzygies in each tested prefix are pairwise non-isomorphic.

The reusable constructor was also regression-tested at the nonintegral
rational parameter `q=3/2`; the first parameter shift is
`Omega M(3/2) = M(9/4)` up to QPA isomorphism.

## Canonical implications

The computation certifies a reusable implementation of the Ringel--Zhang
construction and a finite regression benchmark for consumer threads. The
all-degree semi-Gorenstein-projective statements retain their
`proved/literature` evidence; they are not upgraded from this finite run.
