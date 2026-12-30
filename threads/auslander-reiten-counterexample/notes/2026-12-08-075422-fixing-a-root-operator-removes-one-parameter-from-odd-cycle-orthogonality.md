# Fixing a root operator removes one parameter from odd-cycle orthogonality

Date: 2026-12-08T07:54:22+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent, without independent or owner review.

Over any field the odd-cycle construction admits a comparison algebra with just one auxiliary polynomial variable. Its marked endomorphism algebra is the cochain algebra of the two-dimensional torus. The full algebra still uses two auxiliary scalars to recover predecessors. Only one of them occurs on the common faces of the square. This gives an ordinary one-dimensional simple Auslander–Reiten counterexample by the [two-vertex construction](2026-12-08-072625-turning-positive-self-extensions-into-negative-self-maps-with-two-vertices.md). Before the finite-window stabilization, the totally orthogonal objects in that construction now have just nine nonidentity basis classes in their endomorphisms.

## Fixing a scalar value

Here is the general calculation. Let the distinguished vertex of a proper ordinary dg module have dimension one. Adjoining a free degree −1 loop whose differential is a given degree-zero root operator minus its value on the module adds one root relation row in degree two to its deformation cochain. For several such absolute attachments on old paths, the map from the old first self-extensions to the new rows is their simultaneous derivative. If the old self-extensions vanish above degree one, the new first and second self-extensions are its kernel and cokernel. This follows from the triangle for relative noncommutative differentials. Each relation generator gives a free root bimodule on that generator and the boundary is the derivative of its differential. Degree zero is unchanged.

In particular one can use a root operator which already detects the unique first self-extension to impose a prescribed scalar value and obtain an exceptional lift. Suppose a remaining term of a functor comparison on ordinary pairs has differential

    b ↦ b K_X − h_Y b.

On pairs satisfying K_X=λ·1 this differential is multiplication on the left by λ·1−h_Y. Inverting this one root map makes the comparison term acyclic on arbitrary pairs of such modules. No balancing over a polynomial scalar is required in this mapping test. A scalar used internally to recover a predecessor can consequently be omitted from the common comparison algebra when the individual full-coordinate actions still recover that predecessor. We verify this distinction for the square below.

## The two presentations

Use the [odd-cycle algebra](2026-12-08-054344-inserting-two-positions-on-orthogonal-marked-odd-cycles.md) R₀ and the [root operators and recovery formulas](2026-12-08-064519-a-shrinking-equivalence-after-imposing-two-nilpotent-root-relations.md). Write P for the root idempotent and Mₙ for the mark with 2n+1 positions, starting at n=1. On Mₙ the root is scalar. Distinct marks have zero derived Hom. At equality the only positive class is in degree one. It has a representative varying c by −1, varying the cyclic step and the doubling matrix, and keeping the two auxiliary generators z,w and their return states zero.

The preserved operator K₊ has the following expression, in the notation of the second reference:

    K₊ = P − c + k⁺ + mD⁻¹A⁺.

The paths k⁺, m and A⁺ are independent of the free generator c. On the displayed first-order representative they stay zero, so the derivative of K₊ is +1. Let G be the derived quotient of R₀ imposing K₊=P. Equivalently, substitute c=k⁺+mD⁻¹A⁺ in the full matrix relation. The free change of variable c↦c−k⁺−mD⁻¹A⁺ followed by contraction of this variable with its relation cell gives the equivalence. The scalar calculation proves that every G-mark is exceptional, in characteristic two as well. Insertion F preserves the new relation. In the model retaining its cell the lift has coefficient one on that cell, using the homotopy for preservation of K₊ by the raw substitution.

Let u and t be polynomial scalars of degree zero. Before the common inversions the presentations are

    R = R₀ ⊗ k[t],
    G₁ = (G ⊗ k[u])⟨a⟩,       da=h₊−uP,
    S = (G₁ ⊗ k[t])⟨b⟩,       db=h₋−tP.

The two attachments are absolute root loops of degree −1. In particular the second scalar t first commutes with the whole preceding dg algebra, including a. There is a map R→S with the indicated value of t. In both charts invert P−h₊ and K₋+tP on the root. Both act as the identity on the marks, where u=t=0. The same preservation of root paths as in the [successive-parameter construction](2026-12-08-071020-successive-root-relations-and-the-image-of-odd-cycle-insertion-on-punctured-products.md) extends F on both charts compatibly. Each polynomial extension on the full side adds a degree-one self-extension to an exceptional mark. The derivative of its own following relation on that extension is −1, so the mark is again exceptional after each pair. On the common side the Künneth formula gives the exterior algebra on two degree-one generators at equality and zero derived Hom at unequal marks.

## The square and its adjoint

Let U=S⊗S and let C be the derived pushout of S⊗R and R⊗S along R⊗R, over the common product vertices. Then in both D(C) and D(U) simultaneous insertion is an equivalence onto the full subcategory obtained by additionally inverting, in each coordinate at each other vertex, the operators

    B₊−h₊,                  B₋+tP.                              (1)

In checking this assertion one must account for the extra degree-zero scalar u on S. An ordinary C-module consists of the two face actions agreeing on R⊗R. Indeed H⁰ of the connective pushout on fixed vertices is the ordinary pushout of H⁰. Each coordinate has a full S action on every slice in the other vertex. In that action K₊=P, h₊=uP, h₋=tP, and both u and t commute with the old paths. These equalities hold on the corresponding raw restrictions. The argument uses exactly the commutations present on each face. In particular, no commutation between the two hidden u actions on different faces has to be supplied.

For ordinary X,Y restricted from C or U, the comparison on an R-coordinate is the one-variable t Koszul cochain of the raw comparison. The two residual rows from the cited insertion calculation are, up to signs,

    a ↦ K₋,Y a + a h₋,X,         b ↦ b K₊,X − h₊,Y b.

The second is the invertible left action of P−h₊,Y, already before the Koszul cochain. In the first, h₋,X=t_X on its root. On the Koszul cochain right multiplication by t_X is homotopic to left multiplication by t_Y by exterior contraction. Thus this row is homotopic to the invertible left action of K₋,Y+t_Y P. Both comparisons commute with the other coordinate acting on that face. On an S-coordinate the additional absolute relation rows compare by the identity on their relative root cells. Strip off the last row, then the preceding row under its later polynomial Koszul functor, and the K₊ relation row under both. The comparison reduces to the raw one balanced over both u and t. The same two calculations give acyclicity there. These arguments use the raw Jacobian comparison on arbitrary ordinary modules. The attachment calculation uses natural triangles, so homotopy preservation of the prescribed degree-zero path by F suffices.

Apply the comparison to one coordinate at a time. The other algebra on a face acts by commuting morphisms, and taking its derived invariants preserves the equivalence. Taking the mapping pullback over the three faces gives full faithfulness on ordinary C-modules. The full product has the same conclusion by its two coordinate comparisons. The substitutions are t-exact, preserve products and coproducts, and act by finite direct sums at the vertices. The bounded-truncation and sequential-limit argument in the cited successive-parameter proof therefore gives full faithfulness on unbounded modules as well.

For recovery write r=PTP and s=PT⁻¹P, with T the cyclic step. The nonlinear equations are rB₊=h₊r and B₋s=−s h₋. On each full-coordinate slice, u commutes with r and t commutes with s. Thus r(B₊−h₊)=0 and (B₋+tP)s=0. Inverting (1) forces r=s=0. The ordinary reconstruction now splits off the two positions adjacent to the root. Its summands, cyclic and doubling operators and return states are recovered by the same old paths on every face. On a face carrying u, that action restricts to the recovered summands since it commutes with those paths. The same holds for t and all the other coordinate actions available on that face. Consequently the two predecessors agree on their common R⊗R restriction and define a C-module. With both full actions commuting the same reasoning gives the U-module predecessor. The recovered K₊ is P by invariance, both scalar equations hold, and the old inversions follow since on an inserted object (1) becomes P−h₊, K₋+tP. Conversely every inserted object satisfies (1). This proves ordinary recovery. Bounded truncations and then sequential limits and colimits give all local complexes. The cones of (1) are compact, so these image localizations have compactly generated kernels.

The map C→U preserves (1), and restriction commutes with both insertion equivalences and their inverses. The presentations have common finite directed windows by the [relative finite-cell product construction](2026-12-08-071020-finite-directed-windows-for-products-and-punctured-cubes-of-presentations.md). To see that its relative hypothesis applies here, retain the cell for K₊=P and use the finite product models for the polynomial variables. Over the original R₀⊗k[t] subpresentation first add the missing u arrows, the requisite commutation cells and the K₊ relation with its commutations with the subsequent variables, respecting the construction order of S. Equivalently use a finite mapping cylinder for R→S. The relative filtration allows degree-zero as well as negative new arrows. The same common inversions can then be applied to each face. The finite-window graph and adjunction lift used for the two-vertex theorem applies to these two equivalences.

## The endomorphisms and the ordinary example

Let Nₙ be the restriction to C of the exterior square of the exceptional S-mark. The full lift is exceptional. Each proper face has an R-coordinate, so RHom_C(Nᵢ,Nⱼ)=0 for i≠j. Write H=Λ(k²), I=H in strictly positive degrees. At equal marks the square computes the homotopy pullback of H→H⊗H←H, with the unit inserted in the missing factor. More precisely the scalar unit is an equivalence on the full single-coordinate mark and the single-coordinate raw dg endomorphisms are equivalent as associative dg algebras to C*(T²;k). This follows from the two-term polynomial resolution and the scalar-circle calculation in the two-vertex theorem. Consequently the boundary algebra is C*(T²*T²;k), with T²=S¹×S¹. Equivalently its reduced graded space is (I⊗I)[−1]. Since I has dimensions 2 and 1 in degrees 1 and 2, the three reduced dimensions are 4,4,1 in degrees 3,4,5.

Applying the two-vertex theorem gives a pairwise totally orthogonal orbit with formal square-zero endomorphism algebra having dimensions 1,4,4,1 in degrees 0,−1,−2,−3. The last three dimensions are for the intrinsic glued category. The finite adjunction lift may add strictly negative classes and preserves the scalar degree-zero endomorphisms. The [square-zero extension and ordinary scalar realization](2026-12-08-071020-a-one-dimensional-auslander-reiten-counterexample-over-every-finite-field.md) now give, over each field k, an ordinary finite-dimensional algebra A and a one-dimensional simple M of infinite projective dimension with Extⁱ_A(M,M⊕A)=0 for every i>0.

The elementary calculation also locates the issue with simply fixing both coefficients. After imposing K₊=P the mark is exceptional. Directly imposing h₋=0 by one more absolute relation adds an uncancelled scalar in degree two.

## Power substitutions and a single degree-three class

There is a family of comparisons retaining the full adjunction at each finite stage. For an integer m≥1 take Rₘ=R₀⊗k[vₘ] with map to the same full presentation given by vₘ↦tᵐ. In the common and full charts invert P−h₊ and

    K₋ᵐ − (−1)ᵐ vₘ P.

All marks are local. The second additional image inversion in (1) becomes B₋ᵐ−(−1)ᵐvₘP. To prove the mapping comparison, on the negative row let A be left multiplication by K₋,Y and D be right multiplication by −t_X. They commute. The differential is A−D. Its product with the sum of A^(m−1−j)D^j over 0≤j<m, in either order, is Aᵐ−Dᵐ. On the vₘ Koszul cochain this last map is homotopic to the invertible left multiplication by K₋,Yᵐ−(−1)ᵐvₘ,Y. Thus A−D is an isomorphism in the homotopy category. On a full coordinate use the t Koszul contraction, or the same polynomial identity balanced over t. For recovery, B₋s=−s h₋ gives B₋ᵐs=(−1)ᵐs h₋ᵐ=(−1)ᵐvₘ s. The new image inversion again gives s=0. The full-coordinate action supplies the ordinary t action wherever the predecessor must recover it. All other parts of the square and finite adjunction proof apply verbatim. In particular there is no restriction on m relative to the characteristic.

For d≥2 the maps Rₘd→Rₘ, vₘd↦vₘᵈ, and the identity on the full presentation give a map of the two squares. To work with the insertion equivalences on both, use the stronger md-th source and image inversions on the m side as well. Each implies its m-th inversion by the same difference-of-powers factorization for the commuting root operators (the scalar vₘ commutes with the relevant matrix). These common additional inversions are localizations at finitely many compact cones and are identities on the marks. The recovery above works with the stronger inversion on both sides. Alternatively the marked endomorphism calculation can be performed before all inversions and then restricted to these local modules.

Restriction on each single-coordinate self-cohomology carries the original circle generator to itself. It kills the clock generator, because the clock module at zero varied by a dual number ε has (ε)ᵈ=0. The product generator is killed as well, by multiplicativity. At equal marks over the boundary squares the resulting map thus has image k in degree zero and k in degree three, with zero product on its reduced line. Indeed on the positive summands it is the tensor square of the map on the two augmentation ideals, shifted by one. Only the tensor of the two original circle classes survives. This proves

    image[ Ext* over the m-th boundary → Ext* over the md-th boundary ]
        ≅ H*(S³;k)

as graded algebras. Already m=1 and d=2 suffice, over every field.

One can also take the filtered homotopy colimit of the marked endomorphism algebras for m=1,2,4,…, using the unlocalized square diagrams for the compatible restriction maps. Localizing at paths which are invertible on the marks computes the same marked endomorphisms. Filtered colimits of dg algebras over a field compute filtered homotopy colimits up to quasi-isomorphism and cohomology commutes with them. The surviving unit and degree-three line consequently give all its cohomology. In a strictly unital minimal associative model every higher product on positive inputs has output degree at least six. Thus this colimit algebra is equivalent as an associative derived algebra to C*(S³;k). The finite-stage image above is a statement about graded cohomology. The colimit supplies a dg algebra, but the finite-window realization of ARC in this note uses a finite torus square. A realization of the sphere itself furnishing that finite adjunction is still open.

The preceding ARC deduction uses the raw Ext, insertion and recovery calculations with their constructing-agent provenance. The [partial independent audit](2026-12-08-074530-independent-audit-of-the-finite-field-arc-counterexample.md) confirmed the orbit-to-ordinary reduction and left four supporting steps unconfirmed. A [supplement](2026-12-08-075434-marked-pair-proofs-and-missing-ingredients-for-the-every-field-arc-audit.md) gives a further marked-pair proof and identifies the remaining review work.
