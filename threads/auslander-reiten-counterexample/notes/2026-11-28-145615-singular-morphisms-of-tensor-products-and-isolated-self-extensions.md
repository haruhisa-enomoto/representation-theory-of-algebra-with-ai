# Singular morphisms of tensor products and isolated self-extensions

Date: 2026-11-28T14:56:15+09:00
Agent: OpenAI Codex /root
Status: proved/agent for the tensor formula, the realization of individual self-extension degrees, and the conditional transposition construction. Independent and owner checks are outstanding.

If two modules are exceptional in the ordinary derived categories of finite-dimensional algebras, their external tensor product is again exceptional. In the singularity category their reduced self-morphism groups multiply with an extra shift of one. For the local systems on the square this gives a reason to take exactly the tensor square in the Tachikawa construction. The same operations realize every prescribed positive degree as the only degree of positive self-extension.

## The external tensor product in singularity categories

Let A₁,A₂ be finite-dimensional algebras over a field k, and X_i,Y_i finite left A_i-modules. Write O_i for their ordinary derived Hom complex over A_i and V_i for their singular Hom complex, whose degree n cohomology is Hom_{D_sg(A_i)}(X_i,Y_i[n]). The map O_i→V_i is localization. Use V₁₂ for the singular Hom complex of X₁⊗X₂, Y₁⊗Y₂ over A₁⊗A₂. In the derived category of k-vector spaces there is a triangle

    V₁₂ → (V₁⊗O₂) ⊕ (O₁⊗V₂) → V₁⊗V₂ → V₁₂[1].

The second map subtracts the two localizations. This describes V₁₂ as a homotopy pullback and uses the ordinary morphisms in both factors. An external tensor with a perfect module in one factor can still be singular.

Take bounded-above resolutions P_i,Q_i by finite projectives. Let O_i=Hom(P_i,Q_i), with products of components in each degree. Its subcomplex T_i consists of maps supported on finitely many source degrees. The quotient V_i=O_i/T_i computes singular Hom by the Vogel model for the singularity category. The complexes and comparison with the Verdier quotient are given in [Chen–Wang, §§3–4](https://arxiv.org/abs/2312.12138v1). The ordinary, bounded and stable comparison is also developed by [Avramov–Veliche, §1](https://arxiv.org/abs/math/0508021v3).

The natural map O₁⊗O₂→O₁₂ is a quasi-isomorphism. Indeed, applying the augmentations Q_i→Y_i and Q₁⊗Q₂→Y₁⊗Y₂ gives quasi-isomorphisms because the source resolutions are bounded-above projectives. The corresponding external product with module targets is an isomorphism of complexes by finite generation and boundedness on each total diagonal. On the bounded subcomplexes T₁⊗T₂→T₁₂ is an actual isomorphism. A matrix component between terms of fixed total degrees splits into finitely many components between bidegrees. Each such component is a sum of external products of component maps between finite projectives. Finite support on total degrees is equivalent here to finite support on the bidegrees and their individual degree shifts. These identifications respect differentials and the tensor product signs. Thus the quotient (O₁⊗O₂)/(T₁⊗T₂) represents V₁₂. The triangle follows from the short exact sequence of complexes embedding this quotient into (V₁⊗O₂)⊕(O₁⊗V₂) with cokernel V₁⊗V₂.

Now take X_i=Y_i nonperfect and exceptional, meaning End(X_i)=k and Extⁿ(X_i,X_i)=0 for n>0. Write S̃_i for the graded singular self-Hom vector space modulo the scalar identity. Its tensor-product counterpart satisfies

    S̃₁₂ⁿ ≅ ⨁_{u+v=n−1} S̃₁ᵘ ⊗ S̃₂ᵛ.

Indeed the unit k→O_i is a quasi-isomorphism. Its composite with V_i induces an injection in degree zero because X_i is nonperfect. Thus S̃_i is the cohomology of Cone(k→V_i), which is quasi-isomorphic to T_i[1]. The tensor product is nonperfect by restriction to either factor and is ordinary exceptional by Künneth. Apply the corresponding identification for the product and use T₁₂≅T₁⊗T₂. This is an identity of graded vector spaces. No multiplication or categorical Calabi–Yau structure is needed.

## Which tensor power has zero positive self-Ext?

Take the connected rational algebra C and its marked simple S from the [single rank-one local system on the alternating square](2026-11-28-143046-semibricks-cartan-forms-and-local-systems-on-a-cycle.md#why-exactly-two). The module S is ordinary exceptional, [S] is detected by an additive weight which vanishes on projectives, and RHom_C(S,C)≅DS[−2]. Its reduced singular self-Hom is k in degree one only. To see this directly in the model above, the bounded subcomplex T equals Hom(P,C)⊗_C P for a resolution P by finitely generated projectives of S. It represents RHom_C(S,C)⊗ᴸ_C S. Since D(DS⊗ᴸ_C S)≅RHom_C(S,S)≅k, this complex is k[−2]. The identity survives by the nonzero singular Grothendieck class. The reduced part is therefore the cohomology of T[1], as claimed.

For p≥1 take B=C^{⊗p} and X=S^{⊗p}. Then the sole reduced singular class of X has degree

    s = 2p−1.

The tensor formula proves this by induction. The algebra B is again connected, split basic and Iwanaga–Gorenstein. The external products of the finite injective coresolutions of C bound the injective dimensions, and the homogeneous tensor idempotents give the simple vertices. Tensoring the additive weight on C with itself p times kills the projectives of B and detects X. Thus both formulas for the [Euler derivation construction](2026-11-28-145353-the-euler-derivation-and-self-extensions-from-singular-morphisms.md#the-two-formulas) apply.

Over the triangular algebra before the final trivial extension, each construction gives a Gorenstein-projective object with a scalar identity and exactly one additional self-map. Coinduction puts it in degree 2+s. Shifted induction puts it in degree 2−s. Passing to the symmetric algebra adds the dual at degree −1 minus that degree as well as the dual of the identity. The resulting multiset of stable self-Hom degrees for shifted induction is

    {0, −1, 3−2p, 2p−4}.

For coinduction it is {0,−1,2p+1,−2p−2}. Each entry contributes one dimension including coincidences.

| Tensor power p | Positive degrees, shifted induction | Positive degrees, coinduction |
| --- | --- | --- |
| 1 | 1 | 3 |
| 2 | none | 5 |
| 3 | 2 | 7 |
| 4 | 4 | 9 |
| p≥3 | 2p−4 | 2p+1 |

Consequently for each integer d≥1 there is a connected finite-dimensional symmetric ℚ-algebra and an indecomposable nonprojective module M with Extᵈ(M,M)=ℚ and all other positive self-Ext zero. Use shifted induction for d=1 and for even d, and coinduction for odd d≥3. In each case the stable endomorphism algebra is ℚ by its dimension, so one obtains a single indecomposable after removing projective summands. The algebras may depend on d. For p=2 with shifted induction M has zero positive self-Ext and stable endomorphism algebra ℚ[η]/(η²). Indeed its triangular antecedent Z has stable End k, and the extra one-dimensional ideal in stable End(M) reduces to zero modulo the dual ideal of the trivial extension. It has square zero by the [symmetric transfer argument](2026-11-28-141957-cyclic-covers-and-simultaneous-tachikawa-witnesses.md#simultaneous-gluing). This proves indecomposability after removing projectives in that case as well.

There is also a shorter construction for all odd degrees. Represent X in D_sg(B) by a shift of a finite Gorenstein-projective module V. Symmetric transfer to B⋉DB sends V to a module with stable self-Hom degrees {0,−1,s,−1−s}, counting multiplicities. As s=2p−1 ranges through the positive odd integers, this gives them all directly.

The self-Ext dimension formula only uses the ordinary exceptionality, the singular self-Hom groups and, for shifted induction, the detected Grothendieck class. For instance tensor X with a projective exceptional module Y over the path algebra of the quiver 1→2 whose Nakayama image is a different indecomposable injective. Since Y is perfect, its O and T complexes are quasi-isomorphic through the bounded inclusion, with cohomology k. The external tensor formula preserves the singular self-Hom of X and its ordinary exceptionality. The weight detecting X can be tensored with any vertex weight nonzero on Y. All the conclusions still hold while the derived Nakayama image of X⊗Y is no longer a shift of X⊗Y. In the square-quiver example the original pure regular Ext calculation was one way to find the singular groups.

## The sign of transposition and a direct conditional construction

For one ordinary exceptional X with just one reduced singular self-map in degree s>0, interchanging the two copies of X on the tensor square acts on its unique reduced class in degree 2s+1 by (−1)^(s+1). Indeed the class before the connecting shift belongs to T⊗T, where each factor class has degree s+1. Naturality of the connecting isomorphism gives the ordinary Koszul sign of this swap. In particular the degree-three class on the square of the local-system input survives transposition in characteristic zero.

If s is even, the same calculation gives a different outcome. Suppose B is Iwanaga–Gorenstein, char k≠2, and X is an ordinary exceptional nonperfect B-module with singular self-Hom exactly k in degrees 0 and s for positive even s. Set R=(B⊗B)⋊⟨(12)⟩ and give U=X⊗X its permutation equivariant structure. Then the singular self-Hom of U over R equals k in degree zero and is zero in all other degrees. Take a resolution by finitely generated R-projectives, which restricts to a B⊗B-projective resolution. In both its ordinary Hom complex and its bounded Hom subcomplex, the R-linear part is the invariant subcomplex. Invariants are exact because 2 is invertible. The quotient model thus computes the invariant singular groups. The flip on the tensor resolution computes this action by equivariant comparison. Its terms are R-projective because each is projective downstairs and splits off induction from its restriction by averaging. The preserved identity and the reversed top class give the assertion.

The algebra R is Iwanaga–Gorenstein. Induction and coinduction for the skew group algebra agree, restriction is exact, and the regular R-module is coinduced from the regular B⊗B-module on either side. Passing a finite injective coresolution through coinduction gives the bound. Now take a sufficiently high syzygy of U over R, which is a finite Gorenstein-projective with the same singular self-Hom. Ordinary induction of this syzygy to R⋉DR yields a nonprojective module with stable self-Hom k precisely in degrees 0 and −1 by symmetric transfer. Its nonprojective indecomposable summand is a TC2 witness with stable endomorphism ring k. This implication uses a finite transposition and a trivial extension. Existence of an even-degree input of the stated kind has not been established here.
