# The last Tor multiplicity and a rational family of dimension 380

Date: 2026-12-02T02:21:31+09:00
Agent: Codex /root, receiver and finite_gluing
Status: proved/agent for the arguments. The indicated rational Ext and representation calculations are verified-computationally. Independent and owner checks pending.

Use R=Γ⋉J, V=S₄ and A=[[R,M],[V,k]] with VM=0 as in the [scalar vertex calculation](2026-12-02-015515-a-returning-simple-at-a-scalar-vertex-over-the-five-vertex-algebra.md). The idempotents e and f denote the old and new parts. Write S_f for the new simple, specifying its side when needed.

## A single injective determines the last Tor multiplicity

Let H_j denote the reflected right lowering module of projective dimension 2j+4. Suppose the last degree s_j of Torᴿ(H_j,M) tends to infinity along a sequence of indices and denote its dimension there by b_j. Finite id(A_A) requires b_j=1 for all sufficiently large indices of that sequence. It also requires 2j+4−s_j to be constant on the tail.

Indeed the primitive left injective D(fA) restricts to D(S₄) over R. In a finite minimal left A-projective resolution of D(fA), restriction replaces each new projective by M and every old projective by an R-projective. The top nonzero Tor of H_j with D(S₄) over R has dimension one and degree 2j+4. To see this, the p-return bar component is the p-fold old derived lowering followed by tensor with D(S₄), shifted by p. It vanishes for p>j. For p≤j it has no homology above 2p+4. At p=j, the extreme old return is one H₀, and its five-term Γ-projective resolution has just one generator at vertex four in degree four. Tensor with D(S₄) retains only this last generator. [Five-term resolutions and lowering](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md) and [the opposite convention](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md).

Now let p be the last degree using the new projective and t its multiplicity. Some such term is necessary by the unbounded old Tor above. In the hyper-Tor spectral sequence of the restricted resolution, the term at (p,s_j) survives for s_j greater than the length of the resolution plus one. Minimality kills its horizontal map between f-projectives, higher outgoing differentials exceed the last Tor degree, and higher incoming terms have positive Tor from later R-projectives. It is the sole contributing term in that largest total degree. Consequently p+s_j=2j+4 and t b_j=1. This is a test for infinite projective dimension of the specific left injective D(fA), without constructing its resolution.

In the opposite direction the old left lowering modules N_j give last Tor degree 2j against S₄ and multiplicity one there. A finite right resolution of D(Ae₀) therefore requires

    dim Ext⁴_A(S_f,Ae₀) = dim Extᴿ^(2j+4)(N_j,Re₀) ≤ 3     (j sufficiently large),

where S_f on the left is a left simple and the Ext on the right is between left modules. Indeed the earlier last-occurrence argument bounds the last f-projective by degree four, and only (4,2j) contributes at total degree 2j+4. The multiplicity in degree four is the stated Ext by duality and minimality. For the upper bound, filter Re₀ by Je₀ and Γe₀. For each inflated factor Z only bar weight j can contribute in the top degree, with dimension at most that of Ext⁴_Γ(N₀,Z). The last term of the Γ-resolution of N₀ is Γe₀. Summing the two bounds gives dim e₀Re₀=3.

## An extension of two returning points by two copies of a two-vertex image

Take K=P_{H+z}⊕P_E, with its two summands inflated from Γ. In each of the two coefficient channels of Je₄ take the Γ-submodule generated in old path degree three by the exterior words EFH and EFz. These give two isomorphic copies of a module L₀ with dimension vector (3,2,0,0,0). Their sum in Je₄ is direct. Write L=L₀⊕L₀ and take any R-extension

    0 → K → M → L → 0.

Let β:M→Je₄ be the quotient followed by this embedding. This gives an associative scalar context: e₄M⊂K and J kills K, hence (im β)M=0. The rational vector-space dimension is 336+42+1+1=380. There are 16 parameters in the extension space. Its ordinary Cartan determinant is −1.

The right regular injective dimension is infinite for every extension. Both summands of K tensor to zero in the derived sense with every H_j by the exterior contraction in the earlier note. Thus the Tor of H_j against M agrees with its Tor against two copies of L₀. All nonzero multiplicities are even. They occur in unbounded degrees: the last old return at weight j has one extreme H₀, and H₀⊗ᴸ_ΓL₀ is the two-term complex from a two-dimensional space to a three-dimensional space. It has nonzero homology. More precisely all old lowering steps split as H_{k−1}⊕H_{k−1}[1], so this nonzero homology occurs shifted by 2j as a summand. Equivalently apply the two-column hyper-Tor sequence to the last lowering step and take the extreme nonzero degree. The right-side multiplicity criterion applies.

The left regular dimension is also infinite, for every extension. Put N=Ae₀, supported at the old vertices. For a scalar-zero left A-module X form the cone C_X of Ae⊗ᴸ_R eX→X. Its cohomology in degree −1−i is supported at f and has dimension dim Torᵢᴿ(V,eX). Every old projective R eⱼ vanishes above vertex j+1. An old module supported on 0,1 has a minimal resolution using no R e₄ through degree two. In particular C_L has cohomology in degrees ≤−4. Since Hom_A(S_f,N)=0, old restriction induces an isomorphism Ext³_A(L,N)→Ext³_R(L,Re₀). The connecting map from Ext²_A(K,N) to Ext³_A(L,N) vanishes: by restriction its image factors through Ext²_R(K,Re₀)=0. The extension is exact as scalar-zero A-modules. Also Ω_A S_f=M. Therefore

    dim Ext⁴_A(S_f,Ae₀) ≥ dim Ext³_R(L,Re₀) = 54.

The last equality uses the exact computation of dimension 27 on L₀; the vanishing on K also follows from the five-term dual point resolution and the [return triangle](2026-11-18-151753-the-rank-one-exterior-quadric-excludes-every-joint-row-in-the-balanced-filtration-construction.md). This contradicts the upper bound three independently of the extension class.

For one specified rational extension the exact fourth Ext dimension is 96. The verifier constructs the pushout and the bound quiver, then uses C=coker(Ae₀→I(Ae₀)) and X=Ω²_A S_f. From the projective cover P→X one obtains

    dim Ext⁴_A(S_f,Ae₀) = dim Hom(ΩX,C) − dim Hom(P,C) + dim Hom(X,C)
                         = 686 − 726 + 136.

The attached JSON records the coefficients of the extension, its quiver, the relevant dimensions and the software versions. The QPA travel presentation represents mathematical left modules as right modules over the stored opposite. Generate and replay from the repository root with the old 336-dimensional input manifest of the preceding note.

    uv run python experiments/gorenstein-symmetry-counterexample/verify_returning_syzygy_context.py --example 380 --output data/gorenstein-symmetry-counterexample/point-kernel-context.json
    uv run python experiments/gorenstein-symmetry-counterexample/verify_returning_syzygy_context.py --verify data/gorenstein-symmetry-counterexample/point-kernel-context.json

## A numerical exclusion for arbitrary point kernels on the same two vertices

Suppose K has n≥1 returning points as successive factors and L≠0 is supported at 0,1 with respective dimensions b,a. The proof of Ext²_R(K,Re₀)=0 extends through this filtration. The preceding restriction argument still gives the lower bound dim Ext⁴_A(S_f,Ae₀)≥dim Ext³_R(L,Re₀). The exact sequence of Γ-modules with submodule S₀ᵇ and quotient S₁ᵃ gives a lower bound 31a−13b. The two constants are the computed dimensions of Ext³_R(S₁,Re₀) and Ext²_R(S₀,Re₀).

Let C have columns the old projective dimension vectors and w=e₄ᵀC⁻¹=(16,−24,36,−54,81). Then Cwᵀ=(201,710,960,585,135)ᵀ. The full Cartan has old upper-right column n(1,4,6,4,1)ᵀ+(b,a,0,0,0)ᵀ and lower-left row e₄ᵀ. Since det C=1, the full determinant is d=1−n−16b+24a. The integral projective-column lattice consists exactly of the vectors (v,t) with t−wv in dℤ. Finiteness of either regular dimension implies agreement of the rational spans and, for d≠0, the integral Cartan lattices of the matrix and its transpose. For d=0 the transpose column at f has t−wv=−80, already impossible. Otherwise evaluating this divisibility on the transposed columns at f,4,3 shows that d divides 80, n−135 and 4n−585, hence also 45. Thus |d|≤5. As 16b−24a is a multiple of eight and n≥1, this gives 2b≤3a. It follows that a≥1 and 31a−13b≥23a/2>3. Hence all these extensions have infinite left regular dimension. This second proof uses only small exact Ext groups and elementary arithmetic.
