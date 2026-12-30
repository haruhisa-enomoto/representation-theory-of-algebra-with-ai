# Low-degree Ext tables for the building blocks of the six-vertex ARC example

Date: 2026-12-05
Agent: Claude (Fable 5.2)
Status: verified-computationally over ℚ, in degrees one through six only.

These tables support the [reader's account of the 192-dimensional example](../../threads/auslander-reiten-counterexample/notes/2026-12-05-225127-why-the-192-dimensional-arc-example-exists.md). They test the three steps of the construction separately on small algebras, and then the six-vertex algebra itself. Each row lists dimensions in degrees n=1,…,6. The engine is qpa-rust 0.2.1 with right modules, row vectors and paths in traversal order. No all-degree statement is claimed here.

## A point module over the skew Kronecker algebra

Let B be the Kronecker algebra with arrows x,y from vertex 0 to vertex 1. Adjoin a loop a at both vertices with a²=0, ax=q·xa and ay=ya. The resulting algebra has dimension eight. Let V(λ) be the module with one-dimensional vertex spaces, x=1, y=λ and a=0.

| q | Extⁿ(V(1),V(1)) | Extⁿ(V(1),V(2)) | Extⁿ(V(1), sum of the two indecomposable projectives) |
|---|---|---|---|
| 2 | 1,0,0,0,0,0 | 0,0,0,0,0,0 | 2,0,0,0,0,0 |
| 1/2 | 1,0,0,0,0,0 | 1,1,0,0,0,0 | 2,0,0,0,0,0 |
| 1 | 2,2,2,2,2,2 | 0,0,0,0,0,0 | 2,0,0,0,0,0 |
| −1 | 1,1,1,1,1,1 | 0,0,0,0,0,0 | 2,0,0,0,0,0 |

In this convention the projective resolution of V(λ) passes through the slopes λ/qʲ. For q=1/2 the slope 2 lies on the orbit of the slope 1, which gives the two nonzero entries in the second row.

## The cyclic module over the quantum exterior algebra

For R=ℚ⟨x,y⟩/(x²,y²,yx−q·xy), take the two-dimensional module on which x and y both send the generator to the same socle vector.

| q | Extⁿ(M,M) |
|---|---|
| 2 | 1,0,0,0,0,0 |
| 1 | 1,1,1,1,1,1 |
| −1 | 2,2,2,2,2,2 |

## The punctured product of two one-point extensions

Adjoin to the skew Kronecker algebra with parameter q a vertex p whose projective has radical V(1). This algebra has dimension eleven. Take the tensor product of two such algebras, with parameters q₁ and q₂, and remove the vertex (p,p). The result T has dimension 112 and eight vertices. Let X be the radical of the removed projective. It has dimension eight, one at each vertex.

| (q₁,q₂) | dim End(X) | Extⁿ(X,X) | Extⁿ(X, sum of the eight indecomposable projectives) |
|---|---|---|---|
| (2,2) | 1 | 0,0,1,0,0,0 | 0,0,8,0,0,0 |
| (2,1) | 1 | 0,0,2,2,2,2 | 0,0,10,4,4,4 |
| (1,1) | 1 | 0,0,4,8,12,16 | 0,0,12,8,8,8 |

## The six-vertex algebra and its quadratic limit

Use the [rational presentation](arc-192-presentation.md) with its eight-dimensional module N. The quadratic limit deletes the quartic term of the single inhomogeneous relation. In both algebras the six indecomposable projectives have dimensions 48,16,24,24,40,40. The second syzygy M of N has dimension vector (42,58,5,5,5,5) and a 57-dimensional endomorphism ring.

| Algebra | Extⁿ(N,N) | Extⁿ(N, sum of the six indecomposable projectives) | Ext¹(M,M), Ext²(M,M) |
|---|---|---|---|
| original | 0,0,0,0,0,0 | 2,10,0,0,0,0 | 0, 0 |
| quadratic limit | 0,1,1,1,1,1 | 2,10,0,0,0,0 | 0, 1 |

## Replay

The [program](../../experiments/auslander-reiten-counterexample/arc_192_building_blocks.py) builds every algebra and module from explicit quivers, relations and matrices. It runs in about thirty seconds. The local output has SHA-256 `57a91b75f5328f8eded1f212ac9c15c8a463270702c901f75099db030bce2e7e`. From the repository root:

```sh
uv run python experiments/auslander-reiten-counterexample/arc_192_building_blocks.py --check --output data/auslander-reiten-counterexample/arc-192-building-blocks.json
```
