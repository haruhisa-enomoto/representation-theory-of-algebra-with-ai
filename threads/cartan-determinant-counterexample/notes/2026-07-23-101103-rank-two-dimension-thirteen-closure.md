# Rank-two dimension-thirteen arbitrary-field closure

Date: 2026-07-23T10:11:03+09:00
Agent: codex
Status: verified-computationally (exact finite census and unit-minor
certificates); proved/agent (arbitrary-field syzygy exclusion)

## Outcome

There is no split basic algebra over any field with exactly two simple
modules, dimension 13, finite global dimension, and Cartan determinant `-1`.
Together with the Cartan classification in claim 15, this raises the
two-simple split-basic lower bound to dimension 16.

Up to opposite algebra and vertex interchange, the target is

```text
C = [[3,2],[5,3]],
```

with arrows `a_i:0->1` and a unique arrow `b:1->0`, where the number of
`a_i` is 2, 3, or 4.  Claim 15 gives `J^6=0`.

## Exact normal-language and support census

A normal path of length `L` has a normal contiguous factor in every length
`2,...,L`.  The exact higher-path budget therefore bounds `L` by one more
than that budget, and an empty layer forces every later layer to be empty.
This gives exhaustive factorial cutoffs 9, 8, and 7 for the three quivers.

| Arrows `(0->1,1->0)` | Languages | Arrow-language orbits | Opposite seed orbits | Boolean supports |
|---|---:|---:|---:|---:|
| `(2,1)` | 8 | 4 | 3 | 5,664 |
| `(3,1)` | 87 | 15 | 10 | 117,202 |
| `(4,1)` | 172 | 11 | 8 | 225,678 |
| **Total** | **267** | **30** | **21** | **348,544** |

The opposite-minimized seed charts are retained only as an audit.  Arrow
reordering and passage to the opposite can change the chosen triangular
completely reduced chart, so the universal coefficient census uses every
fixed-label language and every one of the 348,544 supports.

The exact first-stage partition is:

| Arrows | Positive weight | Guard only | Unit overlap | Unit `J^6` | Residual |
|---|---:|---:|---:|---:|---:|
| `(2,1)` | 69 | 36 | 5,556 | 3 | 0 |
| `(3,1)` | 3,820 | 984 | 111,348 | 823 | 227 |
| `(4,1)` | 30,734 | 3,248 | 183,808 | 5,797 | 2,091 |
| **Total** | **34,623** | **4,268** | **300,712** | **6,623** | **2,318** |

Positive integral arrow weights and recursive guards force determinant one
at finite global dimension by claims 10 and 26.  In the next two categories,
a required overlap or radical-sixth equation restricts on the declared
support torus to a monomial with coefficient `+1` or `-1`, so it cannot
vanish over any field.

## Residual quadratic-relation certificates

For `(3,1)`, form at each vertex the matrix whose columns are minimal
self-relations and whose rows are their coefficients on the quadratic self
paths.  Every one of the 227 residual supports has a `2 x 2` minor that is a
unit-coefficient monomial in active coordinates.  The witness distribution
at `(vertex 0,vertex 1)` is

```text
(false,true): 35,  (true,false): 35,  (true,true): 157.
```

Thus two self-relation classes have independent degree-two images.  If `r`
is the arrow ideal and `I` the admissible relation ideal, then
`I subset r^2` and `rI+Ir subset r^3`; hence those quadratic images remain
independent in `I/(rI+Ir)` and give independent top generators of a second
syzygy.

For `(4,1)`, the same conclusion is presentation-independent.  There are
four quadratic self paths `b a_i` at vertex 1, while
`dim e_1 J e_1=C_11-1=2`.  The multiplication map therefore has kernel
dimension at least two.  These homogeneous quadratic relations remain
independent modulo `rI+Ir`.  The language census independently records two
quadratic self tips in 156 languages and three in 16.

## Unique-outgoing syzygy lemma

Use right modules and let `T` be the simple at vertex 1.  Since normal paths
from source `j` give Cartan column `j`,

```text
dim P_0=(3,5),  dim P_1=(2,3),  dim Omega^2(T)=(1,3).
```

Two independent self-relation classes give a two-dimensional subspace `U`
of `Omega^2(T)e_1` that injects into its top.  Right multiplication by the
only outgoing arrow `b` maps `U` into the one-dimensional space
`Omega^2(T)e_0`.  Its kernel contains a nonzero `z`; because `b` is the only
arrow out of vertex 1, `zJ=0`.  The top class of `z` is nonzero, so `zA` is a
copy of `T`.  The top projection, followed by a semisimple projection onto
that copy, splits its inclusion.  Hence

```text
T is a direct summand of Omega^2(T),
```

which forces `pd(T)=infinity`.  If the unit minor occurs only at vertex 0,
pass to `A^op` and interchange the two vertices; for the permutation matrix
`P`, one has `P C^T P=C`, and finite global dimension is left-right
symmetric.

## Artifacts and verification

The compact certificate is
`rank-two-dimension13-arbitrary-field-closure.json`.
It is produced from a full self-contained discovery census by the maintained
[`generator`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension13-arbitrary-field-closure.py)
and
[`compact builder`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension13-compact-certificate.py).
The compact-only
[`verifier`](../../../experiments/cartan-determinant-counterexample/verify-rank-two-dimension13-arbitrary-field-closure.py)
uses only the compact certificate.  It re-enumerates all 267 languages,
recomputes the 348,544-mask universe from their exact coordinate counts,
exhaustively reclassifies every `(2,1)` and `(3,1)` support, reconstructs the
complete set of 227 residuals and all unit minors, and checks the universal
`(4,1)` tip distribution.

The exact commands are

```text
uv run python experiments/cartan-determinant-counterexample/rank-two-dimension13-arbitrary-field-closure.py --output .research-scratch/cartan-determinant-counterexample/rank-two-dimension13-full.json
uv run python experiments/cartan-determinant-counterexample/rank-two-dimension13-compact-certificate.py --frontier .research-scratch/cartan-determinant-counterexample/rank-two-dimension13-full.json --output data/cartan-determinant-counterexample/rank-two-dimension13-arbitrary-field-closure.json
uv run python experiments/cartan-determinant-counterexample/verify-rank-two-dimension13-arbitrary-field-closure.py data/cartan-determinant-counterexample/rank-two-dimension13-arbitrary-field-closure.json
```

The fresh complete discovery run used Python 3.12.11 and SymPy 1.14.0 and
took 602.6 seconds.  The final hashes are

```text
d5454e096658b9acdd012fb70b4871e10f10eb9628bbaebf26e4bbe559bccf7c  generator
9740c5236c99f0150d7c13445672d0c7c32fd59f7904243cf4ec5e24288cab4b  compact builder
9b6d396dc9de10b3f4f7b5e7e36f7d06dee7c23280c4e6da8b0f42b4e7e1d6d8  verifier
9831101c0a1987028677d3f46a99250fa78b3ec201f7dfcd9d41ab0a4ef309b6  compact certificate
5c7abab7a568eaa6e0f970ae60b3c4879c5942b196f989494f4006d0fc731680  ignored full intermediate
```

The full output agrees with the exploratory run on every universe count,
quiver summary, cell, and residual.  The programs passed `py_compile`, Ruff,
and the final compact-only verifier.  The internal `rank2_dim13_languages`
agent produced the census and proof package; `dim13_checkpoint_review`
independently audited the arbitrary-field reasoning and characteristic
integrity, and the lead checked and canonicalized both returns.  No QPA
computation or new literature claim was needed.  The owner's standing
direction is to check the local
catalog first and then use the Benson archive immediately if a needed source
is absent or public retrieval is troublesome.

## Canonical implications

- Add claim 36 excluding the complete dimension-13 rank-two frontier over
  every field.
- Add claim 37 raising the two-simple split-basic lower bound to dimension
  16.
- Replace dimension 13 by the corrected dimension-16 frontier as the live
  structural target.
