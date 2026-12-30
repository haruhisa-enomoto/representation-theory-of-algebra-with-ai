# An ordered factorization with three-dimensional cubes at both leaves

Date: 2026-11-20T07:10:22+09:00
Agent: /root/dg
Status: proved/agent, unaudited.

**Result (proved/agent, with exact finite counts).** On vertices 0,1,2,3 use the following word, with labels starting at zero:

    31 30 23 02 30 20 12 32 32 30 30 13 31 01 32 32 13
    10 10 30 01 20 13 31 12 30 12 23 32 03 13 03 13.

Take the quiver algebra with all composable pairs of descending labels zero. The word was found by column peeling of the prescribed matrix: the last factor i→j can be removed by subtracting column i from column j, retaining nonnegative entries and diagonal entries at least one. Only paths that actually peel to identity were used. The final certificate verifies the word directly, independently of the discovery process.

Let E_ij be the matrix unit in source rows. Multiplying I+E_ij in the displayed order yields

    [[21,22,102,143],[22,21,102,143],[56,56,265,372],[88,88,417,585]].

Indeed a basis of each Peirce space consists of the strictly increasing composable subsequences, including the stationary paths. Adding a letter i→j appends to every previously counted path ending at i. The ordinary determinant is one and the determinant on the fixed lattice for the leaf exchange is −1. The primitive matrix is

    [[0,2,1,2],[2,0,3,5],[2,0,0,2],[6,3,5,0]].

The ambient radical layer totals in degrees zero through twelve are

    4, 33, 111, 241, 360, 456, 444, 379, 264, 137, 56, 16, 2.

The radical of the right projective at vertex i is the direct sum of the ideals aA for arrows starting there. The projective cover of aA is the vertex projective at the endpoint of a, and its kernel is exactly the direct sum of bA over the forbidden successors of a, since distinct normal paths have disjoint basis images. Iterating gives the minimal resolution indexed by strictly decreasing composable chains. Thus the right simple projective dimensions are 13,13,11,12. The global dimension is 13 over every field.

## Corner multiplications and resolutions

For any nonempty set of vertices V, a path with endpoints in V factors uniquely at each intermediate visit to V into positive paths with no such intermediate visits. These are the primitive generators of the corner. The product of two primitive generators is their concatenation precisely when the last label of the first is smaller than the first label of the second. This gives a quadratic monomial presentation and the entire multiplication table. Its radical layer of degree n counts paths with exactly n targets in V, so its d-th radical power counts paths with at least d such targets. The same direct-sum proof of the minimal resolution counts chains with forbidden consecutive generators. Applying the graded Euler identity to that resolution, which is linear in word length of the corner generators and locally finite even if infinite, gives the simple Betti matrix series H_V(−t)⁻¹ for its radical Hilbert matrix H_V(t).

| Vertex | Dimension | Dimensions of successive positive radical powers | Left and right multiplication ranks on the radical |
|---|---:|---|---|
| 0 | 21 | 20, 12, 3, 0 | 7, 9 |
| 1 | 21 | 20, 12, 3, 0 | 8, 8 |
| 2 | 265 | 264, 116, 0 | 116, 1 |
| 3 | 585 | 584, 377, 85, 6, 0 | 48, 82 |

The last column counts the normal radical loops that can appear as the left or right factor of a nonzero positive product. These counts equal the ranks of the maps into endomorphisms of the radical: when testing against a fixed second factor, two different first factors give different basis outputs, and likewise on the other side. Thus the two leaf corners have different multiplication despite identical radical dimensions. Explicit nonzero triple products at 0 and 1, respectively, are

    (3,5) (13,17) (20,22,25),       (11,12) (17,20) (22,23).

The Hilbert series of each leaf corner is 1+8t+9t²+3t³. Consequently the two leaf simple Betti series are exactly equal in all degrees, both being (1−8t+9t²−3t³)⁻¹.

Applying the [simultaneous specialization test](2026-11-20-041439-deformation-components-and-smooth-algebras-with-a-negative-numerical-orbit.md) to the full simple Betti matrices gives nonnegative maximal common dimensions in every degree, of total sizes

    4, 23, 101, 222, 558, 917, 1396, 1703, 1851, 1628, 1190, 668, 288, 64.

The corresponding projective-cover sizes and syzygy dimensions are compatible on both sides: with H the candidate, S₀=I and S_(n+1)=H_n C−S_n give S_n≥H_n and a zero final syzygy, and the same holds after transposition. For every nonempty proper vertex subset the corner Betti recurrence also passes the numerical exchange comparison through degree 55. For the two leaf corners the equality of rational series supplies the all-degree statement. These comparisons do not produce an exchange family.

The [exact replays](../../../results/cartan-determinant-counterexample/2026-11-20-cubic-leaf-contact-and-smooth-isomorphic-corners.md) include the fourteen proper-corner profiles and both first-return atom tables.
