# Unbalanced Kronecker extensions: periodicity and finite pools

Date: 2026-09-05T13:16:49+09:00
Agent: Codex
Status: verified-computationally

The algebra `A_r`, its relations, the modules `N_m`, and the periodic
modules `K,L` are defined in the
[proof note](../../threads/boundedness-counterexample/notes/2026-09-05-131649-periodic-obstruction-for-unbalanced-kronecker-extensions.md).
All computations use right modules, traversal-order path products, and
the QPA Rust port through the Python binding, distribution `qpa-rust`
version `0.1.0`. The session's `qpa` preflight passed.

## Periodicity verifier

```bash
uv run python experiments/boundedness-counterexample/verify_unbalanced_kronecker_periodicity.py --output data/boundedness-counterexample/unbalanced-kronecker-periodicity.json
```

The 32 cases use `GF(2),GF(3)`, `r=2,3,4,5`, and
`m=r-1,r,r+1,r+2`. Every check passed. QPA verifies the dimensions,
endomorphism-space dimension one, both periodic syzygy isomorphisms,
`Omega^2 N_m = K^(m-r+1)` by decomposition and isomorphism tests,
and the self-Ext dimensions through degree eight. The field-independent
all-degree assertion is proved in the note.

For `A_3` over `GF(2)`, the six distinct modules
`P_0,P_1,I_0,I_1,N_1,N_2` are all self-orthogonal, certified by closed
indecomposable syzygy sets. Their undirected compatibility edges are

```text
P_1 -- P_0 -- N_1 -- N_2,       I_0 -- I_1.
```

There is no triangle. This is an exact statement about these six modules.

## Length-five census

The complete bounded-length enumeration over `A_3/GF(2)` returned 924
indecomposable types of composition length at most five. None is
self-orthogonal. Adding all projectives and injectives, with isomorphism
deduplication, gives 928 types; the only self-orthogonal ones are these
four added modules. Their compatibility edges are `P_0--P_1` and
`I_0--I_1`. Every all-degree check resolved: none hit the guards of 128
syzygy types or syzygy dimension 2048. A null projective or injective
dimension in the output means only that the dimension was not resolved
within four; it is not an infinity certificate.

Original completed command:

```bash
uv run python .research-scratch/boundedness-counterexample/2026-09-05-unbalanced/census.py
```

The original JSON was preserved, with scope and engine metadata added, as
`data/boundedness-counterexample/unbalanced-kronecker-length5.json`.
The computation was not repeated during promotion. Its maintained replay
command is

```bash
uv run python experiments/boundedness-counterexample/verify_unbalanced_kronecker_periodicity.py --mode census --output data/boundedness-counterexample/unbalanced-kronecker-length5.json
```

The replay mode uses the same QPA enumeration and syzygy-closure routines.
This bounded census does not classify all modules over `A_3`; in
particular `N_1,N_2` have length seven.

## Truncated resolutions as complexes

```bash
uv run python experiments/boundedness-counterexample/verify_unbalanced_kronecker_periodicity.py --mode complexes --output data/boundedness-counterexample/unbalanced-kronecker-truncations.json
```

For `r=3`, `m=3,4,5`, take the first `ell` terms of the minimal
projective resolution of `N_m`, with its projective cover in degree zero.
The maintained tensor-window construction computes the positive homotopy
self-Homs using QPA Ext. The complete positive-degree profiles are

| Number of terms ell | Hom(X,X[1]) | Hom(X,X[2]) | Hom(X,X[3]) |
|---|---|---|---|
| 2 | 0 | 0 | 0 |
| 3 | 0 | `(m-2)(m+1)` | 0 |
| 4 | 0 | 0 | `m-2` |

Higher degrees vanish by the support width. These values are checked for
the three stated `m`, not asserted here for arbitrary `m`. In particular
the three- and four-term truncations are not presilting.

All outputs are local ignored data files. The tracked verifier, relation
presentation, exact scope, commands, and summary provide their replay
manifest. No counterexample was found.
