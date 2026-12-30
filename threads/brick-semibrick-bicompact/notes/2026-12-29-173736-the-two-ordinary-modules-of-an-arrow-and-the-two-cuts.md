# The ordinary module of a triple, the two cuts and localization of their intervals

Date: 2026-12-29T17:37:36+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Uses the [category of triples](2026-12-29-171105-the-common-perpendicular-as-a-category-of-isomorphisms.md). Continue with [relative cotilting](2026-12-29-171105-cotilting-over-the-endomorphism-ring-of-relative-injectives.md). Take e so that the omitted vertices are positive, A=mod C/CeC, T=Fac Ce, D=f∩T, Q(Y)=Hom_C(Y,I), L=End_C I and Φ=RHom_L(−,I)[1]. Use

    h = f[1] * t,          H_g = f_g[1] * t_g.

All objects of A belong to t and all sufficiently nearby t_g, and Φ takes values in all these hearts. The latter includes h by the fixed-module test on cohomology. It is exact and faithful into h as well, by the same triangles and truncations.

A Γ-module is written Z=(X,Y,φ:X→Φ(Y)), with X∈A, Y a left L-module viewed contravariantly, and φ a morphism in h. Exactness is componentwise on X,Y. Use the weight ψ(g) of the [triangular comparison](2026-12-29-171105-a-local-comparison-with-a-triangular-algebra-by-extension-classes.md), so evaluation on Z gives

    ψ(g)[Z]=g[X]−g[Φ(Y)].

For weights in a sufficiently near full chamber the numerical test is that of the presilting matrix Z_g. The strict positive class at ψ(g) need not be its weak positive class.

## The two ordinary modules

Let K₀=H⁻¹Φ(Y), Y₀=H⁰Φ(Y), and take the induced ordinary map u:X→Y₀. Put J=ker u and W=coker u. The restriction to J gives a unique class in Ext¹_C(J,K₀), using the canonical triangle K₀[1]→Φ(Y)→Y₀. Let V be its ordinary middle, so

    0 → K₀ → V → J → 0.

These assignments are functorial. A map of triples induces a map on the displayed extensions because pushforward and pullback agree by the defining square. The resulting map on middles is unique by Hom(J,K₀')=0, as J belongs to A and all such K₀' belong to f. Ordinary cohomology of the cone of φ gives V and W in degrees −1 and zero. In particular

    ψ(g)[Z]=g[V]−g[W].                                           (1)

For a short exact sequence of triples there is a natural exact sequence

    0 → V₁ → V₂ → V₃ → W₁ → W₂ → W₃ → 0.                         (2)

Indeed take the actual two-term complexes X→Φ(Y) in a fixed nearby full heart H_g, placing X in degree −1. This gives a componentwise short exact sequence of complexes, since both component functors are exact. Transport its triangle by the tilting equivalence and take ordinary cohomology. The identification of the first cohomology with the extension above follows by restricting to J and the triangle for K₀[1]. One may choose the sign in identifying the connecting morphism with the extension consistently throughout. Uniqueness on maps shows agreement with the functor already defined.

Every nonzero W has θ-weight bounded below by a common positive number. Indeed it is a quotient of Y₀=Ext¹_L(Y,I). Embed Y in a sum of copies of the injective cogenerator of L. Since the injective dimension of I is at most one, Y₀ is a quotient of copies of the fixed ordinary module Ext¹_L(L*,I) in t. Use a filtration by successive images and the strictly positive lower bound on the nonzero quotients of this fixed module. The same bound, slightly reduced, works for all nearby normalized g.

## The numerical cuts

Use the notation t_ξ,f_ξ for the strict classes at ξ on C, where ξ is θ or a sufficiently near full-chamber weight. Then

    Z weakly ψ(ξ)-positive   ⇔   W=0 and V∈t_ξ,
    Z weakly ψ(ξ)-negative   ⇔   V∈f_ξ.                           (3)

Indeed the first right hand side says φ is epic in the corresponding heart, and the second says it is monic. The kernel there is t_ξ V and the cokernel has ordinary cohomologies f_ξ V and W in degrees −1 and zero. This follows by tilting the ordinary cohomologies of the cone, using W∈t_ξ. For a full chamber on C the comparison follows also by testing with its projective generator M_g. The two-term presilting Z_g gives precisely these weak tests by the projective kernel and cokernel calculation on the two matrix spaces.

To pass to θ, use full-chamber weights g tending in direction to θ. The right hand sides are eventually constant on any fixed triple, by the strict cut on C. If a weak test holds along this sequence it holds in the limit by closed inequalities. Conversely a failing weak positive test at each g gives a nonzero strictly negative quotient. Its V lies in f_g by the second test, and at least one of its V,W is nonzero by (1). All V,W for subquotients of a fixed triple have bounded dimension, by the component bounds and the fixed finite Ext¹ calculation. Accordingly pass to fixed classes along a subsequence. Nonzero V and W have opposite strict signs at θ, using the fixed finite lists of possible submodule and quotient vectors or the torsion decomposition at θ. More explicitly a module of bounded dimension in f_g belongs to f for all sufficiently close g, since any nonzero t-submodule would have positive θ-value bounded away from zero in those dimensions. This proves strict negativity of the limiting quotient class. The failure of the weak negative test uses a strictly positive subobject and the first test in the same manner.

Consequently the semistable category U at ψ(ξ) is independent of ξ and consists of the triples with φ an isomorphism. It is given by W=V=0. For the strict positive test add Hom(Z,U)=0 to the weak test. For the strict negative test add Hom(U,Z)=0. Indeed any quotient of a weakly positive module with weight zero is semistable, and dually for subobjects.

## A canonical lift

Let E₀ be the full subcategory of C-modules B satisfying T B∈D. Every V above belongs to E₀. Indeed T V⊆K₀ since J∈A, and K₀ lies in f. Define

    Λ(B) = (B/T B, Q(T B), B/T B → (T B)[1]=Φ(Q(T B)))

using the ordinary extension class. There is a natural adjunction

    Hom_Γ(Λ(B),Z) ≅ Hom_C(B,V(Z)),           V Λ(B) ≅ B.          (4)

In fact a map B→V carries T B into K₀ and descends to B/T B→J. The first map corresponds to Y→Q(T B) by

    Hom_L(Y,Q(T B)) = Hom_C(T B,Hom_L(Y,I)) = Hom_C(T B,K₀).

Its Φ-image is exactly the induced (T B)[1]→K₀[1]→Φ(Y) by evaluation. The compatibility square is the assertion that the two induced extension classes agree. Conversely the component B/T B→X of a triple map must land in J. Injectivity of Hom(B/T B,K₀[1])→Hom(B/T B,Φ(Y)) shows equality of extension classes, and the map of middles is unique by the same orthogonality as above. This proves (4). In particular the lift is fully faithful, and every Λ(B) has zero Hom into U.

Consider the full subcategory R given by W=0. It is closed under quotients and extensions by (2), and V is exact there. For every Z∈R the counit

    Λ(V(Z)) → Z

has kernel and cokernel in U. To see this write V=V(Z). In the first component the map is V/T V→J→X with kernel K₀/T V and cokernel Y₀. In the second, after Φ, it is

    (T V)[1] → K₀[1] → Φ(Y).

The first arrow is an epimorphism in h with kernel K₀/T V because the quotient is in A. The second arrow is monic with cokernel Y₀. The two kernels correspond by the identity of K₀/T V, since the extension defining the lift pulls back there to K₀. The cokernels correspond by the identification X/J=Y₀. Exactness of Φ now gives the assertion.

In particular localizing R at the maps having kernel and cokernel in U gives E₀ as an ordinary category. Indeed V inverts these maps by (2), using that their images are in R by quotient closure. The unit and counit give inverse functors after localization.

## Strict intervals and the absence of the common semistables

Take ξ,η among the allowed weights, and denote the strict positive and negative classes over Γ by t' and f' with those weight subscripts. Then V gives an equivalence of ordinary categories

    t'_{ψ(ξ)} ∩ f'_{ψ(η)}    ≃    t_ξ ∩ f_η.                       (5)

The same is true for the weak intersection after localization as above. For (5), each B on the right belongs to E₀ since T B⊆B∈f_η and T∩f_η=D. The lift Λ(B) is weakly positive at the first weight and weakly negative at the second and has no maps into U. Divide it by its largest U-submodule and call the quotient Λ₀(B). Such a largest submodule exists. Every map from U to a weakly negative module at ψ(η) has semistable image by the two signs. Thus finite sums work and the remaining quotient is weakly negative with no semistable subobject by the ordinary torsion decomposition. The quotient remains strictly positive at the first weight by quotient closure. Its V is still B by (2). Every object on the left is obtained this way from the counit, since it has neither maps into nor maps from U. Finally maps Λ(B)→Λ₀(B') factor through Λ₀(B), so (4) proves full faithfulness. This comparison asserts ordinary equivalence. Exactness of V follows from (2), but the inverse need not be treated as ordinarily exact without a further argument.

## Long labels

Suppose also that every sufficiently long old label is faithful and its absolute θ-value tends to zero, as in [faithful quotient](2026-12-29-171105-a-faithful-heart-with-one-negative-simple-at-an-extreme-ray.md). For every sufficiently long label B, T B is a proper submodule, because T-modules are annihilated by a nonzero socle element. Hence T B belongs to f on either sign, and the canonical lift is defined. The reduction Λ₀(B) is defined too. For a positive B take η to be any fixed sufficiently near full chamber strictly below the cut. Then B lies in f_η eventually, since any nonzero map from its fixed positive generator would surject onto B by the positive label test. For a negative B take η=θ.

For either sign Λ₀(B) is a label of that sign for **both** torsion pairs at ψ(θ), the one with strict positive class and the one with weak positive class. Its absolute signed weight equals that of B by (1), and the resulting lifts grow in length by the component bounds used after (3).

For a positive B take a nonzero weakly positive subobject of Λ₀(B). It lies in R by (3), and its quotient is strictly positive if nonzero. The subobject has nonzero V, since otherwise it would belong to U and Λ₀(B) has no such subobject. Thus (2) gives a nonzero ordinary t-submodule of B, necessarily all of B. The quotient therefore vanishes.

For a negative B consider a nonzero weakly negative quotient Y of Λ₀(B) with kernel K. Then Y∈R and V(Y) is nonzero in f by the absence of maps into U. From (2) the cokernel of B→V(Y) is W(K) in t. Thus the map is nonzero and is monic by the label test. If W(K) were nonzero, the uniform positive lower bound above and the small absolute weight of B would give θ[V(Y)]>0, impossible. Hence the map is an isomorphism. Now V(K)=W(K)=0 by (2), so K is in U and is zero by reduction.

In particular the Hom spaces between all these lifted long labels are exactly the old ones, by (4) and the universal reduction. The construction does not require Γ to have the same number of simple types as C.

## An explicit inverse using the double centralizer

Put C'=End_L I as in [relative cotilting](2026-12-29-171105-cotilting-over-the-endomorphism-ring-of-relative-injectives.md) and write Q'(Z)=Hom_{C'}(Z,I). The cotilting equivalence identifies Φ before restriction of scalars with the shifted contravariant equivalence Φ' from mod L into the derived category of C'. Here I is cotilting also on the C'-side by classical cotilting duality. More explicitly its two relevant classes on C' are

    t* = {}^⊥I,                 f* = Sub I = ker Ext¹_{C'}(−,I).

The notation {}^⊥ is ordinary Hom-orthogonality. For U'∈t* one has Φ'(Ext¹_{C'}(U',I))≅U'. For Z∈f* one has Φ'(Q'(Z))≅Z[1]. This follows by applying the inverse derived Hom and using the two vanishing tests. Consequently restrictions of t* belong to t and to all t_g under consideration, and restrictions of f* belong to f and all f_g. For t* this uses exactness of Φ into the respective hearts and ordinary cohomology. In particular every C'-module killed by e belongs to t*, by the positivity of the omitted vertices. Under the triple description the common perpendicular U consists of

    U(U') = (Res U', Ext¹_{C'}(U',I), id)

for these C'-modules U', using the indicated identifications. This last description is the campaign lead's identification of the common perpendicular.

For B∈f_η, with η=θ or any sufficiently near full chamber, set

    rB = Hom_C(C',B).

There is a canonical injection Res rB→B, and its quotient belongs to A. Indeed rB lies in f* by adjunction, since t* restricts into t_η. On e, evaluation is invertible because C'e=Ce by [relative cotilting](2026-12-29-171105-cotilting-over-the-endomorphism-ring-of-relative-injectives.md). Its kernel is therefore supported on the omitted vertices and is at once positive and a subobject of the negative module Res rB. This forces injectivity. We omit Res where unambiguous.

Then the reduced lift has the natural formula

    Λ₀(B) = (B/rB, Q'(rB), B/rB → (rB)[1]),                       (6)

where the last arrow is the ordinary extension class.

To prove this write Z for the triple on the right. It belongs to R with V(Z)=B and has no maps into U since any map (rB)[1]→U' vanishes by degrees. A map U(U')→Z consists of an ordinary map b:U'→B/rB after restriction and a class in Ext¹_{C'}(U',rB), by the full derived equivalence before restriction. Compatibility says that the restriction of that class equals the pullback of (6) by b. Thus its middle admits a C-map into B agreeing on rB with the evaluation inclusion. By adjunction this induces a C'-linear retraction onto rB. The extension class is zero, and b therefore lifts to a map U'→B, also zero by the signs. Hence Z has neither maps from nor maps to U. It follows from the counit that it is the quotient by the largest U-submodule of Λ(B), proving (6).

## The defect on an exact sequence

For every ordinary short exact sequence B₁→B₂→B₃ inside f_η the sequence of reduced lifts

    0 → Λ₀(B₁) → Λ₀(B₂) → Λ₀(B₃) → 0                             (7)

is exact except possibly at the middle. Its homology there is precisely

    U( coker(rB₂→rB₃) ).                                         (8)

In particular the assignment is exact on those sequences for which the coinduction map on the right is epic.

Here are details. Since r is left exact and evaluation on e is invertible, there is an exact sequence

    0 → rB₁ → rB₂ → rB₃ → U' → 0,

where eU'=0. The three quotients B_i/rB_i therefore give a complex exact at the ends with middle homology Res U', by the snake lemma. For the second component compute using Φ' on the C'-side. All rB_i belong to f*. Their shifts belong to the cotilting heart f*[1]*t*, where Φ' is an exact contravariant equivalence from mod L. Putting the three shifts in degrees −1,0,1 gives a total complex with sole nonzero ordinary cohomology U' in degree zero. As U' belongs to t*, this proves that the second component is also exact at the ends with middle homology corresponding to U'.

Finally the arrows of (6) are monic in H_η, with cokernels B_i[1]. Thus the three arrows are a short exact sequence of complexes there, with third complex the exact sequence on the B_i[1]. They induce an isomorphism on middle homology by the long exact cohomology sequence. Together with the two component calculations this proves (8). Equivalently the second component can be checked just by the two ordinary short exact sequences at the image of rB₂→rB₃, using left exactness and vanishing of Ext¹_{C'}(rB_i,I) and Hom_{C'}(U',I).
