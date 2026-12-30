# The universal-extension lattice in the smallest gendo host is non-rigid

Date: 2026-07-22T07:40:32+09:00
Agent: codex

## Host and directed pair

Over `GF(2)`, let

```text
Gamma = GF(2)<x,y>/(x^2,xy,yx,y^2).
```

Starting from the indecomposable projective `P=Gamma` and injective
`I=D(Gamma)`, QPA's basic endomorphism-algebra construction produces a split
rank-two, dimension-13 algebra `A`.  Its first indecomposable projective is
also injective.  Thus, by `boundedness-counterexample-claude:8`, any
self-orthogonal pair of nonprojective modules would become a boundedness
counterexample after adding this projective-injective summand.

Let `S1,S2` be the simple right `A`-modules and set

```text
X = tau(S1),        Y = tau^(-1)(S2).
```

The modules `X` and `Y` are nonprojective, noninjective, indecomposable and
self-orthogonal, with dimension vectors `(3,2)` and `(2,3)`.  Both have
endomorphism triple `(dimension, radical dimension, residue degree)=(1,0,1)`.
The initial directed data are

```text
dim Hom(X,Y)=0,                    dim Hom(Y,X)=4,
dim Ext^{1,...,6}(X,Y)=(6,0,25,0,100,0),
dim Ext^{1,...,6}(Y,X)=(0,0,0,0,0,0).
```

In particular, `X+Y` is not self-orthogonal because `Ext^1(X,Y)` is nonzero.

## Complete universal-extension construction

The six-dimensional vector space `Ext^1(X,Y)` is represented by maps
`Omega(X)->Y`.  For every nonzero subspace `L` of dimension `r`, choose its
unique binary reduced-row-echelon basis and take the direct-sum map

```text
Omega(X) -> Y^r.
```

Pushing out the first syzygy sequence gives

```text
0 -> Y^r -> E_L -> X -> 0.
```

Changing the basis of `L` only composes with an automorphism of `Y^r`, so the
middle term depends only on the subspace.  The reduced-row-echelon enumeration
therefore covers every universal extension of this form exactly once before
isomorphism deduplication of its summands.

The Gaussian-binomial strata and QPA results are:

| `r` | subspaces | `dimvec E_L` | decomposable middles | summand occurrences | distinct types | residue-degree distribution |
|---:|---:|:---:|---:|---:|---:|:---|
| 1 | 63 | `(5,5)` | 54 | 137 | 28 | `1:15, 2:2, 3:2, 4:3, 5:6` |
| 2 | 651 | `(7,8)` | 395 | 1,168 | 24 | `1:17, 2:2, 3:2, 4:3` |
| 3 | 1,395 | `(9,11)` | 1,395 | 3,272 | 16 | `1:13, 2:1, 3:2` |
| 4 | 651 | `(11,14)` | 651 | 2,047 | 10 | `1:9, 2:1` |
| 5 | 63 | `(13,17)` | 63 | 255 | 5 | `1:5` |
| 6 | 1 | `(15,20)` | 1 | 5 | 1 | `1:1` |

There are `63+651+1395+651+63+1=2824` nonzero subspaces.  Every one is
constructed.  The table contains 84 stratumwise distinct indecomposable
summand types; every type has closure status `rejected`, meaning that a
positive self-Ext was found.  None is unresolved at type bound 512 and
dimension bound 65,536.

The exotic residues are genuine but non-rigid: there are respectively
13, 7, 3, and 1 exotic types in strata `r=1,2,3,4`, with residue degrees as
large as five, but none is self-orthogonal.  Strata `r=5,6` have no exotic
type.  Consequently neither the exotic-residue mechanism of
`boundedness-counterexample-claude:6` nor the tensor-permutation mechanism of
`boundedness-counterexample:17` activates here.

## Reproducibility

The verifier is
[`probe.py`](../../../experiments/boundedness-counterexample/gendo-universal-extensions/probe.py).
It was run as

```text
uv run python experiments/boundedness-counterexample/gendo-universal-extensions/probe.py --output data/boundedness-counterexample/gendo-universal-extensions-gf2.json
```

The QPA preflight passed.  The backend was `qpa-rust` 0.1.0 through its
Python binding, with Python 3.12.11 and Rust 1.88.0.  The coefficient field
was the prime field `GF(2)`, and all modules were right modules.

## Canonical implications

- The entire nonzero subspace lattice of `Ext^1(X,Y)` is closed for universal
  extensions in this host; increasing the extension-subspace dimension cannot
  produce a self-orthogonal middle summand.
- The many exotic End-residues in the small strata are systematically
  accompanied by non-rigidity.  A continuation should change the host,
  generator-cogenerator, or module operation rather than repeat this lattice.
