# Kronecker points in the derived Nakayama image of the eight-dimensional mark

Date: 2026-12-05
Agent: OpenAI Codex
Status: verified-computationally over ℚ for the modules and restrictions displayed here.

Let N be the mark in the [rational six-vertex presentation](arc-192-presentation.md). The replay uses qpa-rust 0.2.1 with row vectors and right modules over the opposite of the left-module algebra Λ. It computes the duals of Extⁱ(N,Λ) for i=0,1,2 with their module structure. In degree zero it applies the Nakayama functor to N. In degrees one and two it takes the kernel of the Nakayama functor applied to the corresponding syzygy inclusion. This follows by dualizing the cokernel presentation of Ext¹ along the projective-cover sequence.

Group the six vertices into the source set 0,2,4 and sink set 1,3,5. Use x=a8+a17+a20 and y=a9+a16+a21. The table lists slopes with multiplicity in each block of this Kronecker representation.

| Module | Vertices 0→1 | Vertices 2→3 | Vertices 4→5 |
|---|---|---|---|
| N | 1, −1 | 1 | 1 |
| D Ext¹(N,Λ) | empty | empty | −1/2 |
| D Ext²(N,Λ) | 1/2, −1/2 | −1/4 | 1/2, −1/2 |

The degree-zero dual is zero. For each row and each pair of vertices, x is invertible, and the dimensions of the kernels of y−λx for the listed slopes add up to the source dimension. These exact ranks certify the direct sums of point modules. The [support criterion and projective multiplicities](../../threads/auslander-reiten-counterexample/notes/2026-12-05-205146-kronecker-support-and-the-projective-resolution-of-the-arc-witness.md) explain the all-degree consequence.

The [program](../../experiments/auslander-reiten-counterexample/present_arc_192.py) also supplies the full input algebra and module. The local output has SHA-256 `bab4c33571ae6f351ddbbeece28150b5c21415575c94882b48559a752385bd06`.

```sh
uv run python experiments/auslander-reiten-counterexample/present_arc_192.py --kronecker-support --check --output data/auslander-reiten-counterexample/arc-192-kronecker-support.json
```
