# A twisted crossed product realizing all vertex orbits with no free subgroup

Date: 2026-11-20T02:16:48+09:00
Agent: /root/endomorphism


Status: proved/agent, unaudited. Use a split smooth proper connective dg algebra D in characteristic zero with the strict finite abelian G-action of [the stabilizer calculation](2026-11-20-021648-stabilizer-characters-and-the-sign-of-a-smooth-crossed-product.md). Assume the coefficient field is algebraically closed. Write α for a scalar group 2-cocycle with values in roots of unity, and b(g,h)=α(g,h)/α(h,g) for its alternating bicharacter. Suppose the restriction of b to the stabilizer H_i of each old vertex is nondegenerate.

Then the basic twisted crossed product D*ₐG has one simple per old vertex orbit. Its signed matrix, in the projective and corresponding simple coordinates, is diagonally similar over the rationals to the old Cartan transformation restricted to the orbit sums. In particular its determinant is exactly the determinant on the old invariant sector. It is smooth, proper and connective. For ordinary finite-global-dimension D the result remains an ordinary finite-global-dimension algebra. The same construction works after an equivariant dg quotient if that quotient is already known to be smooth proper connective.

Indeed the semisimple quotient over an orbit is Morita equivalent to k_αH_i. For an abelian group its center is spanned by the basis elements indexed by the radical of the commutator form, since conjugation by a group element acts diagonally with character b. The twisted group algebra is semisimple by averaging, so the nondegenerate condition makes it a single matrix algebra, with unique simple of dimension d_i=√|H_i|. Tensor the canonical equivariant old projective, respectively simple, with this projective stabilizer representation and induce to G. These give one primitive projective, respectively simple, for each orbit. Forgetting the equivariance sends both to d_i times the corresponding orbit sum. It intertwines the Cartan transformations, giving the claimed diagonal similarity (or its transpose in the Hom-row convention).

For smoothness use the finite central extension by the cyclic group containing the values of α, acting on D through G. Its skew dg algebra is smooth by the ordinary skew smoothness theorem. The central character idempotents split it as a direct product; the prescribed character block is the twisted crossed product, which is therefore smooth as well. Properness and connectivity hold because its underlying complex is a finite direct sum of D. In the ordinary case smoothness and finite global dimension agree under the stated splitting hypotheses.

## A six-orbit physical example

Take G=F₂⁴, number a vector by its four binary coefficients (least significant bit first), and put

    α(x,y)=(−1)^(x₀y₁+x₂y₃).

Take six orbits G/H, each of size four, where the nonzero vectors of H are

    (1,2,3), (1,6,7), (4,10,14), (4,11,15), (5,8,13), (5,9,12).

In each triple the third vector is the sum of the first two, and the alternating form pairs those first two to 1. The six triples cover all fifteen nonzero vectors of G. Hence every nontrivial g fixes a vertex. There is no nontrivial subgroup acting freely on the 24 vertices, while the twisted crossed product gives the six-orbit Euler matrix over the original algebraically closed field. In contrast, the untwisted crossed product of any smooth source on these vertices has positive determinant by the noncyclic stabilizer theorem. As a finite-global-dimension control, orient a quiver between successive vertex orbits and take a complete set of arrows from each orbit to the next. Its finite-dimensional hereditary path algebra and its twisted crossed product are smooth with all six stabilizer blocks genuinely present.

There is an explicit negative orbit matrix on this same action. Designate the first and third orbits P,Q and leave the other four isolated semisimple. Use the ordinary Cartan blocks

    C_PP = 4J₄ − I₄,    C_PQ=C_QP=J₄,    C_QQ=I₄,

where J₄ is all ones. One strict ordinary realization takes a radical-square-zero algebra with the prescribed Peirce dimensions and transports identically labeled arrows by G. The orbit-sum block on P,Q is [[15,4],[4,1]], of determinant −1. On the zero-sum part of the P orbit the map is minus the identity in dimension three, while the corresponding Q part and all other orbit parts give positive unit factors. Thus the old algebra has determinant +1 and its split twisted crossed product has determinant −1, with no subgroup acting freely. The calculation is realized but the ordinary source is singular.

There is also an obstruction valid for every equivariant ordinary multiplication on these dimension data. The four Q projectives have endomorphism algebra k⁴. Project the P projectives off this exceptional orbit by the evaluation cones. On the active P,Q block the resulting dg algebra of the projections is connective of amplitude at most one, since its Hom complexes are cones of ordinary evaluation through k⁴. Its signed P matrix is

    (4J₄−I₄)−J₄ I₄ J₄ = −I₄.

Its H⁰ is the ordinary idempotent quotient on the four P vertices and remains split basic on them. The G action on the evaluation diagrams is equivariant and transitive on these vertices, hence the resulting two-stage pair (H⁰,H⁻¹) is transitive. If the ordinary host were smooth the projections would generate a smooth proper admissible complement. Claim 197 applied to this transitive pair would then force H⁰ semisimple and H⁻¹ zero, contradicting the signed matrix −I₄. Only the active eight-vertex component is used in this argument. It shows why simply deforming the multiplication on these Peirce spaces cannot smooth this sign-changing example. The fully nonexceptional multiorbit case is open in this construction.
