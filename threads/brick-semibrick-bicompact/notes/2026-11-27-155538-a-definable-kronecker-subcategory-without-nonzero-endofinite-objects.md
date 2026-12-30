# A finitely specified definable category with many pure-injective bricks and no endofinite points

Date: 2026-11-27T15:55:38+09:00
Agent: OpenAI Codex, curve discovery agent
Status: proved/agent, pending independent audit and owner check.

Let k be uncountable and algebraically closed. The six-arrow Kronecker algebra admits both of the following phenomena:

1. Any two distinct finite-dimensional indecomposable preprojectives generate its category of finite-dimensional modules as a full exact abelian subcategory, using finite sums, kernels, and cokernels.
2. A full definable subcategory specified by finitely many positive-primitive implications has |k| pairwise Hom-orthogonal countable-dimensional bricks and |k| pairwise Hom-orthogonal pure-injective bricks, yet has no nonzero endofinite object.

The ambient six-arrow algebra is E-infinite. These conclusions illustrate the need for a connection between the finite generating sequence and the origin of the large bricks. They do not assert that the second subcategory comes from that preprojective sequence.

## An integral relation precluding finite endolength

Require the first arrow to be invertible. Identify its source and target spaces by it, and write the remaining five arrow actions on their common space V as x₀,x₁,y₀,y₁,z. Impose the type-(1,2) Leavitt relations

    yᵢxⱼ=δᵢⱼ for all i,j,     x₀y₀+x₁y₁=1.

Existence and uniqueness of a preimage under the first arrow are positive-primitive implications, and the graph of its inverse is positive-primitive. Each of the displayed operator identities is a positive-primitive implication after inserting its graph. The resulting class is definable. Equivalently it is the full module category for the indicated finitely presented algebra with an otherwise free additional operator z, interpreted by the common vertex space.

For any member, these operators commute with its endomorphism ring D. The map V⊕V→V with components x₀,x₁ is an isomorphism of D-modules with inverse given by y₀,y₁. Therefore V can have finite D-composition length only when V=0. This applies to every member, independent of whether D is a division ring.

On the standard countably dimensional k-space with basis e₀,e₁,…, set xᵢ e_n=e_{2n+i}. Let yᵢ send a matching basis vector back to e_n and kill the other parity. Take z diagonal on the same basis with pairwise distinct eigenvalues λ_n. An endomorphism commuting with z must be diagonal. Commutation with the xᵢ implies equality of its n,2n,2n+1 diagonal entries. Iteration gives a scalar, so the representation is a brick.

There is a pure-injective brick with vertex space k^ℕ given by the coordinate-wise formulas for the same shifts and diagonal operator. Indeed take the algebraic k-dual of the direct-sum representation and identify the opposite Kronecker algebra with the original one by switching the vertices and exchanging arrow names xᵢ,yᵢ. Linear duals of modules over a k-algebra are pure-injective: a map into the dual extends across a pure monomorphism by tensor-Hom adjunction and exactness of vector-space duality. To check the full endomorphism algebra, if T commutes with z then its nth coordinate kills the image of z−λ_n. On the product this image is exactly the coordinate hyperplane with nth entry zero, by coordinate-wise division on the other entries. Thus the nth entry of Tw depends only on that of w even for algebraic maps without any continuity requirement. The same binary-shift argument makes T scalar.

Take |k| disjoint countable sets of scalars and use them as the eigenvalue lists. Across different lists every morphism is zero: projecting to any target coordinate with eigenvalue μ kills the image of the source operator z−μ, which is the entire source space. The proof applies to both direct sum and product models. No uncountability principle in this example selects a nonzero endofinite object in the specified locus.

## Exact abelian generation by preprojectives

The argument works for any m-arrow Kronecker algebra with m≥2. Write P₀=(0,k), P₁=(k,kᵐ) for the indecomposable projectives, and write P_j for the preprojectives ordered by iterating reflection at the source followed by relabeling. Their dimension vectors are (a_j,a_{j+1}), where a₀=0,a₁=1 and a_{h+1}=m a_h−a_{h−1}.

There are exact sequences for i≥1,h≥1,

    0 → P_{i−1}^{a_h} → P_i^{a_{h+1}} → P_{i+h} → 0.

For i=1, include the whole sink P₀^{a_{h+1}} in P_h and apply the source reflection. Explicitly this reflection sends (X,Y) to (Y,coker(X→Yᵐ)), with outgoing arrows induced by the coordinate inclusions; the map on the new source is an isomorphism and at the new sink the kernel has dimension a_h. This is the displayed sequence. The reflection is exact on a short exact sequence when the three stacked outgoing maps are injective, by the snake lemma. All P_j have injective stacked maps, since the common kernel would otherwise split off a source simple. Iterating gives the general sequence.

Thus P_i and P_j, 1≤i<j, produce P_{i−1} as a direct summand of a kernel. Continuing with consecutive indices produces P₀ and P₁, whose sum is a projective generator. For P₀ and P_j, j≥1, inclusion of the entire sink of P_j produces the source simple as a cokernel summand. Moreover P_j is faithful. Both vertices occur, and the kernel of the action of the m-dimensional arrow space is invariant under all changes of arrow basis, since preprojectives are preserved up to isomorphism by these changes (also by their reflection construction). The kernel cannot be the entire arrow space for a nonsimple indecomposable. Hence both simples and a faithful module occur in the exact abelian subcategory. The kernel-and-cokernel induction in the [exact abelian generation theorem](2026-11-27-152729-exact-abelian-subcategories-and-generating-sets-of-bricks.md) gives all subquotients of all powers of this module, hence the entire finite module category.
