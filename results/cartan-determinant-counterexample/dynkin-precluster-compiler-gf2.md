# Dynkin and folded RFS precluster compiler census over `GF(2)`

## Result

The complete higher-precluster classifications in the following 27
representation-finite selfinjective hosts contain 7,501 nontrivial
precluster generators.  For every one, the CM-Auslander algebra of the
associated minimal Auslander--Gorenstein algebra has Cartan determinant one.

| Host | Stable indecomposables | Syzygy order | Nontrivial preclusters | CM-Auslander determinants |
|---|---:|---:|---:|---|
| `Pi(A3)` | 9 | 6 | 44 | all `1` |
| `Pi(A4)` | 36 | 6 | 6,624 | all `1` |
| `T(kA2)` | 4 | 4 | 4 | all `1` |
| `T(kA3)` | 9 | 6 | 18 | all `1` |
| `T(kA4)` | 16 | 8 | 12 | all `1` |
| `T(kA5)` | 25 | 10 | 15 | all `1` |
| `T(kA6)` | 36 | 12 | 34 | all `1` |
| `T(kD4)` | 20 | 5 | 45 | all `1` |
| `T(kD5)` | 35 | 14 | 7 | all `1` |
| `T(kD6)` | 54 | 9 | 21 | all `1` |
| `T(kD7)` | 77 | 22 | 11 | all `1` |
| `T(kD8)` | 104 | 13 | 13 | all `1` |
| `T(kE6)` | 66 | 22 | 0 | vacuous |
| `T(kE7)` | 119 | 17 | 0 | vacuous |
| nonstandard `(D6,1/3,1)` | 18 | 3 | 12 | all `1` |
| `M(1,1)`, type `(A3,1,2)` | 9 | 6 | 44 | all `1` |
| `M(2,1)`, type `(A5,1,2)` | 25 | 5 | 5 | all `1` |
| `M(3,1)`, type `(A7,1,2)` | 49 | 14 | 135 | all `1` |
| `M(4,1)`, type `(A9,1,2)` | 81 | 9 | 21 | all `1` |
| `M(5,1)`, type `(A11,1,2)` | 121 | 22 | 299 | all `1` |
| type `(D4,1,2)` | 20 | 10 | 7 | all `1` |
| type `(D5,1,2)` | 35 | 14 | 9 | all `1` |
| type `(D6,1,2)` | 54 | 18 | 71 | all `1` |
| type `(D7,1,2)` | 77 | 22 | 13 | all `1` |
| type `(D8,1,2)` | 104 | 26 | 15 | all `1` |
| type `(D4,1,3)` | 20 | 5 | 0 | vacuous |
| type `(E6,1,2)` | 66 | 22 | 22 | all `1` |

The first-stage precluster endomorphism determinants are not forced to be
one: the census contains values `0`, `1`, `2`, and `4`.  Positivity occurs after
passing to the exact `Z(C)` category dual to the Cohen--Macaulay category.

## Exactness

For a selfinjective host, a basic generator has the form `A direct_sum T`.
For each `n>=2`, the verifier:

1. traverses the complete connected stable Auslander--Reiten quiver;
2. partitions it into orbits of `tau_n=tau Omega^(n-1)`;
3. rejects every orbit with an internal `Ext^i`, `1<=i<n`;
4. enumerates every mutually compatible union of the remaining orbits;
5. forms the complete two-sided Ext-orthogonal category `Z(C)`; and
6. computes its exact integer Hom determinant.

The stable-quiver sizes agree with the RFS types.  The search stops at the
stable syzygy order `p`: for `n>p`, every nonprojective `X` has its stable
identity in `Ext^p(X,X)`, so no nonprojective `n`-precluster summand exists.
This is therefore not a module-length-bounded census.

## Reproduction

Engine: Python QPA bindings, port commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`; right modules over `GF(2)`.
Path products use QPA's traversal order.

```text
UV_CACHE_DIR=/tmp/codex-uv-cache uv run python \
  experiments/cartan-determinant-counterexample/dynkin-precluster-compiler/verify.py \
  --output data/cartan-determinant-counterexample/dynkin-precluster-compiler-gf2.json
```

Maintained verifier:
[`verify.py`](../../experiments/cartan-determinant-counterexample/dynkin-precluster-compiler/verify.py)

Machine-readable output (ignored data workspace):
`data/cartan-determinant-counterexample/dynkin-precluster-compiler-gf2.json`

## Scope

This closes only the listed hosts over `GF(2)`.  It does not prove positivity
for all representation-finite selfinjective algebras or all precluster
compilers.  It does show that the smallest torsion-two and torsion-three
Dynkin foldings do not supply the missing orientation reversal.  No Cartan
counterexample is produced.
