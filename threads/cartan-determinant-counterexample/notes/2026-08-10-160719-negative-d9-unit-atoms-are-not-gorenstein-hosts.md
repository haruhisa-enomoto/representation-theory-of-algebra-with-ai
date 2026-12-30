# Negative nonstandard `D9` unit atoms are not Gorenstein hosts

Date: 2026-08-10T16:07:19+09:00

Agent: codex

## Status

Verified-computationally over `GF(2)` for all eighty determinant-`-1`
selected pairs in Asashiba's nonstandard representation-finite
selfinjective algebra of type `(D9,1/3,1)`.  The recurrence implication is
proved/agent.  No Cartan counterexample is obtained.

## 1. Why this second-stage test matters

Claim 89 proved that each rank-five algebra

```text
Gamma_(X,Y)=End_A(A direct_sum X direct_sum Y)^op
```

has Cartan determinant `-1` and infinite global dimension.  That does not by
itself exclude a Han-style two-stage construction.  If such a `Gamma_(X,Y)`
were CM-finite Iwanaga--Gorenstein, its CM-Auslander algebra would have finite
global dimension by Claim 75; its projective boundary might retain the
negative orientation.

The relevant first question is therefore not whether `Gamma_(X,Y)` already
has finite global dimension, but whether it is Iwanaga--Gorenstein.

## 2. Exact computation

For every one of the eighty negative mesh pairs, the expanded maintained
verifier does the following over `GF(2)` using right modules:

1. constructs the basic five-summand generator
   `A direct_sum X direct_sum Y`;
2. constructs a complete quiver-and-relation presentation of its
   endomorphism algebra through QPA's source-faithful Rust port;
3. constructs all indecomposable injective right modules; and
4. computes minimal projective syzygies until a nonzero earlier syzygy is an
   exact direct summand of a later syzygy.

The witness is always indecomposable injective number `3` in the verifier's
zero-based ordering.  The recurrence distribution is

| Earlier degree | Later degree | Number of algebras |
|---:|---:|---:|
| 3 | 6 | 12 |
| 4 | 6 | 32 |
| 4 | 7 | 14 |
| 6 | 8 | 22 |

The explicit endomorphism algebras have dimensions between `24` and `53`.
The machine-readable output retains the algebra dimension, injective
dimension vector, both syzygy dimension vectors, and the two recurrence
degrees for every pair.

The maintained verifier is

[`rfs-d9-nonstandard-negative-pair-screen/verify.py`](../../../experiments/cartan-determinant-counterexample/rfs-d9-nonstandard-negative-pair-screen/verify.py),

and the human-readable result is

[`nonstandard-rfs-d9-negative-pair-screen-gf2.md`](../../../results/cartan-determinant-counterexample/nonstandard-rfs-d9-negative-pair-screen-gf2.md).

The exact replay command was

```text
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  experiments/cartan-determinant-counterexample/rfs-d9-nonstandard-negative-pair-screen/verify.py \
  --output data/cartan-determinant-counterexample/nonstandard-rfs-d9-negative-pair-screen-gf2.json
```

It completed successfully with QPA port commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.  The output schema is
`nonstandard-rfs-d9-negative-screen-v3`.

## 3. Recurrence implication

Suppose `Omega^l(I)` contains the nonzero module `Omega^e(I)` as a direct
summand with `l>e`.  Minimal projective covers and their kernels are additive
on direct sums.  Applying `Omega^(l-e)` repeatedly therefore produces a
nonzero descendant containing the previous one as a direct summand at every
iteration.  The projective resolution of `I` never terminates, so
`pd(I)=infinity`.

The direct sum of the indecomposable injective right modules is the dual of
the left regular module.  Hence an injective right module of infinite
projective dimension forces the corresponding one-sided self-injective
dimension of the algebra to be infinite.  In particular the algebra is not
Iwanaga--Gorenstein.

Thus none of the eighty determinant-`-1` pair rings can be fed into the
CM-Auslander compiler.

## 4. Strategic consequence

This closes the smallest negative selected atoms in nonstandard `D9` twice:
they neither solve the conjecture directly nor become higher-Gorenstein
inputs after the first failure.  Together with Claim 84's analogous closure
for the negative cluster-tilted `D5` rings, it indicates that
"find a negative partial-generator ring first, then hope it is Gorenstein"
systematically preserves the same relative-growth obstruction in injective
resolutions.

The higher-Gorenstein route should therefore reverse the order of
construction: begin with a class whose Iwanaga--Gorenstein property and
CM-finiteness are theoretical, then engineer an orientation-reversing stable
core or projective boundary.  It should not promote arbitrary negative RFS
endomorphism rings and test Gorensteinness afterward.

## Canonical implications

- All eighty minimal determinant-`-1` selected-pair rings in nonstandard
  `(D9,1/3,1)` are not Iwanaga--Gorenstein.
- The complete minimal selected-pair regime cannot be recycled as a
  CM-Auslander two-stage construction.
- A successor should guarantee higher Gorensteinness structurally before
  tuning Cartan orientation.
