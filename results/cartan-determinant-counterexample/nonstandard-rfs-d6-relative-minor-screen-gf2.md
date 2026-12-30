# Nonstandard RFS `(D6,1/3,1)` relative-minor screen over `GF(2)`

## Status

Verified-computationally for **every basic partial generator containing the
two indecomposable projectives** in the smallest nonstandard
representation-finite selfinjective host.  Among all `2^18` choices of
stable summands, every determinant-`-1` endomorphism algebra has a cyclic
relative transition matrix and therefore infinite global dimension.  This
subsumes the earlier pair/triple and omitted-six screens.  It is an
obstruction result, not a Cartan counterexample, and it does not cover
modules which omit a projective.

## Command and environment

```text
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  tools/research_preflight.py --profile qpa --json
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  experiments/cartan-determinant-counterexample/rfs-d6-nonstandard-relative-minor-screen/verify.py \
  --output data/cartan-determinant-counterexample/nonstandard-rfs-d6-relative-minor-screen-gf2.json
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  experiments/cartan-determinant-counterexample/rfs-d6-nonstandard-relative-minor-screen/all_partial_generators.py \
  --output data/cartan-determinant-counterexample/nonstandard-rfs-d6-all-partial-generators-gf2.json
```

The QPA preflight passed.  The exact engine was the QPA Python binding to
the qpa-rust port at commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.  Computations use right
modules over `GF(2)`.

## Host and conventions

The verifier constructs Asashiba's nonstandard RFS algebra of type
`(D6,1/3,1)`.  Its quiver has two vertices, arrows

```text
v2 --a1--> v1 --a2--> v2
                b loop at v1,
```

and relations, in QPA's left-to-right path convention,

```text
a2 a1 = b^2,
a1 a2 a1 = 0,
a2 a1 a2 = 0,
a1 a2 = a1 b a2.
```

QPA obtains

```text
dim A = 10,
C(A) = [[4,2],[2,2]],
det C(A) = 4.
```

Both projectives are injective.  The complete catalog through length seven
has 20 indecomposable modules: two projective and 18 stable.  Exact
irreducible morphisms and Auslander--Reiten translations identify the stable
quiver with `Z D6/<tau^3>`.

Mesh vertices are indexed by `6p+i`, where the `D6` edges are
`0-1-2-3` with fork leaves `4,5` attached to `3`, and `p` is modulo three.
The symmetry used is translation `C3` and fork exchange `C2`.

## Complete partial-generator census

For each nonempty set `J` of omitted stable indecomposables, the complete
determinant distribution is

```text
 -8:      3     -4:     84     -3:      3     -2:    549
 -1:   5256      0:  45763      1: 174978      2:  29220
  3:   1578      4:   4088      5:    141      6:     60
  7:      3      8:    395     16:     21     32:      1
```

The `5,256` determinant-`-1` sets form `1,048` orbits under `C3 x C2`.
For every labeled set—not merely each orbit representative—the verifier
computes the quotient-Hom Cartan matrix `D` and the relative transition
matrix `F`, checks

```text
I+F=R[J,J]D,
```

and asserts that `F` is entrywise nonnegative.  The exact distributions are

```text
det D                         orbits   labeled sets
  1                             1047          5253
  2                                1             3

shortest cycle in supp(F)     orbits   labeled sets
  1 (self-loop)                   37           189
  2                              1011          5067
  acyclic                           0             0
```

Thus every determinant-`-1` case has nonnilpotent `F`, so the relative
resolution never terminates and the corresponding endomorphism algebra has
infinite global dimension.  The full Auslander generator has determinant
`+1`.

## Negative pairs

There are no negative singletons.  The 24 negative pairs form six orbits:

| Representative | Determinant | Orbit size | Simple recurrence |
|---|---:|---:|---|
| `[0,4]` | `-1` | 6 | `K0` divides `K3` |
| `[0,7]` | `-4` | 3 | `K0` divides `K1` |
| `[1,3]` | `-4` | 3 | `K0` divides `K1` |
| `[1,14]` | `-4` | 3 | `K0` divides `K1` |
| `[3,9]` | `-4` | 3 | `K0` divides `K4` |
| `[3,16]` | `-2` | 6 | `K0` divides `K2` |

## Negative triples

The 60 negative triples form twelve orbits:

| Representative | Determinant | Orbit size | Simple recurrence |
|---|---:|---:|---|
| `[0,2,4]` | `-1` | 6 | `K0` divides `K1` |
| `[0,2,7]` | `-4` | 3 | `K0` divides `K1` |
| `[0,4,5]` | `-1` | 3 | `K0` divides `K1` |
| `[0,4,7]` | `-2` | 6 | `K0` divides `K1` |
| `[0,4,9]` | `-1` | 6 | `K0` divides `K1` |
| `[0,7,9]` | `-4` | 3 | `K0` divides `K1` |
| `[1,3,16]` | `-2` | 6 | `K0` divides `K1` |
| `[1,14,16]` | `-2` | 6 | `K0` divides `K1` |
| `[2,3,16]` | `-1` | 6 | `K0` divides `K1` |
| `[2,4,9]` | `-1` | 6 | `K0` divides `K4` |
| `[2,10,15]` | `-1` | 6 | `K0` divides `K2` |
| `[3,16,17]` | `-3` | 3 | `K0` divides `K2` |

Here `K_i divides K_j` means that QPA certified `K_i` as an actual direct
summand of `K_j` in one minimal right-relative simple resolution.  Relative
syzygy additivity makes each sequence nonterminating.  Translation and fork
symmetry transport the conclusion across each orbit.  Thus every negative
pair and triple gives an endomorphism algebra of infinite global dimension.

## Negative omitted six-sets

Negative principal mesh minors first occur on omitted sets of size six.
There are exactly 18, in five symmetry orbits:

| Representative | Determinant | Orbit size |
|---|---:|---:|
| `[0,1,2,7,12,14]` | `-1` | 3 |
| `[1,2,3,7,9,14]` | `-1` | 3 |
| `[2,3,4,5,9,15]` | `-1` | 3 |
| `[2,3,4,9,14,16]` | `-1` | 6 |
| `[3,4,5,9,16,17]` | `-1` | 3 |

For each representative, the verifier computes minimal right approximations
of all six omitted modules, decomposes their kernels in the complete module
catalog, and constructs the nonnegative transition matrix `F`.  It also
computes the ideal-quotient Hom matrix `D` and checks entrywise

```text
I+F=M[J,J]D.
```

All five representatives have

```text
det M[J,J] = -1,
det D = +1,
det(I+F) = -1.
```

Each support graph contains a directed cycle, so `F` is nonnilpotent.
Translation and fork symmetry close all 18 omitted sets.  By the relative
transition criterion, all 18 rank-14 endomorphism algebras have infinite
global dimension.

## Reproducibility

The maintained
[`verifier`](../../experiments/cartan-determinant-counterexample/rfs-d6-nonstandard-relative-minor-screen/verify.py)
asserts the presentation invariants, complete module catalog, stable
translation-quiver identification, exact mesh-orbit census, direct Hom
determinants, all 18 recurrence certificates, the omitted-six census, and
all five quotient/transition factorizations before emitting JSON to
`data/cartan-determinant-counterexample/nonstandard-rfs-d6-relative-minor-screen-gf2.json`.

The complete
[`all-partial-generators verifier`](../../experiments/cartan-determinant-counterexample/rfs-d6-nonstandard-relative-minor-screen/all_partial_generators.py)
enumerates all `262,143` nonempty omitted sets, directly checks all `5,256`
negative labeled quotient-Hom transitions, and emits the compact census to
`data/cartan-determinant-counterexample/nonstandard-rfs-d6-all-partial-generators-gf2.json`.
