# A module over the original disk obstructs adjoining the third syzygies of its simples

Date: 2026-12-05T22:36:32+09:00
Agent: Codex (disk_third_kernel)
Status: proved/agent, without independent audit or owner check

Let D be the split collapsed disk over ℂ, of weight R≥4. Write U_t for the third syzygy of the simple at a_t stripped of all projective summands, for t=0,1,R. Put G=D⊕U₀⊕U₁⊕U_R and Γ=End_D(G). There is an explicit ordinary D-module X for which pd_Γ Hom_D(G,Ω²_D X)>1, in the right-module convention for Γ. In particular gl.dim Γ≥4. The obstruction already occurs for a presentation between old projectives.

## The last projective presentations

Use the strict rank ω of the [collapsed disk](2026-12-05-152830-a-fourth-extension-in-the-resolution-disks-of-the-infinite-family.md). The unique rank-four vertex is x=(second colored R,1). All rank-three vertices and x form an upper ideal, with hereditary path algebra: each arrow space H_z is from some rank-three vertex z into x. Put q=(second colored R,0), b=(second plain R,1), y=(second colored 1,1) and w=(second colored 0,2). The arrow spaces at q,b have dimension one, H_y=B is the space of words on three diagonal x-letters of lengths at most R−1, and H_w=H has basis the three diagonal r-letters of degree −1. Put m=dim B=1+3+⋯+3^(R−1) and n=m+2.

For a module Z supported on this upper ideal set

    V_Z=ker[⊕_z H_z⊗Z(z) → Z(x)].

This is the space of relations in a minimal presentation, even if Z also has a simple direct summand at x. Every map Z→Z′ induces V_Z→V_Z′. Its class modulo morphisms factoring through projectives is zero precisely when its induced relation map is zero. Indeed, the vertex maps at the leaves z give a canonical map between the corresponding direct sums of P_z. It descends to a lift Z→P(Z′) when it kills V_Z. Choose complements to the images of the incoming arrows at x to supply the maps on any simple projective direct summands. Conversely these relation spaces are zero on projectives. A map through an old projective from lower rank has zero second leg when Z′ is supported on this upper ideal. Thus the criterion uses the same stable maps in D. In particular the stable maps form the space of linear maps f:V_Z→V_Z′ such that each of the leaf components V_Z→H_z⊗Z′(z) agrees with (1⊗f_z) on the defining relation array of Z for some f_z:Z(z)→Z′(z).

All three U_t are supported on the last star. At q and b their relation maps are isomorphisms onto their respective one-arrow rows, after removal of projective summands. This follows from the two last-factor surjections and the dual description of the last differential (an unused complementary direction at a leaf splits off a projective). The other nonzero relation rows are as follows; signs can be absorbed in identifications of the one-dimensional factor spaces.

- For U_R the relation space is k, with no other rows.
- For U₁ the relation space is B, with just the row B→B⊗k at y, the identity.
- For U₀ let A have basis 1,x₁,x₂,x₃ at the numeric step 0→1 and let C have basis all words of length at most R. Then its relation space is
      V₀=ker[(μ,d):(B⊗A)⊕H→C],       dim V₀=n,
  where μ is multiplication followed by base filling, and d sends r to its quadratic-linear relation. The rows at y and w are the two projections V₀→B⊗A and V₀→H⊗k.

Here the last rectangle gives the first description. The product of the m-Kronecker quiver, the color arrow and the three-site vertical radical-square-zero line gives the second one from its tensor resolution. For the third, use the [three-tensor cycle description and the independent color step](2026-12-05-162821-the-three-fourth-extension-groups-and-their-vertical-factor.md#exact-fourth-betti-numbers). Splitting off the last numeric 1→R word of the cycle leaves the color step interleaved with the commutator of the vertical and the 0→1 step. These residual three-tensor cycles form the space A at y. Its last coefficient is precisely the projection of (λ,ρ) to λ∈B⊗A. Splitting off a last r at w leaves the two vertical steps and the color step. Its coefficient is ρ∈H. The color shuffle only changes a common sign on either projection. No other rank-three vertex accessible from a₀ has a path to x, apart from q,b,y,w. The y row uses every A direction, by the relations 1⊗x_i−x_i⊗1 (products are read with the input letter first). The w row uses its k direction because μ is onto. This verifies the arrays also after stripping projective summands.

The only stable endomorphisms of U₀ are scalars, and there are no nonzero stable maps U₁→U₀ or U_R→U₀. For an endomorphism its relation map is obtained by restricting (1_B⊗L)⊕c1_H to V₀, for L∈End(A) and c∈k. Since that restriction preserves V₀, applying it to 1⊗x_i−x_i⊗1 yields L(x_i)=L(1)x_i in the word space, in the input-first order (the reversed convention puts x_i on the left). A linear term in L(1) would give nonzero words of length two. Hence L(1) is scalar and so is L. The projection to H is onto, and d is nonzero, so the same scalar is c. For a map from U₁ the projection to H is zero and the other one has the form v↦v⊗a with a∈A. Its multiplication would have to vanish for all v; the base word v=1 gives a=0. For a map from U_R both projections are zero. The relation-space criterion proves all three assertions. In particular U₀, which has no projective summand and nonzero relation space, is indecomposable.

## The second syzygy and its relative approximation

The second colored sites at numeric levels 1 and R and heights −1,0,1 form an upper ideal isomorphic to the m-Kronecker quiver times the three-site vertical line modulo radical square. Indeed no later p-flag or first block is reachable. The numeric gap R−1 permits only degree-zero words. Their bases and the vertical factors commute, and no path reaches (second colored R,−2) from this ideal. Consequently its projectives extend to the same projectives of D.

Take T to be the representation of this Kronecker quiver with vertex spaces B* and k and arrow action B⊗B*→k given by evaluation. Tensor it with the simple at the bottom of the vertical line and extend by zero to obtain X. Set Y=Ω²_D X. The tensor-product minimal resolution gives the following minimal presentation:
  
    P_x⊗H′ → (P_q⊗H′) ⊕ (P_y⊗B*) → Y → 0,
    H′=ker[ev:B⊗B*→k].

Thus V_Y=H′ has dimension m²−1. Its q row is the identity and its y row is its inclusion in B⊗B*. All other rows are zero. The signs in either row are immaterial.

There is no nonzero stable map U_R→Y, since projection to the y-row of Y is injective. A stable map U₁→Y would have to be v↦v⊗t for t∈B* and take every v into H′, forcing t=0. Stable maps U₀→Y are identified with maps L:A→B* such that ev∘(1_B⊗L) kills the projection of V₀ to B⊗A. Indeed the y row forces the central map to be (1_B⊗L) on that projection, and the q row imposes no further restriction. Distinct such L give distinct maps on V₀ because the y row uses all A directions. This gives s≥4m−n=3m−2 independent stable maps. In fact equality holds: d is injective from its independent quadratic-linear diagonal relations, so V₀→B⊗A is injective and evaluation pairs Hom(A,B*) perfectly with B⊗A.

Take a projective cover P→Y and add the maps out of U₀ indexed by a basis of this s-dimensional stable Hom. The resulting map F=P⊕U₀^s→Y is a right add G approximation: maps factoring through projectives lift to P, and the only nonzero stable Hom from an auxiliary constituent is the one supplied. Its kernel K is supported on the last star. The functor V is left exact there, by exactness at each vertex. Hence

    dim V_K≥s n−dim V_Y≥(3m−2)(m+2)−(m²−1)>0.

On the other hand there are no nonzero stable maps from any U_t to K. The inclusion into F is injective on relation spaces and hence on stable maps. On applying stable Hom(U_t,−) the map F→Y is an isomorphism: for t=0 this follows from the scalar stable endomorphism ring and the basis choice; for t=1,R the source and target vanish by the preceding calculations. Thus any such map into K is stably zero. The nonzero relation space proves that K has a nonprojective summand; it cannot be a summand of sums of the U_t either, since that would yield a nonzero stable map into it. Consequently K∉add G.

The approximation gives an exact sequence of right Γ-modules 0→Hom(G,K)→Hom(G,F)→Hom(G,Y)→0. Since G contains D, the evaluation equivalence identifies the projective representables with add G and detects the summands: Hom(G,K) is projective exactly when K∈add G. This proves pd Hom(G,Y)>1. If P₁→P₀ is the beginning of the D-projective resolution of X, Hom(G,Y) is the second syzygy in the projective presentation Hom(G,P₁)→Hom(G,P₀). Dimension shifting yields gl.dim Γ≥4 as claimed.

## Why the earlier third-syzygy family by itself does not suffice

Every Ω³_D X, up to a projective summand, is the kernel of a surjection from an object of add G to a sum of U_R. To see this, split X by its rank-zero quotient, which is semisimple. The third syzygy of the positive-rank kernel is a sum of the unique rank-four simple projective P_x. Horseshoe gives, up to projective summands, a third syzygy W in an exact sequence 0→P_x^u→W→Q→0 with Q∈add G (third syzygies of the other rank-zero simples are projective). Take the presentation 0→P_x→P_q⊕P_b→U_R→0. Ext¹_D(Q,P_q⊕P_b)=0 by dimension shifting on the three auxiliaries: the last vertical and color factors imply vanishing of each Ext⁴(S_a,P_q) and Ext⁴(S_a,P_b), since the corresponding incident arrow maps onto the sole x-space there. Hence the class of the displayed extension of Q is a pullback of u copies of this presentation along a map Q→U_R^u. It follows that 0→W→Q⊕(P_q⊕P_b)^u→U_R^u→0 is exact. The module X used above detects a failure of right approximations despite this supply of left coresolutions.

For the [Kronecker family of third syzygies](2026-12-05-155756-third-syzygies-and-the-injective-at-the-unique-fourth-extension-target.md#infinitely-many-third-syzygies) in the same twelve-vertex tensor product, the reflected central space is the hyperplane ker λ⊂B. That family is, on the box, precisely the kernels of U₁→U_R corresponding to the functionals λ on B. Nonisomorphism of arbitrarily many third syzygies therefore does not exclude one-step coresolutions by these auxiliaries.
