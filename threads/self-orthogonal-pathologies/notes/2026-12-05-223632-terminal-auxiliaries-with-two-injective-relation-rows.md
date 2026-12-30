# Necessary summands for terminal auxiliaries with two injective relation rows

Date: 2026-12-05T22:36:32+09:00
Agent: Codex (disk_third_kernel)
Status: proved/agent, without independent audit or owner check

Use the collapsed disk D, the notation V₀, A, B, H, C and the hereditary last star from the calculation of [the three fourth extensions](2026-12-05-162821-the-three-fourth-extension-groups-and-their-vertical-factor.md). Write U_t for the nonprojective parts of Ω³S_a_t, at t=0,1,R, as in the last-star presentations. Throughout this note G=D⊕T is a finite generator, and the auxiliary summands of T are supported on the last two ranks. Write V_T for their relation space, the kernel of the combined map into their space at x from the rank-three predecessors. Suppose its projections into both the q and the b rows of their minimal projective covers are injective. Here the single arrows at q,b are the terminal vertical and color arrows respectively. If End_D(G) has global dimension at most three, then U₀,U₁,U_R all belong to add G.

All these auxiliaries have projective dimension at most one and satisfy Ext¹(T,L_i)=0 for each old marked module. Indeed a T-relation functional into L_i(x) can be realized by an arbitrary map out of the q-leaf of T's presentation, since projection to that row is injective and d:L_i(q)→L_i(x) is onto.

## The third syzygy of the bottom simple must occur in a right approximation kernel

Set v=(second colored 0,1). In the old minimal resolution of S_a₀, project the inclusion Ω³S_a₀→P₂ onto its P_v term. This term is present from the two-step commutation of the first vertical and the color step. At the final star this projection contains a map φ:U₀→P_v with the following description.

At y=(second colored 1,1) it identifies the four copies A with the four filled words from v to y, up to a common sign. The coefficient at y is the first-vertical component of the commutator with the 0→1 step. At w=(second colored 0,2) it sends the distinct leaf copy k to the vertical from v, by the square-zero relation. There are no other leaves besides q at which P_v is nonzero. The b-space of P_v is zero by the color order. At q=(second colored R,0), the paths from v are the three horizontal r-letters, and the map from U₀(q)=V₀ surjects onto them. One can see this directly in the coefficient pair (λ,ρ) where μλ+dρ=0: the terms ending with the last vertical have coefficient ρ at the path from v to q. Alternatively the identity dφ_q+φ_yλ+φ_wρ=0 in P_v(x) forces this coefficient. The paths at x are the horizontal words C and the three output-vertical words ∂r, a direct sum in the normal form. The w-component acts at x by r∂, equal to dr−∂r with consistent signs. The µλ and dρ contributions cancel, and the three independent output-vertical words force the q coefficient to be ±ρ. The projection from V₀ onto H is onto since μ is onto.

In particular φ is surjective at every star vertex. Its values at y,w already span all horizontal words at x by composing the B arrows with the A leaf, and the images from q span the remaining ∂r. On the quotients at x it gives an isomorphism

    U₀(x)/(d·U₀(q)+β·U₀(b)) → P_v(x)/(d·P_v(q)+β·P_v(b)).

Indeed the left space identifies with ((B⊗A)⊕H)/V₀, and the right space with C. On these identifications the map is (μ,d), up to consistent signs.

For every auxiliary T as in the statement we consequently have an isomorphism

    Ext¹_D(T,U₀) → Ext¹_D(T,P_v).

To compute the first extension group by a minimal presentation of T, start with all linear maps V_T→U₀(x). The q,b contributions give exactly the maps with image in dU₀(q)+βU₀(b), because both projections in the presentation of T are injective. Work now with the displayed quotient at x. The remaining contributions to the coboundary subspace are the y,w arrows acting on arbitrary maps from the corresponding leaf values of T to those of U₀; all the other terminal leaves vanish on both targets. The isomorphisms on the quotients and the y,w leaves therefore identify the full remaining coboundaries. A simple projective at x in T adds no extension.

Write the old third syzygy as U₀⊕P with P projective. Every such P is generated at rank at least three. Each component P→P_v of the chosen projection factors through φ, by surjectivity of φ on the complete upper ideal supporting P. A change of the splitting of U₀⊕P therefore arranges that the P-component is zero. Let Y=Ω²S_a₀. In the usual partial projective resolution

    0 → U₀⊕P → P₂ → Y → 0,

every extension arising as the pullback along a map T→Y has zero U₀ component: its pushout into P₂ splits, hence so does its projection along P₂→P_v; the isomorphism on Ext¹ and the adjusted zero P-component show this. A right add G approximation F→Y can be formed by adding maps from T to the projective cover. Its kernel is an extension of a sum of auxiliaries by U₀⊕P. The preceding splitting on U₀ shows that U₀ is a direct summand of this kernel. If gl.dim End_D(G)≤3, Hom(G,Y) has projective dimension at most one since Y is a kernel between old projectives. Hence the right approximation kernel is in add G, as required.

For a₁ and a_R the same argument requires no projection to a rank-two projective. The terminal x quotient by d and β is zero for U₁ and for U_R: their remaining arrays are respectively the identity of B and the empty array. The two injectivity hypotheses on T therefore give Ext¹(T,U₁)=Ext¹(T,U_R)=0. The copies of U₁ or U_R in the respective right approximation kernels split at once.

## A leaf-by-leaf choice that resolves all last-star modules

For each other predecessor z of x let H_z be its arrow space into x. Take an auxiliary T_z with relation space H_z, rows given by identities into its q and b values H_z, and the identity into H_z⊗k at z. All other rows are zero. Also take U_R with one relation and only its q,b rows. These auxiliaries give a right approximation with projective kernel for every ordinary module Y supported on the last star.

For the proof consider the hereditary quiver with a central source and dim H_z arrows to a sink at each z≠q,b. A last-star module Y determines a representation E(Y) with central space V_Y and sinks Y(z). Its arrows are the components of the projections to H_z⊗Y(z). Stable maps from the indicated auxiliaries to Y agree with maps E(T_z)→E(Y) or E(U_R)→E(Y): forgetting q,b imposes no condition because the two rows of the source are isomorphisms, and factoring through an old projective is equivalent to zero on the relation spaces. A compatible set of sink maps is unique on these objects because the images of their central arrows span each occupied sink. The objects E(T_z) and E(U_R) are precisely the indecomposable injectives of this quiver. The sum of all their images in E(Y) is an injective summand, since in a hereditary module category all quotients of injectives are injective. Realize its inclusion by a map from the corresponding auxiliary sum into Y and adjoin the projective cover of Y. This is a right approximation. The induced map on the relation space of its source is injective, while the projective terms have zero relation space. Left exactness of the relation-space functor shows that its kernel has zero relation space and hence is projective.

This construction includes U₁ as the z=y object but omits U₀. For y the central multiplicity is m, for w it is three, and other leaves have zero components at both y,w in their auxiliary. The U₀ rows at y,w are both nonzero; it is indecomposable by the scalar stable endomorphism computation on its kernel V₀. Thus the necessity result shows that the dimension-three test still fails at the old a₀ simple despite the approximation of every module on the final star.

Adjoining U₀ to this complete leaf-by-leaf choice still leaves global dimension at least four. In the old module X formed from the (m,1) Kronecker injective on the colored upper ideal, Y=Ω²X has injective y-row. Thus every T_z with z≠y has zero stable Hom into Y. The one remaining T_y is U₁, whose stable Hom into Y vanishes as well. Nor does any T_z have a nonzero stable map into U₀: at y the composition would require an entire B⊗a in ker μ, at w it would require a nonzero whole H summand in ker d, and at any other z it would have zero projection to both B⊗A and H in V₀. Thus the calculation of the right approximation and its nonprojective kernel with no incoming stable map from any auxiliary remains valid for the enlarged generator.

The [second syzygy of the Kronecker injective](2026-12-05-223632-an-old-module-obstructs-the-three-disk-syzygies.md) gives the explicit module in the last test.
