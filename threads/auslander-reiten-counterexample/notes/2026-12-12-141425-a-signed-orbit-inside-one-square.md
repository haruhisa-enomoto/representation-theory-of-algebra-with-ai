# A signed orbit inside one square

Date: 2026-12-12T14:14:25+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The [separate leaf in the signed orbit](2026-12-12-114851-a-leaf-and-a-square-give-the-signed-orbit-on-42-vertices.md) can be removed. **Put the whole correction from the first horizontal slice of the square to the last.** The new arrows all act by zero. The cubic in the square is cancelled by the differential of one of these arrows. This gives a signed family on the square alone, an integral successor and its returning adjoint there, and hence an ordinary ARC counterexample over every field. With the initial layered presentation the signed diagram has 36 vertices. With a single middle vertex in each factor it has 25.

There is a point about the proof of finiteness. After inverting the links the new arrows can occur arbitrarily many times in a word, and some have positive degree. Counting these arrows lets us do the calculation of the adjoint with nonpositive coefficients anyway. It also explains why it is safe to restore the extra differential at the end.

## 1. A cochain complex between the two slices

Use the [commutator leaf](2026-12-12-111932-one-commutator-compares-the-lengths-over-every-field.md) A with the free relation letters, and the punctured square C of §3 of the [free presentation](2026-12-12-133009-a-finite-field-arc-construction-using-only-words-derivatives-and-finite-cones.md). We use the finite layered A before inversion. The initial and final root vertices are x,y, the root link path is t:x → y, and the root relation letter is η:x → y, of degree −1. Write p = (x,x), q = (y,y). The only omitted interchange letter in the square is θ = [η,η]. Its differential in the full square is a cycle

    w:p → q         of degree −2 in C.

On the length-i mark Pᵢ the two root lines are identified by t. Write Yᵢ for the restriction of Pᵢ ⊠ Pᵢ to C. The free diagonal calculation gives zero derived maps between different Yᵢ, and k in degrees 0,3 on each Yᵢ. The derivative of w on the symbol cochains detects the degree-three class, with values in the line of maps from p to q. Indeed the full product cochain matrix is the tensor of the two diagonal matrices. Passing to C quotients by the joint η slot in degree four. At inequality this slot maps isomorphically onto the full cohomology. At equality the only full cohomology is in degree zero, so the connecting map onto the slot is an isomorphism. Its formula is the derivative of w since θ acts by zero.

For a pair of finite C-inputs Y,Z let X be the horizontal restriction of Y at second coordinate x, and V the horizontal restriction of Z at second coordinate y. Use the following notation for tests on the leaf, placing a complex j degrees higher by ⟨j⟩.

    H = RHom_A(X,V),       Hᵛ = D RHom_A(V,X),
    L = Homₖ(X_x,V_y),     L′ = Homₖ(X_y,V_y),     L″ = Homₖ(X_y,V_x).

Here H and its reversed version use the finite vertex and letter diagonal, D is linear duality, and the complexes at the vertices use their usual differentials. Put a:H → L′ equal to final vertex evaluation and let b:L → H include the η slot, of degree two. Write aᵛ:L′ → Hᵛ and bᵛ:Hᵛ → L″ for the transposes for the reversed pair under the trace pairing. Thus ab = bᵛaᵛ = 0 strictly. Use the same [alternating complex](2026-12-12-114851-a-leaf-and-a-square-give-the-signed-orbit-on-42-vertices.md#alternating-the-two-tests) T as before,

    Hᵛ⟨3⟩ → H → Hᵛ⟨1⟩ → H⟨−2⟩ → Hᵛ⟨−1⟩ → L″⟨−2⟩,

with successive components v,u,v,u,bᵛ, where

    u = aᵛa,             v = b (h ↦ V(t) h X(t)) bᵛ.

Use the ordinary shift signs internally. The arrows have total degree one, their consecutive products vanish and aᵛ into the first term gives a chain map from L′⟨3⟩. Now use

    T₁ = cone[ L′⟨3⟩ → L⟨3⟩ ⊕ T ],        h ↦ (h X(t), −aᵛ h).           (1)

The summand L⟨3⟩ includes as a subcomplex. This is the reason for (1). Its two ends are exactly p and q. No backward link is needed.

On the marks, T → T₁ is an equivalence since X(t) is the identity. At inequality H has only degree two, detected by b, so v,v,bᵛ cancel the six terms in pairs. At equality H has only degree zero, detected by a. The two u arrows cancel four terms. Only degrees 3 and −2 remain, too far apart for a further differential. The inclusion of L⟨3⟩ detects the degree-three class, since (1) identifies it with the image of aᵛ on the first term.

## 2. One change to a differential

Take the finite free bimodule representing (1), with its input end at the initial slice and its output end at the final slice. Concretely each Hom on a pair of vertices gives a generator from the input vertex to the output vertex. Transpose the differential and reverse the shifts, with the Hom signs. For H use the leaf diagonal on these two slices. For Hᵛ take its perfect bimodule dual with sides exchanged before placing the two ends on the slices. These formulas follow on vertex pairs by graded trace and extend to the finite matrices by transposition. They give ordered free generators, by reversing the order for a dual or a transpose.

Adjoin those generators as arrows to C, with their linear differential, and make **one addition**. For the generator z representing L⟨3⟩, put

    |z| = −3,                 dz = d_linear z + w.                       (2)

Indeed no linear differential uses z, by the subcomplex inclusion in (1). Hence the differential squares to zero. All new arrows go strictly forward in the second coordinate. This gives a finite directed free dg diagram B. On each Yᵢ use zero on every new arrow. This is a module Uᵢ since w acts by zero.

In the diagonal cochains for B the new slots form T₁⟨1⟩, the shift being the symbol shift. In differentiating a linear term, variation of an old coefficient leaves a new arrow acting on a mark and thus contributes zero. The same is true of the new arrows in the boundary to vertex terms. Consequently the whole cochain complex is the fiber of

    RHom_C(Yᵢ,Yⱼ) → T₁(Yᵢ,Yⱼ),

given up to the orientation sign by the derivative of w into L⟨3⟩. It is an isomorphism on the cubic, by §§1–2. We have proved

    H* RHom_B(Uᵢ,Uⱼ) = 0 for i ≠ j,       k in degrees 0,−1 for i = j.    (3)

This computation uses just one diagonal resolution and no action on the Hom of a nonzero marked crossing.

## 3. The two substitutions

Use as S the extension of B by the link and gate inverses of the [bounded graph construction](2026-12-12-135210-the-bounded-path-construction-on-the-leaf-and-square-diagram.md#3-the-two-diagrams-for-arc), in every slice. Use as Q its extension also by the two deletion inverses in each slice. Every inversion is by the four free blocks y,h,κ,t of that construction. They involve only old letters. The common target R now has just the four vertex types of the folded punctured square, with the additional letters (1) between the two occurrences of the same horizontal slice at the folded root. Keep (1) even when the path t in it becomes the identity. Use as w in R the folded image of w in C.

There are dg maps

    S → add(R),                  Q → add(R)                             (4)

by folding, and by folding followed by insertion. Here and below a vertex can go to a sum of vertices, and a letter then goes to a matrix. On the old letters these are precisely the square components of [the common target calculation](2026-12-12-135210-the-bounded-path-construction-on-the-leaf-and-square-diagram.md#4-the-common-target). The folded w is fixed by insertion. Indeed the interchange choices for the links, g and η are made within that subpresentation, and the folded subpresentation uses just the root, g and η, on which insertion is the identity. No inversion or comparison involving a state is needed for w.

On the new letters use the transpose of a comparison of (1). We recall why this is a strict comparison where it matters. In H use restriction of cochains by the derivative of the substitution. In Hᵛ use the transpose of a filtered homotopy inverse for the reversed cochains. At the level of representing matrices the leaf diagonal comparison preserves the filtration by the final root vertex, all symbols except η together with the vertices, and the whole complex. On both extreme pieces it is the identity. In the leaf comparison before the deletion inverses, no substituted letter other than η uses η. The ordinary contraction on the middle quotient lifts by the [finite nilpotent sum](2026-12-12-132203-a-finite-adjoint-pair-from-a-substitution-and-its-ordinary-derivative.md#the-last-new-letter), and the two extreme identity disks extend it by triangular elimination. Thus the inverse can also be taken filtered with the same extreme components. This is the [filtered comparison for the alternating terms](2026-12-12-133009-a-finite-field-arc-construction-using-only-words-derivatives-and-finite-cones.md#4-one-crossing-and-its-substitution). After putting the two ends on their slices it commutes strictly with the root maps, since t folds to 1. Take identity on the additional root pairs of (1). This gives a comparison with identity on the inclusion of L⟨3⟩. Its transpose is linear in the new letters and commutes with (2). Use insertion before adding the deletion inverses, then extend on the inverse blocks. This proves (4).

The cycle marks of R with the new letters zero restrict to Uᵢ and Uᵢ₊₁ respectively. It remains to check the ambient graphs and the finite adjoint. Only here do we have to handle the positive degrees of the new letters.

## 4. Counting the added arrows

Give each of the new letters of (1) count one and every other letter count zero. Count occurrences additively on words. The differential preserves or lowers count, and (4) preserves it. In the associated graded the term w in (2) disappears. Regrade the associated graded by subtracting an even integer times the count, large enough that every new letter becomes strictly negative. This preserves all signs and gives nonpositive dg presentations. We use this regrading **only on the associated graded**.

Here are the checks in this grading.

* The ordinary categories and comparison on the old symbols are unchanged from the square calculation. In particular the maps are fully faithful on the indicated sums in H⁰. For the first map there is a preimage vertex for each folded type. For the second, remove the joint root from each of the single states, then the three available summands from the double state. Layer copies are identified by links.
* The ordinary symbol comparisons on the new symbols are the linear maps of (1), transposed and shifted. Every other term in differentiating one of these formulas has a coefficient containing a new letter, zero on ordinary coefficients in this grading. The comparison passes the [ordinary disk test](2026-12-12-140102-finite-path-lists-give-the-integral-adjunction-on-42-vertices.md#3-checking-the-ordinary-test-after-expanding-vertices) separately on this block. Indeed on the successive pieces of (1) it uses the leaf comparison, its inverse with sides exchanged and dualized, and identities on root cells. For the leaf the pivots are the link and definition differences, the one-sided inverse blocks and the [four root rows](2026-12-12-111932-one-commutator-compares-the-lengths-over-every-field.md#the-same-four-root-entries-split-the-relative-complex). Tensoring two leaf comparisons and removing the identity disk of θ gives the same test on the old square symbols. These operations use elementary changes and invertible changes on a single side. The extra attachments between pieces split by the contractions of their cones.

We explain in detail how this check gives the two finite graphs for the original grading. We use the [graph recipe](2026-12-12-135210-the-bounded-path-construction-on-the-leaf-and-square-diagram.md#1-the-graph-recipe), with both original finite diagrams equal to B. Count on a diagonal symbol is count of its letter, and all vertex terms and the generators of the lifts of vertices have count zero. Include both coefficient words in the total count of a monomial on a generator.

**Filtered contractions.** On each Hom complex the associated graded maps (4) have linearly contractible cones by the ordinary calculation and [the cylinder and splitting argument](2026-12-12-135210-the-bounded-path-construction-on-the-leaf-and-square-diagram.md#2-comparing-coefficient-rings-by-ordinary-calculations). Project each value of a contraction onto the count of its argument. The result is still a contraction, since the differential is homogeneous in count. Undo the regrading. This contraction h has degree −1 in the original grading as well. For the actual cone differential d the operator E = 1−dh−hd strictly lowers count. The sum

    h (1 + E + E² + ⋯)

therefore contracts it, by a finite formula on each input. In particular every step preserves the increasing filtration by total count. There is no completed path space.

**Filtered graphs.** Lift the second map in (4) through the first into f:Q → add(S) by the triples of the graph recipe. Use actual preimages for the four types in the first map. Projection to the prescribed component of a triple has kernel the fiber of the Hom comparison just contracted. The error in lifting a letter has count at most that of the letter, and the preceding contraction fills it with this bound. Thus f and the derivation homotopy respect the filtration. On the associated graded these give the corresponding lift and homotopy. In particular f itself has filtered Hom cone contractions by composition, or by the same count argument. Take the right Q-cell lifts Pₛ of the S vertices by cones of summand inclusions and the link equivalences. All these data use count zero. Extend their left action over S by the same triples argument. On matrices of cells the contractions exist by the cell filtration, whose attaching entries here have count zero.

Write D for the graph of f. The two S–Q cell complexes are

    X = D ⊗_B Δ_B ⊗_B Q,               Y = S ⊗_B Δ_B ⊗_B P,

where Δ is the vertex and letter diagonal. We need the comparison of these particular complexes to preserve the filtration. In the graph recipe the augmentation kernel of a free diagonal is contracted by moving a letter across the cut, which preserves total count. In passing from Δ_B to Δ_S or Δ_Q the extra inverse symbols have count zero and their contractions use only old letters. The common symbols cancel by identity disks. The two augmentations to D thus have filtered linear cone contractions by the same word and finite triangular formulas. The section onto D from the vertex terms of X preserves count. Lift the augmentation of Y through X on each generator, filling the error by the contraction of that kernel. This gives the filtered comparison α:Y → X. Its cone has a filtered linear contraction by the augmentations. On ordered cells the recursion h(c) = k(c−h(dc)) for a linear contraction k turns it into a filtered bimodule contraction. This proves that the inverse β:X → Y used for cutting can be taken filtered. Each of these choices induces the stated comparison or contraction on the associated graded. The two single tensor tests on X,Y follow from the vertex cuts exactly as in the graph recipe. Restriction by f of the S mark is equivalent to the Q mark by the derivation homotopy in the triples, so the tests apply to the desired pair.


**Two blocks in the matrix reduction.** Now filter cone(β) just by the counts of its generators, ignoring coefficients. This is a two-step filtration over the actual S–Q. A generator of count zero can use only such generators in its differential. Within either diagonal block every coefficient is in the subpresentations on the old letters. Thus each diagonal block is obtained by extending a finite cell complex over these nonpositive subpresentations. These are precisely the two diagonal blocks of the associated graded comparison when one discards all terms with new letters in their coefficients.

For clarity, the ordinary disk test applies to the two blocks **separately**. In the regraded comparison use the [based calculation of the two graphs](2026-12-12-140102-finite-path-lists-give-the-integral-adjunction-on-42-vertices.md#4-the-two-graphs-for-the-signed-diagram). Extension on the right by the opposite graph compares X to the S diagonal by the derivative of f, and Y by the equivalences of the right vertex lifts followed by the B diagonal comparison. Their composites agree up to homotopy by the augmentation. The cut homotopy, the triangular lift of the vertex equivalences on symbols and the derivative of the derivation homotopy preserve total count on this associated graded. One can also project any such homotopy to its count-preserving component. After ordinary reduction all coefficient words of positive count vanish. The comparison triangles, inverse homotopies and their cone splittings thus apply separately to each generator count. The only pieces needed are the two symbol comparisons checked above, and the one-sided vertex equivalences for the corresponding generators. Descent from expanded vertices uses the same summand formulas on either block. Undoing the regrading shifts each entire block by a constant, leaving its disk test unchanged.

Apply the [matrix of changes of lists](2026-12-12-140102-finite-path-lists-give-the-integral-adjunction-on-42-vertices.md#2-a-matrix-of-changes-of-path-lists) within each block over the old rings. This reduces the block to contractible disks with maps over a single factor, by actual shears and triangular isomorphisms after adding identity disks. Extend to S–Q. The remaining attachment of one block to the other is removed by one triangular shear, since the receiving block contracts. Explicitly, for an attaching entry c of degree one its Hom differential is zero, and a primitive is h c with h the receiving contraction. This removes c by changing the section. These operations supply the same sequence of changes as in that proof, now ordered first by the two blocks and then by descending generator degree inside a block. Only entries going from the second block to the first can involve positive degrees.

**Finite cuts.** The [path list and tensor calculation](2026-12-12-134719-finite-lists-of-paths-suffice-for-the-adjoint-on-the-original-diagram.md#1-a-finite-set-of-paths-for-a-single-test) is valid for the present letters. For termination under differential replacements and taking prefixes give every letter a positive weight strictly larger than the weights of its differential words, in attachment order. These operations then strictly decrease weight. The proof for completion of a terminal row of inverse letters uses just that finiteness for old words and induction on inverse stages. In the tensor calculation the filtration by prefix degree at a fixed number of last-stage letters is finite on every resulting list, and a prefix differential still raises degree. These are all the needed changes. Propagation of the lists uses the finite generator order just described. For an elementary shear within one degree put the receiving cell first in the simultaneous filtration of its cone. For the shear between blocks put the receiving block first. Thus on each quotient the cone still uses just an inclusion of lists at a single generator. Both cuts and the fiber matrix of the [integral adjunction](2026-12-12-140102-finite-path-lists-give-the-integral-adjunction-on-42-vertices.md#1-the-construction-with-a-matrix-hypothesis) now apply on B itself. This proves that the positive letters allowed by (2) do not require a new auxiliary factor.

## 5. A version with five vertices per leaf

The following optional change reduces the square to 25 vertices. It exchanges some vertices for relations. Keep the two vertices E₀,B₀ in the initial layer and E₂,B₂ in the last. Use one middle vertex V. Write i,j for types E,B and iᶜ for the other type. Use link matrices

    L:E₀ ⊕ B₀ → V,                    U:V → E₂ ⊕ B₂.

For each of the 22 letters a:i → j of the [quadratic presentation](2026-12-12-111932-one-commutator-compares-the-lengths-over-every-field.md#a-quadratic-presentation-and-the-route-to-ordinary-arc) take a₀:i₀ → V and a₁:V → j₂. Use degree −1 relation letters for

    U_j L_i = 0        (i ≠ j),
    U_(jᶜ) a₀ = 0,          a₁ L_(iᶜ) = 0,         U_j a₀ = a₁ L_i.

Keep the 21 padded equations, writing a product ba as b₁ a₀, an individual letter as U_j a₀ and the type-i identity as U_i L_i. In particular t = U_E L_E and dη = U_E g₀ − t. On the marks V is the sum of the two spaces, with L and U identities, and a₀,a₁ the column and row supported in the indicated components.

In the inverse presentations invert L,U by matrix blocks, then W,J,g on the first layer, reading a as the j component of L⁻¹ a₀. In Q also invert the two deletion tests as before. After L,U identify the layers, the off-diagonal equations make UL block diagonal with invertible diagonal blocks. The two vanishing equations on each letter force the column and row to be supported in exactly their stated components, and the last identifies the two surviving entries. This proves the ordinary folding. It applies to the common leaf as well as the full one.

Here is also the formal derivative check. At the folded entries eliminate the full middle basis change against δL by the identity. Eliminate the last vertex changes against the diagonal blocks of δU. The off-diagonal blocks now pivot on the off-diagonal relations. For each letter eliminate the two unwanted entries of its column and row on the vanishing relations. The remaining difference pivots against the last displayed equation. All pivots are identities up to sign. The remaining matrix is the original one for the padded equations after folding. The same elimination on the marks, with rectangular variations, gives the required leaf cochains and extreme slots. In the interchange construction the small subpresentation for w still suffices. On folding use the inclusion and projection of the E summand for the two root links, and the same summand for the padded g entries. In all mixed corrections for this subpresentation use the root part and zero on the inactive summands. Indeed for a mixed pair of these letters every nonzero matrix entry in either order uses the active summands. This gives the same choice of folded w fixed by insertion.

The extra middle vertex on folding has image the sum of two existing vertices. Use the link L to split it and identify the duplicate copies, in both directions of the square. The initial vertices remain preimages of all four folded types. In descending the disk test of §4 a left label mapping to a sum can first be changed over the left ring alone to the corresponding list of chosen preimages, at each fixed right label. Its invertible matrix is given by the link. This reduces exactly to the preimage and duplicate case of the disk test. The right summand formulas use the initial vertices and so are unchanged. These observations verify all hypotheses of §4 on the smaller square.

## 6. Output

The finite integral bimodule just constructed has tensor functor G with right adjoint F satisfying on every field fiber

    F Uᵢ ≃ Uᵢ₊₁,                  G F Uᵢ → Uᵢ invertible.

Indeed the two tensor tests give isomorphic objects for the return, and the counit splits by the triangle identity on the image of G. Finite total cohomology then makes it invertible. Contractions on a given word use only the finite sums described above. All paths, row operations and lists can be taken over the integers before reduction, and the single tests use the corresponding lists on every field. Directed vertex bar resolutions give finite free models for the adjoint and the starting mark. By (3) the [ordinary line](2026-12-12-113513-one-line-realizes-both-a-dg-algebra-and-its-successor.md) produces one integral ordinary algebra and module refuting ARC over every field. The 25 vertices count the directed dg diagram alone. The new presentation does not supply a small bound for the final algebra.
