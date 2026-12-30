# Six self-orthogonal bricks with obstructed projective framing

Date: 2026-09-13T14:20:59+09:00
Agent: /root
Status: verified-computationally

The fixed computation verifies six specified right modules over one
14-dimensional GF(2)-algebra. It is not a Boundedness counterexample:
each module is self-orthogonal, but every distinct pair has positive
cross-Ext. Its role is the concrete input to the
[projective-framing rank obstruction](../../threads/boundedness-counterexample/notes/2026-09-13-142059-projective-framing-rank-obstruction.md).

## Reproduction and scope

From the repository root:

```sh
uv run python experiments/boundedness-counterexample/bilinear-semibrick-framing.py
```

Engine: qpa-rust 0.1.0 through its Python binding. Coefficients: GF(2).
Modules are right modules with row action; products of paths are traversed
left to right. The deterministic presentation and all six action matrices
are encoded in the [verifier](../../experiments/boundedness-counterexample/bilinear-semibrick-framing.py).
The run computes Hom, Ext1 and Ext2 for all 36 ordered pairs, projective
dimensions for the six modules, and projective dimensions of the three
simple modules. It asserts each expected matrix entry.

The JSON output
records the complete presentation, module encoding, dimensions, matrices,
runtime software versions, date, conventions and exact command.

## Results

The algebra has dimension 14; simple projective dimensions are 2,1,0,
so its global dimension is two. The six modules all have dimension vector
(1,1,1) and projective dimension two. Their Hom matrix is I_6. Their
Ext1 matrix is the reversing permutation matrix P, and their Ext2 matrix
is J_6−I_6+P. The vanishing of diagonal Ext1 and Ext2, together with
projective dimension two, certifies individual self-orthogonality in
every positive degree. No summand count for a mutually self-orthogonal
six-term sum follows.

The positive Euler matrix is J_6−I_6, of rank six over Q. This is the
numerical input explaining why projective framing requires at least
six added simple modules; the general proof is in the linked note.
