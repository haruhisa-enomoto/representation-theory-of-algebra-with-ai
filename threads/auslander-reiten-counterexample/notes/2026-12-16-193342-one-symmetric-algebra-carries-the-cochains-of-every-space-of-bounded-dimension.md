# One symmetric algebra carries the cochains of every finite space of bounded dimension

Date: 2026-12-16T19:33:42+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

For each d≥0 there is one finite free symmetric ℤ-algebra Λ_d with the following property. Over **every** field k and for every finite simplicial complex Y of dimension ≤d, there is a sequence of ARC bricks X₀,X₁,… over Λ_d⊗k. Ordinary maps between them inject into the stable category. On every finite subsequence the dg category of their ordinary derived maps is quasi-equivalent to

                        k·1_i                    i=j
     Hom(i,j)    =      C*(Y;k)                  i<j                         (1)
                        0                        i>j

with composition of strictly forward maps given by cup product. Use ordered cochains of a barycentric subdivision. The X_i may be constructed over ℤ before base change. We can take these sequences simultaneously for all finite Y, with zero derived maps between different sequences.

Thus the self-extensions of each brick are trivial in positive degrees. On every increasing string all cochains, including higher operations, are still present. The fixed algebra depends neither on the space nor on the number of terms in a string. There is also a version of (1) with all X_i of infinite grade over a fixed nonsymmetric algebra. The construction uses only the [label theorem](2026-12-16-192538-orthogonal-arc-modules-encode-all-finite-categories-of-bounded-height.md) and categories of height at most d+3.

## 1. An interval with one distinguished point

Work first with the line of vertices 0,…,n and arrows from s to s−1 for 1≤s≤n. The covariant projectives P_i take value k on 0,…,i with identity maps where possible and zero elsewhere. The maps P_i→P_j are k for i≤j, zero otherwise, and have no higher cohomology. We need this description inside categories of uniformly bounded height. We need in addition a way to **evaluate at the top** of the interval, obtaining k at i alone.

Use vertices v_s and edge objects h_s with arrows h_s→v_s and h_s→v_{s−1}. Realize any line representation by putting its value at s also on h_s, with identity and the given arrow to the two endpoints. This preserves derived maps. Indeed the vertex-arrow Hom complex cancels the h_s changes against the identity arrow slots, leaving the ordinary vertex-arrow complex of the line. The latter computes derived maps by the resolution of any representation by induced vertex modules with relations from the individual arrows. For example on each vertex, cancelling the initial arrow of every nontrivial path proves exactness of that resolution. The comparison on ordinary maps is by the original line maps.

Add a vertex z_s with an arrow v_s→z_s for every s. For each h_s add a vertex o_s and a commuting square

    h_s   →   v_{s−1}
     ↓           ↓
    o_s   →   z_{s−1}.

Use the category with these arrows and precisely these identifications of paths. Call it B_n. Its height is two. Assign zero to o_s. On P_i assign to z_s the cokernel of the incoming line map into v_s, with missing input interpreted as zero, and use the quotient map from v_s. Denote the resulting representation by D_i. The displayed squares commute and

    D_i(z_s)=k for s=i,            D_i(z_s)=0 otherwise.                      (2)

Restriction recovers all the derived maps just computed. To verify it, cancel the product slots in the vertex bar as in [the polygon calculation](2026-12-16-192741-addition-of-paths-inside-one-fixed-algebra-of-diagrams.md#1-equating-two-paths). The square equations are independent. The kernel on restriction of the three-term mapping complex from D_i to D_j is, for each s, the complex

    Hom(D_i(z_s),D_j(z_s)) → Hom(D_i(v_s),D_j(z_s))
                            → Hom(D_i(h_{s+1}),D_j(z_s)),

using zero at h_{n+1}. The arrows use the quotient map and the incoming arrow, up to signs. This is exact since each incoming map on the projective interval is injective. The slots involving the o_s are zero. Consequently the actual inclusions of the intervals, with the induced maps on the cokernels, give

    RHom_{B_n}(D_i,D_j) ≃ k if i≤j,          0 otherwise.                   (3)

They compose to the corresponding inclusions. All these computations already work over ℤ.

## 2. Multiplying by a space, then coning only the distinguished points

Let C be the face poset of nonempty simplices of Y and let q be its constant line. Choose C or its opposite so that the bar convention gives ordered cochains of the desired subdivision. We have RHom_C(q,q)≃C*(Y;k) as dg algebras. For example with covariant diagrams use the projective resolution by strings, applying an ordered cochain on the opposite nerve to the initial segment and deleting it as in [the cut formula](2026-12-16-182844-the-ordinary-and-singular-cohomology-of-a-map-into-the-parameter-sphere.md#2-the-action-on-cochains). Taking C opposite to inclusion gives the usual subdivision order.

On B_n×C use A_i=D_i⊠q. Strictly forward maps are now the cochains of Y. More precisely projective resolutions on the two factors tensor to resolutions on the product. Lift the interval inclusions functorially by the vertex bar and tensor them with the cochain actions on the resolution of q. By (3) this gives the asserted simultaneous dg comparison, including compositions. At i=j the same calculation currently gives the whole cochain algebra.

Adjoin a separate terminal cone point c_s for the copy of C at z_s. There is one arrow from (z_s,y) to c_s for each y and these agree under all the C arrows. In total the arrows from (b,y) to c_s are indexed by the arrows b→z_s in B_n, by composition. There are no further nonidentity arrows. The height is at most d+3. A representation consists of its restriction A to the product, spaces V_s on the new vertices, and maps

    A|_{z_s×C} → q ⊗ V_s.

Extend A_i by V_s=D_i(z_s) with these maps identities. Call the extension E_i.

For two such representations the mapping complex is the fibre of

    RHom(A_i,A_j) ⊕ ⊕_s Hom(D_i(z_s),D_j(z_s))
                 → ⊕_s RHom_C(D_i(z_s)⊗q, D_j(z_s)⊗q)                       (4)

by differences of composites. One verification uses the vertex bar. The new strings ending at c_s with a last nonidentity arrow give, shifted by one, the bar for maps on the product into the representation with values

    Hom_k(k[Hom_{B_n}(b,z_s)], D_j(z_s))     at (b,y).

This is right Kan extension of q⊗D_j(z_s) from that slice. It is exact by the displayed formula and takes injectives to injectives by exact restriction. The remaining strings give the two source terms in (4) and the end faces give the difference map. This also proves the fibre formula without hypotheses on exactness of taking a colimit over C.

By (2) the target vanishes for i≠j, as does the second source summand. For i=j the first source term maps by a quasi-isomorphism to the target, since the identity of D_i restricts to 1 at z_i. This leaves only the line of scalar endomorphisms. In particular coning has acted exactly on the diagonal.

To check the simultaneous dg statement, keep the actual identity lines on the diagonal of the dg category of resolutions of E_i, keep all strictly forward maps and take zero backwards. This subcategory is quasi-equivalent by (3) and (4). Restriction to the product preserves projective resolutions since the cone points are sinks. It induces quasi-isomorphisms on the strictly forward terms, with the diagonal now restricted to the scalar lines on both sides. Comparison to the tensor resolutions above gives (1). Different resolutions in this argument may be compared in the same dg category of projective resolutions using homotopy equivalences, or by making the comparisons before restricting the diagonals and then retaining only the common identities there.

## 3. One fixed algebra

Apply the [height theorem](2026-12-16-192538-orthogonal-arc-modules-encode-all-finite-categories-of-bounded-height.md#4-from-arbitrary-categories-to-the-shape-of-a-simplex) and its symmetric transfer. It preserves derived maps by the exact embeddings. At the enhanced level exact functors on complexes descend to dg derived categories, and an Ext isomorphism in every degree gives a quasi-isomorphism on the mapping complexes. The diagonal calculation makes the E_i into ARC bricks X_i. The ingredients use integral lines, identities, quotient maps between coordinate intervals and the integral labels of the height theorem.

One can choose the terms of the infinite sequence compatibly. Include the categories just constructed into the one with all s≥0, and choose distinct integer labels once for the strings of this countable category. Each finite initial category is closed under all outgoing arrows from its objects. Each E_i extended by zero to any longer category is the indicated representation there. After pullback to the category of strings its nonzero entries still occur only on the finite initial category, since the initial vertex must already be there. Its labels use exactly the same tuples, so the assigned module over the fixed algebra is independent of n≥i. Every finite calculation can therefore be performed in one of the finite initial categories. Use disjoint labels across a countable list of spaces, which includes representatives for all finite complexes up to isomorphism.

The same proof gives the infinite-grade form of the result by stopping before the symmetric transfer. A useful distinction from the [join with a torus](2026-12-16-111901-a-torus-joined-to-any-finite-space-and-its-cup-ring-in-three-ordinary-arc-modules.md) is that here no Betti growth bound is asserted. Instead all the mixed forward complexes are isolated exactly, over a single ambient algebra.

## 4. Positive degrees and a ring recovered from three modules

Work over a field with the symmetric version. Put M_i=Ω^{2i}X_i, taking minimal syzygies. In the stable category suspension is Ω⁻¹. Thus for i<j and any integer r,

    Hom_st(M_i, M_j[r]) = H^{r−2(j−i)}(Y;k).                                  (5)

For a nonnegative exponent on the right this is (1), since the comparison to the stable category is an isomorphism on all nonnegative degrees between the X_i. For negative exponents it is zero by symmetric stable duality with the reverse maps of nonnegative degree (the Serre functor is Ω). The same argument gives zero for all nonnegative maps M_j→M_i when j>i. Each M_i is nonprojective and indecomposable with stable endomorphism ring k and no positive self-extensions, by the syzygy equivalence. We assert stable Hom-orthogonality here. There can be ordinary maps factoring through projectives after taking syzygies.

Positive ordinary Ext agrees with the stable calculation. Since the shifts are even the strictly forward products in (5) are the ordinary cup products without changes of sign from shifting. In particular for connected nonempty Y three terms M₀,M₁,M₂ recover the graded ring of Y. Subtract 2,2,4 from the three sets of degrees, respectively. The connecting choices of any nonzero shifted-degree-zero input in each of the two consecutive spaces identify both with the third by multiplication. Transport the product using these identifications. It gives the original graded algebra up to a nonzero scalar multiplying the whole multiplication, hence an isomorphic unital algebra. This uses only the graded spaces and binary composition.

The same shifts transfer all defined Massey products on increasing strings of (1), with the degrees shifted by twice the interval length. The positive degree comparison to the singular category applies even to all the intermediate entries of a defining system: on an interval of length l an entry has degree at least 2l−l+1=l+1. Starting from (1), on the strictly forward maps of the X_i the singular quotient is a quasi-isomorphism in all degrees by the same duality argument as above. Shift the objects in that category before comparing to ordinary Ext of the M_i. The lifting argument for defining systems is given in [§4 of the join computation](2026-12-16-111901-a-torus-joined-to-any-finite-space-and-its-cup-ring-in-three-ordinary-arc-modules.md#4-longer-strings). It applies here with this lower bound, and shows in particular that exclusion of zero is preserved.
