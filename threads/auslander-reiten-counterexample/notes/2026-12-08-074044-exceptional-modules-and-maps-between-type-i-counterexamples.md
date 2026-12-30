# Exceptional modules and maps between Type I counterexamples

Date: 2026-12-08T07:40:44+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent review and owner check are outstanding.

Let k be a field of characteristic zero. All modules are finite left modules unless a right action is specified. Put D = Homₖ(−,k). A module U over R is exceptional if End_R(U) = k and Extⁱ_R(U,U) = 0 for all i > 0. For modules M,N over A put

    S_Aⁿ(M,N) = Hom_{D_sg(A)}(M,N[n]).

Here D_sg(A) is the bounded derived category modulo bounded complexes of projectives, up to quasi-isomorphism. For Gorenstein-projective modules, S⁰ is ordinary Hom modulo maps through projectives and Sⁱ is ordinary Extⁱ for i > 0.

## The theorem for ordinary modules

Let R be a finite-dimensional split basic k-algebra of finite global dimension. There exist a finite-dimensional nonnegatively graded algebra Λ and a finite graded Λ-R-bimodule K, projective as a right R-module. Give R degree zero and put Z_U = K ⊗_R U. Then Z is an exact functor to finite graded Gorenstein-projective Λ-modules. The following assertions concern maps after forgetting the internal grading.

1. Every nonzero U gives a nonprojective Z_U. We have Extⁱ_Λ(Z_U,Z_U ⊕ Λ) = 0 for every i > 0 if and only if Extⁱ_R(U,U) = 0 for every i > 0 and End_R(U) is semisimple.
2. Suppose that Extⁱ_R(U,U) = 0 for all i > 0. Put H = End_R(U) and let J be its Jacobson radical. The singular self-maps of Z_U, as vector spaces, are DH, H, J and DJ in degrees −1, 0, 1 and 2 respectively, and zero in every other degree. The identification in degree zero is induced by Z and respects composition. In particular every exceptional U gives exactly one scalar self-map in each of degrees 0 and −1. Conversely, these two scalar groups and vanishing in all other degrees imply that U is exceptional.
3. If R is hereditary, then for **all** finite R-modules U,V there are isomorphisms natural in both modules,

       S_Λ⁰(Z_U,Z_V) ≅ Hom_R(U,V),
       S_Λ⁻¹(Z_U,Z_V) ≅ D Hom_R(V,U).

   The first isomorphism is inverse to the map induced by Z. In the second, a choice of a generator of one fixed one-dimensional k-space is understood. Thus composition with an ordinary map acts by dual composition on the groups in degree −1. In every positive degree the functor induces an injection on ordinary Ext, for arbitrary R as in the theorem.

The same Λ and K work for all U. One may take Λ₀ to be a product of 32 copies of R. For R = k and U = k this gives the graded two-Kronecker-factor example up to projective summands. The construction starts with two ordinary representations of the Kronecker quiver. The simple obtained from them has nonzero second Ext into its regular algebra.

There are no ARC counterexamples over the input algebra R. Indeed a module of positive finite projective dimension p has Extᵖ_R(U,R) ≠ 0. In a minimal resolution the last differential has image in the radical of its target. Every composite from that differential to R therefore lands in rad R, while the last nonzero projective admits a map to R with image outside rad R.

## A single map of bimodules gives the functor

Let B be a finite-dimensional split basic algebra of finite injective dimension on both sides. Take a linear combination ℓ of the vertex dimensions which vanishes on the projectives. Put E = B ⋉ DB, with B in weight zero and DB in weight one. An ordinary B-module becomes an E-module via E → B. This weight is separate from any grading on B. Put I = E ⊗ᴸ_B E. In the graded singularity category of E-bimodules put Y = I[−1]⟨−1⟩, where ⟨j⟩ raises the weight by j. Give P = E ⊗ₖ k[ε]/(ε²) its ordinary left action and the right action twisted by e ↦ e(1+ε)ʷ for e of weight w.

Use the map g:P → Y induced by the weighted trace. Its adjoint after restriction on the left is the composite of the ε-coefficient λ with the bimodule trace class ω:B → DB[−1] tensored with E. In particular g is specified before taking any module. There is a finite graded E-bimodule F, projective on both sides, in a stable triangle F → P → Y → F[1]. Indeed E is symmetric, I is perfect on each side, and a representative of g becomes a surjection after adding a projective bimodule. Take its kernel. [Trace, adjunction and the kernel](2026-11-28-162132-singular-traces-and-the-connecting-bimodule.md#the-bimodule-for-the-first-variation) · [Singular Serre duality, Benson–Iyengar–Krause–Pevtsova, §2](https://arxiv.org/abs/1905.01506v1)

There is a simultaneous lift of the constant component, including its right B-action. To see this, let T be B as an E-B-bimodule, with E acting by the quotient. Then P ⊗_E T is the direct sum T ⊕ εT as bimodules. Let α:T → P ⊗_E T be inclusion of its constant summand. We claim that (g ⊗ᴸ_E T)α is zero in D_sg(E ⊗ Bᵒᵖ). Under left coinduction adjunction it is the composite

    Res T → Res(P ⊗_E T) → Res T → DB ⊗ᴸ_B Res T[−1],

with the internal weight normalized as in Y. The first map is Res α, the second is λ ⊗_E T and the last is induced by ω. The first two compose to zero already as ordinary B-bimodule maps. This proves the claim. To justify the adjunction with the right action retained, E is perfect as a left B-module, so left coinduction commutes with derived tensor on the right here. Restriction and coinduction preserve perfect bimodules, as is seen on the free generator, with the free right factor adjoined throughout. Tensoring over E with T takes right-E-perfect complexes to bounded complexes and perfect E-bimodules to perfect E-B-bimodules, since T is right B-free. These facts give the indicated adjunction and composite in the quotient.

By the triangle for F, take a homogeneous lift v:T → F ⊗_E T of α in D_sg(E ⊗ Bᵒᵖ). Put

    Λ = ( E  0 ),       i(M) = (M, F ⊗_E M, id),       j(M) = (0,M).
        ( F  E )

A Λ-module is an arrow F ⊗_E M → N. Apply j to v and then use the inclusion j(F ⊗_E T) → i(T). Take the cone of the resulting map j(T) → i(T) in D_sg(Λ ⊗ Bᵒᵖ), and denote it by L. Both column functors preserve perfect bimodules. The two endpoints are perfect on the right B-side. The cone has a bounded representative perfect on that side as well. Indeed, in a roof whose denominator has perfect bimodule cone, restriction to the right preserves perfectness. Taking the mapping cone in the roof therefore keeps the same right-sided bound.

Derived tensor with this representative gives an exact functor

    Φ : Dᵇ(B-mod) → D_sg(Λ),       M ↦ L ⊗ᴸ_B M.

Perfect Λ-B-bimodules evaluate to perfect Λ-complexes at every bounded M, by evaluation on the free bimodule. Thus a different representative of L gives an isomorphic functor. There is a choice of v. All the formulas below hold for each such lift. At M the defining triangle is the triangle of the two columns with arrow induced by v_M. In particular the first vertex of Φ(M) is the inflated M in D_sg(E). The lifts commute with every derived map of B-modules since they come from a bimodule morphism. This last assertion is needed in degrees in which several lifts exist.

The algebra Λ has injective dimension at most one on each side. A module with both vertex modules projective over E has a projective presentation of length one from its two columns. Apply this on both sides to DΛ, using symmetry of E and separate projectivity of F. If B has a nonnegative grading with B₀ of finite global dimension, all the constructions admit a second grading. Give b ∈ Bⱼ bidegree (j,0) and D(Bⱼ) bidegree (−j,1). In a homogeneous basis each Casimir summand pairs a vector with its dual. Since the weighted sum of vertex idempotents has degree zero, the trace class is homogeneous of degree zero in the first coordinate. The symmetry of E has bidegree (0,1). Thus g, α and the lift can be taken homogeneous with the indicated weight shift on Y. Add a sufficiently large multiple of the second coordinate to the first and raise the lower-left entry by a constant, shifting the target vertex at the same time. This gives Λ₀ = B₀ × B₀ with all degrees nonnegative. [The two gradings and the finite kernel](2026-12-08-000547-two-positive-singular-classes-give-a-graded-arc-module.md#preserving-the-nonnegative-grading)

## Maps between two modules

Let M,N be ordinary B-modules. Put Oⁿ = Extⁿ_B(M,N), extended by zero for n < 0, and Wⁿ = D S_B⁻ⁿ(N,M). For each n let μⁿ:Oⁿ → Wⁿ be the map given by g on the ε component. In degree zero it takes f to the functional u ↦ t_N(fu), where t is the singular trace induced by ℓ. On ordinary endomorphisms this is the weighted matrix trace. There is a natural direct sum and a natural short exact sequence

    S_Λⁿ(ΦM,ΦN) ≅ Oⁿ ⊕ Aⁿ,
    0 → coker μⁿ⁻² → Aⁿ → ker μⁿ⁻¹ → 0.                         (1)

Here the inclusion of Oⁿ is induced by Φ. Composites of any two members of the spaces A, with matching source and target and arbitrary degrees, are zero.

To prove (1), denote by Hⁿ the stable E-maps from M to N[n], summed over all weights. Its weight-zero part is Oⁿ, by inflation. In nonnegative degrees a graded projective resolution has generators of nonnegative weight, and its weight-zero part is a B-projective resolution. In degree zero, any map from an inflated module to an E-projective has image in the DB part of a free module, which maps to zero in an inflated target. In negative degrees the symmetric stable pairing over E pairs weight w with weight 1−w in degree −1−n in the opposite direction. All weights in nonnegative degree are at most zero. Hence there are no weight-zero maps in negative degree. Stable duality and left induction adjunction identify the maps from M to (Y ⊗_E N)[n] with Wⁿ, entirely in weight zero. [Weight calculation and shifted induction](2026-11-28-145353-the-euler-derivation-and-self-extensions-from-singular-morphisms.md#the-weights-in-stable-hom)

Put Vⁿ = Hom_st,E(M,(F ⊗_E N)[n]), and let π:Vⁿ → Hⁿ ⊕ εHⁿ be induced by F → P. The first triangle gives ker π = coker μⁿ⁻¹ in weight zero. Its image in that weight is Oⁿ ⊕ ε ker μⁿ, since g kills all constant components by the simultaneous lift. In nonzero weight π is an isomorphism.

The long exact sequence for maps between the two column cones has connecting map

    Δⁿ : Hⁿ ⊕ Hⁿ → Vⁿ,       (f,h) ↦ F(f)v_M − v_N[n]h.

Indeed maps from a first column to a second column vanish in every degree, and maps in the other direction are stable maps into F ⊗_E N. This is the two-object form of the orthogonal-triangle exact sequence, also obtained by taking the two corners for M and N in the sequence for M ⊕ N. [Hongxing Chen, §2, endomorphisms of an orthogonal triangle](https://arxiv.org/abs/2611.12176v1)

For maps of weight w, πΔⁿ(f,h) = (f−h,wf), since the action of P on f is (1+ε)ʷf. For w ≠ 0 this is invertible in characteristic zero. At weight zero, every f comes from the bounded derived category. Naturality of v gives Δⁿ(f,f) = 0, including when Wⁿ⁻¹ is nonzero. Hence ker Δⁿ is precisely the diagonal Oⁿ. Its lift to maps of cones is Φ on Oⁿ. The image of Δⁿ in weight zero projects isomorphically onto the constant Oⁿ. Dividing Vⁿ by this image gives an extension of ker μⁿ by coker μⁿ⁻¹. The column sequence identifies Aⁿ with coker Δⁿ⁻¹. This proves (1). The maps in this cokernel factor through the boundary of the source triangle and the inclusion in the target triangle. The reversed composite of that inclusion and its own boundary is zero, proving the assertion on products. All maps in (1) commute with ordinary maps in M and N by the bimodule construction. In particular the isomorphisms obtained when only one term remains are natural.

## Finite global dimension in the coefficient algebra

There is a general version of the input to the theorem. Let B′ be a finite-dimensional split basic, two-sided Iwanaga–Gorenstein algebra, nonnegatively graded with (B′)₀ of finite global dimension. Let X be a finite graded ordinary exceptional B′-module. Suppose S⁰_B′(X,X) = k·id, and that its other singular maps form a nonzero graded vector space V concentrated in degrees at least three. Take a vertex weight ℓ′ which kills the projectives and has ℓ′(X) = c ≠ 0. In this generality the negative self-maps in assertion 2 become D(V²⁻ⁿ ⊗ H) for n < 0. For hereditary R and V a line in degree d ≥ 3, the second group of assertion 3 occurs in degree 2−d.

Put B = B′ ⊗ R and X_U = X ⊗ U. Give R the trivial grading. Use the weights of ℓ′ times the all-ones vertex weight on R. They kill every projective of B and evaluate on the endomorphism id_X ⊗ f as c Trₖ(f). Both regular B-modules have finite injective dimension by tensoring finite injective resolutions. Its degree-zero algebra has finite global dimension by the tensor-product resolutions of its simple modules. With E and Λ constructed from this B, put Z_U = Φ(X_U) for the moment.

This assignment has an exact representative on ordinary modules. Evaluate the cone bimodule L at X ⊗ R, retaining the right R-action, to obtain an object of D_sg(Λ ⊗ Rᵒᵖ). This evaluation descends on the right-B-perfect subcategory since X ⊗ R is right R-free. The algebra Λ ⊗ Rᵒᵖ is Iwanaga–Gorenstein by tensoring finite injective resolutions. Represent the object by a finite graded Gorenstein-projective Λ-R-bimodule K. Indeed a high graded syzygy is Gorenstein-projective, and the inverse syzygies exist in the graded stable category of Gorenstein-projectives. One can take the projective coresolutions there by dualizing graded projective resolutions of the module dual into the regular algebra.

Every cycle in a complete projective resolution of K is right R-projective. It is a syzygy of arbitrarily high order over R, which has finite global dimension. The resolution therefore stays exact on tensoring with any U, and its terms become Λ-projectives. Every acyclic complex of Λ-projectives is totally acyclic since Λ has finite injective dimension as a left module. This proves that K is right R-projective and K ⊗_R U is Gorenstein-projective. Different representatives of the bimodule object give isomorphic evaluations in D_sg(Λ), by right perfection and the free bimodule test. Associativity of derived tensor shows that K ⊗_R − induces U ↦ Φ(X_U), also on derived maps.

For U,V′ over R put Eⁿ_{UV′} = Extⁿ_R(U,V′), extended by zero in negative degrees. In (1) for X_U,X_V′ we have

    Oⁿ = Eⁿ_{UV′},
    Wⁿ = D(E⁻ⁿ_{V′U} ⊕ ⨁_{s≥3} Vˢ ⊗ E⁻ⁿ⁻ˢ_{V′U}).

Indeed the ordinary derived Hom factors by the external product. Take bounded resolutions by finite projectives over R. Every map of these resolutions has finite support. By the comparison of finite-support and full Hom, the singular derived Hom factors as singular Hom over B′ tensored with ordinary Hom over R. This identification is natural in the R-modules. [External product on ordinary and singular maps](2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md#the-external-tensor-product-in-singularity-categories) · [Chen–Wang, §4, the Vogel model](https://arxiv.org/abs/2312.12138v1)

The spaces Oⁿ and Wⁿ overlap only at n = 0. The sole possibly nonzero comparison μ is therefore

    Hom_R(U,V′) → D Hom_R(V′,U),       f ↦ (g ↦ c Trₖ(fg)).

If U is nonzero its identity survives by (1). If U has a positive self-extension it also survives by (1). Suppose now that U has no positive self-extensions. At U = V′ the kernel of μ⁰ is the Jacobson radical J of H = End_R(U), and its cokernel is DJ by symmetry of the trace form. Here are the details over an arbitrary field of characteristic zero. The action of H on U is faithful. Each element of J gives trace zero after multiplication by any element of H, by nilpotence of J. Extend scalars to an algebraic closure. The radical extends to the radical there since the semisimple quotient is separable. In a composition series of the extended H-module U each simple matrix block occurs with positive multiplicity. Otherwise a lift of a nonzero primitive idempotent of the missing block would act trivially on every composition factor, hence nilpotently on U. Its idempotence and faithfulness exclude this. The induced trace pairing on each matrix block is the matrix trace pairing times its positive multiplicity and the nonzero c. This is nondegenerate in characteristic zero. Descending the kernel gives the assertion.

Formula (1) now gives H in degree zero, J in degree one, DJ in degree two and D(V²⁻ⁿ ⊗ H) in each negative degree. All degrees above two vanish. This proves the criterion and its converse, since Extⁱ_Λ(Z_U,Λ) = 0 by Gorenstein-projectivity. For hereditary R, Eⁱ_{V′U} = 0 for i ≥ 2. In degree zero the two extra terms of (1) vanish. If V is concentrated in degree d, with d ≥ 3, only W⁻ᵈ = D(Vᵈ ⊗ Hom_R(V′,U)) contributes to degree 2−d. This proves the asserted naturality of the negative dual with both actions. The starting X has a nonzero positive Ext into B′. Indeed, if its positive Ext into B′ vanished, RHom_B′(X,B′) ⊗ᴸ_B′ X would have no positive cohomology. The finite-support comparison would then identify its positive ordinary and singular self-maps, contrary to V ≠ 0.

## The two Kronecker factors and an infinite family with its maps

Let H₀ be the path algebra of the two-arrow Kronecker quiver. Fix the automorphism θ which fixes the first arrow and doubles the second. Put T₀ = H₀ ⋉ (DH₀)θ. Inflate the two right representations with one-dimensional vertex spaces and arrow maps (1,1) and (1,3) to T₀. Denote them by V₁,V₃. Put C = End_{T₀}(T₀ ⊕ V₁ ⊕ V₃) and let S be the simple left C-module at V₁. The rank-one calculation gives S exceptional, RHom_C(S,C) ≃ DS[−2] and just one additional singular self-map, in degree one. The weight (1,1,−2,−2) kills the projectives and takes value −2 on S. The recorded grading gives C₀ = k⁴. These statements hold in characteristic zero, since 1 and 3 remain in distinct doubling orbits. Equivalently, the rational resolutions and their Hom complexes extend over k. [The resolutions, the grading and the tensor square](2026-12-08-000547-two-positive-singular-classes-give-a-graded-arc-module.md#two-kronecker-representations-over-the-rationals)

Take B′ = C ⊗ C and X = S ⊗ S. The finite-support complexes tensor, and passing to the reduced singular maps shifts once. Hence V is a line in degree 1+1+1 = 3, and c = 4. The degree-zero algebra of B′ is k¹⁶. Thus Λ₀ is a product of 32 copies of R. The regular dual of the intermediate module X_U is (DX)[−4] ⊗ₖ RHom_R(U,R). For nonzero U the second factor is nonzero by perfect duality over R. Thus X_U has a nonzero positive Ext into B. This proves the theorem from ordinary inputs.

For an example with nonidentity maps, take R itself to be the Kronecker path algebra. Let L_n = k[x,y]_n for n ≥ 0, with L_n = 0 for n < 0. Take P_n, n ≥ 0, to be the representation L_{n−1} ⇉ L_n given by multiplication by x and y. Then

    Hom_R(P_m,P_n) = L_{n−m}.

Indeed, for m = 0 a map is specified by the image of 1 in L_n. For m ≥ 1, let a_i be the images under the source map of the monomials x^{m−1−i}yⁱ. Commuting with both arrows gives y a_i = x a_{i+1}. Since x and y are relatively prime, a₀ is divisible by x^{m−1}. The equations give a_i = x^{m−1−i}yⁱ h for a unique h in L_{n−m}. If n < m the maps vanish. The target map is determined on xL_{m−1}+yL_{m−1} = L_m. This also shows that composition is multiplication of polynomials. The Kronecker Euler form of (m,m+1) with itself is one. The quiver is hereditary, so the scalar endomorphism ring implies that P_m is exceptional.

Consequently the Z_{P_n} are pairwise nonisomorphic in the singularity category, and each is a graded Type I counterexample with just the scalar identity and its degree −1 dual. Their maps of degree zero from index m to n are the polynomials L_{n−m}. Their maps of degree −1 in the opposite direction are D L_{n−m}. In particular the two maps x,y from index 0 to 1 give two dual maps back in degree −1. The two factorizations of xy from index 0 to 2 agree. A regular Kronecker representation with arrow maps (1,λ) has a first self-extension, by its dimension vector and scalar endomorphisms. Its image has a first self-extension over the same Λ. The bimodule K itself, viewed as a left Λ-module, has a two-dimensional first self-extension space. Indeed K = Z_R, and the Jacobson radical of End_R(R) is spanned by the two arrows.

The family also has short exact sequences of ordinary Λ-modules. In each vertex the homogeneous pieces of the Koszul sequence of x,y give

    0 → P_n → P_{n+1} ⊕ P_{n+1} → P_{n+2} → 0,       n ≥ 0,

with maps (−y,x) and (x,y). This sequence is nonsplit since Hom_R(P_{n+2},P_{n+1}) = 0. Applying K ⊗_R − gives a nonsplit short exact sequence with terms Z_{P_n}, two copies of Z_{P_{n+1}}, and Z_{P_{n+2}}. Exactness follows from right projectivity of K, and nonsplitting follows from the injection on Ext¹.

## Canonical implications

The singular trace gives an exact tensor functor from any split basic finite-dimensional algebra of finite global dimension in characteristic zero. Exceptionality of an ordinary module is equivalent to the scalar Type I pattern for its image. Over hereditary algebras this identifies the whole category of ordinary modules in degree zero and the dual of the opposite Hom in degree −1. The construction uses the same ordinary Kronecker factors as the one-object calculation. Functoriality here concerns modules over a fixed input algebra.
