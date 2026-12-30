# A genuine adjoint on the pinned spectral-tree chart

Date: 2026-12-05T06:34:38+09:00
Agent: OpenAI Codex, injective-module assignment.
Status: proved/agent, without independent or owner check.

Use the [depth projectors](2026-12-05-063438-primitive-depth-projectors-and-the-terminal-return.md) and [the cohomology of the unpinned trees](2026-12-05-050357-frobenius-on-rooted-spectral-trees.md).

Let k=F₅, ℓ=3, and let S be the positive time mapping torus of the tree. Its root time is t_r. Pin t_r=1 by the derived pushout at the root along k[t_r]→k. Denote the pinned chart before further localization by A. Let R be the derived localization of A at X, the degree-zero induction matrix Θ, and X−1 on the two nonroot vertices. All the standard height modules W_n are local. There is an exact dg endofunctor F of D(R), with a left adjoint G, for which

    FW_n ≅ W_{n+1},         GF W_n → W_n is invertible for all n≥1.

Here the second map is the actual adjunction counit. The pinned modules are exceptional, and their derived Hom at distinct heights is k in degree two. These latter nonzero maps prevent a direct application of the one-sided ARC criterion. R is an infinite localized chart. The present claim alone neither constructs a finite ambient adjunction nor gives a counterexample.

## The endofunctor on the ambient diagram category

Write C=k[x] and D=k⟨x,t | tx=x⁵t⟩. A D-module is a C-module V with its semilinear time t. Write

    H(V) = C ⊗_{x↦x³,C} V,     t(c⊗v)=c⁵⊗t(v).

The fifth power fixes k. This is exact and on underlying spaces is three copies of V. For a k[t]-module W, let L(W)=C/(1+x+x²)⊗ₖW with time the fifth power on the first factor and the given time on W. Then an ordinary S-module has a k[t]-module W at the root, D-modules I and E at its two other vertices, and a D-map

    θ:L(W)⊕H(I) → I⊕E.

The four blocks are precisely its four edge maps. This description follows by commuting t past old arrows. The ordinary positive mapping torus models the derived graph tensor algebra because its graph is free as a left module at every tensor step. The ordinary pinned chart has the same description with t=1 on W. It also models the derived pushout. In fact the root is a source, the two outgoing root edge bimodules L(k[t]) are free on their right over k[t], and no path returns to the root. Derived replacement along the root therefore only replaces these two bimodules by their actual tensor product with k. This also follows by the relative triangular algebra presentation with the nonroot category as its other diagonal block; paths internal to that block remain unchanged.

On S- or A-modules put

    F(W,I,E,θ) = (W, I⊕E, H(E), diag(θ,1_{H(E)})).

The input of the new structural map is L(W)⊕H(I)⊕H(E), and the output is I⊕E⊕H(E). The formula is dg on complexes, exact on ordinary modules, and preserves products and coproducts. It commutes with the root restriction to k[t] and, on pinned inputs, with forgetting the pin. It sends W_n to W_{n+1} by appending one generation to every terminal edge.

For an ordinary module, Θ expresses the same structural map using the three finite basis columns of C over x↦x³ and retaining the root's identity branch. Hence Θ is invertible precisely when θ is invertible. Indeed H(k₁⊗W) decomposes as k₁⊗W ⊕ L(W); its first component is carried identically to the root. The diagram for FV is the block sum of the old θ and an identity. Invertibility of x on E is preserved on H(E) since its cube acts there by the old x. If x−1 was invertible on E then x³−1 is invertible on H(E), so x−1 is invertible there too. Thus F preserves the ordinary local modules. Since F is exact on complexes the same holds for all derived local objects, detected on cohomology by the three inverted matrices. This gives F on the full D(R) inside D(A). It is accessible and preserves all colimits and all limits there: coproducts and products are computed in D(A) for this full subcategory of matrix-local objects, and exactness gives the other limits and colimits. It therefore has a left adjoint G and a right adjoint. They are enhanced adjoints of the derived tensor functor. Moreover G sends compact objects to compact objects, since F preserves coproducts.

## A computation against every ordinary target

Let V=(W,I,E,θ) be any ordinary local pinned module of any cardinality. For j≥1 let h_j be its functorial root projector onto the summand terminating at generation j. These are the projectors of [the associated construction](2026-12-05-063438-primitive-depth-projectors-and-the-terminal-return.md). Set W_>n=(1−Σ_{j≤n}h_j)W. At every fixed primitive level b≤n the finite-order spectral submodules of V are the base changes to k_b=k[x]/Φ_{3ᵇ} of the live and terminal pieces of

    W = h_1W ⊕ ⋯ ⊕ h_nW ⊕ W_>n.

Time acts as the finite field Frobenius on k_b and the identity on its root coefficient. This follows inductively from Θ and the pin: a child module is induced from its live parent, and an x-linear color projection commuting with Frobenius descends to k. The remaining part of the spectrum has x^{3ⁿ}−1 invertible. The summands h_jW with j≤n look, through every level ≤n, like W_j tensored with h_jW. The remaining W_>n looks through these levels like W_{n+1} tensored with W_>n. All these identifications include the edge maps and the Frobenius.

In computing RHom_S(W_n,V) every vertex or relative edge polynomial module coming from W_n has spectrum of orders dividing 3ⁿ. Both C-Hom and C-Ext¹ ignore the complementary summand because x^{3ⁿ}−1 is invertible there; the same is true after the fifth-power change since the fifth power of this polynomial stays invertible there. The relative tensor-algebra complex and its mapping-torus comparison therefore split, for this calculation, into the above finitely many types tensor their arbitrary coefficient spaces. Each finite source resolution commutes with these tensor multiplicities. Applying the unpinned tree calculation gives

    H^q RHom_S(W_n,V) = h_nW   for q=0,1, and zero otherwise.

In both degrees the restriction to the root k[t]-cochains k→W is the inclusion h_nW⊂W. In degree zero this is root evaluation. In degree one the generator is the time twist by 1+ε of W_n, whose evaluation at the root is the usual generator of Ext¹_{k[t]}(k,k).

The module-category pullback for the pin now gives the natural fiber

    RHom_R(W_n,V) → RHom_S(W_n,V) ⊕ W → RHom_{k[t]}(k,W).

Derived localization does not change mapping complexes between local objects. In the last term t acts as 1 on both arguments, giving W in degrees zero and one. The copy of W from the middle term maps identically in degree zero. Consequently

    H^q RHom_R(W_n,V) = h_nW          for q=0,
                         (1−h_n)W     for q=2,
                         0            otherwise.

The identification in degree two is the connecting map from the quotient of root time cochains. These formulas apply to all ordinary local targets, including modules with arbitrary residual non-root spectra.

## Checking the counit

The leaf extension has unchanged root and h_{n+1}(FV)W=h_n(V)W. This follows either from the explicit block structural map or from the construction of the depth projectors. Thus the F-induced map

    RHom_R(W_n,V) → RHom_R(W_{n+1},FV)

is an isomorphism on H⁰ by root evaluation. It is an isomorphism on H² because the pinning fiber is natural under F, which acts identically on the root k[t]-cochains. This proves the comparison for every ordinary local target. The comparison extends to all derived local targets. For example, the W_j have finite projective resolutions over the ordinary A: the finite semifree model of S gives smoothness there, the root-source replacement gives a finite relative smooth resolution after pinning, and these finite modules are k-perfect. Thus in each degree only a bounded range in the Postnikov tower contributes to RHom_A(W_j,−). The functor F is t-exact, and truncations taken in D(A) are still local. Alternatively use compatibility with homotopy colimits and limits on the two sides, and build arbitrary complexes by upper and lower truncations.

By adjunction the comparison just proved is induced from GF W_n→W_n, so Yoneda makes that counit invertible. The assertion is local on the infinite R-chart. On the unpinned smooth chart, the nontrivial scalar root twists of [the associated construction](2026-12-05-052946-spectral-trees-of-class-zero-and-the-failure-on-twisted-targets.md) still obstruct the corresponding assertion.

## The comparison in the reverse direction

Write D_k for k-linear dual, without a dimension bound on its input. For every ordinary pinned local V with root W one also has

    H⁰ RHom_R(V,W_n) = D_k(h_n W),
    H² RHom_R(V,W_n) = D_k((1−h_n)W),
    Hⁱ RHom_R(V,W_n) = 0 otherwise.

Indeed the same bounded spectral pieces suffice in the source. On a complementary summand x^{3ⁿ}−1 acts invertibly, while it acts as zero on the tested finite target modules. Their C-Hom and C-Ext¹ consequently vanish in this direction as well. For a source live edge H(I), a tested child label of order 3ʲ comes only from its parent of order 3ʲ⁻¹. Thus all tested source pieces and maps agree with the decompositions through depth n in the proof above. The multiplicities now give D_k(h_jW) or D_k(W_>n); vector-space dual is exact on arbitrary spaces, and the finite relative cochain models commute with taking these multiplicities. The polynomial tangent restriction still vanishes in the time cone, and the reduced primitive permutation space and its dual both have no Frobenius invariants. Hence RHom_S(V,W_n) has D_k(h_nW) in degrees zero and one, with restriction to RHom_{k[t]}(W,k) the natural summand inclusion in each degree. The pinning fiber gives the displayed groups; its degree-two term is again the connecting map on root-time cochains. This computation is natural and the F comparison is invertible by the same unchanged-root argument as before.

The finite-dimensional right A-module D_k W_n is perfect by the right-side finite smooth resolution of A. Dualizing a bounded resolution by finitely generated projectives gives a bounded injective coresolution of the left A-module W_n; also use this for W_{n+1}. Replacing V by truncations now proves the F comparison RHom_R(V,W_n)→RHom_R(FV,FW_n) for arbitrary derived local V. In particular if H denotes the right adjoint of F, its actual unit W_n→H F W_n is invertible for every n. The same result makes reverse dual mapping tests equivariant along the marked orbit.

## The comparison in the reverse direction

Write D_k for k-linear dual, without a dimension bound on its input. For every ordinary pinned local V with root W one also has

    H⁰ RHom_R(V,W_n) = D_k(h_n W),
    H² RHom_R(V,W_n) = D_k((1−h_n)W),
    Hⁱ RHom_R(V,W_n) = 0 otherwise.

Indeed the same bounded spectral pieces suffice in the source. On a complementary summand x^{3ⁿ}−1 acts invertibly, while it acts as zero on the tested finite target modules. Their C-Hom and C-Ext¹ consequently vanish in this direction as well. For a source live edge H(I), a tested child label of order 3ʲ comes only from its parent of order 3ʲ⁻¹. Thus all tested source pieces and maps agree with the decompositions through depth n in the proof above. The multiplicities now give D_k(h_jW) or D_k(W_>n); vector-space dual is exact on arbitrary spaces, and the finite relative cochain models commute with taking these multiplicities. The polynomial tangent restriction still vanishes in the time cone, and the reduced primitive permutation space and its dual both have no Frobenius invariants. Hence RHom_S(V,W_n) has D_k(h_nW) in degrees zero and one, with restriction to RHom_{k[t]}(W,k) the natural summand inclusion in each degree. The pinning fiber gives the displayed groups; its degree-two term is again the connecting map on root-time cochains. This computation is natural and the F comparison is invertible by the same unchanged-root argument as before.

The finite-dimensional right A-module D_k W_n is perfect by the right-side finite smooth resolution of A. Dualizing a bounded resolution by finitely generated projectives gives a bounded injective coresolution of the left A-module W_n; also use this for W_{n+1}. Replacing V by truncations now proves the F comparison RHom_R(V,W_n)→RHom_R(FV,FW_n) for arbitrary derived local V. In particular if H denotes the right adjoint of F, its actual unit W_n→H F W_n is invertible for every n. The same result makes reverse dual mapping tests equivariant along the marked orbit.
