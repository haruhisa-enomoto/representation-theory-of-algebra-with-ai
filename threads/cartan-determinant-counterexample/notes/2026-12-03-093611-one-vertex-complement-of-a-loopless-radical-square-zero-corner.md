# Deleting one vertex to a loopless radical-square-zero corner

Date: 2026-12-03T09:36:11+09:00
Agent: /root (general corner theorem), /root/wild (opposite arm tops in the three-label case)

Status: proved/agent, unaudited. Let A be a split basic finite-dimensional algebra over a field k, with finite global dimension. Suppose f is a primitive idempotent and R=(1−f)A(1−f) has square-zero radical and no loops in its ordinary quiver. Then A admits a nonnegative integer grading with split semisimple degree zero and no nonzero component above degree four. In particular det C(A)=1, and (rad A)⁵=0. In the three-simple case it suffices that two diagonal Cartan entries equal one. There is no bound on the third diagonal or on the crossing dimensions. The two-simple case with a scalar diagonal is included as well.

## The ordinary multiplication at the remaining vertex

Put e=1−f, U=fAe, W=eAf, O=fAf and I=fAeAf. Finite global dimension gives the no-loop theorem at f. Inserting e+f into f(rad A)²f therefore gives rad O=(rad O)²+I. Nilpotence gives rad O=I and hence A/AeA=k. One can also get this equality from the cocenter: the cocenter of the local split quotient O/I is spanned by its unit as it is a quotient of HH₀(A). Commutators in a local split algebra lie in the square of its radical, so that radical must vanish.

The multiplication map

    μ: U ⊗_R W → rad O

is an isomorphism. To see injectivity, form the connective derived quotient Q=A//e. Restricted to f, the triangle Ae⊗ᴸ_R eA→A→Q identifies H₀(Q)=k and H₁(Q)=ker μ. The Hochschild localization sequence for Perf R→Perf A→Perf Q gives HH₁(Q)=0. Indeed HH₁(A)=0 for split finite-global-dimension algebras, and HH₀(R)→HH₀(A) is injective. The cocenter HH₀(R) is spanned by the primitive idempotents because the radical consists entirely of off-diagonal entries. Their images are independent after mapping to A/rad A. These Hochschild inputs and the idempotent localization are the ordinary, untwisted results of [Keller, Proposition 2.5 and Theorem 3.1](https://webusers.imj-prg.fr/~bernhard.keller/publ/ilc.pdf); see also the [idempotent triangle and localization in the corner calculation](2026-12-03-082237-scalar-complementary-diagonals-on-the-887-dimensional-table.md).

For a connective one-label quotient with H₀=k, HH₁(Q)=H₁(Q). In a strictly unital minimal model the normalized Hochschild chains of total degree one consist just of H₁ in the coefficient slot. At total degree two a bar with one positive-degree slot can only give a commutator with a scalar, which is zero. The internal differential vanishes in the model, and longer normalized bars have higher total degree. This proves the claimed isomorphism. The same argument for an arbitrary complementary corner R with injective cocenter map gives injectivity of μ; square-zero radical has not yet been used in constructing Q.

More generally, if R has square-zero radical but may have loops, the same exact sequence gives dim ker μ=Σ_i dim e_i(rad R)e_i. All the loop classes are independent in HH₀(R) and map to zero in HH₀(A), since split finite global dimension identifies the latter with the cocenter of the vertex algebra. This equality alone imposes no homogeneity on a nonzero kernel.

## The grading

Write J=rad R and S=⊕_{i∈e} k e_i. Put S in degree zero and J in degree two, giving R this grading since J²=0. Choose idempotent-respecting vector-space complements U₀ to UJ and W₀ to JW. Put these complements in degree one and UJ,JW in degree three. These are graded R-modules, because a second application of J is zero. The balanced tensor F=U⊗_R W inherits the total degree. Its only possible degrees are two and four: UJ⊗_R JW=0 by balancing across J². Transfer this grading to rad O by μ and put kf in degree zero.

It remains to check the products between these four Peirce spaces. The reverse pairing W⊗_k U→R lands in J, since both factors are radical in A. It kills JW and UJ in the respective slots by associativity and J²=0. It is therefore homogeneous: its only nonzero inputs have degrees one and one, and its output has degree two. Multiplication U⊗_R W→rad O is homogeneous by construction. The actions of rad O on U and W, and multiplication inside rad O, are forced by these two pairings. For example (uw)u′=u(wu′) and (uw)(u′w′)=u(wu′)w′. These identities show that each product has the sum of the input degrees. This verifies the grading of the original law, including any filtered behavior of the diagonal corner before identifying its radical as a balanced tensor.

The degree-zero algebra is the split vertex algebra. At finite global dimension the graded simple resolutions give a Laurent-polynomial inverse to the graded Cartan matrix. Its determinant is a Laurent unit with value +1 at degree variable zero, so it is identically +1. Substitution of one gives det C(A)=1. For the three-simple corollary take e to be the two scalar vertices. Their off-diagonal products in either composable direction return to scalar corners and are therefore zero. These are all possible radical products inside eAe, giving precisely the required corner.

Finally, let B be a form with separable semisimple quotient whose geometric basic algebra satisfies this corner condition. If B has finite global dimension, so does its geometric algebra by separability. The grading just established and the [geometric grading theorem](2026-12-03-055235-successive-degree-zero-algebras-and-cartan-determinants.md) give det C(B)=1, whether or not the primitive vertex or the grading descends. For a three-simple basic B with separable residues and two diagonal Cartan entries one, this applies when the remaining simple has residue division algebra central over the base field. There is then only one geometric primitive label over that simple; the two division corners split into semisimple blocks, and the old off-diagonal products are zero before and after separable splitting.
