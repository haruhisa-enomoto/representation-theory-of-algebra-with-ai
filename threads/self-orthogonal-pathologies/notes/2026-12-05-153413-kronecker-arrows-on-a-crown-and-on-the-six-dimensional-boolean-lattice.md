# Two Kronecker arrows on a crown and on the six-dimensional Boolean lattice

Date: 2026-12-05T15:34:13+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

On a 16-point poset of incidence-algebra dimension 64 and global dimension two there is an infinite mutually Ext¹-orthogonal family with precisely one approximation side. On the Boolean lattice of rank six the corresponding numbers are 64 points, dimension 729 and global dimension six. The modules on both posets can be written by two inclusions of vector spaces. These constructions work over every field.

## Four points for the two parallel arrows

Let H have two minimal points x,y and two maximal points u,v, with every minimal point below every maximal point. A Kronecker representation V⇉W with arrows a,b gives the diagram

| Point | Space | Outgoing maps |
|---|---|---|
| x | V | a to u and b to v |
| y | W | the identity to u and to v |
| u,v | W | none |

The image consists exactly of the diagrams in which both arrows out of y are invertible. It is closed under extensions. A morphism is just a pair of linear maps commuting with the two Kronecker arrows, since its three W-components are forced to agree after identification. Consequently Hom and Ext¹ are preserved and reflected, and both hereditary algebras have no higher extensions.

For the Boolean construction use instead the six nonempty proper subsets of {1,2,3}, ordered by inclusion. This is an alternating hexagon, with each edge directed from a singleton to a pair. Place V at {1} and W at the other five points. The two edges out of {1} carry a and b. The remaining four carry the identity and connect the five W-points in a tree. Contracting these four isomorphisms recovers V⇉W, and gives the same Hom and Ext comparison.

In either case write F for the resulting functor. On the product of t copies the exterior functor preserves Hom and every positive Ext on arbitrary modules over the product Kronecker algebra. Indeed the exterior functor is exact, since it repeats evaluations at vertices. For exterior products of indecomposable projectives, Hom and higher Ext agree by the one-factor computation and Künneth. These projectives generate the bounded derived category of the product of hereditary algebras. The comparison extends to all pairs by their finite projective resolutions. Both finite-module adjoints exist: the construction is restriction along the finite linear category functor collapsing the indicated tree to one vertex, so use the two finite Kan extensions. Equivalently it is tensor by a finite bimodule projective on the side of its input algebra, and the adjoints are ordinary dual tensor and Hom.

## The squares and the missing approximation

For t=2 use Pₙ⊠Pₙ, where Pₙ is the preprojective kⁿ⇉kⁿ⁺¹ with its two coordinate inclusions. In each ordered pair between two preprojectives at least one of Hom and Ext¹ is zero. The two contributions to the first extension of squares are Hom⊗Ext¹ and Ext¹⊗Hom, so both vanish. The resulting family is infinite. It has left approximations by finite generation of the spaces of maps into the Pₙ⊠Pₙ over the diagonal polynomial ring in two pairs of variables. It has no right approximation of R_p⊠R_q for any two rational regular simples. Every square maps nontrivially to this point, and all sufficiently late squares have zero Hom to any fixed finite sum of squares. Both sides of the approximation assertion pass exactly through a fully faithful functor with both finite adjoints. In particular the images of the point modules already witness the failure on the posets. [The two-arrow proof](2026-12-05-124736-diagonal-tensor-powers-of-kronecker-preprojectives.md) · [The point test for general modules](2026-12-05-150031-which-modules-have-a-right-approximation-by-kronecker-squares.md)

The square of H has 4²=16 points and (4+4)²=64 intervals, including the trivial intervals. Its incidence algebra is the tensor product of the two hereditary incidence algebras, of global dimension two. The square of the hexagon is a convex subposet of the Boolean lattice on two disjoint triples of letters. Extend by zero at every subset which is empty or full on either triple. In the incidence bar complex, every nonzero term has both end points in the subposet and every intermediate is then also in it by convexity. This proves comparison of all Ext after zero extension. This exact functor between finite module categories also has both finite adjoints, by the same finite-bimodule argument. The lattice has 2⁶=64 points and 3⁶=729 intervals. Its algebra is the sixth tensor power of the path algebra of one arrow, hence has global dimension six. Over both posets the second extension from the square of P₂ to that of P₀ is one-dimensional. This exhibits the positive extension which survives the first-extension construction.
