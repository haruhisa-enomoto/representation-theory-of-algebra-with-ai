# Nonstandard RFS `D9` negative-pair screen over `GF(2)`

## Status

Verified-computationally for every stable singleton and pair in Asashiba's
nonstandard representation-finite selfinjective algebra of type
`(D9,1/3,1)`.  All eighty pair selections with Cartan determinant `-1` have
infinite global dimension.  No counterexample is obtained.

## Host and stable category

In QPA's left-to-right convention the algebra has vertices `v0,v1,v2`, a
loop `b` at `v0`, and the oriented cycle

```text
v0 --a3--> v2 --a2--> v1 --a1--> v0.
```

Its relations are

```text
a3 a2 a1 = b^2,
a1 a3 a2 a1 = a2 a1 a3 a2 = a3 a2 a1 a3 = 0,
a1 a3 = a1 b a3.
```

The exact host data are

```text
dim A = 18,
C(A) = [[4,2,2],[2,2,1],[2,1,2]],
det C(A) = 4.
```

All three projectives are injective.  Traversal from the simple modules finds
exactly 45 stable indecomposable modules.  Their irreducible maps and computed
Auslander--Reiten translation identify the stable quiver with
`Z D9/<tau^5>`.

## Mesh screen

Index stable vertices by `9p+i`, where `0<=i<=8` and `p` is modulo five.
The full stable mesh determinant is `4`.  The complementary-minor
distributions are

```text
selected singletons:
  -4:10, 0:15, 1:10, 4:10;

selected pairs:
  -24:5, -16:15, -12:5, -9:10, -8:80, -5:10,
  -4:205, -3:40, -2:20, -1:80, 0:380, 1:80, 4:50, 8:10.
```

By the relative-transition determinant obstruction, a finite-global-dimension
selection can only have determinant of magnitude one.  The only negative
pair targets are therefore the eighty determinant-`-1` pairs.  Under
translation and exchange of the two `D9` fork vertices, they form eight
orbits, each of size ten, represented by

```text
[0,7], [0,16], [0,34], [1,7],
[1,25], [1,34], [1,43], [7,25].
```

## Exact nontermination certificates

For every one of the eighty pairs `{X,Y}`, the verifier forms the five-term
basic generator

```text
N = A direct_sum X direct_sum Y
```

and checks directly that

```text
det C(End_A(N)^op) = -1.
```

It then computes exact relative projective resolutions of the five simples
until it finds a kernel `K_e` which is a direct summand of a later kernel
`K_l`.  Relative syzygy is additive, so this recurrence proves that the
simple has infinite projective dimension.  The latest recurrence depths are

| Later kernel | Number of pairs |
|---:|---:|
| `K_2` | 13 |
| `K_3` | 34 |
| `K_4` | 28 |
| `K_5` | 5 |

Thus all eighty rank-five negative endomorphism algebras have infinite global
dimension.

## The negative pair rings are not Gorenstein inputs

A Han-style two-stage successor could try to retain these negative rings as
singular inputs and apply the CM-Auslander construction afterward.  The
verifier closes that shortcut for all eighty negative pairs.  It constructs
each endomorphism algebra explicitly.  In every algebra, an indecomposable
injective has a nonzero earlier syzygy which is a direct summand of a later
syzygy; the exact algebra dimensions, injective indices, dimension vectors,
and recurrence degrees are retained in the machine-readable certificates.
The recurrence-degree distribution is

| Earlier syzygy | Later syzygy | Algebras |
|---:|---:|---:|
| 3 | 6 | 12 |
| 4 | 6 | 32 |
| 4 | 7 | 14 |
| 6 | 8 | 22 |

In all eighty cases the witness is indecomposable injective number `3`
(zero-based).  The endomorphism-algebra dimensions range from `24` to `53`.

Minimal syzygy is additive, so each recurrence iterates forever.  Hence that
injective has infinite projective dimension.  Equivalently, the relevant
one-sided self-injective dimension of the algebra is infinite.  None of the
eighty negative pair rings is Iwanaga--Gorenstein, so they cannot serve as
first-stage hosts for the CM-Auslander determinant compiler.

## Complete precluster-to-CM-Auslander screen

The converse construction starts with Gorensteinness rather than testing for
it afterward.  For a selfinjective host, a nonprojective summand set `T`
gives an `n`-precluster tilting generator `A direct_sum T` exactly when it is
stable under `tau_n=tau Omega^(n-1)` and is self-orthogonal in extension
degrees `1,...,n-1`.

The computed stable syzygy permutation has order ten.  For `2<=n<=10`, the
exact classification is

| `n` | `tau_n` orbits | Internally rigid orbits | Precluster subsets, including empty |
|---:|---:|---:|---:|
| 2 | 8 | 0 | 1 |
| 3 | 9 | 0 | 1 |
| 4 | 40 | 5 | 6 |
| 5 | 9 | 0 | 1 |
| 6 | 8 | 0 | 1 |
| 7 | 9 | 0 | 1 |
| 8 | 8 | 0 | 1 |
| 9 | 45 | 0 | 1 |
| 10 | 8 | 0 | 1 |

The five valid `n=4` orbits are mutually incompatible singleton sets, at
mesh vertices

```text
0, 9, 18, 27, 36.
```

For `n>=11`, a nonprojective summand is impossible: the required vanishing
range contains degree ten, while `Omega^10 X isomorphic_to X`, so
`Ext^10(X,X)` contains the stable identity.

For each of the five nontrivial `4`-precluster generators `M`, the first-stage
ring `Gamma=End_A(M)` is minimal Auslander--Gorenstein and has Cartan
determinant `0`.  Iyama--Solberg's category `Z(add M)` contains exactly 12
indecomposables, including the three projectives.  Their CM duality identifies
this category, contravariantly, with `CM Gamma`.  Therefore the Hom matrix of
the twelve objects is the CM-Auslander Cartan matrix up to transpose.  In all
five cases its determinant is

```text
det C(CM-Aus(Gamma)) = +1.
```

Thus the complete nontrivial higher-precluster regime of this nonstandard
`D9` host guarantees Gorensteinness but again repairs Cartan orientation at
the finite-global-dimension CM-Auslander stage.

## Minimal negative omitted blocks

Let `J` be the set of omitted stable objects.  A minimal negative principal
block is connected in the undirected support of the mesh matrix, because
determinants multiply over disconnected blocks.  Exhausting connected sets
gives

| `|J|` | Connected sets | Principal determinant distribution |
|---:|---:|---|
| 1 | 45 | `1:45` |
| 2 | 125 | `1:125` |
| 3 | 445 | `1:445` |
| 4 | 1,725 | `1:1,725` |
| 5 | 6,964 | `1:6,955, 2:9` |
| 6 | 28,215 | `0:120, 1:28,095` |
| 7 | 112,590 | `0:760, 1:111,670, 2:160` |
| 8 | 440,380 | `-1:45, 0:2,970, 1:435,435, 2:1,930` |

Thus the first negative principal blocks occur at size eight, and there are
exactly 45, all with determinant `-1`.  They form eight `C5 x C2` orbits,
represented by

```text
[0,1,2,10,19,28,36,38]
[1,2,3,10,12,20,29,38]
[2,3,4,12,21,30,38,40]
[3,4,5,12,14,22,31,40]
[4,5,6,14,23,32,40,42]
[5,6,14,16,24,25,33,42]
[5,6,15,16,17,24,33,42]
[6,7,8,15,24,33,43,44].
```

For each representative the verifier computes the ideal-quotient Hom matrix
`D` by spanning all maps through the 37 selected stable objects and through
projectives.  Claim 82's exact factorization then gives

```text
I+F = M[J,J] D.
```

All eight orbits have

```text
det M[J,J] = -1,
det D = +1,
det(I+F) = -1,
F nonnilpotent.
```

Hence all 45 associated rank-40 endomorphism algebras have infinite global
dimension.  The nonstandard deformation again repairs quotient orientation
instead of producing an acyclic negative transition.

## Command and environment

```text
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  experiments/cartan-determinant-counterexample/rfs-d9-nonstandard-negative-pair-screen/verify.py \
  --output data/cartan-determinant-counterexample/nonstandard-rfs-d9-negative-pair-screen-gf2.json
```

The verifier used right modules over `GF(2)` and the QPA Python binding to the
Rust port at commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.  The ignored machine-readable
output is
`data/cartan-determinant-counterexample/nonstandard-rfs-d9-negative-pair-screen-gf2.json`.

## Reproducibility boundary

The verifier exhausts all stable singleton and pair selections and checks the
non-Gorenstein obstruction on every negative pair.  It also exhausts all
nontrivial `n`-precluster generators for `n>=2`; syzygy periodicity proves the
recorded finite `n` range complete.  On the complementary side, it exhausts
all principal blocks through size eight and all
quotient/transition factorizations at the first negative size.  It does not
claim to exhaust intermediate larger selected sets or omitted sets of size
greater than eight.
