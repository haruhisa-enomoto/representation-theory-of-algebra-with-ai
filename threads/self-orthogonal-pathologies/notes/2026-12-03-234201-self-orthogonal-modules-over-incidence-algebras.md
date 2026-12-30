# Infinite self-orthogonal families over incidence algebras

Date: 2026-12-03T23:42:01+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

**Theorem (SOP-010).** There is a finite connected poset W such that, over every field k of characteristic zero, its incidence algebra kW admits infinitely many pairwise nonisomorphic indecomposable finite right modules M₁, M₂, … with

    Extʳ_{kW}(Mᵢ,Mⱼ) = 0     for all i,j and all r > 0.

The additive closure is an infinite self-orthogonal subcategory. It is extension-closed because every short exact sequence with ends in it splits. The direct sum of any |W|+1 distinct members is a basic self-orthogonal module of finite projective dimension with more summands than kW has simple modules.

The starting algebra is the rational directed algebra with 280 simple modules. We first embed its perfect category into that of a finite poset. We then realize the resulting complexes as modules over the incidence algebra of a product poset. [Source family](../../boundedness-counterexample/CLAIMS.md#106-an-infinite-self-orthogonal-subcategory-over-one-algebra-of-finite-global-dimension)

## Rational chains of a diagram of subcomplexes

For a finite poset P, use the incidence basis `u_{pq}` for p ≤ q, with `u_{pq}u_{qr} = u_{pr}`. Thus right modules are covariant diagrams and left modules are contravariant diagrams. Write Fₚ for the left projective which is ℚ at t ≤ p, with identity maps there, and zero elsewhere. Maps out of Fₚ evaluate a left module at p. The normalized bar resolution of a diagram is indexed in degree m by strict chains of length m in P. It gives finite projective resolutions on either side.

Let L be a bounded homological complex of finite left ℚP-modules. We will construct a finite based simplicial complex K and subcomplexes Kₚ containing its basepoint b such that Kₜ ⊆ Kₚ for p ≤ t and, as a diagram of rational chain complexes,

    C_*(Kₚ,b;ℚ) ≃ L(p)[s],       (L[s])ⱼ = Lⱼ₋ₛ.

Here C_* denotes simplicial chains of the indicated pair, and ≃ denotes an isomorphism in the derived category of diagrams. Each simplex other than b has a label a ∈ P and belongs to Kₚ exactly when p ≤ a.

Choose a bounded projective complex for L and express its terms as sums of the Fₚ. Shift the complex so its nonzero terms lie in [d,D] with d ≥ 3 and D ≤ 2d−2. Denote this shift by s. For the zero complex take just the basepoint. We construct a model for the truncation in degrees at most m, starting with a point and adding generators in increasing degree.

At degree m a generator Fₚ specifies an attaching morphism from Fₚ in degree m−1 to the preceding truncation. It sends the generator to its differential. In the derived category that morphism is precisely a class in the degree-(m−1) homology at p, since Fₚ is projective and represents evaluation there. The cone of the sum of these morphisms is the next truncation.

Every space Kₚ built before this step is (d−1)-connected. For such a finite based complex the rational Hurewicz map πⱼ(Kₚ) ⊗ ℚ → Hⱼ(Kₚ;ℚ) is an isomorphism for 2 ≤ j ≤ 2d−2. Indeed, Freudenthal identifies homotopy in this range with stable homotopy. Serre's finiteness theorem for the higher homotopy groups of odd spheres gives zero rational stable stems in positive degrees. The stable Hurewicz map is therefore a rational isomorphism on spheres, and then on finite based complexes by the cellular cofibration sequences. [Hatcher, *Algebraic Topology*, Corollary 4.24](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) · [Serre, *Homologie singulière des espaces fibrés. Applications*, Chapter V, Proposition 3, p. 494](https://doi.org/10.2307/1969485)

Transport each attaching class through the isomorphism already constructed at p. Some positive integral multiple is the Hurewicz image of a based map Sᵐ⁻¹ → Kₚ. Attach an m-cell by that map at every t ≤ p, using the inclusions Kₚ ⊆ Kₜ, and give the new part label p. This is one attachment in the common space K. Different summands give separate attachments. Each evaluation remains (d−1)-connected since every attachment has dimension at least d. The relative chains of the new space modulo its old part represent the sum of the corresponding Fₚ in degree m. Their connecting morphisms are the spherical classes just chosen, by evaluation at each generator. These multiples precompose the algebraic attaching morphism by a diagonal automorphism of its domain over ℚ. Its cone therefore gives the required truncation in the derived category of diagrams. Induction gives the asserted derived isomorphism.

Here is a finite simplicial model for each attachment. Approximate the sphere map simplicially. Take the order complex of the disjoint union of the face posets of source and target, ordering a source face below a target face when its image is contained in that face. This cylinder contains both subdivisions. The retraction to the target sends each source face to its image. Every face lies below its retracted image, giving a homotopy to the identity relative to the target. Thus coning off the subdivided source gives the homotopy cofiber of the sphere map relative to Kₚ. Glue the piece along the subdivided Kₚ and subdivide the rest of the old diagram compatibly. Every new simplex outside the old target belongs precisely at t ≤ p. Subdivision preserves this property for old simplices by taking the label of the simplex containing the new relative interior. Thus the finite triangulation has the claimed labels. The label of a face is at least the label of its coface if we assign b a new greatest label.

## Adding one projective with prescribed morphisms

Write per A for the homotopy category of bounded complexes of finite projective right A-modules and use the cohomological shift X[h]ⁱ = Xⁱ⁺ʰ. Put A = ℚP and fix Y in per A. There is a finite poset H, a fully faithful exact functor i from per A to per ℚH, and a shift V of a simple projective of ℚH such that, naturally in X,

    RHom_H(iX,V) ≃ RHom_A(X,Y),       RHom_H(V,iX) = 0.

Here and below the subscript H on a Hom complex denotes the incidence algebra of H.

Form the left homological complex Lⱼ = Hom_ℚ(Yʲ,ℚ), with differential the transpose of the differential into Yʲ. Take K, its labels, and s from the preceding construction. Let Q be the opposite face poset of the nonempty simplices of K. Adjoin a greatest element ⊤ to P to form P⁺. The labels give an order-preserving map g from Q to P⁺, with g(b) = ⊤. Form D by taking Q and P⁺ disjoint and adjoining q ≤ t exactly when g(q) ≤ t for q ∈ Q and t ∈ P⁺. Finally adjoin a maximal vertex v above every q ∈ Q and incomparable to P⁺. This defines H. It is connected since ⊤ lies above Q and P, and b lies below v.

On covariant diagrams, first extend by zero from P to P⁺. Pull back to D by the retraction r which sends q to g(q) and fixes P⁺. Then extend by zero to H at v. Each functor is an exact fully faithful right adjoint to restriction. For the middle step, the elements of P⁺ above q have least element g(q), so right Kan extension is exactly evaluation there. In the other two steps the new maximal vertex has no arrow to the old poset, giving zero for right Kan extension. The restrictions are exact, so these adjunctions hold on derived categories and their counits are isomorphisms. This proves full faithfulness for the composite i. Its objects vanish at v. The simple Sᵥ is projective and represents evaluation at v, so RHom_H(Sᵥ,iX) vanishes.

To compute the opposite direction, use the normalized bar resolution. For a diagram Z its term in degree h is the sum over chains z₀ < ··· < zₕ of Z(z₀) tensored with the right projective at zₕ. Applying Hom into Sᵥ selects chains ending at v. In positive degree all preceding vertices are in Q. For Z = iX the degree-zero term after applying Hom is zero as well. For a stalk module X the resulting cochain complex in degree h ≥ 1 is the linear dual of the degree-(h−1) chain group of the order complex of Q with coefficient X extended to P⁺ and pulled back by g. The coefficient sits at the first vertex. The first face uses its structure map, and the face dropping v vanishes.

Evaluate this formula on the right projective Eₚ = eₚA. Define Qᵖ = {q ∈ Q | p ≤ g(q)}. It is an upset and is the opposite face poset of Kₚ. The coefficient is ℚ on Qᵖ except at b, where it vanishes. A chain starting in Qᵖ stays there, and b is maximal in Q. The bar chains are thus exactly the relative chains C_*(|Qᵖ|,b;ℚ). For p ≤ t the map Eₜ → Eₚ induces the inclusion of chains for Qᵗ into those for Qᵖ before dualizing. These identifications respect all compositions. Barycentric subdivision identifies the relative complexes naturally, up to quasi-isomorphism, with C_*(Kₚ,b;ℚ).

Consequently the cochain diagram p ↦ RHom_H(iEₚ,Sᵥ) is the dual of the relative chain diagram with the additional bar degree. In cochain degree h it uses chains in degree h−1. Those chains realize L[s], so shifting the target by s+1 yields the cochain diagram p ↦ Y(p). This is a quasi-isomorphism in the derived category of right A-modules and is compatible with every map between the Eₚ. For a bounded complex X of projectives, totalize the functorial bar resolutions of the terms of iX. Applying Hom into Sᵥ now uses precisely the values of this cochain diagram and its maps on the projective terms of X. Replacing the diagram by its quasi-isomorphic model commutes with this finite totalization, giving the natural formula with V = Sᵥ[s+1]. In particular the formula identifies the action by precomposition as well as the graded Hom spaces.

## Directed rational algebras in finite posets

Let R be a nonzero finite-dimensional split basic ℚ-algebra whose quiver is acyclic. Order its primitive idempotents so that eᵢReⱼ = 0 for i > j. Each eᵢReᵢ is ℚ and the radical strictly raises vertices. Successive minimal syzygies raise the least possible vertex, giving finite global dimension, also after extension to any characteristic-zero field.

We construct a bounded projective complex T over the incidence algebra of a connected finite poset P such that End(T) ≅ R and Hom(T,T[h]) = 0 for h ≠ 0, with morphisms in the homotopy category. Such a T gives a fully faithful exact functor Φ from per R to per ℚP, with essential image thick(T). Indeed the differential graded endomorphism algebra of T is quasi-isomorphic to its cohomology algebra R through its nonpositive truncation (cycles in degree zero). The functor taking the free rank-one dg module to T identifies its perfect category with thick(T), first on the generator and then on sums, shifts, cones and direct summands.

Start with the one-element poset for one vertex. For the induction remove a source with idempotent e, put f = 1−e and R′ = fRf. The cross terms are fRe = 0 and U = eRf, a finite right R′-module. The latter is perfect since R′ is directed. By induction choose Φ′ for R′. Apply the preceding construction to Y = Φ′(U). In per ℚH take the direct sum of iΦ′(R′) and V. In the direction from the old regular module to V its Hom groups are those from R′ to U, concentrated in degree zero. The opposite direction vanishes in all degrees, and V has endomorphism algebra ℚ and zero Hom to its own nonzero shifts. Hence the sum has no self-Hom in any nonzero degree. Ordering V first, the endomorphism algebra has diagonal ℚ and R′ and upper-right block U. Precomposing a map R′ → U with left multiplication by r sends its value u at 1 to ur. Naturality gives exactly this right R′-action in the endomorphism algebra. This is precisely R, completing the induction.

The same poset and the scalar extension Tₖ give a fully faithful functor Φₖ from per (R ⊗ℚ k) to per kP for every field k of characteristic zero. The endomorphism complex commutes with extension of scalars term by term since T is bounded and finite projective. There is also a uniform interval of projective degrees for the images of *all* finite modules over all these fields. Choose [a,b] containing projective models for the images of the finitely many indecomposable rational projectives, and use their scalar extensions. If g bounds the global dimension of the source, a resolution in [−g,0] and its successive mapping cones give models in [a−g,b]. One may use the number of source vertices minus one for g in every field.

## From projective complexes to modules over a poset

Let P be any finite poset and k any field. After a common shift suppose the projective complexes under consideration have representatives in [0,N], with N ≥ 1. Replace each by a minimal representative by splitting off contractible summands. This only removes terms. Write D_N for the path algebra of 0 → 1 → ⋯ → N modulo all paths of length two. A finite right module over kP ⊗ D_N is precisely a cochain complex of right kP-modules in those degrees. For such complexes X,Y, if X is termwise projective, then

    Extʳ_{kP ⊗ D_N}(X,Y) ≅ Hom_{Kᵇ(mod kP)}(X,Y[r])     (r ≥ 1).

In degree one, every extension splits termwise, so its off-diagonal differential gives a chain map X → Y[1] modulo homotopy. The projective presentation by two-term identity complexes and the projective at the last level has kernel X[−1] truncated above degree N. Iterating gives the displayed comparison in all positive degrees. This is Chang and Tang's Ext comparison, applied to the opposite algebra to use right modules. [Chang–Tang, *Tilting Completion and Full-Rank Self-Orthogonal Modules*, arXiv:2608.20722v2, `Tilting-completion-self-orthogonal.tex`, lines 369–429 and 509–570](https://arxiv.org/abs/2608.20722v2)

An indecomposable nonzero object represented by a minimal complex stays indecomposable as a module in this description. A direct summand as a module is a summand complex and is itself minimal. If it vanishes in the homotopy category it is contractible, forcing its identity to vanish modulo the radical in every term. All its terms are then zero. A module isomorphism gives a chain isomorphism, so distinct homotopy classes of objects also stay distinct.

It remains to realize this line algebra within the module category of an incidence algebra, preserving Ext. Define J to have one element xᵢ at every level i = 0,…,N and a second element bᵢ at every intermediate level 1 ≤ i ≤ N−1. Order elements strictly by level, with distinct elements on the same level incomparable. In B = kJ let I be the ideal generated by the e_{bᵢ}. In B/I the intervals from xᵢ to xᵢ₊₁ survive and every longer interval factors through a deleted vertex. Hence B/I ≅ D_N.

As a right B-module I is projective. For a deleted vertex bᵢ its row e_{bᵢ}I is e_{bᵢ}B. For a retained vertex xᵢ with i ≤ N−2, the nonzero entries of its row in I have targets bᵢ₊₁ and every vertex at level ≥ i+2. Left multiplication by u_{xᵢ,bᵢ₊₁} identifies e_{bᵢ₊₁}B with that row. The remaining rows vanish. Thus B/I has a right projective resolution of length at most one, and Tor₁ᴮ(B/I,B/I) = I/I² = 0 by idempotence. Tensoring this resolution over k with kP gives the same Tor vanishing for the quotient

    k(P × J) = kP ⊗ B  →  kP ⊗ D_N.

Write C for the quotient and B′ = k(P × J). Multiplication identifies C ⊗ᴸ_{B′} C with C by the Tor calculation. For any right C-complex Z, associativity identifies the counit (Res Z) ⊗ᴸ_{B′} C → Z with this isomorphism tensored over C by Z. Restriction is therefore fully faithful on derived categories. Ordinary restriction is fully faithful as well, since the algebra map is surjective. It preserves indecomposability, distinctness and all positive Ext between the modules just constructed.

## The infinite family

Take R to be the 35-level interval algebra of the rational example. Its diagonal at each level is split semisimple and its radical strictly raises levels, so it satisfies the hypotheses of the embedding. Over each characteristic-zero field, R ⊗ℚ k has an infinite family of pairwise nonisomorphic indecomposable modules with all positive Ext zero in both orders. The rational grading and the interval family

Full faithfulness carries these to indecomposable perfect complexes with the same vanishings. The uniform interval above fixes a single N for the entire family and for all the fields. Passing to minimal complexes in that interval, and then restricting along the quotient, gives the modules Mᵢ over W = P × J. Both factors are connected, so W is connected. The vertex simples give exactly |W| isomorphism classes of simple modules over kW. The finite bar resolutions show that all the Mᵢ have finite projective dimension. This proves both failures asserted in SOP-010.

## Canonical implications

SOP-010 has a negative answer to both assertions. The incidence algebra of one fixed finite poset admits self-orthogonal modules with arbitrarily many pairwise nonisomorphic summands, and the summands may all be drawn from one infinite self-orthogonal subcategory over each characteristic-zero field.
