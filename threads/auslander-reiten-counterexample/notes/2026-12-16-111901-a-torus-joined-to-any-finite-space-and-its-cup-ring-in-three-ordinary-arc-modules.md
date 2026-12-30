# A torus joined to any finite space, and the cup ring in three ordinary ARC modules

Date: 2026-12-16T11:19:01+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let Y be a nonempty connected finite simplicial complex. There is one finite free ordinary algebra over ℤ with a family of modules giving, over **each field k**, pairwise stably orthogonal indecomposable ARC witnesses M₀,M₁,M₂ whose positive Ext composition

    Ext^{>0}(M₁,M₂) × Ext^{>0}(M₀,M₁) → Ext^{>0}(M₀,M₂)                 (1)

determines the graded ring H*(Y;k), including its multiplication and unit. Every module in this triple has quadratic Betti growth and scalar stable endomorphisms. In particular the positive self-extensions of each are zero. The extraction of the ring uses only the three graded spaces in (1) and their bilinear map.

There is a version with longer strings. Every defined higher Massey product of classes on Y which excludes zero occurs, shifted, between such consecutive modules and still excludes zero. No restriction on the characteristic or simple connectivity is needed. More generally we can use a finite connected nonnegatively graded dg algebra in place of cochains, with no commutativity hypothesis.

The construction giving these statements is geometric. Over the vertex of a cone on Y keep a d-torus of comparison loops. Over Y fill all d loops, forgetting the grading on filling each. A label is a d-tuple of weights. **At equality the space is the join of the torus and Y. At any change of label the cochains are just those of Y shifted up by two per change.** Then the integral two-reading procedure reflects the reduced join to negative degrees while retaining the products on Y in the positive mixed extensions. Here d=4 suffices for (1) independent of the dimension of Y.

## 1. The join calculation

Use the common leaf Γ and pinned leaf A of the [mapping-torus description](2026-12-16-092926-graded-local-systems-on-the-mapping-torus-of-doubling-in-the-arc-comparison.md), with constant line marks of all weights. Use a finite directed dg input D with a finite perfect mark E. Write R for its dg endomorphisms. Assume H⁰(R)=k and Hⁱ(R)=0 for i<0. For now we need only a splitting as complexes R=k⊕R̄ by the unit. For Y use the face poset of its nonempty simplices as D and the constant line as E. Its mapping algebra is the normalized cochains on the nerve with the ordered cup product. This follows by resolving along strict chains and cutting chains for composition, as in [the face calculation](2026-12-16-095021-relative-cochains-on-a-moment-angle-space-compute-the-multiweight-category.md#1-a-finite-category-for-the-face-diagram). This nerve is the barycentric subdivision of Y. Evaluation at any vertex gives the desired splitting. Work over fields or with these finite free models over ℤ and specialize.

Put G₀=Γ^⊗d and L₀=A^⊗d. The two blocks of our first diagram are G₀ and L₀⊗D. Use the crossing

    U(X,Z) = RHom_{G₀⊗D}(X⊠E, res Z),

where res restricts each pinned leaf to its common leaf. For the full pinned tuple Pₓ use X=res Pₓ, Z=Pₓ⊠E and the identity in U. Write Nₓ for the resulting object, with a uniform shift of the cone so that the X endpoint has no shift. These prescriptions are functorial in the pinned module. They give a functor h on full pinned tuples and one root evaluation through X at the all-root vertex. The crossing is finite directed on the ambient diagrams by the vertex projective argument of [the dg calculation](2026-12-16-111558-the-two-readings-split-into-a-product-ideal-and-a-square-zero-ideal.md#2-realizing-this-calculation-on-finite-diagrams). For the face poset this is just the diagram with a new least element below all of its elements, G₀ at that element and L₀ at every other one. The transitions are the evident restrictions. The datum X⊠E→res Z is exactly the family of maps from the cone point.

Write G,L for the dg categories of common and pinned tuples. Use the [one-coordinate formal arrow](2026-12-16-095021-relative-cochains-on-a-moment-angle-space-compute-the-multiweight-category.md#2-one-coordinate-including-the-restriction-arrow) and tensor it d times. Thus G is zero on unequal labels, with the exterior algebra F on d generators of degree one at each label. Write F̄ for its positive part. L has its lines v_S in degree 2|S| for the change set S. Restriction takes identities to identities and every mixed term to zero. The mapping complexes in the diagram are the fibres

    G(x,y) ⊕ L(x,y)⊗R  →  G(x,y)⊗R,          (a,b) ↦ a⊗1−res(b).       (2)

Composition is the matrix product of the cone description, with the crossing a square-zero ideal. One may take the bar comparison of the two leaf categories tensored with the identity on R. It respects the map induced by h: a pinned map acts by its restriction on X and by tensor with 1 on Z, with zero homotopy. In particular no formality assumption is made on R.

We obtain a strictly unital dg model C on the Nₓ. Write s=|S|.

    C(x,x) = k ⊕ (F̄⊗R̄)⟨1⟩,
    C(x,y) = R v_S                    for x≠y,            |v_S|=2s.       (3)

The reduced diagonal lies in the crossing, the mixed terms in the second endpoint. These inclusions with the identity are quasi-isomorphisms by (2), since the cokernel of the diagonal map there is F̄⊗R̄ and its kernel the common scalar. The action of a mixed term on the crossing factors through its zero restriction or its zero first endpoint. Thus the reduced diagonal annihilates all nonidentity terms. Two mixed terms multiply by the product of R and v_S v_T, zero for intersecting change sets and the orientation of their union otherwise. In particular a path going back to its starting label has zero product if it changes a label. The root kills all nonidentity terms, and h includes the mixed pinned line by the unit in R.

For Y this is also a topological calculation of the diagonal. Its homotopy pushout of spaces is

    (S¹)^d  ←  (S¹)^d × Y  →  (D²)^d × Y.

The first map projects and the second includes. Replacing the right term by Y gives the two projections whose double mapping cylinder is the join. Cellular or simplicial cochains on this homotopy pushout give (2) at equal labels, with the two maps on the torus product as displayed. Equivalently use cochains of the two mapping cylinders and their common end. A changed coordinate requires its disk orientation and is zero on the common end. This accounts for the whole second line of (3).

## 2. The ordinary family

Apply [the two readings and the independent signed square](2026-12-16-111558-the-two-readings-split-into-a-product-ideal-and-a-square-zero-ideal.md) to (3), including their integral versions for a poset Y. Use a separate full pinned copy for the second reading. This gives one ordinary algebra and the family Mₓ after removal of projectives over a field. The uniform degree bound follows from the directed vertex resolutions. For the first diagram the endpoints are tensor products of marks of bounded degree, and taking their cones changes bounds only by a fixed amount. The same reasoning applies to the two readings. The integral vertex bars use finite free terms and these bounds also hold before changing fields.

The enhanced singular category is (2) and (4) of [the splitting theorem](2026-12-16-111558-the-two-readings-split-into-a-product-ideal-and-a-square-zero-ideal.md#1-a-calculation-with-dg-categories). In particular with V=k⊕k⟨−1⟩, V_red²=0, the self-complex is

    ( k ⊕ D(F̄⊗R̄)⟨1⟩ ) ⊗ V,                                           (4)

with square-zero reduced part inside the parentheses. The reduced part there has cohomology only in strictly negative degrees. This proves the ARC assertion, infinite projective dimension and quadratic growth by the ordinary realization in that theorem. For x≠y with s changes the complex is

    ( R⟨4s⟩  ⊕  R⟨2s+1⟩  ⊕  D R⟨2−2s⟩ ) ⊗ V.                            (5)

The dual term has no positive cohomology, and if s≥2 it has no cohomology in degree zero either. Stable Hom between distinct labels is therefore zero for s≥2. The other two terms have strictly positive cohomology. Among pairs of mixed terms only the first summands can have nonzero products, and these compose for disjoint change sets by the product of R⊗V. This is a statement on dg models, including all the shifts and the usual signs. In positive cohomological degrees the groups and products are the actual ordinary Ext groups and products, by the comparison functor to the singular category.

## 3. Extracting a ring without a specified splitting

Take d=4 and use the three labels 0000, 1100, 1111. Put B=H*(R)⊗V. The two changes are disjoint and each has size two. The first summands in the consecutive positive spaces in (1) are B⟨8⟩ and the product lands in B⟨16⟩. At the level of the positive graded spaces quotient each input by the annihilator of the other input, and replace the output by the span of products. By (5) and the unit of B these operations give exactly the first summands. Subtract the indicated even shifts. We are left with a bilinear map

    μ: P × Q → W

isomorphic to the multiplication B×B→B on **three possibly differently based copies** of B. Here categories compose in the order left after right. To recover B choose p∈P⁰, q∈Q⁰ so that μ(p,−) and μ(−,q) are bijective. These exist. On W put

    w · w′ = μ( μ(−,q)⁻¹ w, μ(p,−)⁻¹ w′ ).

Indeed in copies of B the elements p,q are units by finite-dimensionality, and the new product is w q⁻¹p⁻¹ w′. Multiplying on the left by q⁻¹p⁻¹ identifies this algebra with B. Therefore its isomorphism class is independent of both choices. The quotient by the ideal generated by its degree −1 part is H*(R), since that degree is exactly 1⊗V_red and its ideal is H*(R)⊗V_red. This proves the recovery claim, with no chosen toric classes or residue bases in (1).

For example taking the spaces ℂP² and S²∨S⁴ gives the same dimensions in all the displayed cohomology groups but different positive multiplication between these three modules, over every field. Only the cohomology ring of the input is being recovered here. The construction does not assert reconstruction of a homotopy type from cup products.

## 4. Longer strings

Use 2m coordinates and labels x₀,…,xₘ, turning on the next two coordinates at each step. On strictly forward pairs the first summands R⟨8(j−i)⟩ of (5), with V coordinate 1, form a nonunital dg subcategory. There is also a dg projection back to them, by deleting the other two summands and augmenting V. The composite is the identity. All changes along a forward string are disjoint. Subtracting the even shifts at the objects gives exactly multiplication in R for every composable string.

Let a₁,…,aₘ be cohomology classes of R in nonnegative degrees with a defined m-fold Massey product, m≥3. Use their lifted classes in positive ordinary Ext of degrees 8+|aᵢ|. On the singular side their Massey product is defined by the inclusion and every value projects to a value of the original product. In particular if the original product excludes zero, so does the new one.

Here is the comparison with ordinary defining systems. Along the dg functor from the bounded derived category to its singular quotient all Hom maps in the forward string are isomorphisms in positive cohomological degrees. The same holds for every arrow of the zigzag of dg models for (5). In all these comparisons every entry on an interval of length l has degree Σ(8+|aᵢ|)−l+1≥7l+1. The class of its required differential is one degree higher. Thus defining systems lift through each comparison up to equivalence. To check this directly use the usual shifts on the objects making each entry of the upper triangular system have degree one. In increasing interval length, the obstruction to lifting a primitive is zero by injectivity in the differential degree, since its image already has a primitive. Correct the primitive by a cocycle using surjectivity in the entry degree. The remaining exact difference downstairs can be killed by a unit upper triangular change of basis with one off-diagonal entry, a primitive of that difference. Such a change preserves all shorter entries and changes the top curvature entry by at most an exact term when the top defining entry is discarded. Indeed conjugation of the differential conjugates its square, which is supported only in the extreme corner. This proves the lifting statement and preserves membership of zero, also across a zigzag. The constant shift of the original integer degrees by multiples of eight introduces no sign change.

This proves the claim about ordinary higher products. In contrast to a degree separation argument, adjacent contributions in (5) are allowed to overlap in these degrees.

## 5. Coefficients beyond spaces

One can take any finite-dimensional nonnegative dg algebra R with R⁰=k, or a finite free version with R⁰=ℤ to use on all field fibres. Here are details yielding the input D,E of §1. They also apply to a finite graded algebra with zero differential. Use the graded dual coalgebra H=Dₖ R of R with its usual coaugmentation and differential. It is conilpotent because every reduced factor has negative degree. Form its cobar algebra A′, a free tensor algebra on the reduced coalgebra raised one degree. A letter dual to Rⁱ has degree 1−i. Its differential consists of letters for degree i−1 and two-letter terms for decompositions i=j+l with j,l positive. The signs are the usual ones from the suspension in cobar. Equivalently choose the signs making projection from H to the generators a twisting cochain of degree one. Thus the differential uses only earlier letters and weight i is sufficient for this letter.

By the [finite directed window](2026-12-05-041417-directed-dg-windows-for-semifree-localizations.md) the augmentation module of A′ restricts to a perfect mark E on a finite directed D, with all its derived maps preserved. Indeed the window consists of words of bounded weight padded with a central link between consecutive layers, so it and its mark are integral and finite free in the integral case. Apply the window comparison over each field. The mark has one line on each layer. Diagonal comparison is induced by the restriction functor, so preserves the dg endomorphisms.

For completeness, the cochains of the augmentation are the dual of the reduced bar construction including its unit, with product dual to cutting the bar. The twisting cochain gives a coalgebra map H→Bar(A′) by iterating the reduced coproduct and separating the letters by cuts. It is a quasi-isomorphism. Filter by total weight and within fixed weight by descending total number of cobar letters. Both filtrations give finite calculations on each weight, since internal differentials lower weight and coproduct terms increase the letter count. What remains on each fixed word is the complex of all choices of cuts with differential removing one cut. It contracts when there is more than one letter and for one letter is exactly the leading term of the displayed map. The empty word is the coaugmentation. This proves the comparison by finite induction and union over weights. Dualizing over the field gives R as dg endomorphisms up to quasi-isomorphism, using the convention of composition corresponding to convolution. Reversing the convention throughout would use the graded opposite input. The calculation with duals does not require a finite-dimensional bar complex.

Thus (1) and the lifting of higher products include arbitrary finite connected positively graded coefficient rings and the differentials on them. The constructions make no inference about positive self-extensions of the final modules from positive extensions of the input in isolation. It is the reduced join on the diagonal and the relative orientations away from it that make the two calculations different.

## 6. A nonzero higher operation of every order with inputs of fixed degree

Fix m≥3. For a particularly short integral example take R with basis the unit, degree-one letters a_{ij} for 0≤i<j≤m except (0,m), and degree-two letters b_{ikj} for 0≤i<k<j≤m. Use

    a_{ik} a_{kj}=b_{ikj},           d a_{ij}=Σ_{i<k<j} b_{ikj}

and all other nonunit products and differentials zero. These rules are associative and satisfy the differential rule since all triple products of nonunits vanish. Use the convention for degree-one defining systems with d a_{ij}=Σ a_{ik}a_{kj}, changing signs of entries by length if using the opposite convention. The consecutive letters define an m-fold product with representative Σ b_{0km} in degree two.

Every defining system has this same component on the span of the b_{0km}. Indeed give both kinds of letters the weight j−i. The only degree-one cycles are the adjacent letters, since the displayed nonzero differentials have disjoint supports. For a defining entry on an interval [i,j] its weight is at most j−i, and its part of that largest weight is a_{ij}. Prove this by induction using additivity of weight on nonzero products and injectivity of d on every weight ≥2 in degree one. The same induction at length m gives the asserted component. It cannot be a boundary, since a_{0m} is absent. This works integrally and over every field.

Consequently one finite free ordinary algebra for each m has, on every field fibre, m+1 pairwise stably orthogonal indecomposable ARC witnesses of quadratic growth with consecutive classes all in **degree 9** whose m-fold Massey product excludes zero in **degree 8m+2**. The shorter inputs at m=3 can also carry a toric example: take the [six-vertex cochain algebra and its three classes](2026-12-16-095501-toric-cup-products-and-a-massey-product-between-ordinary-arc-witnesses.md#2-a-six-vertex-calculation) for R to get degrees 11 and 32. Using six coordinates per step there gives 27 and 80, the degrees in the earlier face construction.
