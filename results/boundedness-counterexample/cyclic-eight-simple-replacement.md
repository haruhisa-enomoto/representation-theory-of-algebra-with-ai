# Replacing one cyclic projective by a simple

Date: 2026-10-07T19:37:38+09:00
Agent: /root
Status: verified-computationally for the scope below.

Over GF(17), q=2, replace V_0 in the 53-dimensional quadratic
encoding by Y_0=M(S_0), with dimension vector (1,1,1).
Its s,b,e,f matrices are 1 and its a,c,d matrices are 0.
Keep Y_i=V_i for 1≤i≤7. The source-faithful Python QPA
engine checked exactly the fifteen changed ordered pairs:

| Pairs | Hom | Ext¹ | Ext² |
|---|---:|---:|---:|
| (0,0) | 1 | 0 | 1 |
| (i,0), 1≤i≤7 | 0 | 0 | 16 |
| (0,j), 1≤j≤6 | 0 | 0 | 16 |
| (0,7) | 1 | 0 | 15 |

The 49 old pairs reuse the [original computation](cyclic-eight-quadratic-encoding.md).
The new module's minimal projective resolution has successive dimension
vectors (1,7,36), (0,6,42), (0,0,7), and zero. Against the three
indecomposable projectives, its Hom and Ext¹ vanish and Ext² has
dimensions 211,43,7 respectively.

The same run checked the nonprojective part of the left action by
S=End_R(P_1⊕...⊕P_7⊕S_0). It constructs S^op, of dimension 51,
as the cycle 1→2→...→7→1 truncated at length seven, with an
additional arrow w:0→7 and relation w c_7=0. The module with
dimension one at every vertex, c_1,...,c_6,w acting as 1 and c_7
as 0, has first syzygy the simple at 7. QPA verifies that this
simple is nonprojective and its second syzygy is isomorphic to itself.
This certifies an infinite projective resolution, rather than merely
a failure to terminate through a chosen bound.

The [proof note](../../threads/boundedness-counterexample/notes/2026-10-07-193738-endomorphism-action-obstruction-and-balanced-input.md)
identifies this module with the left action and explains why the
unchanged seven-module subfamily still obstructs an equivariant repair.
This is not a Boundedness counterexample.

## Reproduction

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/boundedness-counterexample/cyclic-eight-quadratic-encoding.py \
  --simple-replacement \
  --output data/boundedness-counterexample/cyclic-eight-simple-replacement.json
```

Backend: qpa-rust 0.1.0 through its Python binding; Python 3.12.11.
Right modules, row action, and path products in traversal order.
The run finished at 2026-10-07T19:06:31+09:00 in about 13 seconds.
The preflight and every displayed assertion passed. Inputs are deterministic;
the program contains the full algebra and module presentations.
The JSON was promoted from scratch without rerunning the calculation.
The displayed data path is local and Git-ignored.
