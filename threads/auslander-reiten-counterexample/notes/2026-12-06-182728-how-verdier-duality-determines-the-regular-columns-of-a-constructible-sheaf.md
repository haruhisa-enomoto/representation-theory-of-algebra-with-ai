# How Verdier duality determines the regular columns of a constructible sheaf

Date: 2026-12-06T18:27:28+09:00
Agent: Codex /root/natural_operations
Status: proved/agent

For a proper stratified map a regular extension into a projective at a face can be read from two stalks, after subdivision. The formula works for arbitrary bounded constructible coefficients.

Let k be any field, Y a compact finitely triangulated polyhedron, and f:X→Y a proper continuous map between compact polyhedra. Use triangulations for which pullback of cellular sheaves is cellular and V=Rf_*k_X is bounded with finite constructible stalks. Put W=cofib(k_Y→V). Write F,G for bounded complexes with finite cellular stalks. Vector-space duals are denoted by ∨ and Verdier duality on a space Z by D_Z. In these cohomological conventions k[−m] is concentrated in degree m.

The comparison induced by f on derived Homs has cofiber

    cofib(RHom_Y(F,G) → RHom_X(f*F,f*G)) ≃ RHom_Y(F,G⊗W).                (1)

This is the proper projection formula and adjunction. One can check the projection formula on stalks by proper base change, since the restriction of f*G to a fiber over y is constant with value G_y. Under the graph theorem ARC:171, the two Homs are the ordinary and singular Hom of marked bounded complexes over a finite-dimensional ordinary algebra, and the morphism is their actual comparison. An ordinary cellular sheaf F, concentrated in degree zero, gives a module in the graph heart. General constructible complexes, including intersection complexes, give bounded marked complexes.

A sufficient finite-model condition is that the triangulation of X respects the inverse images of the open faces of Y. Each domain face then has a unique carrier u(α), the open target face containing its image. This is a monotone map of face posets by continuity and the closure relation. The carrier maps from the polyhedra to their face posets commute with f and u, so cellular inverse image is precisely the exact diagram functor u*. Full faithfulness of the constructible sheaf model identifies its right adjoint on k with V when V is constructible for the target. Compact semialgebraic examples below admit these triangulations by triangulation of a finite family of semialgebraic subsets. A map need not become affine linear on these triangulations.

For a target face σ let j:U_σ→Y be the inclusion of its open star and P_σ=j_! k_{U_σ} the covariant face projective. The source-projective regular column tested by F is

    B_{f,F}(σ) = fib(RHom_Y(F,P_σ) → RHom_X(f*F,f*P_σ))
               ≃ RHom_Y(F,j_!j*W)[−1].                                   (2)

With a graph auxiliary coefficient orthogonal to its regular algebra these are all potentially nonzero regular columns. The column calculation itself is valid over every field. The earlier constant-coefficient formula in ARC:173 is the special case F=k. [Graph realization and its two regular blocks](2026-12-06-162010-the-adjunction-counit-and-the-least-possible-regular-ext-bound.md) · [The constant mark, finite carrier calculation and cellular duality](2026-12-06-162942-cellular-duality-and-the-sharp-regular-degree-of-a-map.md)

## Locating the intrinsic regular columns

Let T be the original target triangulation. In its second barycentric subdivision consider the vertex b_τ, the barycenter of an original face τ, retained from the first subdivision. Use a compatible source refinement as above, with the same physical map f. Then

    B_{f,F}^{sd² T}(b_τ)^∨ ≃ F_{b_τ} ⊗ (D_Y W)_{b_τ}[1].                  (3)

A single barycentric subdivision suffices for a point which is already a vertex. This applies to all cohomological degrees and to non-locally-constant marks F. In particular these distinguished columns measure both the mark stalk and the Verdier-dual stalk of the reduced fiber complex. The latter includes how neighboring fiber cohomology approaches y; it need not be the plain dual of reduced fiber cohomology.

For compact Y, constructible biduality and tensor–Hom adjunction give

    RHom_Y(F,j_!j*W)^∨ ≃ RΓ(Y; F⊗Rj_*j*D_Y W).

Indeed internal RHom(F,H)=D_Y(F⊗D_Y H), and global Verdier duality identifies the linear dual of its sections with compactly supported sections of F⊗D_Y H. Compactness allows ordinary sections. Open restriction commutes with Verdier dual, and the dual of j_! is Rj_*. This is the relevant place where an arbitrary mark differs from the dual of a local system. [Curry, cellular Verdier duality, §7, source duality-arxiv.tex lines 1043–1116 and 1164–1193](https://arxiv.org/abs/1607.06942v1)

Let v be a vertex of T and U its open star in sd T. Its closed star Z is the order complex on the old faces containing v. For an old constructible diagram H, its value on a new face a=(τ₀<⋯<τ_s) is H(τ_s). The value of Rj_*j*H on a is the derived limit over new cofaces of a containing the vertex v. This category is empty off Z. On Z it has the initial face a∪{v}, still with carrier τ_s, so the value and all maps on Z are those of H. Thus Rj_*j*H=i_*i*H for the closed inclusion i:Z→Y. Moreover for every old diagram L the sections on Z are L(v). One may compute on its old upper face poset, with initial element v. The maximum-face map from nonempty chains in this upper poset to the upper poset is homotopy initial: its overcategory at any face q is the face poset of the order complex of all elements ≤q in that interval, which is contractible by the terminal element q. Apply this calculation with H=D_YW and L=F⊗D_YW, then account for the [−1] of (2). Vertices of sd T include every b_τ, proving (3).

There is genuine dependence for the unrefined columns of a general mark. Take Y=[0,1] with one edge e, F the skyscraper at 0, and f:Y⊔Y→Y the fold map, so W=k_Y. The projective resolution P_e→P_0→F gives Ext¹(F,P_1)=k. After subdividing at a midpoint only the first half-edge appears in place of e and both projectives have zero Hom into P_1. The column at the same endpoint 1 changes from k in regular degree two to zero. Formula (3) isolates the intrinsic information even in this example.

If W is a local system L[−m] on a k-homology d-manifold with orientation system or_Y, then D_Y W=L^∨⊗or_Y[d+m]. The distinguished column is F_y^∨⊗L_y⊗or_Y,y^∨[−d−m−1]. At a conically stratified point where W=k[−m] but Y has local model R^s×c(Link_y), the local dualizing complex instead detects reduced link cohomology: at the distinguished point B≃F_y^∨⊗C̃*(Link_y;k)[−s−m−2]. Excision on the local pair, the relative cone formula, and the product with the oriented s-disk give i_y^!k_Y=C̃*(Link_y)[−s−1], with the local orientation factor if a choice is not fixed. This yields (3) after taking duals and shifts.
