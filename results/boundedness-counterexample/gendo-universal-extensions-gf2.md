# Universal extensions in the smallest GF(2) Morita--Tachikawa host

Let

```text
Gamma = GF(2)<x,y>/(x^2,xy,yx,y^2)
```

and form the rank-two endomorphism host from the basic
generator-cogenerator `Gamma + D(Gamma)`.  The resulting algebra `A` has
dimension 13 and one indecomposable projective-injective module.

For its two simple right modules, put

```text
X = tau(S1),        Y = tau^(-1)(S2).
```

Both are nonprojective, noninjective, indecomposable self-orthogonal modules,
with dimension vectors `(3,2)` and `(2,3)`.  Their endomorphism algebras are
both `GF(2)`.  The directed wall is

```text
dim Hom(X,Y)=0,      dim Hom(Y,X)=4,
dim Ext^1(X,Y)=6.
```

For every nonzero `r`-dimensional subspace `L` of `Ext^1(X,Y)`, the program
uses the unique reduced-row-echelon basis of `L` to construct the universal
extension

```text
0 -> Y^r -> E_L -> X -> 0.
```

Every middle term is decomposed, its indecomposable summands are deduplicated
within the stratum, and every distinct type is tested for all-degree
self-orthogonality by finite syzygy closure.

| `r` | subspaces | dimension vector of `E_L` | decomposable middles | summand occurrences | distinct types | End-residue-degree distribution |
|---:|---:|:---:|---:|---:|---:|:---|
| 1 | 63 | `(5,5)` | 54 | 137 | 28 | `1:15, 2:2, 3:2, 4:3, 5:6` |
| 2 | 651 | `(7,8)` | 395 | 1,168 | 24 | `1:17, 2:2, 3:2, 4:3` |
| 3 | 1,395 | `(9,11)` | 1,395 | 3,272 | 16 | `1:13, 2:1, 3:2` |
| 4 | 651 | `(11,14)` | 651 | 2,047 | 10 | `1:9, 2:1` |
| 5 | 63 | `(13,17)` | 63 | 255 | 5 | `1:5` |
| 6 | 1 | `(15,20)` | 1 | 5 | 1 | `1:1` |

All 2,824 nonzero subspaces are covered.  Every one of the 84 stratumwise
indecomposable types is rejected by a positive self-Ext; no closure is
unresolved.  In particular, the 24 stratumwise exotic-End types are all
non-self-orthogonal.  Thus the universal-extension lattice supplies neither
a projective-injective-assisted pair, an exotic-residue tensor candidate, nor
a tensor-permutation sequence.

The verifier is
`experiments/boundedness-counterexample/gendo-universal-extensions/probe.py`.
Its machine-readable output is
`data/boundedness-counterexample/gendo-universal-extensions-gf2.json`.
