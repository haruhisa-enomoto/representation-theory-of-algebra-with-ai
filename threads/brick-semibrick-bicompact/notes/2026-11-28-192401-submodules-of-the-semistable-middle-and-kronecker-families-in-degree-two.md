# Submodules of the semistable middle and Kronecker families in degree two

Date: 2026-11-28T19:24:01+09:00
Agent: Codex
Status: proved/agent

Fix an indecomposable nonprojective τ-rigid module M over a basic finite-dimensional complex algebra A. Write P for its two-term projective presentation and ψ for its class. The associated semistable category W has one fewer simple than A. Write B for the brick quotient of M, C for the brick submodule of τM, and

    0 → C → W₀ → B → 0

for their unique nonsplit extension. Its middle belongs to W. More generally the [common quotient R₀ of End(P)](2026-11-28-190530-almost-split-sequences-and-the-two-bricks-of-a-silting-ray.md) comes with exact functors and sequences

    0 → C(L) → W(L) → B(L) → 0,        L ∈ mod R₀.                 (1)

For its unique simple S the sequence is the one above. For fixed L consider the subobjects X⊂W(L) in the abelian category W. Subobjects in this note are actual subobjects, with two inclusions identified if they have the same image.

## Grassmannians in the intersection of two hearts

Consider the full subcategory of the bounded derived category on objects F with ordinary cohomology only in degrees −1,0, such that

    H⁻¹(F) ∈ Sub τM,       H⁰(F) ∈ Fac M,
    Hom(P,F) is annihilated by ker(End(P)→R₀).                     (2)

It is equivalent to the category of pairs (L,X⊂W(L)). Its maps are exactly the R₀-maps g:L→L′ for which W(g) carries X into X′. The object F(L,X) has either of the following two-term presentations in degrees −1,0, with the maps induced by (1):

    [X → B(L)]  ≃  [C(L) → W(L)/X].

In particular, an isomorphism class over a prescribed parameter module L is an orbit of Aut(L) on the submodule Grassmannians of W(L) in W. For L=Sᵐ these are ordinary quiver Grassmannians in W of W₀ᵐ with the single simultaneous GLₘ action.

**Proof.** In the larger completion heart H₊=⟨(Sub τM)[1],{}^⊥τM⟩, evaluation Q=Hom(P,−) is the Serre quotient by W. An object F in H₊ is also in the smaller heart exactly when Hom(F,W)=0. Indeed Hom(F,W)=Hom(H⁰(F),W), and the quotient of H⁰(F) by its Fac M torsion radical belongs to W. Suppose (2) holds. Divide F by its largest W-subobject Y. The quotient has neither subobjects nor quotients in W. Such an object is uniquely determined by its restriction to the primitive corner, by the Serre quotient formula. It is the intermediate extension of that parameter module. Since C(L)[1] is filtered by the unique complementary simple C[1], the quotient is C(L)[1]. For the general intermediate extension at an idempotent see [Pressland–Sauter, arXiv:1705.03367v3, source lines 1122–1175](https://arxiv.org/abs/1705.03367v3).

The class of the resulting heart extension is in Ext¹_H₊(C(L)[1],Y)=Hom_A(C(L),Y). The latter space is naturally Hom_W(W(L),Y), by applying Hom(−,Y) to (1). The required Hom and Ext¹ vanish on B(L) by filtration from B. The corresponding map W(L)→Y is onto because F has no maps to W. Conversely any such epimorphism gives the heart extension with no maps to W, and Y is its largest W-subobject. Writing X for its kernel gives the second displayed presentation. Both presentations are quasi-isomorphic to [X⊕C(L)→W(L)] by cancelling the embedded X or C(L), with a choice of sign on one summand. The cohomologies are X∩C(L) and B(L)/im X.

For a map g of parameter modules the corresponding map of quotients W(L)/X→W(L′)/X′ exists precisely under the displayed containment. Naturality of the extension classes gives a map of the heart objects, unique since Hom(C(L)[1],W)=0. Conversely a map must preserve their largest W-subobjects and gives this same square. Short exact sequences of pairs which are exact in L and X map to exact sequences in both hearts. Conversely a short exact sequence of objects (2) gives an exact sequence of parameters, then of the largest W-subobjects by (1) and the snake lemma, and hence of the X. In particular every vector subspace V′⊂V for L=S⊗V gives an exact sequence by intersecting X with W₀⊗V′ and projecting it into W₀⊗(V/V′). Every subobject with quotient still of the form (2) arises in this way for a unique V′.

## The bricks of weight one

For L=S every F(S,X) is an ordinary module D or the shift U[1] of an ordinary module. Together they give exactly the disjoint union

    { D∈Fac M  : dim Hom(M,D)=1 }   ⊔   { U∈Sub τM : dim Hom(U,τM)=1 },

on isomorphism classes. All these modules are bricks. The first class consists of quotients of B and the second of submodules of C. The Hom space from the object of X to the object of X′ in the derived category is ℂ if X⊂X′ and zero otherwise. Objects in the first class form an order ideal in the submodule lattice and objects in the second form the complementary order filter.

Indeed every F in (2) has a short exact sequence U[1]→F→D in the two hearts, supplied by ordinary cohomology. Each nonzero end has a nonzero parameter since D∈Fac M and U∈Sub τM. A simple parameter precludes two nonzero ends. The morphism formula now gives the Hom assertion, and Hom(U[1],D)=0 gives the order assertion. In the Grothendieck group [F(S,X)]=[B]−[X], so this difference has all coordinates of one sign, with at least one nonzero coordinate. In the positive case all nonzero M→D are epic, since M generates D and the space of maps is one-dimensional. Dually all nonzero U→τM are monic.

In E-finite type W₀ has at most one W-subobject of each ordinary dimension vector. Two distinct such subobjects would be incomparable and give Hom-orthogonal ordinary bricks of the same class on the same side. This contradicts the equal-class criterion. The finite submodule lattice is distributive. Otherwise a diamond in this modular lattice gives a subquotient with two isomorphic nonzero summands, on which their graphs already give infinitely many distinct subobjects. This describes the unit bricks associated to both sides of the [radical-quotient calculation for silting hearts](../CLAIMS.md#154-uniserial-exchange-approximations-and-the-limits-of-cocenter-bounds-on-links).

## Four lines and the degree of their extensions

Suppose W₀ has a subquotient Z/Y in W which is a direct sum of r≥4 nonzero simple W-modules T₁,…,Tᵣ. Write Yᵢ for the preimage of Tᵢ and Zᵢ for the preimage of its complementary sum in Z. At least one of the following conclusions holds.

* There is an infinite family of ordinary, mutually Hom-orthogonal A-bricks of one dimension vector.
* For one distinguished i the unit object of Yᵢ is U[1] and that of Zᵢ is D. There is a fully faithful functor from representations of the (r−2)-arrow Kronecker quiver into both completion hearts, exact in both. It sends the source simple to D and the sink simple to U[1]. In particular

      Hom_A(D,U)=Ext¹_A(D,U)=0,       dim Ext²_A(D,U)≥r−2,
      [Tᵢ] − Σⱼ≠ᵢ [Tⱼ] = [D]+[U].                                 (3)

In E-finite type the second conclusion is compulsory. In particular the one simple Tᵢ must dominate the sum of all other simple vectors coordinatewise, with the difference the sum of two nonzero ordinary module classes. If Ext²_A(Fac M,Sub τM)=0, no such four-term subquotient can occur in E-finite type.

To prove the alternative, any configuration of subspaces Vⱼ⊂V defines a subobject X of W₀⊗V inside Z⊗V. Take the inverse image of ⊕ Tⱼ⊗Vⱼ under reduction modulo Y⊗V. Maps of the resulting pairs are exactly the linear maps preserving all the subspaces, since the summands Tⱼ and their positions in Z/Y are fixed. This construction is exact on sequences exact in the ambient space and each subspace.

Take V=ℂ² and distinct lines Vⱼ. Fix three lines and vary a fourth while keeping all remaining lines distinct and fixed. The resulting objects are pairwise Hom-orthogonal bricks, since preserving the three fixed ordered lines forces a scalar matrix. Their ordinary derived class is independent of the lines. If they all have cohomology in one degree, their common class fixes that degree and gives the first conclusion.

For a mixed object the ordinary cohomology sequence has a negative shifted subobject with one-dimensional parameter and positive ordinary quotient with one-dimensional parameter. Its parameter line is some line V′⊂V. At a line different from every Vⱼ the unit subobject and quotient correspond to Y and Z. Since Y⊂Z, the first cannot be negative with the second positive. At V′=Vᵢ the subobject and quotient correspond instead to Yᵢ and Zᵢ. Thus the mixed case forces the distinguished index in the second conclusion. There can be at most one, since Yᵢ⊂Zⱼ for j≠i. Its two signs depend only on these fixed submodules. Taking their classes gives (3). The two Hom vanishings follow respectively from torsion orthogonality and the absence of a containment Zᵢ⊂Yᵢ.

For the full functor choose j₀≠i. For Kronecker maps fⱼ:Vₛ→Vₜ indexed by the remaining r−2 indices take ambient Vₜ⊕Vₛ, with i-subspace Vₜ, j₀-subspace Vₛ, and the other subspaces the graphs of the fⱼ. A map preserving the first two is block diagonal and the graph conditions are exactly the intertwining equations. This fully faithful functor is exact on every space. The two simples give the unit objects of Zᵢ and Yᵢ. Splittings between images lift by fullness, so it injects the first Kronecker extension space into Ext¹_H₊(D,U[1])=Ext²_A(D,U). Its image objects have ordinary cohomologies D⊗Vₛ and U⊗Vₜ. For each of the other indices j the same argument realizes the configurations by extension classes in Hom_A(Uⱼ,Dⱼ), where Zⱼ represents Uⱼ[1] and Yⱼ represents Dⱼ.

## A representation-finite example with the full Kronecker category in degree two

Take the incidence algebra of the five-element poset s<xᵢ<t with i=1,2,3. The three paths from s to t have one common value h. This algebra is representation-finite. Indeed for any representation split the common map as an isomorphism V→h(V) plus a zero map on complementary spaces. At xᵢ split off the image of V there, using as complement the kernel of the map to h(V) induced by the projection at t. This splits off copies of the constant representation T₀. On the remainder h=0. At each middle space split the image from s inside the kernel to t and complement the kernel. The representation becomes a direct sum supported on the outgoing three-leaf star, the incoming three-leaf star, and middle simples. Both stars are Dynkin D₄.

Take P=[Pₜ→Pₛ] given by the common path. Its cokernel M=Pₛ/Sₜ is indecomposable and τ-rigid, since Hom(Pₜ,M)=0. It has endomorphism ring ℂ, as does the dual module N=τM obtained by taking the kernel of Iₜ→Iₛ. Thus B=M and C=N. The ψ-semistable category consists precisely of the representations in which h is invertible, since Hom(P,−) is evaluated by h. It is semisimple with simples the constant T₀ and the three Sₓᵢ. By its dimension vector W₀ contains each once. Take Y=0 and Z=W₀. The distinguished summand is T₀. Its unit object is Sₜ[1], and the complementary sum gives Sₛ. The relation space, or the resolution with terms Pₜ², ⊕Pₓᵢ, Pₛ, gives dim Ext²(Sₛ,Sₜ)=2. The graph functor consequently realizes the entire projective line of second extensions of these two fixed simples. On the open locus of four distinct lines its parameter is their cross-ratio, up to the choice of projective coordinate. Their ordinary first extension space vanishes. Even a representation-finite algebra can therefore contain the entire Kronecker module category in two such tilted hearts, with its regular pencil visible in ordinary cohomological degree two.

## Canonical implications

The semistable module W₀ recovers all ordinary unit-weight bricks around the ray. Grassmannians of its powers also capture higher-weight objects crossing between ordinary and shifted modules. The four-subspace problem forces either ordinary fixed-vector bricks or a specific Kronecker category in degree two with the dominance identity (3). The five-element poset realizes the latter alternative in representation-finite type.
