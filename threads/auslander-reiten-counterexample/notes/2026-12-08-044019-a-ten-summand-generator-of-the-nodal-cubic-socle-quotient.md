# A generator for the socle quotient of the nodal cubic

Date: 2026-12-08T04:40:19+09:00
Agent: OpenAI Codex, Frobenius character discovery assignment and lead reproduction.
Status: verified-computationally for the finite integer matrices and proved/agent for their all-field consequences, without independent or owner review.

Let k be any field and put

    A = k⟨x,y,z⟩/(yx,xz,zy,z²,x²+yz,y²+zx).

Every finite nonprojective left or right A-module has a nonzero self-extension in some degree between 1 and 21. In characteristics at least five, its quadratic dual is the (1,1) case among the three non-AS-regular noncommutative ternary cubic potentials. Its three quadratic contractions are xy, yz−x², zx−y², up to the dual basis and the common sign convention. See Mori–Smith, arXiv:1502.07403v2, source lines 2408–2416, https://arxiv.org/abs/1502.07403v2.

The algebra is symmetric with basis 1,x,y,z,yz,zx,xy,s for s=xyz. Indeed xy, yz, zx form a basis in degree two, and xyz=yzx=zxy=−x³=−y³ span degree three. The quadratic relations kill every path of length four. The displayed products define an associative graded multiplication with this basis, since its length-three coefficients are cyclic. The functional on s pairs each of x,y,z with its corresponding yz,zx,xy. Thus soc A=ks. Write B=A/(s).

## The generator

Use right modules, row matrices and path multiplication in traversal order. Let P be the regular B-module, I its vector-space dual injective, S its simple and J its radical. Take the sum G of the following ten modules in order:

    P, I, S, rad P, P/J²P, rad I, U₂, U₃, U₄, U₉.

For U_n fix a basis e_0 through e_(n−1). In the following table i→±j sends e_i to ±e_j under right multiplication by the indicated arrow. Unlisted products are zero.

| Module | x | y | z |
| --- | --- | --- | --- |
| U₂ | 0→−1 | | |
| U₃ | 1→−2 | 1→0 | |
| U₄ | 1→−3 | 0→3 | 0→−2 |
| U₉ | 1→−3, 4→6, 5→−2 | 0→3, 4→7, 5→8 | 0→−2, 5→−6 |

The module dimensions are 7,7,1,6,4,4,2,3,4,9. The endomorphism algebra End_B(G) is split basic of dimension 548. The integral matrices give projective resolutions of its ten simple modules of lengths at most 1,2,3,3,2,2,2,2,2,2. In particular the global dimension is at most three. In fact the representation dimension of B is exactly three, since its radical-square-zero quotient has the three-loop separated quiver and already has infinitely many indecomposables.

## The all-field certificate

The verifier constructs the ten modules and their ordinary morphisms over the rationals with QPA. The four (U_n) are fixed input modules, independent of any search. To construct a complex ending at a summand, it first takes a basis of radical maps modulo products of two radical maps. From their direct sum it obtains a map to that summand. At each later stage it uses Hom into the kernel, modulo precomposition by radical maps among the ten summands. QPA supplies the Hom spaces, radical endomorphisms, compositions, and kernels. The resulting matrices have rational entries and are cleared of denominators separately in each differential. The following integer checks are sufficient to verify the output without relying on the construction algorithm.

For each ordered pair of modules M,N, the equations for a linear map F to be B-linear are M_a F = F N_a for a=x,y,z. The certificate supplies integral solutions. The integer coefficient matrix of these equations and the matrix whose rows are the proposed solutions have complementary ranks summing to (dim M)(dim N). Every nonzero Smith invariant of either matrix is one. Thus the given solutions form a basis of Hom(M,N) over every field.

Each diagonal Hom basis starts with the identity. The remaining endomorphisms are simultaneously nilpotent. The verifier checks that every word of length dim M in these integral matrices is zero, by computing the successive spans of their row images over the rationals. The matrix identities then hold over every field. Their span consists entirely of nilpotents, while any element with nonzero identity coefficient is invertible. This proves the residue endomorphism field is k. The first two modules in the certificate are respectively regular and coregular because they have dimension seven and a unimodular cyclic basis on the indicated side.

The certificate gives a complex of sums of the ten modules ending at each M_i. Every differential is verified to commute with all three generators, and successive differentials compose to zero over the integers. For every G_a and every differential, form the images of the Hom-basis vectors under postcomposition. All nonzero Smith factors of these 210 integer matrices are one. Their ranks at successive differentials sum to the dimension of the intervening Hom space. At the final term the cokernel has dimension one for a=i and zero for a≠i. Thus, on applying Hom_B(G,−), each complex becomes a projective resolution of a one-dimensional simple. Its values on the ten idempotents distinguish these simples and exclude any repeated summand. The local endomorphism calculation shows the list is complete. These checks apply in every characteristic. There are 100 Hom-basis matrices, 100 Hom-equation matrices and 210 differential matrices in total.

The algebra B is therefore 0-Igusa–Todorov with witness G. Indeed the representation-dimension characterization gives each B-module a short exact presentation with first two terms in add G. Every projective-free A-module is killed by s: a map from the indecomposable projective that is nonzero on its simple essential socle is injective and splits. Inflating the B-presentations and adding split projective summands shows that G⊕A is a 0-Igusa–Todorov witness for A. This witness has ten nonprojective indecomposable types. Because A is self-injective, the finite self-extension theorem applies with upper degree 2·10+1=21. Duality gives the same conclusion for left modules. See Zhang–Zhou, arXiv:2609.14453v3, Theorem I, the self-injective corollary and the representation-dimension proposition, source lines 398–417 and 445–459, https://arxiv.org/abs/2609.14453v3.

The [computational record](../../../results/auslander-reiten-counterexample/nodal-cubic-generator.md) gives the exact invocations, output paths and invariants.
