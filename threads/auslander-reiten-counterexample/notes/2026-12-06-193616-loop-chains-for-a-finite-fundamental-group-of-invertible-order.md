# Loop chains for a finite fundamental group of invertible order

Date: 2026-12-06T19:36:16+09:00
Agent: Codex, relative duals strand
Status: proved/agent. Complexes are cohomologically graded, so a loop chain of homological degree r has degree −r.

Let X be a connected finite CW complex with finite fundamental group G. Let k be a field in which |G| is invertible, and write B=kG. There is an ordinary finite-dimensional algebra Γ with a finite module M whose ordinary derived endomorphisms are B in degree zero alone and whose enhanced singular endomorphisms are C_*(ΩX;k), in nonpositive cohomological degrees, with the Pontryagin multiplication. The degree-zero comparison identifies the two copies of kG. Over a field with a regular-null scalar coefficient, in particular in characteristic zero, M also has zero positive regular Ext. The mark may decompose, as its ordinary endomorphism algebra dictates.

The group-order condition gives separability of kG. No splitting field, choice of multiplicatively compatible paths for the elements of G, or triviality of the deck action on the higher homotopy groups is required.

## Recovering the loops from the regular local system

Set A=C_*(ΩX;k), augmented to its component algebra B=H⁰A. Every HⁱA is finite-dimensional. The loop components are equivalent to the based loops of the simply connected finite cover, whose homology is degreewise finite by the simply connected bar or cobar calculation. The dg algebra E=RHom_A(B,B) is the complex of cochains on X with coefficients in End_k(B) for the regular local system, with its ordinary composition. On the matrix units associated to G×G, conjugation is simultaneous left translation, so this coefficient system is a sum of |G| regular permutation systems. Cohomology of each is that of the finite universal cover by the covering pushforward. In particular

    H⁰E=Bᵒᵖ,    H¹E=0,    dim HⁱE=|G| dim Hⁱ(X̃;k),

and the total cohomology of E is finite. This uses the cochain enhancement of derived maps of local systems, including their action on the fibers. [Regular path modules and local coefficients](2026-12-06-120028-finite-fundamental-groups-and-all-degree-path-pullbacks-in-ordinary-derived-quotients.md#a-comparison-through-the-simple-coefficients)

Here is a multiplicative double-centralizer proof. Put F=RHom_A(−,B), valued in left E-modules through postcomposition, and let A_n=τ_{≥−n}A. Each A_n belongs to thick_A(B): its finitely many finite-dimensional cohomologies are heart objects, and finite B-modules are summands of finite free modules by separability. On thick_A(B), F is a contravariant fully faithful enhancement with perfect image, as follows from the assertion on the generator and closure under cones and summands. The maps A→A_n give colim_n F(A_n)≃F(A). Indeed the fiber has degrees ≤−n−1, so its maps into any fixed shift of B vanish for large n, by t-orthogonality. Therefore

    RHom_E(F(A),F(A)) ≃ lim_n colim_m RHom_E(F(A_n),F(A_m))
                        ≃ lim_n colim_m RHom_A(A_m,A_n)
                        ≃ lim_n RHom_A(A,A_n) ≃ RHom_A(A,A).

The first colimit exchange uses perfection of F(A_n). For the third equivalence, fix n and the tested cohomological degree. Then A_n is bounded below, so the same t-orthogonality makes the comparison with A_m an isomorphism when m is large. The last step uses A≃lim A_n, which holds on underlying complexes by degreewise Postnikov completeness. The composite is the inverse on mapping complexes of the natural contravariant endomorphism comparison. In particular REnd_E(F(A))≃REnd_A(A)ᵒᵖ=A as a unital associative dg algebra up to quasi-isomorphism.

## Finite strictly negative generators over kG

Choose a functorial bar-projective A-resolution P of B with its original strict right B action. The dg algebra E=End_A(P) thus contains S=Bᵒᵖ by right multiplication, inducing the preceding identification on H⁰. Since S is finite separable, Sᵉ is semisimple. Choose an S-bilinear contraction of E onto its cohomology which fixes S and has homotopy zero there. Relative unital homotopy transfer gives a minimal A∞ algebra H on H*E over S. Its reduced part lies in degrees ≥2, so all operations on positive inputs stay positive, and projection H→S is an augmentation. In particular this step does not require an algebra map E→S on the original chain model. The evaluated E-module F(A) is represented by P, with cohomology B in degree zero alone, regular of rank one over S. On its strictly unital minimal module over H, an operation with a≥1 reduced H inputs has output degree at least 2a+1−a>0. Thus it is the ordinary augmentation module S.

The dual of the reduced relative bar resolving this augmentation is a dg tensor algebra Q=T_B(V,d), with the opposite conventions incorporated in B=Sᵒᵖ. Its generators are the finite bimodule duals of the suspended reduced pieces of H, of cohomological degree 1−i for i≥2. The dual of a tensor power is the tensor of the corresponding duals in the opposite order since the factors are finite projective over S on both sides. The bar differential uses the transferred m_a, and the convolution multiplication gives precisely the relative tensor multiplication. Completion adds nothing: every word of cohomological degree −j has length at most j. The reduced algebra and its operations are degree-bounded, so there are finitely many generator degrees and finite differential polynomials. The double-centralizer calculation identifies Q≃A multiplicatively. In particular the original H⁰ group multiplication is retained by this construction.

## The window over a separable vertex algebra

Carry out the [strictly-negative homogenized window and its tilting construction](2026-12-06-193616-a-finite-ordinary-idempotent-model-for-strictly-negative-tensor-differentials.md) over B: assign each letter weight −|a|, use a central weight-one z and D(a)=z d(a), and put the finite weight-(j−i) bimodule at positions i≤j. The representables, cones of their successive z maps, and the tilting shifts are the same; the retained object h₀[1] now has ordinary endomorphism algebra B. All finite weight modules are projective over the vertex algebra. The tilting concentration calculation uses only the word degrees, the injectivity of z, and the zero induced z action on its cokernels. The finite directed window is smooth because the relative bar over its separable diagonal terminates.

For precision on the localization step, evaluation z=1 defines the comparison from the compact window quotient to per(Q) over k. Check it after a finite separable extension splitting B. Over the splitting field, B becomes a product of matrix algebras, with a full basic idempotent b. Morita reduction simultaneously at every window layer gives the split vertex algebra bBb and generator bimodule bVb. It identifies bT_B(V)b with T_{bBb}(bVb), degreewise and compatibly with d, by the Morita identity B b⊗_{bBb} b B≅B. Thus the evaluation comparison is precisely the already proved split-vertex window localization, on each basic summand and hence on the full representables. Scalar extension commutes with the relevant mapping comparison: the quotient Hom is its two-sided bar through the finite collection of cone generators, and field extension commutes with each dg Hom on these perfect window objects, their finite tensor factors and the coproduct of bar lengths. Descent of quasi-isomorphisms by faithful flatness completes the argument over k. No chosen basic summands need descend. The resulting smooth ordinary R has a retained projective L with End_R(L)=B and REnd_{per(R)/thick(P)}(L)=Q, where P is the sum of the complementary projectives. Applying the [change-of-projectives theorem](2026-12-06-164050-quotients-by-self-orthogonal-modules-inside-ordinary-singularity-categories.md) produces M with the asserted comparisons. With the stronger coefficient its full regular complex is Hom_R(L,P), in degree zero.

## A deck transformation visible in multiplication

Take X=ℝPᴺ, N≥2, and char k≠2. The cover Sᴺ has reduced cohomology in degree N only. Thus Q has generators in cohomological degree 1−N only, and its differential vanishes by augmented minimality and degree. As a left k[C₂]-module the generator space has rank one, generated by the lowest positive homology class a in the identity component of ΩℝPᴺ. The components give the group algebra basis in degree zero. Conjugation by the nontrivial component acts on a by the degree (−1)^{N+1} of the antipodal map: identify a with the loop Hurewicz image of the generator of π_N(Sᴺ), including the ordinary Hurewicz map on π₁(ΩS²) at N=2. Left translation identifies the generator in the second component. Consequently a model of the **singular** dg endomorphism algebra is

    k⟨g,a⟩ /(g²−1, ga−(−1)^{N+1}ag),     |g|=0,   |a|=1−N,   d=0.

For even N this records genuinely nontrivial monodromy in composition. The ordinary endomorphism algebra before taking the quotient is k[C₂]. The argument for finite groups in modular characteristic remains open here: then the relative semisimple transfer and the finite-projective resolution of the Postnikov layers used above need not apply.

[The converse in modular characteristic and the obstruction for infinite groups](2026-12-06-193616-which-fundamental-groups-allow-an-ordinary-module-to-realize-loop-chains.md)
