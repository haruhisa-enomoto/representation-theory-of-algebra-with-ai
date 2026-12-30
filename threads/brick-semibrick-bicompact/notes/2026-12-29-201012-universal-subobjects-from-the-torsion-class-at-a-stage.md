# Universal subobjects from the t-modules at a stage

Date: 2026-12-29T20:10:12+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Use the conventions of [coind universal](2026-12-29-201012-killing-extensions-from-all-modules-of-late-stages.md), the finite HRS heart h=f[1]*t over B, and the stages S⊆F of the minimum model. Write Dₖ for k-duality. No independent audit or owner check.

## A simultaneous construction on the heart

For X∈h and a stage S with Hom_B(S,H⁻¹X)=0, put

    E_S(X)=H⁰ RHom_B(S,X),      D_S(X)=t E_S(X).

This condition holds for every sufficiently late stage. Evaluation gives a **monomorphism in h**

    D_S(X) → X

which is universal for maps to X from S-modules in t. This is the largest subobject in h of X which is an S-module in t. The subobject is essential. Indeed the image of any morphism from any such module lies in D_S(X), even if the morphism is not monic. The construction is natural on the indicated objects and preserves kernels whenever the three objects satisfy the vanishing. Use the dual construction to obtain the universal quotient X→G_S(X) with G_S(X) shifted from S-modules in f. Its kernel is superfluous.

For S⊆S', D_{S'}(X) is an h-subobject of D_S(X). Dually X→G_{S'}(X) factors through X→G_S(X).

### Proof

For an S-module Y, derived adjunction gives

    Hom_{D(B)}(Y,X) ≅ Hom_S(Y,E_S(X)),

since RHom_B(S,X) has no negative cohomology. This is also the elementary degree-zero truncation of coinduction on a bounded below injective resolution. For Y∈t with S-action the last term equals Hom_B(Y,D_S(X)) by the stage signs. The evaluation is the map to X corresponding to the inclusion D_S(X)⊂E_S(X).

Every nonzero finite object Z of h receives a nonzero map from all sufficiently long positive labels. This is [the heart simple theorem](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md) on the opposite side, applied to (Dₖ Z)[1] in the opposite heart and DₖY for long positive Y. If the kernel of the evaluation in h were nonzero, choose such a label Y admitting S mapping nontrivially to the kernel, contradicting injectivity of the displayed representing isomorphism. The same argument applied to an arbitrary nonzero subobject of X proves essentiality. The stage comparison and naturality follow from universality.

For the kernel assertion use that the category of S-modules in t is closed under h-kernels of maps between its objects. In fact such maps are S-linear. Their h-kernel is the ordinary torsion radical of the ordinary kernel, thus an S-module by the stage property. Yoneda on the representing category now gives the assertion. Dualize in the opposite heart.

### The two endpoint cases

For X=N[1] with N∈f this is exactly the extension (1) of [coind universal](2026-12-29-201012-killing-extensions-from-all-modules-of-late-stages.md), viewed as the h-subobject D_S(X)→N[1]. For X=P∈t the map t Hom_B(S,P)→P is ordinary evaluation. Its h-monicity says that its ordinary kernel belongs to f. It need not be an ordinary embedding. For a positive label P it is ordinary epic, since a sufficiently long positive label mapping nontrivially to P admits S and maps onto P. More generally the ordinary image contains the sum of the images of positive labels in P, by precomposing with such epimorphisms from sufficiently long positive labels.

## A numerical formula on modules of injective dimension at most one

For N∈f with injective coresolution 0→N→I⁰→I¹→0 and Hom_B(S,N)=0 one has

    D_S(N[1])=E_S(N[1]),

and this is an injective S-module. Indeed applying Hom_B(S,−) gives an injection of injective S-modules, which splits, so the cokernel is injective and its restriction lies in t by the regular signs. If I¹−I⁰ has injective multiplicities g_i at vertices e_i of B, then

    p(D_S(N[1])) = Σ_i g_i θ[Dₖ(e_i S)].

This follows by applying Hom_B(S,−) to the displayed coresolution, since Hom_B(S,Dₖ(e_i B))=Dₖ(e_i S). In particular the limiting length on such modules is the linear form given by the limiting right regular weights. There is an opposite formula for universal quotients on t-modules of projective dimension at most one. The upper and lower generators used for [the interval limit calculation](2026-12-13-024816-projectively-trivial-maps-in-the-finite-tilted-heart-and-the-interval-limit.md) lie in the respective cases.

## The limit detected by all late modules

Define the right F-module

    V(X)=H⁻¹(((Dₖ X)[1])⊗ᴸ_B F).

There is a natural identification

    V(X) = colim_S Dₖ E_S(X) = colim_S Dₖ D_S(X)

of right F-modules. For the first equality take a bounded above finite projective resolution on the right and commute cohomology with filtered colimits. At each finite stage one uses tensor-Hom duality. The second equality follows by exactness of colimits. Indeed the kernels of Dₖ E_S(X)→Dₖ D_S(X) vanish on passage to a sufficiently late stage because every map from a module over that stage to the fixed f-module E_S(X)/D_S(X) vanishes.

For any morphism a:X→Y in h the following are equivalent.

* V(a)=0.
* For some sufficiently late S, a vanishes on D_S(X).
* For some sufficiently late S, composition with a kills all maps Z→X in the derived category from all finite S-modules Z.

For the first implication take a fixed large A where both degree-zero formulas hold. By finite dimension the map from Dₖ E_A(Y) to Dₖ E_S(X) is zero for a sufficiently late S. Dualize and restrict to D_S(X). The composite to D_A(Y) is zero, proving the assertion by its monomorphism into Y. The second condition implies the third after passing to a later stage, since for every Z there, all maps Z→X factor through D_S(X). Indeed use the representing isomorphism with E_S(X), automatic S-linearity of the restriction along Z, and the eventual vanishing into E_S(X)/D_S(X). Finally apply the third condition to the regular modules of all later stages and pass to the colimit.

Consequently the limit

    d(X)=lim_S p(D_S(X))

is the infimum of p(Z) over h-subobjects Z⊆X for which V(X)→V(Z) is invertible. For one direction the natural maps D_S(X)→X induce isomorphisms on V by the same late-module test. For the other direction the quotient map X→X/Z has zero action on V, so contains some D_S(X) in its kernel. In fact injectivity of V(X)→V(Z) suffices here. The statement dualizes.

## Lower bound from every projective summand

For a finitely generated right F-projective P, write bᵣ(P) for its limiting right regular weight. Explicitly choose a right projective model P_A over some stage A by an idempotent matrix, and write P_S for its induced module at S⊇A. Then bᵣ(P)=lim_S p(Dₖ P_S), since the difference P_{S'}/P_S at nested stages is a summand of a sum of S'/S and its dual belongs to f. These weights are independent of the model by descending finite projective isomorphisms.

If P is a direct summand of V(X), then

    d(X) ≥ bᵣ(P).

For the proof abbreviate W_S=Dₖ D_S(X). The summand inclusion P→V(X) lifts at one stage to a map P_A→W_A, enlarging the modeling stage as needed. Indeed represent the finitely many images of generators of the ambient free module at a common stage and restrict to the summand. Extending along the transition maps gives P_S→W_S at every later S. Restrict the retraction V(X)→P to W_S. As its image is finite dimensional it takes values in P_{S'} for some S'⊇S. Thus the composite

    P_S→W_S→P_{S'}

is the canonical inclusion, since P_{S'} embeds into P. Dualizing gives Dₖ P_{S'}→D_S(X)→Dₖ P_S whose composite is h-monic by the sign of the difference noted above. Hence p(D_S(X))≥p(Dₖ P_{S'}) and the bound follows.

If V(X)=P is finitely generated projective, there is equality. Indeed W_S→P factors at some stage T through P_T. The composite to W_T by the chosen lift agrees in the colimit with the transition from W_S. By finite dimension the two maps agree at a larger stage S'. Thus W_S→W_{S'} factors through P_T. Dually D_{S'}(X) embeds in Dₖ P_T in h and d(X)≤p(Dₖ P_T). Taking S arbitrarily large proves the claim.

In particular if the right regular limiting weight is positive, then d(X)>0 for every nonzero X, by the projective summand property of [the heart simple theorem](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md) on the opposite side and simplicity of F, which makes every nonzero projective summand a generator. If the limiting weight is zero, d(X)=0 for every X. Indeed any fixed X embeds in sums of sufficiently late upper generators N[1] as in [the interval limit calculation](2026-12-13-024816-projectively-trivial-maps-in-the-finite-tilted-heart-and-the-interval-limit.md), and these have d=0 by the finite injective dimension formula. Monotonicity under subobjects follows from the monomorphisms and universal property.

## Agreement with the length of the opposite core quotient

In fact

    d(X)=bᵣ(V(X))

with the length convention of 2026-12-12-163603 applied to the simple target F. Here is a direct computation via finite modules. Put W_S=Dₖ D_S(X) as above. For S⊆S' the transition W_S→W_{S'} has kernel in f on the opposite side and cokernel in t there. Indeed this is the ordinary cohomology statement for an h-monomorphism between t-objects, dualized. Thus the drop in p equals the sum of the p-values of that kernel and cokernel.

Let W̄_S be the image of W_S in V(X), a finite module in the opposite f since every F-module has this property on its finite submodules. Then

    d(X) ≤ p(W̄_S) ≤ p(W_S).

For the first inequality pass to a stage S' killing the entire finite kernel of W_S→V(X). The drop estimate at S' gives the claim. The second follows by the sign of the kernel. As W̄_S increase to V(X), each successive quotient is in t on the opposite side by quotient closure. Thus V(X)/W̄_S belongs to the corresponding direct limit closure. The length is the infimum of p over finite enlargements of W̄_S inside V(X), attained in the limit by the cofinal images W̄_{S'}. The inequalities give the formula.

This calculation does not require an additive claim for d on h. It realizes the length of the core quotient by a decreasing system of finite essential subobjects in h.
