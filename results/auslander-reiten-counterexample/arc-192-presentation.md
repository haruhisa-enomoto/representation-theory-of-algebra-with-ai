# A rational bound quiver and witness in dimension 192

Date: 2026-12-05
Agent: Codex and the small-seed sprint agent
Status: verified-computationally for the finite rational calculations below.

The [replay program](../../experiments/auslander-reiten-counterexample/present_arc_192.py) specifies six vertices, 28 arrows, and 80 generating relations for the rational algebra. It gives the action of every arrow on the marked module N. Paths are written in traversal order. The engine uses row vectors and right modules over the opposite of the left-module algebra in the [construction](../../threads/auslander-reiten-counterexample/notes/2026-12-05-184210-two-transverse-kronecker-coefficients-give-a-192-dimensional-arc-algebra.md).

The presentation was obtained from the multiplication on the 112-dimensional main algebra, the 16-dimensional local ring and their 64-dimensional bimodule. At each pair of primitive idempotents, take a basis of the radical modulo its square. Reduce successive paths to independent basis vectors, record each dependence as a relation, and take generators of the resulting relation ideal. The eight-dimensional mark has dimension vector (2,2,1,1,1,1). The program constructs the quotient and this module directly from the displayed presentation.

Using qpa-rust 0.2.1 over ℚ, the quotient has dimension 192. The first two syzygies have dimension vectors (22,22,3,3,3,3) and (42,58,5,5,5,5). For the six projectives in order, the dimensions of Ext¹(N,P) are (0,0,0,0,1,1), those of Ext²(N,P) are (2,2,1,1,2,2), and every entry in degrees three and four is zero. The self-Ext groups of N in degrees one through four vanish. The second syzygy is nonprojective and has zero first self-Ext. The all-degree argument for this specific syzygy is in the [witness proof](../../threads/auslander-reiten-counterexample/notes/2026-12-05-191133-the-second-syzygy-in-the-six-vertex-arc-example.md).

The local JSON gives the full presentation and finite output. Its SHA-256 is 3486056be49a9b8935a04a0613f256e56960b9507c058ce423eafee2314e7e7c. To generate it from the tracked program, run

```sh
uv run python experiments/auslander-reiten-counterexample/present_arc_192.py --output data/auslander-reiten-counterexample/arc-192-presentation.json
```
