# A leaf and a square give the signed orbit on 42 vertices

Date: 2026-12-12T11:48:51+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The two endpoint categories needed for the finite-field refutation can be taken to be just **one full leaf A and its punctured square C**. For the six-vertex presentation this gives 6 + 36 vertices. The [two readings](2026-12-08-212103-two-restrictions-of-the-punctured-cube-give-the-signed-orbit.md) use C and C ⊗ A, hence 36 + 216 for the same leaf. The new construction needs neither a third coordinate on the second block nor two different functors returning a sphere.

There are two ideas. An alternating sequence of a single mapping complex and its reversed dual produces a complex with cohomology in degrees 3 and −2 on equal marks, zero on unequal marks. Then **one path of degree −2** in C detects the cubic of the punctured square. It lets that cubic cancel the degree-three term in the alternating sequence. The degree −2 term gives the degree −1 self-map of the signed object.

All dimensions here refer to the directed dg input. The finite successor bimodule and the ordinary ARC algebra are subsequent constructions.

## A single root symbol

Use the three-layer leaf of [the commutator construction](2026-12-12-111932-one-commutator-compares-the-lengths-over-every-field.md). We recall the data needed for this proof. Write A for the full dg quiver, with an arrow in degree −1 for each padded quadratic relation, and A₀ for the common one. The only extra generator of A is η from the initial root x to the final root y. Its differential is the root specialization g−1 padded by the root links. Write t from x to y for the product of the two identity links. The vertices x and y are a source and a sink. Both quivers model the corresponding ordinary bound quivers. The ordinary marks Pᵢ have lines at x and y, identified by t. We use left modules with arrows acting in the displayed direction.

Write H(X,Z) for the symbol complex computing RHom_A(X,Z), and write D for linear duality. We use cohomological degrees. Write V⟨n⟩ = V[−n], so a scalar in V originally in degree zero is in degree n in V⟨n⟩. There are closed operations

    a : H(X,Z) → Homₖ(X_y,Z_y)                     degree 0,
    b : Homₖ(X_x,Z_y) → H(X,Z)                     degree 2.

The first projects to the vertex y. The second includes the η relation slot. In the free diagonal resolution the latter is a subcomplex because no other differential uses η. We have ab = 0 strictly. On the pair Pᵢ,Pⱼ,

    i = j      H has just k in degree 0, and a is an isomorphism there,
    i ≠ j      H has just k in degree 2, and b is an isomorphism there.

The second assertion follows also by quotienting H by the η slot. This leaves the common diagram whose marks are orthogonal at unequal indices. Put Hᵛ(X,Z) = D H(Z,X). The transposes of the two operations for the reversed pair, using the trace pairing on root lines or perfect complexes, are

    aᵛ : Homₖ(X_y,Z_y) → Hᵛ(X,Z)                   degree 0,
    bᵛ : Hᵛ(X,Z) → Homₖ(X_y,Z_x)                   degree 2.

They satisfy bᵛaᵛ = 0. Define

    u = aᵛ a : H → Hᵛ,       v = b (f ↦ Z(t) f X(t)) bᵛ : Hᵛ → H.

The degree of u is zero and that of v is four. All these formulas use maps of complexes with the graded sign convention. In particular vu = uv = 0.

## Alternating the two tests

Use the following single complex T(X,Z). Its terms already carry their internal differentials with the indicated shifts. Successive arrows, in order, are v,u,v,u,bᵛ.

    Hᵛ⟨3⟩ → H → Hᵛ⟨1⟩ → H⟨−2⟩ → Hᵛ⟨−1⟩ → Homₖ(X_y,Z_x)⟨−2⟩.           (1)

Each displayed component has total degree one and successive composites vanish. The map aᵛ into the first term gives a chain map

    Homₖ(X_y,Z_y)⟨3⟩ → T(X,Z).                                        (2)

At unequal indices the first and second terms pair by v, as do the third and fourth. The last two pair by bᵛ. These are isomorphisms on their one-dimensional cohomology groups. At equality the second and third pair by u, as do the fourth and fifth. Only degrees 3 and −2 survive, too far apart for any further differential. Map (2) induces the isomorphism in degree 3. This proves the assertions by the finite column filtration.

The construction uses six terms irrespective of the size of A. For example, stopping after Hᵛ⟨1⟩ and mapping it by bᵛ to an unshifted root term would leave degree zero at equality. That degree would contribute a positive self-extension of the final arrow. The extra pair of terms in (1) avoids this.

## The path in the square

Use the [finite coalgebra model](2026-12-08-115217-one-socle-relation-and-its-exterior-square-produce-the-three-sphere.md#a-koszul-coalgebra-and-the-hochschild-class-of-the-punctured-power). In brief, take the coalgebra K on vertices, arrows and quadratic relations in homological degrees 0,1,2 with reduced coproduct the inclusion of the relations in length-two words. Then A = ΩK. Write K₀ for the common subcoalgebra without the last relation h corresponding to η. Let

    F = Ω(K ⊗ K),           C = Ω(K₀ ⊗ K + K ⊗ K₀).

Only the cell θ of h ⊗ h is missing from C. Its degree is −3 and

    w = dθ : p = (x,x) → q = (y,y)

is a closed path combination of degree −2 in C. Use the ordinary marks Yᵢ of C obtained by restricting Pᵢ ⊠ Pᵢ from F through the product model. Then w acts by zero. The two horizontal restrictions Y ↦ Yˣ and Y ↦ Yʸ fix the second coordinate at x and y respectively. Both give Pᵢ on Yᵢ, with the chosen basis of the second root.

Here is the precise detection statement. Let L be the free dg quiver of a single arrow of degree −2 between two vertices. Map it to C by w. At equality the restriction

    Ext³_C(Yᵢ,Yᵢ) → Ext³_L(Yᵢ|_L,Yᵢ|_L)

is an isomorphism of lines. Indeed the free diagonal complexes give a triangle

    Homₖ((Yᵢ)_p,(Yⱼ)_q)⟨4⟩ → RHom_F(Yᵢ,Yⱼ) → RHom_C(Yᵢ,Yⱼ).

Here the F notation uses the indicated full lifts. The left map is b ⊗ b up to orientation under the tensor resolution. The reason is that extending the symbol diagonal of Ω(K ⊗ K) to the ordinary tensor algebra gives the tensor of the two twisted coalgebra diagonals, with exactly the one symbol h ⊗ h at this position. At inequality the left map is an isomorphism, and at equality the middle term has just the identity in degree zero. Thus the C marks are orthogonal at inequality and have just degrees 0,3 at equality.

The connecting map from degree three to the displayed root line is the linearization of w. Indeed the θ row of the differential of a lifted cochain is obtained by differentiating dθ on the remaining symbols. Both endpoint actions of θ vanish. This linearization is precisely restriction to the L arrow, by the Leibniz rule on w. Projection to the arrow row computes Ext³ over L since w acts by zero. This proves detection, including the normalization up to sign.

## The one mixed coefficient

Given an A-input X and a C-input Y, use the mapping fiber

    G(X,Y) = fib( H(X,Yˣ) ⊕ Homₖ(X_y,Y_p) → Homₖ(X_x,Y_p) ),

where the map is evaluation at x minus precomposition by X(t). Write l for the projection onto Homₖ(X_y,Y_p). Whenever X(t) is invertible, G projects by a quasi-isomorphism to H(X,Yˣ). The fiber implements this change of root using only the forward path t.

The desired mixed complex W is G followed by the six terms of T(X,Yʸ) in (1). Its only additional differential is

    G ──l──▶ Homₖ(X_y,Y_p) ──Y(w)──▶ Homₖ(X_y,Y_q) ──aᵛ──▶ Hᵛ(X,Yʸ)⟨3⟩.    (3)

The degree is −2+3 = 1. The next differential kills it by bᵛaᵛ = 0. On the ordinary marks this particular component is zero. Consequently

    H* W(Pᵢ,Yⱼ) = k in degree 2                              if i ≠ j,
                    k in each of degrees −2, 0, 3             if i = j.

At equality take the class zᵢ given by the identity on Pᵢ, the common root identification and zero homotopy in G, with zero further components. These formulas on ordinary marks define actual closed arrows.

The two actions needed on W can be verified separately.

* At unequal indices precomposing zⱼ with a map Pᵢ → Pⱼ identifies the entire source mapping complex with W on cohomology. Project to G and then H(X,Yˣ) to see the identity.
* At equality postcomposing zᵢ with a cubic of Yᵢ gives the generator in degree 3 of W. To see the action before passing to cohomology, replace T in W by the single term Homₖ(X_y,Y_q)⟨3⟩ and keep the differential Y(w)l. Call the result W₀. There is a map W₀ → W by (2), an isomorphism on degree three at the equal mark. Also W₀ maps by l and the identity on the last term to

      fib( Homₖ(X_y,Y_p) → Homₖ(X_y,Y_q)⟨2⟩ ),

  with map Y(w). This is RHom_L(S ⊗ X_y,Y|_L) for S the simple at the source of L. At equality the map is again an isomorphism on degree three and sends the identity lift to the inclusion of the source line. Precomposition by that inclusion is an isomorphism on degree three over L, since the other line is at a projective sink. The detection statement now gives the asserted action by naturality. In particular it would be incorrect to drop (3) merely because it vanishes on each ordinary mark.

All tests just used are represented by perfect coefficients. For a C–A bimodule Q take the test RHom_C(Q ⊗ᴸ_A X,Y). A vertex pair represents a root Hom. The ordinary H tests use the finite A diagonal extended on the target along the chosen horizontal inclusion. The Hᵛ tests use its exchanged perfect dual extended on the target. On a vertex pair the latter assertion is the graded trace pairing, so it holds on the whole finite symbol diagonal. The root operations are the inclusions and projections of the specified symbols and their transposes. Thus one can build Q by dualizing the diagram of tests, reversing the arrows and shifts, with the usual Hom signs. Equivalently replace every root Hom by its representing cell and every test map by its Yoneda transpose. The zero composites are literal at the level of the finite symbol matrices. This construction also works with auxiliary outside actions and uses the perfect dual of bimodules, so it never needs to linearly dualize the entire localized algebra.

Form the triangular dg algebra with diagonal blocks A,C and crossing Q from A to C. Its modules are diagrams (X,Y,z) with z : Q ⊗ᴸ_A X → Y. Take the indicated lifts of zᵢ, using resolutions if needed. The mapping complex between the two marked diagrams is the fiber of

    RHom_A(Pᵢ,Pⱼ) ⊕ RHom_C(Yᵢ,Yⱼ) → W(Pᵢ,Yⱼ),

by the one-edge resolution of a diagram. The map is the difference of the two actions. It is an equivalence off the diagonal. At equality degree three cancels, the scalar difference leaves just the common identity, and degree −2 of W contributes one degree −1. This gives exactly the signed marks. The crossing is a finite complex on the same two blocks, so the algebra is finite directed with scalar diagonal. No vertices for its internal cones are required.

## Compatibility on both localizations

We give the details for the commutator leaf so that the argument supplies an ambient returning adjoint. Calculating the groups between marks alone would not supply one.

Use the [leaf substitution and two root tests](2026-12-12-111932-one-commutator-compares-the-lengths-over-every-field.md) with the variable g and the free cell η retained. In the abstract free presentation the new gate and comparison letters do not involve η. Insertion fixes g and η. One initial inversion there is redundant. In degree zero the equation jR = Dj forces D to be invertible because j and R are invertible. Thus on all modules multiplication by D already acts by a quasi-isomorphism, and localizing at it has no further effect.

Let the first localization of the leaf fold the layers and invert the gate matrices, comparison and root unit. The second additionally inverts the two deletion tests and uses insertion to identify the result with the same full chart. Use the corresponding two coordinatewise localizations on C. For clarity we spell out why the assertions about the punctured diagram apply to this smaller finite C.

* The union of the two cobar faces along the common face is a homotopy pushout since the inclusions attach free ordered cells. On each face the full tensor comparison is the coalgebra quasi-isomorphism recalled above. Localizing the coordinates on the union has the same effect as localizing facewise, by the universal property. Thus this recovers the punctured chart without an extra copy of each vertex for the face labels.
* On ordinary modules each coordinate has the full action, since it is full on one of the faces. The ordinary deletion and relative comparison from the leaf therefore apply on all ordinary slices, including those tested in a common coordinate. Both work with commuting operators. Taking derived invariants of the other actions and the mapping limit of the span proves the comparison on ordinary modules. The [truncation argument](2026-12-08-071020-successive-root-relations-and-the-image-of-odd-cycle-insertion-on-punctured-products.md) gives full faithfulness on arbitrary modules and identifies the image by the two tests in each coordinate. This uses connectivity and preservation of the vertex truncations, sums and products. In particular there is no invocation of a compact localization theorem for the unrestricted common leaf.
* Each horizontal restriction at x or y becomes the first-coordinate restriction at the fixed second root. Indeed on the corresponding face it is induced from the first full leaf at that vertex, and insertion preserves the other root, also with commuting coefficients. The maps of the root links t are the identity after folding. The class of w is preserved **as a map of projectives**. To see this, take just the subquiver of root links and the padded g arrow occurring in dη, first without and then with η. The differential dθ uses only the tensor square of this small pair, by the coproduct formula. The two maps of this subpair to the local chart agree, since the inserted formulas on links, g and η are identical. Taking the punctured square of that map and then including into the corresponding faces proves the assertion for w, with the fixed root identifications. This also gives a choice of the comparison on the horizontal restrictions agreeing on their root columns.

Here is a detailed justification for alternating the diagonal and its dual in (1). On a leaf symbol diagonal use the filtration by its vertex x or y and the η symbol, or dually on cochains the inclusion of the b slot and projection onto the chosen vertex. These are split as graded modules. The comparisons after extension to a common chart preserve this filtration. On cochains they are ordinary restriction of a vertex map and the Leibniz derivative of the substituted paths, including the negative symbols. The η slot maps by identity because η is carried to η and no other substituted symbol uses it. The vertex projection also compares by identity at the chosen root. These statements hold for folding the finite quiver and for insertion. The quasi-isomorphism on the whole diagonal follows from homological localization. In the invertible free graph one can use the symbol resolution before inversion and extend it, with the inverse variations prescribed. Equivalently take free contraction cells for the inverted matrices, all independent of η. The same descriptions apply to the coefficient complexes by transposition.

For use with these strict rows and columns, a filtered quasi-isomorphism f of finite projective cell models that is the identity on the two extreme pieces admits a filtered homotopy inverse equal to the identity there. Here each extreme is the indicated root pair with its shift, and the middle graded piece is also a finite cell complex. Indeed on the middle piece f is a quasi-isomorphism by the two triangles. Contract its cone there, and take the usual identity-disk contractions at the extremes. The cone filtration splits in graded modules. Successively remove the strictly triangular attaching maps by the contractions, or extend the direct-sum contraction h by h(1+δh)⁻¹ where δ is the strictly triangular differential. The sum is finite and the diagonal contractions are unchanged. Reading the inverse from this cone contraction proves the assertion.

Consequently use a comparison on H and the exchanged dual of its filtered inverse on Hᵛ. They commute with a,b,aᵛ,bᵛ at the indicated vertices, including the zero composites. Only the y projection is needed in (1). The x projection is used separately for G. This gives a filtered comparison for (1), (2) and G. The two-sided extension of an induced diagonal along a horizontal inclusion is the induced local diagonal, by multiplication over the intervening localization. Extension commutes with its perfect dual before the horizontal induction, as is verified on each vertex pair. These facts allow the preceding leaf comparisons on the C–A coefficients themselves. The last attachment (3) factors as the projection l, the path w and the chain map (2). Its comparison follows from the fixed root columns and the class of w. A homotopy in this last square suffices for a map of its cone, so it contributes only a triangular entry. Thus the two extensions of the whole crossing are identified. The proof uses maps of bimodules and is valid before evaluating on the marks.

Localizing a triangular diagram at its two vertex sets of tests gives the triangular category on the localized vertices with the extended crossing. Indeed on local modules the arrow spaces are exactly those for the extended coefficient by adjunction, and likewise for the mapping fibers. This proves the two required localizations of the new window. The nonzero scalar arrow at each height goes to the nonzero scalar arrow at the next, since the projection to the primary H test gives the identity in degree zero. A change of basis of that line gives the same diagram. As usual one can shift a whole block to put the crossing strictly below degree zero. This is a shift of the projective generators accompanied by the corresponding shift of the module component. It changes no marked maps or comparisons.

## The based comparison and the finite-field conclusion

Use the [ordinary disk test and finite lift](2026-12-12-105739-lifting-the-returning-adjoint-by-elementary-operations-on-the-original-window.md). We specify the input for the new window.

1. On the leaf use the based free diagonal. The [interval differences](2026-12-08-093449-independent-proof-of-the-finite-window-step-for-the-arc-counterexample.md) contract by units, the named letters by their defining equations, and the [relative commutator calculation](2026-12-12-111932-one-commutator-compares-the-lengths-over-every-field.md#the-same-four-root-entries-split-the-relative-complex) uses elementary operations and invertible changes at one endpoint. Keeping the identical root symbol is compatible with these reductions.
2. On C use the diagonal of its displayed free presentation. At either ordinary end the coordinate actions are full. Its cochain comparison is the quotient of the full tensor comparison by the joint η slot, which compares by the identity. More explicitly the cochain on an ordinary pair is the tensor-symbol matrix with the h ⊗ h row removed, using both actions on the same rectangular coefficients. This follows by extending the cobar diagonal to H⁰, where the differential is the twisted coproduct with one exterior arrow on either side. The restriction to C forgets the one cell. Equivalently take the maps on the two tensor faces and their intersection. The projections of the tensor-symbol matrix drop the missing rows on each face, their difference onto the intersection is degreewise split surjective, and its kernel is precisely the matrix with the one row removed. This computes the homotopy pullback, with only identity disks for the duplicate rows. Insertion acts on these face comparisons by the two leaf comparisons, with the η slots fixed. This identifies the comparison of the actual diagonals by their augmentations, also on the formal pair of ordinary coefficient rings. In passing to the quotient one can remove the identity disk for the joint slot from the cone by triangular operations. The disk test allows that very disk as stabilization in the reverse direction.
3. The diagonal of the triangular window uses the two induced block diagonals and one induced copy of the edge, by the [length-one relative bar](2026-12-08-104133-whitehead-torsion-and-the-direct-compact-lift-of-a-single-sphere.md#the-full-product-punctured-span-and-signed-arrow). Filter the edge by its displayed terms. For each H term use the induced leaf comparison, for the Hᵛ terms the exchanged inverse dual, and for vertex pairs the identity. These are exactly the comparisons above. In particular the choice of inverse respecting the filtration does not change its homotopy class. The extra mapping fiber in G has two ordinary vertex-pair terms. All attaching homotopies are triangular. On the ordinary reduction every diagonal comparison passes the disk test. For a tensor product one changes one variable at a time and filters by the cells in the other. Dualizing, reversing an equivalence and inducing its coefficient all preserve the allowed disk operations. For a triangular cone, split off the contractible diagonal pieces by their contractions. This proves the assertion for the whole diagonal on the given finite window.
4. The individual vertex lifts required by that test use a representative layer under the first extension. Under the second, the root still lifts and the bulk plus a root lifts. Take a cone on a lift of the root inclusion on a one-variable denominator to obtain the bulk. For C one can use horizontal and vertical induction from a fixed opposite vertex. More explicitly the double-root vertex lifts first, then a vertex with one bulk coordinate by removing that root, then the double bulk by removing the three already lifted summands. The same arguments apply in each block. Lifting the inclusions at this stage uses only the single-localization denominator lemma.

The disk test gives a finite ambient adjunction on this directed dg window over each field, returning the successive signed objects. Apply [one line for both differentials](2026-12-12-113513-one-line-realizes-both-a-dg-algebra-and-its-successor.md) directly to obtain an ordinary square-zero extension with an ARC witness. This route works over every finite field, including 𝔽₂. It uses one leaf with both the full and common presentations, a single omitted cell in its square, and the alternating complex above. The reduction of the vertex count concerns the signed window. It supplies no small bound on the terms of the returning bimodule and leaves ARC-Q08 open.
