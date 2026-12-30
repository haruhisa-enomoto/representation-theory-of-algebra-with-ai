# A join and a finite ARC module from the projective line

Date: 2026-12-16T12:48:15+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The [pullback and composition calculation](2026-12-16-124226-one-extension-of-a-section-compares-pullback-and-composition-in-both-orders.md) gives a proof of the all-field phenomenon using only diagrams on the projective line as its source of weights. We explain the passage to ordinary algebras. There are three pieces of the proof.

1. In the product of two diagrams omit the relation interchanging the two pin homotopies. The remaining cochains on one weight are those of the join of two circles. The omitted relation detects the fundamental class.
2. Use one horizontal slice and its dual to move this class across degree zero. A finite equivalence of diagrams of projective-line complexes is sufficient to carry out this step. In particular there is no need to present the coordinate change as a substitution on a free quiver or to assume a nonpositive grading.
3. Apply the [two-arrow theorem](2026-12-08-204451-two-separate-lifts-and-the-kronecker-diagonal-give-a-finite-successor.md) and the [ordinary line](2026-12-16-104150-ordinary-syzygies-translate-the-marks-and-betti-numbers-read-the-size-of-the-iterates.md). The result is one finite free ℤ-algebra with a finite free integral representation which violates ARC over every field, with quadratic Betti growth. The same representation has the two positive Ext vanishings and infinite projective dimension after extension to any nonzero commutative ring.

This proof makes no small-rank assertion about the output. It uses the alternating complex of [the signed square](2026-12-12-141425-a-signed-orbit-inside-one-square.md), with a different localization argument and the new geometric input. We give the details of the transport since a homotopy equivalence of complexes found just on the marks would be insufficient here.

## 1. A product without the last relation

Write A₀,A for the common and pinned diagrams of the preceding calculation. They differ by a single free letter η:x→y of degree −1 with dη=g−t on the scalar vertices x,y. We use the finite dg models. Arrows strictly increase the vertex order, so a path sees at most one η. In particular, writing D=A₀⊗A₀, the following pushout is also a homotopy pushout,

    C = (A⊗A₀) ∐_D (A₀⊗A).

Here and below products and pushouts are linear over the base ring k. For detail, in each factor the quotient by D as a D-bimodule is the external product of the shifted free pair A₀ e_y ⊠ e_x A₀ with the other diagonal, in the appropriate order of coordinates. Denote these two bimodules by J₁,J₂. The extensions are free tensor categories on these bimodules with the internal differential and one extra component to D given by dη. Consecutive letters from the same factor have zero tensor product. The alternating tensors of length two have one free pair in each coordinate. Tensors of greater length vanish. These assertions hold for derived tensors too, by the unit law for the diagonal and the absence of paths from y to x. Resolve J₁,J₂ by finite free cells over D and lift the components into D by composition. The resulting two relative free cell extensions compute the homotopy pushout. Filtering their coproduct by length gives the stated derived tensors, which equal the underived ones on the unresolved model. This proves the assertion, including for the differential with constant parts. It gives the usual description of a C-module as a pair of face modules with their common restriction identified. For example one may specify the common module first, then independently give the two actions with their prescribed differentials. This also works in diagram coefficients.

Let p=(x,x), q=(y,y). The two orders of the two pins give a closed path combination

    w=η₂ η₁ + η₁ η₂ : p → q,             |w|=−2.                         (1)

Only the Koszul sign matters here. Each pin commutes with the other coordinate's g−t. Adjoining θ:p→q of degree −3 with dθ=w gives A⊗A up to quasi-isomorphism. Indeed words containing θ have one such letter and no other pin. The two copies J₁⊗_D J₂ and J₂⊗_D J₁ differ in the ordinary tensor product by precisely the relation (1), generating a free vertex pair D e_q ⊠ e_p D shifted by the degree of w. The θ words pair isomorphically with this kernel. On the marks we use θ=0.

Write Lᵢ for the weights and Yᵢ for the restriction of Lᵢ⊠Lᵢ to C. Write H and H₀ for mapping complexes on A and A₀. The mapping complex between Yᵢ,Yⱼ is the homotopy pullback

    (H⊗H₀) ×ʰ_(H₀⊗H₀) (H₀⊗H),

with all pairs evaluated at i,j. At inequality it vanishes. At equality H is the unit and H₀ has degrees 0,1. These are the two solid tori and their boundary in the join of the circles. The missing product of the degree-one generators at the common restriction yields degree three in the pullback. More explicitly the cohomology is free with degrees 0,3. For the cochain interpretation one can use the arrows from the scalar unit to the common endomorphism cochains. These are formal as an arrow here. The strictly unital transferred products on the degree-one generator have output in degree two, hence vanish, and the unit map fixes the source. Equivalently use the usual two-term cochains of a circle and the split complexes above for the additive assertion.

Restriction along w to the quiver on one arrow of degree −2 detects degree three by an isomorphism of lines. Indeed a free θ with prescribed differential adds its single mapping slot in degree four between these marks, and its action is zero. The resulting full product has only degree zero on the diagonal. Thus the boundary from degree three to that slot is an isomorphism. The boundary is exactly the action of w on the arrow variation, by differentiating dθ. This argument uses just a free arrow over C. It also follows by taking the space of nullhomotopies of w for triangular diagrams with fixed diagonal.

## 2. Transport on the product

Use 𝒰 and 𝒱 of [the two endpoint tests](2026-12-16-124226-one-extension-of-a-section-compares-pullback-and-composition-in-both-orders.md#4-two-open-conditions-and-the-successor) on **each** coordinate of C at every remaining vertex. These are localizations at compact tests. The successor in either coordinate defines an equivalence onto the category with its second list of tests in that coordinate. It commutes with all the scalar data including (1).

Here is the point about the common restriction. In the moving coordinate, any module of C is pinned on one face. Its underlying common object at every other vertex of the remaining coordinate therefore admits a pin even on the other face. That other face has arbitrary actions of the remaining pinned factor, which need not be compatible with a single choice of the first pin. We use the **full** subcategory of common objects admitting a pin, with no choice made. It is closed under shifts, and its mapping spectra are the common ones. The equivalence on this full subcategory is [the forgetful triangle](2026-12-16-124226-one-extension-of-a-section-compares-pullback-and-composition-in-both-orders.md#6-what-is-used-of-the-common-category) of the single coordinate. It identifies diagrams taking values in this subcategory with the corresponding diagrams in the second chart. Indeed an equivalence on a full enriched subcategory transports actions of a fixed dg category and all their compatibilities, as is seen by transporting their Hom complexes, compositions and identities. Equivalently take the corresponding full subcategories of enriched functor categories. On the face where the moving coordinate is pinned use the pinned equivalence. Taking the pullback over the common diagrams gives the desired equivalence. One may first ignore the tests in the other coordinate. They are preserved and reflected, since the operation on the moving coordinate is exact, acts on the underlying pinned slice, and tests in the other coordinate can be checked on that slice by forgetting its pin. In particular their finite cones vanish before transport if and only if they vanish afterwards.

The restriction of this whole equivalence to the root data of both factors is the identity. More explicitly, restrict the diagram of the three terms of the pushout to the parallel arrows t,g with and without their chosen homotopy. The equivalences used above commute with these restrictions with their common identification. The resulting pushout on this small diagram contains w itself. This proves compatibility as a path, including the zero action on the weights, before choosing any representatives for a localized diagonal.

## 3. Changing the sign of the surviving degree

We recall the alternating construction, specifying exactly the operations on the mapping complexes. For C-inputs U,W restrict horizontally at second vertices x,y respectively, obtaining A-inputs X,Z. Use

    H=RHom_A(X,Z),        Hᵛ=Dₖ RHom_A(Z,X),
    L=Homₖ(X_x,Z_y),      L′=Homₖ(X_y,Z_y),      L″=Homₖ(X_y,Z_x).

The notation with Dₖ is only for inputs perfect over k. In general use the exchanged projective dual of the diagonal as below. Write ⟨n⟩ for a shift of degrees up by n. The projection a:H→L′ onto vertex y and the inclusion b:L⟨2⟩→H of the η slot have composite zero. Write aᵛ,bᵛ for the transposed operations with reversed arguments, unshifting b so it has degree two. Set

    u=aᵛa,               v=b (l ↦ Z(t) l X(t)) bᵛ.

Their degrees are 0,4. Use the six terms with consecutive arrows v,u,v,u,bᵛ, all now of degree one,

    T = ( Hᵛ⟨3⟩ → H → Hᵛ⟨1⟩ → H⟨−2⟩ → Hᵛ⟨−1⟩ → L″⟨−2⟩ ).

Composition of consecutive arrows is zero. Take

    T₁=cone( L′⟨3⟩ → L⟨3⟩ ⊕ T ),             l ↦ (l X(t), −aᵛ l).

This gives a subcomplex L⟨3⟩ with ends p,q. On the marks T→T₁ is an equivalence since X(t)=1. At inequality b is an isomorphism on cohomology. The arrows v,v,bᵛ then cancel the six terms in pairs. At equality a is an isomorphism, the two u's cancel four terms, and degrees 3 and −2 remain, with the inclusion of L⟨3⟩ detecting degree 3.

The terms are represented by a perfect C-bimodule K with test RHom_C(K⊗_C U,W). For H take the finite diagonal of A induced from the two slices. For Hᵛ take its perfect dual into the enveloping category with ends exchanged before induction. On a pair of representables this is precisely the trace identification on perfect vertex complexes. It extends by finite cones. For the L terms use single vertex pairs. Transpose the maps in the display. Thus all letters in the free cell description of K go from second coordinate x to second coordinate y. The inclusion L⟨3⟩ gives a projection of K to the vertex pair for p,q with generator z in degree −3. Attach the K letters freely to C with their linear differential, adding w to the differential of z. This is the composite from K to that pair and then w, a closed map of degree one. It is equivalently the condition that the action map on K supplies a homotopy to zero of this composite action. The result B is finite directed, since there is no path back in the second coordinate. In particular one may use finite cell models over ℤ. Mark Yᵢ with all the added letters zero, possible since w acts by zero. Call the result Uᵢ.

The mapping complex between Uᵢ,Uⱼ is the fibre of the action variation

    RHom_C(Yᵢ,Yⱼ) → T₁(Yᵢ,Yⱼ).

Indeed the new actions themselves vanish on these objects, so a variation of an old coefficient multiplying a new letter contributes zero. The sole inhomogeneous term differentiates w into L⟨3⟩. This description by arrow variations works for free cell attachments over a nonfree C too, by the same space of homotopies as in §1. By detection in §1 we obtain

    H* RHom_B(Uᵢ,Uⱼ) = 0 when i≠j,       k in degrees 0,−1 when i=j.      (2)

## 4. Why the signed attachment transports

On B impose the tests of §2 on the underlying C-module. We claim that the equivalence obtained by moving both coordinates extends to an equivalence on these localized B-module categories, carrying the Uᵢ to Uᵢ₊₁.

We give details at the level of perfect bimodules, since the expression for Hᵛ on proper objects alone would not justify the claim. Localization extends a finite diagonal to the new diagonal. This is exactly the homological localization identity. Extension of perfect bimodules on both sides also carries their exchanged projective duals to the exchanged duals of the extensions, first on vertex pairs and hence on finite cells. These facts apply equally to identification across a Morita equivalence. The root pairs are identified by the root evaluations. Induction from either slice is represented by its restriction adjunction, and the restrictions commute with the equivalence by the construction of §2. Consequently it is enough to check compatibility of the two maps a,b of the **single pinned coordinate**, including the zero composite. The vertical transport acts identically on the horizontal diagrams at the two scalar vertices.

Here is a way to make the needed coherence explicit. The quotient of H by the included η slot is the common Hom complex, with its map to the vertex y. This describes the data as the composable pair

    H → H_common → L′,

together with the identification of the fibre of the first arrow with L⟨2⟩. The map a is the composite and b is the fibre inclusion with its prescribed zero composite. All these are identifications of bimodule tests. For example the common test is obtained from the common diagonal by induction to the pinned category. The identification of the fibre is the free pin's variation. By the forgetful triangle and the root compatibility of the successor this composable pair, with its fibre identification, is preserved on the local categories. This can be read on the representing bimodules by evaluating the natural transformations on free localized modules with the other actions retained. The inverse correspondence is the enriched tensor–Hom adjunction.

For clarity on the operations after this identification, represent the composable pair by two degreewise split surjections of complexes and use the actual kernel of the first. On representing projective cells use the opposite, a flag of free cell attachments. A derived comparison of the pairs gives a zigzag of objectwise equivalences of such models. For example resolve successively along the two arrows by mapping cylinders on the representing side, lifting the maps and their commutative homotopies. The kernel or quotient descriptions are then identified by the fibre triangles. Equivalently these are filtered objects with three successive pieces. A map of these flags induces the comparison on the H entries and the inverse dual comparison on the Hᵛ entries, relative to the specified root terms. To implement inverse comparisons one can take filtered projective cell models. An objectwise equivalence then has a filtered homotopy inverse. Its cone has contractible successive projective cell quotients, and their contractions extend by triangular elimination. With fixed identified extreme quotients one may take maps strict there, using the cylinders of the identifications, and use the identity-disk contraction on those quotients in this inverse. Thus the operations on the alternating complex respect a,b and the two zero composites. Alternatively, glue the successive copies of the flags by the indicated maps on the extreme subquotients. Such gluing is by finite cones and uses the null composite already supplied by the fibre, with no choice of a new nullhomotopy.

This proves the identification of K after localization, including its map to the z pair. The extra component to the diagonal is unchanged by the root calculation of §2. The result gives an equivalence of the attached categories. Indeed over each underlying C-input the attachment is the space of a nullhomotopy of the corresponding composite, tested on the input itself. The same statement with diagram coefficients gives the equivalence on arrows. It can also be seen by localizing the free attachment by base change of its bimodule and differential. The zero actions on the marks correspond since the component w and its zero on the marks are identified via the fixed root diagram. Even at the level of isomorphism classes, any two solutions over a given Yᵢ with w zero differ by a degree-zero class of T₁(Yᵢ,Yᵢ), which vanishes.

## 5. A finite ambient adjunction

The chart equivalence above uses tests induced from the finite diagrams. On both sides its vertex evaluations are obtained by finite direct sums, shifts and cones of the old vertex evaluations, without needing to split a new idempotent. On one factor P,Q are twisted by the corresponding line bundles. The two Kronecker evaluations after either twist are obtained by finite cones, using the exact sequences

    0 → 𝒪(j−1) → 𝒪(j)² → 𝒪(j+1) → 0.

The remaining line object R on either side is given by (3). Thus its evaluations use finite cones of those on Q and the constant objects. On products do this first in one and then in the other variable. The attachment has changed no evaluations. Dualizing the resulting perfect representables gives the same assertion on the opposite side.

This verifies the input of the [two-arrow lifting theorem](2026-12-08-204451-two-separate-lifts-and-the-kronecker-diagonal-give-a-finite-successor.md). More explicitly use the graph of the inverse equivalence as the desired left adjoint. Its two partial localizations lift **separately** to perfect bimodules on B. Resolve the remaining finite B action by the directed vertex bar. It is a finite list of cells with the other side given by the evaluations or their duals just discussed. The latter lift by finite cones of the vertex projectives, since maps after a one-sided localization admit finite roofs. To recall why, the local replacement of a perfect target is obtained by successively coning off all maps from the compact test cones and their shifts. It is a filtered colimit of finite such attachments. A map from the perfect source factors at a finite stage, and the target map to that stage is inverted. Applying this to the attaching maps gives the separate lifts with no simultaneous choice. The common localization is perfect as well, being an equivalence graph over the smooth localized category.

Tensor B with W, the path category on a pair of parallel arrows of degrees 0 and 2, and use its two-line module with actions 1,0. Its endomorphism cohomology is k in degrees 0,−1. Localize also at the first arrow. By the two-arrow theorem the separate lifts then give one finite perfect kernel and its right adjoint F, with the prescribed identification on the overlap. Thus on the finite category B⊗W with marks Eᵢ the Uᵢ times this two-line module, for G left adjoint to F,

    F Eᵢ ≃ Eᵢ₊₁,                  G F Eᵢ → Eᵢ invertible.                 (3)

This gives 128 vertices before the ordinary realization, with diagonal graded ranks 1,2,1 in degrees 0,−1,−2 and no maps between different weights. The use of W explains the extra negative degree. All constructions through the perfect kernel can be performed over ℤ, since the tests, equivalences and finite roofs are integral. Over ℤ the vertex evaluations of perfect objects have bounded finite free representatives and resolving along the directed order gives finite free cell models. Adjunction and the identities on the perfect marks therefore persist under scalar extension.

## 6. Ordinary conclusion

The weights Lᵢ have uniformly bounded cohomological range on their vertices by the cohomology of the line. They have total vertex cohomology dimension comparable with i+1 over every field. For example Q already gives the i+1 sections of 𝒪(i), and each evaluation uses line bundles of degree bounded in absolute value by i plus a constant. The groups are free over ℤ with the same ranks. The corresponding size of Eᵢ is therefore comparable with (i+1)². Shifting vertex projectives to make all nonidentity entries negative preserves this size and a uniform degree bound.

Apply [the ordinary syzygy theorem](2026-12-16-104150-ordinary-syzygies-translate-the-marks-and-betti-numbers-read-the-size-of-the-iterates.md) using (3). It shifts the finite kernel for F down into a square-zero ideal, takes the finite line of differential modules and places the resolution of E₀ just above the ideal. This gives a finite free ordinary algebra Λ over ℤ and a finite free integral left representation M. Over every field the projective-free part is an indecomposable ARC witness with Betti numbers comparable with (n+1)², and singular self-maps of ranks 1,2,1 in degrees 0,−1,−2. The two vanishings follow from (2)–(3) and the placement on the line. The free lattices in the construction can be chosen once, before choosing the field.

For a nonzero commutative ring T the same M_T has infinite projective dimension. Indeed a finite projective resolution would stay a resolution over any residue field, since all syzygies are T-projective by induction from M_T. The two positive Ext vanishings also hold. Use the relative free bar resolution over ℤ of M as a Λ-module, split over ℤ, and Hom into Λ and M. The cochain terms are finite free abelian and specialize to compute Ext over all T. The positive integral cohomology groups vanish since they are finitely generated and vanish after tensoring with ℚ and each prime field by the universal coefficient sequence and the field calculation. For any T the same sequence, now using the vanishings in degrees n and n+1, gives zero in every n>0.

The proof concerns the ordinary ARC vanishings and infinite projective dimension. It does not assert infinite grade, simplicity or a one-dimensional witness for this particular realization.
