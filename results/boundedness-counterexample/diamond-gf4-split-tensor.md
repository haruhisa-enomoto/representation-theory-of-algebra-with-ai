# The quadratic diamond splits to a gentle algebra over `GF(4)`

Date: 2026-07-22T18:19:18+09:00
Agent: codex
Status: proved/agent and verified-computationally as scoped below

## Structural closure of the single algebra

Let `z` satisfy `z^2+z+1=0` in `GF(4)`.  For the rank-three diamond
algebra with arrows `a,b:0->1`, `c,d:1->2` and relations

```text
r1 = ad-bc,              r2 = bd+bc+ac,
```

make the invertible arrow changes

```text
alpha = a+z^2 b,   beta = a+z b,
gamma = c+z d,     delta = c+z^2 d.
```

In characteristic two,

```text
alpha gamma = r2+z r1,       beta delta = r2+z^2 r1.
```

Thus the algebra has the monomial presentation with relations
`alpha gamma` and `beta delta`; it is gentle.  Its three simple modules
have projective dimensions `2,1,0`, so every module is perfect.

Amiot--Plamondon--Schroll, arXiv:1904.02555v3, TeX lines 596--606 and
1138--1268, identify the indecomposable summands of a presilting object
over a gentle algebra with an admissible collection of arcs and bound such
a collection by the number of arcs in a dissection, which is the algebra
rank.  Liu--Zhou, arXiv:2302.12502v2, TeX lines 295--297, explicitly records
the resulting positive answer to the presilting Rank Question for gentle
algebras.  Apply this to stalk complexes over the opposite algebra (also
gentle).  Therefore this `GF(4)` diamond algebra satisfies the boundedness
conjecture for every self-orthogonal right module, not merely in the
computed module range.

## Split closed points and tensor pools

The exotic `GF(2)` dimension-vector `[2,2,2]` module splits after scalar
extension into the conjugate modules

```text
X_z:     a=c=1, b=d=z,
X_z2:    a=c=1, b=d=z^2,
```

both of dimension vector `[1,1,1]`.  Each is an indecomposable brick of
projective dimension two and is self-orthogonal in every positive degree.
The old second-Ext obstruction becomes entirely cross-Galois:

```text
Ext^{1,2,3}(X_z,X_z2)  = (0,1,0),
Ext^{1,2,3}(X_z2,X_z)  = (0,1,0).
```

Adjoining these two modules to the scalar extensions of the ten claim-29
letters gives a 12-letter split pool.  Its direct compatibility maximum is
three.  Exact tensor-word graphs give:

| word length | vertices | edges | maximum | tensor rank |
|---:|---:|---:|---:|---:|
| 2 | 144 | 2,137 | 9 | 9 |
| 3 | 1,728 | 293,747 | 27 | 27 |

Every compatible word pair in these two graphs is already separated by
dimension vector or a Hom-zero direction, so the unrestricted and
certified-distinct graphs coincide.

The new pool also stops exactly at product rank in all of the following
mixed scopes after scalar extension to `GF(4)`:

- 13 pairs with the eight hereditary, four Nakayama, and selected coil
  pools;
- one pair with the v2-transport pool;
- 55 triples with two distinct rank-at-most-four base pools; and
- 11 triples containing the new diamond pool, v2-transport, and one
  rank-at-most-four base pool.

All 80 mixed decisions are exact and none timed out.  The base letters
have split End residues, so scalar extension preserves their elementary
indecomposability; Hom and Ext vanishing base-change faithfully.

## Computation

The source-faithful QPA engine was used through its Python API for right
modules over `GF(4)`: `qpa-rust` 0.1.0 at port commit
`9d682f42e2074876430dd9cf5924745a818a9bac`, Rust 1.88.0.  This exact port
commit is recorded because the computation uses the newly implemented
finite-extension-field API.

```text
uv run python experiments/boundedness-counterexample/diamond-closed-point-mutations-python-qpa.py --output data/boundedness-counterexample/diamond-closed-point-mutations-gf2.json

uv run python experiments/boundedness-counterexample/diamond-gf4-split-tensor-python-qpa.py --output data/boundedness-counterexample/diamond-gf4-split-tensor.json

uv run python experiments/boundedness-counterexample/tensor-word-capacity/mixed_pool_scan.py --output data/boundedness-counterexample/diamond-gf4-mixed-pairs.json --field 'GF(4)' --workers 4 --timeout 180 --extra-pool diamond-gf4:data/boundedness-counterexample/diamond-gf4-split-tensor.json --only-extra-pairs

uv run python experiments/boundedness-counterexample/tensor-word-capacity/mixed_pool_scan.py --output data/boundedness-counterexample/diamond-gf4-v2-mixed-pair.json --field 'GF(4)' --workers 1 --timeout 180 --extra-pool diamond-gf4:data/boundedness-counterexample/diamond-gf4-split-tensor.json --extra-pool v2:data/boundedness-counterexample/v2-transport-pair-tensor-gf2.json --only-extra-pairs --require-all-extra

uv run python experiments/boundedness-counterexample/tensor-word-capacity/mixed_new_pool_triple_scan.py --output data/boundedness-counterexample/diamond-gf4-mixed-triples.json --field 'GF(4)' --workers 4 --timeout 120 --extra-pool diamond-gf4:data/boundedness-counterexample/diamond-gf4-split-tensor.json

uv run python experiments/boundedness-counterexample/tensor-word-capacity/mixed_new_pool_triple_scan.py --output data/boundedness-counterexample/diamond-gf4-v2-mixed-triples.json --field 'GF(4)' --workers 4 --timeout 120 --extra-pool diamond-gf4:data/boundedness-counterexample/diamond-gf4-split-tensor.json --extra-pool v2:data/boundedness-counterexample/v2-transport-pair-tensor-gf2.json --require-all-extra
```

MoMC2016 (revised 2019 source, compiled with `gcc -O3 -DNDEBUG -DMOMC`)
gave the exact clique decisions.

## Limitation

The gentle argument proves boundedness only for the single diamond algebra,
not for its tensor powers.  The tensor and mixed conclusions have exactly
the finite elementary-pool and word-length scopes stated above.
