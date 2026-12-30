# A pencil attaining second-order leaf-corner contact

Date: 2026-11-20T07:02:36+09:00
Agent: /root and /root/endomorphism
Status: proved/agent, unaudited.

Use the repaired law with balanced first and second radical layers. Let M₀ and M₁ be the radicals of its two local leaf corners, both of dimension twenty. The first has four nonzero products between basis vectors: the single left input (6,21) times four independent right inputs, with four independent outputs in its two-sided annihilator. The second has dim M₁²=12, dim M₁³=4 and M₁⁴=0.

On the vector space V=M₁ let ν be its multiplication, let U=V³, and choose an injection of four coordinate outputs onto a basis of U. Choose five independent linear forms on V/V²; write them as λ and the four coordinates of β:V→U. Define μ(x,y)=λ(x)β(y). Its multiplication is isomorphic to that of M₀: the forms are independent, the four-dimensional image is killed by all five forms, and the remaining basis vectors have zero products. Every mixed two-step composition of μ and ν vanishes. Indeed the outputs of ν lie in V², where λ and β both vanish, and U annihilates the entire ν-algebra on both sides. Also μ² in either iterated ternary composition is zero. Hence (1−t)μ+tν is associative over k[t] and every triple product is exactly t² times the original ν-triple. The generic radical cube has dimension four; its order at zero is exactly two in every characteristic. The generic radical square has dimension twelve since it lies in V² and attains that rank at t=1. All fourfold products vanish. Adjoin the identity at each leaf and use the reverse parameter on the other leaf. This gives an exchange-stable affine pencil through both complete diagonal corners. The exchange is accompanied by t↦1−t, including in characteristic two.

One can include eleven dimensions in each of the two mixed Peirce spaces. In the original two-leaf algebra the two-sided annihilator of its radical has dimension eleven in cell (0,1) and twelve in (1,0). Choose eleven independent annihilating vectors in each. Together with the two complete local corners they form a 64-dimensional subalgebra. Fix the mixed spaces along the pencil with zero radical actions; their identity actions are given by their endpoints. Relabel the two mixed spaces by any inverse linear identifications under exchange. This pencil specializes to the indicated subalgebra and its relabeling. Its four nonzero generic cube dimensions attain the order bound established for the restriction of any full-algebra arc. Existence of an arc on the full algebra attaining this order requires more than the local construction.

## Mixed products in the entire 86-dimensional two-leaf corner

Use the repaired 39-rule ordered law, with the four leaf products through arrows 25 and 26 included. Write J for the radical of the full two-leaf corner and N for the subspace consisting of elements annihilated by J on both sides. The following ranks hold in every characteristic.

| Endpoints | dim J | dim J² | dim N | dim of products through 0, through 1 |
| --- | ---: | ---: | ---: | --- |
| 0→0 | 20 | 15 | 10 | 4, 15 |
| 0→1 | 22 | 18 | 11 | 8, 16 |
| 1→0 | 22 | 16 | 12 | 16, 14 |
| 1→1 | 20 | 16 | 8 | 16, 12 |

For each nonempty PBW word w with endpoints i,j, consider the column of multiplication by w on both sides. Label its coordinates by the side, the other word x, and the output word. Each nonzero entry is one. The numbers of zero columns are 10,11,12,8 in row-major order. Among the other columns every column contains a coordinate occurring in that column alone, with the single exception of w=(7,15) in the 1→1 block. If a linear combination vanishes, all the other coefficients vanish by their private unit coordinates, and then the coefficient on (7,15) vanishes by any of its nonzero coordinates. Thus the displayed kernels already allow arbitrary linear combinations, in every field. For the square, the products are individual basis vectors, so its rank is their number of distinct outputs. The two-leaf annihilator replay gives both counts using the certified PBW normal form.

Let μ be the radical product, and let ν be any product obtained by exchanging the two vertices and transporting along invertible linear maps on the four radical blocks. The images of μ cannot be annihilated on both sides by ν: their dimensions modulo the intersection with the two-sided ν-annihilator are at least 7,6,5,6 for the four blocks. These numbers subtract the exchanged annihilator dimensions from the μ-square dimensions. In particular the mixed triple products cannot all vanish separately in a full pencil. The large diagonal deficits come from the opposite off-diagonal products, already spanning 15 and 16 dimensions. A full associative linear pencil would require mixed associators to cancel; the dimension argument does not decide whether such cancellation occurs or whether a nonlinear irreducible exchange family exists.

The [full tangent calculation](2026-11-20-070236-the-universal-first-derivative-of-the-leaf-radical-cube.md) gives the contact-order lower bound. The [integer replays](../../../results/cartan-determinant-counterexample/2026-11-20-ordered-leaf-cubes-and-annihilators.md) give the complete two-sided kernel calculation.
