# Duality and singular extensions for path fibers over nonformal bases

Date: 2026-12-06T15:36:09+09:00
Agent: Codex
Status: proved/agent. The construction and its consequences have not been independently audited or owner-checked.

A path space can kill every ordinary positive extension and still leave a prescribed singular extension. This follows from two duals of one module over the based loop algebra. The formula applies to every finite source of the map, including sources with singular links. It applies also when the target has nonzero Whitehead products or Massey products.

## Two duals of one module

Work over a field k. Let B be a pointed simply connected CW type, let A=C_*(ΩB;k) with chains in nonpositive cohomological degrees, and suppose H_*(Ω²B;k) is a finite-dimensional graded Frobenius algebra of top homological degree t>0. Use a connected finite simplicial complex X and any map f:X→B. Write Y for the homotopy fiber, and use the patches of Y over the closed faces of X to form the proper connective category Q. Two finite-rank local systems U,V on X give ordinary finite modules over the scalar shortening of Q. Denote them by M_U,M_V. Their pullbacks to Y are understood. If B is 2-connected, every ordinary local system on Y arises this way, by the exact sequence for ΩB→Y→X.

Set L=Hom_k(U,V), with the transport on both coordinates, and put

    P = f_!(L*)     in D(A).

Here f_! is the derived left Kan extension of local systems of complexes along f. At the basepoint its underlying complex is C_*(Y;L*). The module P is perfect over A. Indeed the finite CW structure of X supplies a finite cellular resolution of the local system L* over paths on X. Induction takes its free cells to free cells of the same dimensions over A. Write D for linear dual over k. The ordinary complex, the fiber of the ordinary-to-singular comparison, and the singular complex are respectively

    O = DP,
    F = RHom_A(P,A)[t],
    S ≃ DP ⊕ RHom_A(P,A)[t+1].

On the right we take underlying k-complexes. The comparison O→S is inclusion of the first summand. The equalities preserve the actual comparison, functorially in coefficient pairings after an orientation of the Frobenius line has been chosen. The direct sum describes complexes. Yoneda products on S still use composition in the singular category.

To prove the formulas, consider first the universal based path fibration over B. The fiber D_b consists of paths from the fixed point to b. On its linearized path category, the regular dual of the constant diagram at a representable has cohomology a line in degree −t. This follows by pairing the chain algebra on loops in D_b against a cocycle representing the top Frobenius functional. Pairing after multiplication gives a quasi-isomorphism of one-sided modules with the shifted linear dual. Applying Hom from the augmentation gives the assertion. As the point of D_b and the endpoint b vary, these lines form a local system on the total based path space. This space is contractible. A system with one cohomology line in one degree is determined by that ordinary line system, by truncation. Fixing its orientation therefore identifies the evaluation source in fiber b with C_*(D_b)[t]. Its target is C*(D_b).

Over B, the system b↦C_*(D_b) is the free rank-one A-module: it is the point-induced system of paths from that point. The fiberwise regular evaluation is a map of systems A[t]→(b↦C*(D_b)). Its mapping space is contractible. In fact the mapping complex out of the free shifted module is C*(ΩB)[−t], whose cohomology is zero in all degrees ≤0. This proves a coherent nullhomotopy before pullback to any X. Its use is essential, since a family of pointwise null maps can have a nonzero global class.

After pullback, tensor the comparison of systems by L and take sections on X. Finite section descent applies both to ordinary maps and to singular maps, and hence to their comparison fiber. The target sections are C*(Y;L)=DP. By pointwise duality for the finite-rank system and the adjunction for f_!, the source sections are

    RHom_X(L*,f* A)[t] ≃ RHom_A(P,A)[t].

This proves the asserted splitting. Properness follows from the hypothesis on double loops; scalar shortening preserves ordinary and singular maps and their comparison on these modules. [Finite section descent](2026-12-06-114618-singular-maps-by-descent-and-the-punctured-space-of-path-variables.md) · [Frobenius trace, evaluation and ordinary realization](2026-12-06-113205-a-dualizing-module-for-singular-maps-between-local-systems.md)

## Finite ordinary extensions determine all singular degrees

Assume also that the regular dual RHom_A(k,A) has its only cohomology a line in degree m. Choose an orientation of this line. If the total ordinary Ext between the marked pair is finite-dimensional, then in every degree n

    Hⁿ S ≅ Hⁿ O ⊕ H^(n−m+t+1) O.

In particular, when m−t≥2 and the last nonzero ordinary degree is b, the last nonzero singular degree is b+m−t−1. If O=k in degree zero there is just one extra singular degree, m−t−1. A finite complex X of dimension e also gives the exact largest degree e−t of maps from any nonzero marking into the representable columns of Q. Whenever e−t>0 this is the largest positive regular Ext degree in its ordinary realization.

Indeed, finite ordinary cohomology gives a bounded P with finite total cohomology. Since B is simply connected, the heart of D(A) is the category of k-vector spaces. Apply RHom_A(−,A) to the finite Postnikov filtration of P. For a layer in cohomological degree j, the result has cohomology Hom_k(HʲP,k) in degree m−j. In the hyper-Ext spectral sequence the coefficient Ext-degree has only its row m. Thus each total degree has one surviving piece with no extension ambiguity. This gives exactly the same graded groups as DP, shifted up by m. Substituting in the first formula proves the result, including naturality of the graded identification. For the regular degree, the column from a face σ computes the relative cochains of (X,costar σ) tensored with its local regular dual. That local dual is a vector space of rank dim U in degree −t. Relative cochains vanish above e. A maximal simplex of dimension e has relative cohomology k in degree e, so the upper bound is attained. Positive degrees in old columns persist under the ordinary realization, and the extra scalar projectives there introduce only nonpositive degrees. [The regular-column calculation](2026-12-06-113205-a-dualizing-module-for-singular-maps-between-local-systems.md#the-contribution-from-a-face-and-its-link)

For a finite simply connected k-Poincaré duality space B of formal dimension m the required loop-algebra duality is a theorem. More generally the preceding argument needs only the two indicated one-sided duals. Booth, Chuang and Lazarev state the finite-space equivalence between Poincaré duality, the Gorenstein property of C_*(ΩB), and, for simply connected B, the Frobenius property of C*(B). Their convention RHom_A(k,A)[m]≃k gives precisely the cohomological degree m here. [Booth–Chuang–Lazarev, Theorem B and the definition of a Gorenstein augmentation](https://arxiv.org/abs/2502.12162v2)

## The rational degree and a target with a Massey product

Take B finite and 2-connected, over ℚ, with nontrivial finite total double-loop homology. If its rational homotopy generators have degrees d₁,…,dᵣ, then all dᵢ are odd, m=Σdᵢ and t=Σ(dᵢ−2). Therefore the second copy is shifted by **2r−1** for every finite-total pair on every finite X. Indeed rational Milnor–Moore and the Poincaré–Birkhoff–Witt theorem on the connected double-loop space give a free graded commutative homology algebra on its rational homotopy: its loop multiplication is homotopy commutative. Finite dimension forces all primitive generators to be odd. The minimal Sullivan algebra of B is thus exterior on the indicated odd generators, with a potentially nonzero differential. Its top exterior word has no incoming differential since there is no word of degree m−1. Pairing into the top word is perfect on the underlying algebra and compatible with the differential, so it induces Poincaré duality and proves the required Frobenius property. This verifies the loop-algebra hypothesis above. [Félix–Halperin, rational homotopy generators and duality](https://arxiv.org/abs/1708.05245v1) · [Double loops and the orientation calculation](2026-12-06-115528-prescribing-the-dualizing-comparison-by-maps-of-finite-spaces.md)

For a small nonlinear example, pull TS⁶ back along the degree-one collapse S³×S³→S⁶ and let B be its unit sphere bundle. The fiber is S⁵. The bundle Euler class is twice a generator of H⁶(S³×S³;ℤ), since the Euler number of S⁶ is two. Its rational sphere-bundle model is

    Λ(a₃,b₃,c₅),       da=db=0,       dc=ab,

after rescaling c. The triple Massey product ⟨a,a,b⟩ is the nonzero class ±[ac], with zero indeterminacy since H⁵(B)=0. The manifold B is 2-connected. For f=id_B the ordinary mark has only scalar self-maps. Its only additional singular self-map is in degree five, and the last regular degree is six (e=11, t=5). For the bundle projection B→S³×S³ itself the ordinary self-Ext is H*(S⁵). Here the target has r=2, so the singular degrees are 0,3,5,8, one line in each. The nonzero Euler class prevents the bundle from being a rational product over its base.

On an infinite-total pair the first two-dual formula still applies. Already X a point over S³ gives polynomial ordinary cohomology in nonnegative degrees while the regular-dual contribution lies on the negative side. Finite total cohomology is the step allowing the finite Postnikov calculation. This boundary also explains why a scalar path fiber in this presentation necessarily retains a positive singular map, even when a different finite-algebra presentation of a scalar module can have no such map. [An algebra with scalar comparison in all degrees](2026-12-06-121124-invariant-polynomials-and-a-fully-faithful-embedding-in-a-singularity-category.md)
