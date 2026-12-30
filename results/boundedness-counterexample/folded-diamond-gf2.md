# Folded diamond rank-two boundary over `GF(2)`

Date: 2026-07-22T16:52:56+09:00
Agent: codex
Status: verified-computationally

## Construction and result

Fold the two outer vertices of the quadratic diamond algebra into a vertex
`x`.  The resulting rank-two quiver has arrows

```text
a,b:x->y,    c,d:y->x.
```

Impose `ad-bc`, `bd+bc+ac`, and every path of length three.  The closed-point
module folds to the explicit dimension-vector `[4,2]` module with

```text
a = [I_2;0],       b = [C;0],
c = [0 I_2],       d = [0 C],
C = [[0,1],[1,1]].
```

It is indecomposable, nonprojective, and noninjective.  Its endomorphism
algebra has `(total,radical,residue)` dimensions `(6,4,2)`, so its residue
division algebra is `GF(4)`.  It is first-Ext rigid but not self-orthogonal:

```text
dim Ext^1(M,M)=0,    dim Ext^2(M,M)=2.
```

The module annihilates all four opposite-corner quadratic paths
`ca,cb,da,db`.  For every one of the 67 subspaces of this four-dimensional
`GF(2)` path space, add a basis to the relations.  In every case the same
module still has self-Ext dimensions `(0,2)` in degrees one and two.  Thus no
opposite-corner relation saturation repairs the exotic seed.

For the baseline with no added opposite-corner quadratic relation, an exact
QPA enumeration through total module dimension six gives:

| indecomposables | `Ext^1`-rigid | all-degree self-orthogonal |
|--:|--:|--:|
| 757 | 14 | 2 |

The two self-orthogonal types in this bounded list are an indecomposable
projective and an indecomposable injective, both of dimension vector `[3,2]`.
The other 12 rigid types fail finite syzygy-closure certification, including
the exotic folded seed.

## Computation

The source-faithful QPA engine was used through the Python API (`qpa-rust`
0.1.0, Rust 1.88.0), for right modules over the prime field `GF(2)`:

```text
uv run python experiments/boundedness-counterexample/folded-diamond-python-qpa.py --output data/boundedness-counterexample/folded-diamond-gf2.json --enumerate-bound 6
```

The 67 seed tests take below one second.  The baseline indecomposable
enumeration and all-degree closure screen took about 500 seconds.  The
machine record contains every relation-space row and every rigid baseline
type.

## Limitations

The 67-presentation statement concerns only the displayed folded seed.  The
arbitrary-module enumeration covers only the baseline presentation and total
dimension at most six.  It does not classify larger modules or modules over
the other 66 presentations.
