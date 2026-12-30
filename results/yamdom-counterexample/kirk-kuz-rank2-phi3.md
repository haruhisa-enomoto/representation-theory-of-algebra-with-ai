# Computation: rank-two Kirkman--Kuzmanovich `phi=3` wall

Date: 2026-08-07T14:20:07+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Test whether the first growing two-simple Kirkman--Kuzmanovich base beyond
the generic trivial-extension conversion bottleneck supplies an inflated
module rigid through degree three.

The computation uses

```text
Gamma = FiniteGlobalDimKirkKuz(GF(2),3),   A = T(Gamma).
```

It certifies two deterministic `RandomModule` outputs over `Gamma`, their
inflations to `A`, and their self-Ext groups through degree four.  It does not
classify all `Gamma`-modules or all `A`-modules.

## Conventions and implementation

- Coefficient field: `GF(2)`.
- Modules: finite-dimensional right modules.
- Base presentation: QPA's predefined
  `FiniteGlobalDimKirkKuz(GF(2),3)`.
- Candidate coordinates: QPA `RandomModule(source,range)` with the explicit
  Rust RNG seed recorded in the certificate.
- Verifier:
  `experiments/yamdom-counterexample/orbit-cover-python-qpa/kirk_kuz_rank2_phi3.py`
- Backend: `qpa-rust` Python package `0.1.0`, source-faithful Rust QPA port at
  commit `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.
- Python: `3.12.11`.
- Preflight: `tools/research_preflight.py --profile qpa` passed in the same
  session.
- Exact command from the repository root:

  ```text
  env UV_CACHE_DIR=/tmp/homological-uv-rank2 uv run python experiments/yamdom-counterexample/orbit-cover-python-qpa/kirk_kuz_rank2_phi3.py --output data/yamdom-counterexample/kirk-kuz-rank2-phi3.json
  ```

The `RandomModule` outputs depend on the recorded port implementation and
seed, which is why the exact port commit is part of the certificate.

## Certified output

The ignored machine-readable artifact is
`data/yamdom-counterexample/kirk-kuz-rank2-phi3.json`.

QPA verifies

```text
dim Gamma = 23,             gldim Gamma = 7
dim A = 46,                 A connected and self-injective
number of simples of A = 2
```

For `RandomModule(1,2)` at seed `460`, the base module and its inflation `M`
have dimension vector `(6,13)`.  The inflation is indecomposable and
nonprojective, and

```text
dim Ext_A^1..Ext_A^4(M,M) = 0,0,9,16.
```

For `RandomModule(1,3)` at seed `45`, the base module has dimension vector
`(9,20)`, projective dimension one, and base self-Ext profile `0,0,0,0`.
Its inflation `N` is nevertheless not rigid in degree two:

```text
dim Ext_A^1..Ext_A^4(N,N) = 0,75,25,1012.
```

Thus the two complementary ways of passing the cheap base screens both hit
an early return: the first module returns in base degree three, while the
second is base-rigid but returns through the trivial-extension/Nakayama term
in degree two.

## Result

This gives another exact two-simple self-injective realization of `phi=3`,
now inside a nonhereditary trivial-extension family of growing global
dimension.  It does not produce a module with three initial self-Ext zeros.

## Canonical implications

- The rank-two record remains `phi=3`.
- The repeated degree-three wall is not confined to the QCI/parity-cover
  presentations.
- Base self-Ext vanishing alone is not a sufficient discovery screen for
  trivial extensions; the Nakayama-orbit return can occur earlier.
