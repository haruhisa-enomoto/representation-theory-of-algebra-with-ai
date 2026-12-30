# A three-round closed-point mutation pool over `GF(2)`

Status: verified-computationally

## Scope and result

Let `A` be the rank-three, dimension-nine algebra with arrows

```text
a,b: v0 -> v1,    c,d: v1 -> v2
```

and relations `ad-bc` and `bd+bc+ac` over `GF(2)`.  Its simple right modules
have projective dimensions `2,1,0`, so `A` has global dimension two.  Start
with the closed-point module `M` of dimension vector `[2,2,2]` on which

```text
a=c=I_2,    b=d=[[0,1],[1,1]].
```

It is an indecomposable brick over `GF(4)` in the sense that
`End_A(M)=GF(4)`, but it is not rigid: its self-Ext dimensions in degrees one
and two are `0,2`.

Three bounded rounds of nonzero `Ext^1` extensions, described exactly in the
machine record, record 19 indecomposable isomorphism types including `M`.
Four nonprojective types are self-orthogonal split bricks, with dimension
vectors

```text
[2,3,2], [2,3,2], [3,4,2], [2,4,3]
```

and projective dimensions `1,2,2,1`, respectively.  Together with the three
projectives and three injectives they form a ten-letter elementary pool.  Its
exact direct compatibility number is three.  The unrestricted tensor-word
graphs have:

| word length | vertices | edges | product rank | exact maximum clique |
|--:|--:|--:|--:|--:|
| 2 | 100 | 1,521 | 9 | 9 |
| 3 | 1,000 | 153,959 | 27 | 27 |

Thus this mutation route supplies new self-orthogonal modules but no
counterexample, either directly or through tensor words of lengths two and
three.  Since the graphs are unrestricted, they can only overcount the
number of pairwise nonisomorphic basic tensor summands.

## Computation

The mutation pool was generated with the source-faithful QPA engine through
the Python `qpa` API (`qpa-rust` 0.1.0, Rust 1.88.0), for right modules over
`GF(2)`:

```text
uv run python experiments/boundedness-counterexample/diamond-closed-point-mutations-python-qpa.py --output data/boundedness-counterexample/diamond-closed-point-mutations-gf2.json
```

The algebra has global dimension two, so the recorded Ext calculations
resolve all positive degrees.  Generate the unrestricted word graphs with

```text
uv run python experiments/boundedness-counterexample/tensor-word-capacity/export_tensor_graph.py data/boundedness-counterexample/diamond-closed-point-mutations-gf2.json LENGTH2.clq --length 2 --unrestricted
uv run python experiments/boundedness-counterexample/tensor-word-capacity/export_tensor_graph.py data/boundedness-counterexample/diamond-closed-point-mutations-gf2.json LENGTH3.clq --length 3 --unrestricted
```

The exact clique solver was MoMC2016 by Chu-Min Li and Hua Jiang, using the
authors' revised 2019 source at
`https://www.mis.u-picardie.fr/~cli/MoMC2016.c`, SHA-256
`ffe9251b95853997e43426a401c0c8e0d4eb8488375d9e753286bd60aebd3ccd`,
compiled with GCC 11.4.0 by

```text
gcc -O3 -DNDEBUG -DMOMC MoMC2016.c -o MoMC -lm
```

The exact decisions and graph hashes are in
`data/boundedness-counterexample/diamond-closed-point-tensor-decisions-gf2.json`.

## Limitations

The calculation exhausts only the three explicitly described mutation
rounds and tensor lengths two and three for the resulting pool.  It does not
classify all modules over `A`, all iterated extensions, or arbitrary modules
over the tensor powers of `A`.
