# Ordinary periodic quotients for Hochschild classes of every degree at least three

Date: 2026-12-14T00:21:49+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check. No computation.

We extend the [ordinary cubic construction](2026-12-13-230032-inserting-a-relation-in-an-ordinary-resolution-gives-the-path-fibration.md) to every degree. This gives a direct ordinary alternative to the [higher transgression and shortening argument](2026-12-06-185116-bivariant-homological-calculus-higher-path-fibrations-and-toy-model-derivations.md). The algebra is built from a directed algebra and a two-sided projective resolution calculation. The rise in the degree comes from the length of that resolution. All modules are finite-dimensional over a field k and right modules unless indicated. Use cohomological shifts and write Cᵢ=C⁻ⁱ for chain complexes.

## Result

Let T be any finite-dimensional k-algebra, d≥3 and η∈HHᵈ(T,T). Write t=d−1. There is a finite-dimensional ordinary algebra L with quotient T satisfying the following.

1. The right L-module T has a projective resolution periodic of period t, starting at degree zero. We make no minimality assertion. As bimodules, Tor⁽ᴸ⁾ₙ(T,T)=T for n a nonnegative multiple of t and zero otherwise. For every nonzero inflated X the projective dimension over L is infinite.
2. In the two-layer truncations of C=T⊗ᴸ_L T the d-extension from H₍ᵣ₋₁₎ₜ to Hᵣₜ is

       aᵣ η,         aᵣ = ∑_{i=0}^{r−1} (−1)^{it},           r≥1.

   Thus aᵣ=r for d odd. For d even it is 1 for odd r and 0 for even r. For odd d in characteristic zero there is a triangle C[t]→C→T→C[d] of bimodules.
3. For inflated right modules X,Y with Ext*_T(X,Y) supported in degrees 0,d, the only possible positive groups over L occur in degrees rt,rt+1 for r≥1, with exact sequences

       0→Ext^{rt}_L(X,Y)→Hom_T(X,Y) ─aᵣ(−)η_X→ Extᵈ_T(X,Y)
          →Ext^{rt+1}_L(X,Y)→0,             η_X=X⊗ᴸ_Tη.

   In odd degree and characteristic zero, positive Ext over L vanishes precisely when that support condition holds and composition with η_X is bijective. In particular an ordinary d-sphere with nonzero value of η loses all positive self-extensions exactly for odd d in characteristic zero.
4. For n≥1 there are left L-module isomorphisms

       Extⁿ_L(X,L) ≅ Ext^{n+d−2}_T(X,T),

   with inflated left action. For X*=RHom_T(X,T), I_T(X,Y)=Y⊗ᴸ_T X* and similarly over L,

       I_L(X,Y) ≃ (Y⊗ᴸ_L T)⊗ᴸ_T X* [d−2].

   If X* is bounded, a highest nonzero cohomology group of I_T survives as the highest one of I_L, shifted down d−2 degrees. Acyclicity is equivalent on the two sides.

In particular, in odd degree and characteristic zero suppose X has ordinary self-Ext k in degrees 0,d and zero elsewhere, with η_X nonzero, and height h=sup H•X* finite or −∞. Then the indices j for which Ωʲ_L X violates ARC are **all** j≥max(0,h−d+2) if H^{≥d}I_T(X,X)=0, and none otherwise. Indeed the dual shift gives the exact threshold for the regular condition. At or beyond it positive self-Ext equals positive singular Hom by the finite-support triangle and syzygy invariance. Since the inflated module is self-orthogonal, the latter vanishing is precisely H^{≥2}I_L=0. When h≤d the remaining test is just X⊗_T Extᵈ_T(X,T)=0 and the second syzygy suffices.

For d=3 the assertions are given by the cubic construction linked above, using B=k, F=T and G=DT. We give the proof for m=d−3≥1 and indicate where the cubic case fits.

## A directed algebra that places the regular dual in degree m

We first construct an auxiliary algebra B, with a (T,B)-bimodule F such that

* B has finitely many vertices with levels 0 through m, copies of k on the diagonal and all off-diagonal blocks directed strictly up in level.
* Each F-component on the left over T is free. The map T→End_B(F) is an isomorphism and Extʲ_B(F,F)=0 for 0<j<m.
* Extʲ_B(F,B)=0 for j≠m.

This construction uses only triangular algebras. The last condition is the reason for the extra vertices.

**The initial line.** Take A=T×k and give T the right A-action by projection. For dim T>1 one can instead take A=T. Use one vertex at each level. For each i<j the block from i to j is A, with compositions given by multiplication in A. Put T at each vertex of F, using right multiplication by the projected element on each block.

Let H₀=T and Hᵢ₊₁=ker(Hᵢ⊗ₖA→Hᵢ), using the action map. These are projective right A-modules by induction since T_A is projective. A right projective resolution of F over this line algebra has terms

    Pᵢ=Hᵢ⊗ₖ eᵢB,       0≤i≤m.

The differential uses Hᵢ⊂Hᵢ₋₁⊗A in the block from i−1 to i. At vertex j the complex is the successive splicing of the defining short exact sequences, starting with Hⱼ. This proves exactness. Applying Hom_B(−,F) gives Hom_k(Hᵢ,T)=Hom_A(Hᵢ⊗A,T) with maps given by restriction to the kernels and then extension by the action. The split short exact sequences over A give the asserted vanishing for self-Ext and identify degree zero with End_A(T)=T by left multiplication.

There is no nonzero map from F to B. A map to eᵢB for i>0 vanishes since F is generated at level zero. A map to e₀B is determined by h:T→k. At the next vertex the arrow 1 of A forces x↦h(x)1_A, so compatibility with a∈A requires h(xa)1_A=h(x)a. This forces h=0 by taking a nonscalar. Thus the regular dual already vanishes below degree 1.

**Raising the first possible degree.** Suppose it vanishes below g, where 1≤g<m. Assume the projectives at step i of a resolution are generated at vertices of level i. Let D₀ be the quotient supported on levels ≤g and put U=D(D₀) with its left B-action, where D stands for k-duality. Add a new sink of level g+1 by

    B' = [ B  U ],          F'=(F,0).
         [ 0  k ]

The cochain complexes Hom_B(P,B) and Hom_B(P,D₀) agree up to and including their terms in degree g, with the latter zero in higher degrees. Hence RHom_B(F,D₀) is concentrated in degree g and the projection on regular targets is injective on degree-g cohomology. Equivalently F⊗ᴸ_B U is concentrated in homological degree g.

The [two-corner resolution](2026-12-13-230542-the-cone-of-the-structure-map-tests-bounded-duals-in-a-triangular-algebra.md) of F' can be made using the induced P and, at the new sink, the vector space complex P⊗_B U shifted by 1, mapping by the inclusion of the arrow part. Over k we may replace the latter complex before shifting by its homology in degree g, using a choice of cycle representatives. Thus step i still has generators only at level i. The new term is at step g+1. Hom into F' is unchanged because its new component is zero. Equivalently the inflation preserves Ext of all old pairs by this resolution argument.

The target at the new sink gives maps only in degree g+1. For the old rows of B' the regular calculation is the fibre of

    RHom_B(F,B) ⟶ RHom_k(F⊗ᴸ_B U,U).

This is induced by the action, taking h to h⊗1. It is injective on Hᵍ. Indeed compose with evaluation at 1 of D₀ on U, obtaining exactly the projection RHom_B(F,B)→RHom_B(F,D₀) under double duality. The target of the displayed map is concentrated in degree g. Therefore Ext into the entire regular module now vanishes below g+1. This proves the induction. The left T-structure is unchanged on old vertices and zero on new ones. Repeating through g=m−1 gives B,F as claimed.

## The coefficient extension and its distinguished cycle

Write S for the product of the diagonal copies of k in B and b for its radical. Take the normalized relative bar resolution of F,

    Pᵢ=F⊗_S b^{⊗_S i}⊗_S B       (0≤i≤m).

Here b^{⊗_S(m+1)}=0 by the vertex levels. The usual faces start with the positive action on F. Exactness follows by inserting the last B-factor as a bar letter and appending 1 with the alternating sign, projecting the new letter to b. Equivalently this is the normalized quotient of the split augmented relative bar. Each term is projective on the right since S is split semisimple.

Put G=Extᵐ_B(F,B) as a (B,T)-bimodule. The complex Hom_B(P,B) is a resolution of G placed in cohomological degree m. All its terms are injective on the right over T. Indeed duals of the left T-components of F occur there with vector space multiplicities. Since the complex is exact from its first term up to the final cokernel, the successive injections split on the right over T, and G_T is injective.

Use the chain complex

    Kᵢ=Pᵢ⊗_B G=F⊗_S b^{⊗_S i}⊗_S G.

Then HᵢK≅Ext^{m−i}_B(F,F) as T-bimodules. For clarity take the finite double complex with entries

    Hom_B(Pⱼ,Pᵢ) = Pᵢ⊗_B Hom_B(Pⱼ,B),         total degree j−i.

It computes derived endomorphisms of F. Taking cohomology in j first, only j=m survives, giving K with its differential. In particular HₘK=T. A specific injection ι:T→Kₘ is given by ι(a)=az=za, where z is the image of the coevaluation

    id_{Pₘ} ∈ Pₘ⊗_B Hom_B(Pₘ,B) → Pₘ⊗_B G.

Indeed the full chain identity represents 1, and projection to j=m followed by the quotient sends its top component to z. The two T-actions agree on z by naturality of the identity under left action. The differential of z vanishes since dₘ factors through Pₘ₋₁, whose dual maps to zero in G. We obtain the exact sequence of bimodules

    0→T ─ι→ Kₘ→Kₘ₋₁→…→K₀→J→0,          J=F⊗_B G.                 (1)

In the cubic case take just 0→T→F⊗G→J→0, with J=End_k(T)/T.

All Kᵢ have vanishing positive Hochschild cohomology over T. They are sums of U₀⊗V with U₀ a left component of F and V an injective right component of G. For such a summand use U₀⊗V=Hom_k(DU₀,V) and HHⁿ(T,Hom_k(DU₀,V))=Extⁿ_T(DU₀,V), by applying the T-bimodule bar resolution to DU₀. The connecting maps of (1) consequently identify HH²(T,J) with HHᵈ(T,T). Let α:T⊗T→J be a normalized cocycle lifting the desired η by this identification. With δ the Hochschild differential choose normalized linear lifts βᵢ:T^{⊗(i+2)}→Kᵢ satisfying

    K₀→J sends β₀ to α,       d_K βᵢ=δβᵢ₋₁ for 1≤i≤m,       δβₘ=ιη,

where the last equality names a representative of η. These lifts exist by exactness, taking k-linear sections. Normalization means vanishing when an input is 1.

## The block algebra and the period

Let A'=T⊕J with product (a,x)(c,y)=(ac,ay+xc+α(a,c)). Form

    L = [ A'  F ]
        [ G   B ].

Use quotient actions through T, the canonical pairing F⊗_B G→J and zero in the reverse order. Associativity follows from the bimodule identities, the cocycle identity and JF=GJ=0. Denote the two idempotents by e,q. The quotient killing q is T. There is an exact sequence of right L-modules

    0→T→Pₘ⊗_B qL→⋯→P₀⊗_B qL→eL→T→0 .                         (2)

In the q-column it is the resolution of F. In the e-column it is (1) followed by J⊂A' and A'→T. The injection is ι, regarded in the e-column. Its image is a submodule since GF=0. All middle terms are projective. Splice copies and tensor with T. There is one term T in each homological degree rt, r≥0, with zero differentials.

To see the actions and the transgressions, now use the normalized relative bar over S'=ke×S in L. With both ends changed to T, denote the complex by C. Write letters in square brackets for elements of L/S' and suppress unit factors at both ends. A member of Kᵢ in brackets is a word of length i+2, with letters from F, then i letters of b, then G. The word z has length t. It is a cycle since d_K z=0 and the two ends act trivially on T. It commutes strictly in the outer actions on the tensor of letters with A' by (1). It commutes with the remaining blocks as well, since the two products vanish by the corner supports and GF=0.

The classes of [zʳ] freely generate Hᵣₜ C over T on the right. Here is the comparison to the bar resolution ending in L before the final change of rings. At the beginning of period r send e to 1[zʳ]e. On Pᵢ⊗_B qL send

    f⊗b₁⊗⋯⊗bᵢ⊗ℓ ↦ 1[zʳ|f|b₁|⋯|bᵢ]ℓ.

All faces internal to earlier copies of z sum to zero. The face between two excursions through q vanishes by GF=0. The remaining faces give the resolution differential of P for i>0, multiplication for i=0, and the injection after projection at the next period. Explicitly the maps out of a Pᵢ term carry the common sign (−1)^{rt+1}, and the map out of eL in positive degree rt carries (−1)^{rt}. Use these signs in the spliced resolution. This is a comparison lifting the identity, proving the assertion. The generator is central on homology. Insert a lift s(a) of a∈T into all breaks between copies including both ends, with sign (−1)^{it} after i copies. Its boundary telescopes to a[zʳ]−[zʳ]a. Use w=(−1)^{t+1}z and [wʳ] for coordinates from now on.

## Computing the first extension by partitions into intervals

For adjacent nonzero homologies of C separated by t, use the d-extension obtained from the piece of C between them with boundaries divided out on the high-index end and cycles taken on the low-index end. For the first extension lift the identity of T from the ordinary normalized T-bimodule bar resolution. A formula for all lifts is as follows. Write s(a)=(a,0)∈A'. For a block of consecutive inputs of length l choose a word hₗ of the same length,

    h₁=s,        hₗ=(−1)^{l−1}βₗ₋₂    for 2≤l≤t.

Use s modulo k as a bar letter. For a word of n inputs, form h by summing the concatenations of these words over all partitions into consecutive blocks of lengths at most t. Extend by T-bilinearity and use the empty word at n=0.

The defect d_C h−h d_T is a sum of local defects, one for a single consecutive block, with the sign from the total length of the preceding blocks. To verify this, the two end faces cancel against the corresponding input faces whenever the end block is a singleton. A longer end block has that face zero. An interior face either occurs within one block or at the break between two blocks. At a break between two nonsingletons it is zero by GF=0. At any other break merge the two blocks for indexing the defect. On the input side each adjacent multiplication is indexed by the block of the output partition containing the multiplied letter, expanded to its original length. Thus the outside blocks and their signs match, leaving only the local computation:

* Length two gives −(image of h₂ in J)−α=0.
* For 3≤l≤t the defect is −d_K hₗ−δhₗ₋₁. Indeed the first internal face of a long block has sign −, and the two breaks with one singleton give −s(a₁)hₗ₋₁ and (−1)^{l−1}hₗ₋₁s(aₗ). Subtracting the internal input faces supplies the remaining terms of −δhₗ₋₁. These cancel by the lift equations.
* At length t+1 there is no block hₜ₊₁ and the sole defect is −δhₜ=(−1)^t ιη.

Thus h lifts through degree t. In degree t+1 the obstruction h d_T represents (−1)^{t+1}ιη in HₜC, hence η with our w-coordinate. This is precisely the extension class by the usual lifting description of a Yoneda extension. At t=2 the partitions only use singletons and pairs and give the three-term lift of the cubic proof.

## All other extensions by insertion

For j≥0 define Iⱼ:C[jt]→C by inserting j indistinguishable copies of w in all ways among the old letters, allowing repeated gaps and both ends. Use sign (−1)^{tN}, where N counts pairs consisting of an old letter followed somewhere later by one of the new blocks. This is well-defined over S' since w commutes with S'. A gap at a vertex of B contributes zero.

This is a chain map. Faces internal to a new copy sum to zero, faces between two copies vanish by GF=0 and new end faces vanish on T. For a face coupling one copy and an old neighbour, moving the copy to the opposite side gives the same product by centrality. The sign ratio is (−1)^t from the insertion and (−1)^{t−1} from the face positions, so the two cancel. For an old face with i new copies before it, the face position changes by it and the removed old letter counted j−i new copies after it. The total sign is (−1)^{jt}, precisely the shift of the differential. This argument applies also at the two old ends.

On H₀→Hⱼₜ the coefficient is 1. On Hₜ→H₍ⱼ₊₁₎ₜ the new copies can occupy only the two end gaps of w. Its t letters preceding a new copy give sign (−1)^{t²}=(−1)^t. The coefficient is therefore aⱼ₊₁. By naturality of the two-layer extensions the class at r=j+1 is aᵣη. When jt is even there is no sign from shifting the first extension. When jt is odd the coefficient aᵣ is zero, so the target extension vanishes irrespective of this sign. For t even, I₁ acts on Hᵣₜ by r+1. In characteristic zero this identifies C[t] with the augmentation kernel up to quasi-isomorphism. This proves the claimed triangle.

The terms of C are free left T-modules, and its homology is left projective. Starting at degree zero it splits on that side into homology and contractible pairs. Tensoring by X on the left now preserves the extensions and gives Tor⁽ᴸ⁾ᵣₜ(X,T)=X and classes aᵣη_X. Thus nonzero X has infinite projective dimension. By adjunction compute Extⁿ_L(X,Y) as maps from X⊗_T C to Y[n] over T. Under the stated support assumption only the homology layers indexed by n and n−d can contribute to that degree. For n=rt or rt+1 use the truncation to [(r−1)t,rt]. Indeed maps from the discarded higher layers and their shift by 1 vanish by degrees. From the lower layers there are no maps into Y[n] or Y[n+1], by the support condition. The triangle of the two remaining layers gives the asserted exact sequence (a common sign can be absorbed in a boundary). In all other positive degrees the vanishing follows by the same truncation. Conversely for odd d in characteristic zero the triangle for I₁ gives

    RHom_T(X,Y)→RHom_L(X,Y)→RHom_L(X,Y)[−t]→RHom_T(X,Y)[1].

If the middle term is concentrated in degree zero the support condition follows, and the first five-term sequence gives bijectivity. When d is even, a₂=0. When d is odd and char k=p>0, aₚ=0. Both give nonvanishing for a sphere.

## The two dual calculations

Write Q for the bimodule cone of multiplication Lq⊗ᴸ_B qL→L. Use the finite relative bar over S on Lq on the right over B. In the e-row this gives the middle terms of (2), and the q-row is acyclic. The resulting triangle is

    T[t−1]→Q→T→T[t].

As a right module extension its third map is (2) up to sign. In RHom_L(T,−) the corresponding boundary Extⁿ_L(T,T)→Ext^{n+t}_L(T,T) is an isomorphism for n≥0. Indeed the spliced resolution has only the projections from eL contributing after mapping to T, in degrees rt. The class of (2) corresponds to the identification ΩᵗT=T in this resolution, so its powers give precisely the projections up to sign. Bimodule naturality gives compatibility with the regular actions. The only remaining cohomology is the regular bimodule T in degree 1−t, with left L-action through T. Good truncation and coinduction give

    RHom_L(T,Q) ≃ T[t−1],      RHom_L(X,Q) ≃ X*[t−1].

Next, RHom_L(T,qL)≃G in degree zero. On applying Hom into qL to the spliced sequence one obtains successive copies of

    G ─0→ Hom_B(P₀,B) → ⋯ → Hom_B(Pₘ,B) → G.

Signs on nonzero arrows do not affect exactness. The first map is zero by GF=0. The final map takes h to (h⊗1)z, exactly the quotient onto G by its coevaluation definition. The entire part after the first G is exact by the concentration of the regular dual of F. This comparison has the natural left B and right T actions. Hence RHom_L(X,qL)≃RHom_T(X,G) is concentrated in degree zero by right injectivity of G.

Since Lq is perfect on the right over B,

    RHom_L(X,Lq⊗ᴸ_B qL) ≃ Lq⊗ᴸ_B RHom_L(X,qL).

This projection formula follows first for finite free right B-modules and then for the bounded finite projective resolution, using the bar model to keep the left L-action. The right side has no positive cohomology. The triangle defining Q gives the asserted isomorphism of regular Ext in every positive degree. After tensoring on the left by Y over L this last display becomes zero because Yq=0. The identification with the shifted dual into Q gives the formula for I_L.

Finally, truncate Y⊗ᴸ_L T at successive multiples it before tensoring over T with X*. The new lower pieces after tensoring are I_T(X,Y)[it]. When X* is bounded the discarded tail is arbitrarily far to the left. Since t≥2, each term with i>0 has its top at least two below the first top. Thus the top cohomology of the first piece is unchanged, and acyclicity of every piece gives acyclicity of the whole. This finishes the proof.

## Iterated joins

Let s≥2 ordinary circles with bounded duals be joined in any binary tree. Assume one degree-one generator lifts to Hochschild cohomology. At every join along the path from that leaf to the root use the ordinary generator on the other side and the lift on this side. Claims 28 and 37, with right-module conventions, give an ordinary (2s−1)-sphere X with a lift. From here on take characteristic zero. Write hᵢ for the circle heights and Vᵢ for the circle modules.

**Tree independence of the tests.** For the algebra L built above from the root, the syzygy Ωʲ_L X violates ARC exactly when both conditions hold:

    j ≥ max(0, 2+max_{∅≠A⊆{1,…,s}} ∑_{i∈A}(hᵢ−1)),      H^{≥1}I(Vᵢ,Vᵢ)=0 for all i.

Indeed for a sphere subtract its dimension from its height. Claim 31 says that at a join the new difference is max(x,y,x+y) for child differences x,y. Induction gives the subset maximum. For the cohomological test, write ℓ for localization and put a bar on a complex or a map to denote reduction by the unit. By [the calculation of the localization on a join](2026-12-13-230745-one-diagram-computes-the-ordinary-and-singular-endomorphism-algebras-of-a-join.md), the reduced localization at the root is the tensor of the s reduced circle localizations shifted by 1−s. The test at the root, H^{≥2s−1}I=0, is equivalent to ℓ inducing isomorphisms in degrees ≥2s−2 by the comparison triangle (ordinary degree 2s−2 vanishes). Hence the tensor must be an isomorphism in degrees ≥s−1. Its source is a line in degree s. This requires survival of every degree-one class, so all circle modules are nonperfect and their units inject in singular degree zero. Any additional reduced singular class in degree ≥0 on any circle then violates the test by tensoring with the s−1 other degree-one classes. Conversely all additional classes in strictly negative degrees can only contribute below s−1. Thus each localization must be an isomorphism in degrees ≥0, equivalent to the asserted vanishing by the comparison triangle as in the [two-circle test](2026-12-13-231849-the-exact-syzygy-and-the-two-circle-tests-in-the-path-space-construction.md).

If each circle has height at most 1, every intermediate sphere of dimension a has height at most a. If each leaf also satisfies V⊗Ext¹(V,R)=0, every join satisfies X⊗Extᵃ(X,T)=0 in its own dimension. To see this for dimensions b,c and a=b+c+1, apply the [cartesian calculation](2026-12-13-231849-the-exact-syzygy-and-the-two-circle-tests-in-the-path-space-construction.md) in degree a. Adjunction identifies its top regular Ext with degree b+c into the overlap column. The two source rows there are Extᵇ(V₁,R₁)⊗Extᶜ(V₂,V₂) and Extᵇ(V₁,V₁)⊗Extᶜ(V₂,R₂). The induced source terms in the cartesian presentation surject onto the join. Tensoring either with the regular group therefore gives a vanishing source by the two tests. This proves the induction and shows that **the second syzygy always suffices, independently of the number of circles**. If at least one height equals 1 the exact height of the join equals its dimension, by the regular rows, so index two is minimal.

## Canonical implications

The ordinary periodic quotient, signed insertion and dual shift give the odd-sphere construction without a higher algebra or conversion to ordinary algebras. The exact vanishing test applies in every odd degree. The conclusion about a fixed second syzygy is for the specific ordinary models here.
