# Local Frobenius blocks in a zero-product gluing

Date: 2026-12-01T21:07:35+09:00
Agent: Codex, with the dual-number Euler divisibility observation by /root/receiver
Status: proved/agent. Independent audit and owner check are pending.

Let B be a finite-dimensional split basic algebra of finite global dimension over k. Let S be a finite product of finite-dimensional split local Frobenius algebras Sᵢ. For arbitrary bimodules ᴮU_S and ₛV_B put

    A = [[B,U],[V,S]],        UV=VU=0.

Then A satisfies Gorenstein symmetry. For one local factor of dimension greater than one there is an exact criterion: the regular injective dimensions are finite precisely when U_S and ₛV are projective and V⊗ᴸ_B U=0. This includes arbitrary, ungraded bimodule actions. The field is unrestricted.

The intended counterexample had U=D(fB), where fBf=S and fB fails to be projective as a left S-module. The weight-zero condition for the right regular dimension then already fails. On the other side DU=fB is projective and the evaluation fB⊗_B D(fB)→DS is an isomorphism. A left S-projective V would have to kill the remaining obstruction. The proof determines what this requires even when the first evaluation has not been arranged in advance.

## Derived tensor paths

Write D for k-duality, R=B×S and X for the off-diagonal R-bimodule. Thus A=R⋉X. Assume the left regular dimension is finite. The [square-zero projective dimension formula](2026-10-07-094556-square-zero-dual-regular-test.md#an-exact-test-for-the-raw-square-zero-algebra) on the right gives DX perfect and every C⊗ᴸ_R Xʲ perfect, with these tensors zero for all sufficiently large j. Here C=cone(DX⊗ᴸ_R X→DR), with the dual regular evaluation. The individual perfectness conditions are required when R has infinite global dimension. In particular DV is perfect on the right over the Frobenius algebra S, hence projective, and V is left S-projective. We suppress derived tensor signs in the rest of the proof. The components of C are

    C_B = cone(DV⊗_S V→DB),        C_S = cone(DU⊗_B U→DS).

Set Z=V⊗_B U, K=C_B⊗_B U, and use the central idempotents of S to write Zᵢⱼ=Vᵢ⊗_B Uⱼ, with Vᵢ=eᵢV and Uⱼ=Ueⱼ. The right S-complexes C_S⊗_S Zⁿ and K⊗_S Zⁿ are perfect for every n and eventually zero. The complexes C_B,C_S,K,Z have bounded finite-dimensional cohomology.

Draw an arrow i→j if Zᵢⱼ≠0. Call an index recurrent in this proof if a directed path from it reaches a directed cycle. For bounded-above complexes over a split local algebra, the derived tensor of a nonzero right and a nonzero left complex with finite-dimensional cohomology is nonzero. In the sum of the two highest cohomological degrees its cohomology is the ordinary tensor of the highest cohomology modules, which surjects onto the tensor of their nonzero tops over k. Repeating this argument along a path is valid for bounded-above complexes even if they acquire cohomology in arbitrarily low degrees. Decomposition over the central idempotents expresses a tensor power as the direct sum over paths. Consequently C_S eⱼ and K eⱼ vanish for every recurrent j. For all other vertices the induced graph is acyclic.

## The Euler form on the recurrent indices

Work with right B-modules. Put Pⱼ=DUⱼ and Lⱼ=ν_B⁻¹Pⱼ, where ν_B is the right-module Serre equivalence, and write χ for the Euler form. Vanishing of eₖ C_S eⱼ and duality give

    RHom_B(Pₖ,Pⱼ) = 0 (k≠j),      RHom_B(Pⱼ,Pⱼ) ≅ Sⱼ as vector spaces in degree zero

for every k when j is recurrent. In particular χ(Pₖ,Pⱼ)=dⱼδₖⱼ, where dⱼ=dim Sⱼ.

Since each Vᵢ is left Sᵢ-projective, the right B dimension vector [Vᵢ] is dᵢrᵢ for an integral column rᵢ: its components at the primitive idempotents of B are left free. Put aᵢⱼ=χ(rᵢ,[Pⱼ]). Then the Euler characteristic of Zᵢⱼ is dᵢaᵢⱼ by duality. The dual of DB⊗_B Uⱼ is Lⱼ. Dualizing K eⱼ=0 and taking the components at the primitive idempotents of B gives

    [Lⱼ]=Σᵢ dᵢaᵢⱼ rᵢ.

Indeed each term before dualizing is DVᵢ⊗_{Sᵢ}Zᵢⱼ, and its component at a B-idempotent has precisely the corresponding free rank from rᵢ. Only recurrent indices enter the sum since an arrow into a recurrent vertex makes its source recurrent. Serre duality gives χ([Lⱼ],rᵢ)=aᵢⱼ. Applying the Euler form to the displayed columns yields

    aᵗ diag(dᵢ) a = diag(dᵢ)

on the recurrent indices. This integral square matrix is a signed permutation preserving the weights. Indeed its determinant is a unit. Each column of minimum weight has a single entry ±1, at a row with the same minimum weight. Such columns occupy all rows of minimum weight by orthogonality. Remove them and proceed by induction. Thus [Lⱼ] is divisible by dⱼ. Its self-pairing is dⱼ by Serre invariance, so dⱼ² divides dⱼ. Every recurrent block is k.

## The objects on each cycle and the opposite evaluation

For recurrent j the isomorphism giving the last class identity is now an actual direct sum over fields,

    Lⱼ ≅ ⊕ᵢ D Zᵢⱼ ⊗ₖ Vᵢ.

The endomorphism ring of Lⱼ is k and its degree-zero identity is nonzero. There can be only one nonzero summand, its vector complex is a single shift of k, and Vᵢ is indecomposable. The signed permutation above shows that the assignment j↦i is a permutation. Thus for the arrow i→j one has Vᵢ≅Lⱼ[h] for some shift h, hence ν_B Vᵢ≅Pⱼ[h]. For every k, Zᵢₖ is dual to RHom_B(Vᵢ,Pₖ). By the Serre pairing this is, up to shift, RHom_B(Pₖ,Pⱼ). The latter vanishes for k≠j. In particular there are no arrows from recurrent to nonrecurrent vertices. The graph is a disjoint union of isolated directed cycles of scalar blocks and a directed acyclic graph.

Write e for the sum of the nonrecurrent idempotents. Then Zᴺe=0 for large N. Descending from N, suppose Zᵐ⁺¹e is right S-perfect. Two triangles give the induction step:

    DV⊗_S Zᵐ⁺¹e → DB⊗_B U⊗_S Zᵐe → K⊗_S Zᵐe,
    DU⊗_B U⊗_S Zᵐe → DS⊗_S Zᵐe → C_S⊗_S Zᵐe.

In the first triangle the outer terms are perfect by the induction hypothesis, right projectivity of DV, and the regular test. Since DB generates the bounded derived category of right B-modules, the middle term is also right S-perfect with any bounded right B-complex in place of DB. In particular this holds for DU and for B. The second triangle now gives perfectness of DS⊗_S Zᵐe, hence of Zᵐe, since DS≅S as a right S-module. At m=0 the assertion with input B gives Ue right S-perfect. The remaining blocks are fields. Hence U is projective as a right S-module.

Both sides of X are now perfect over R. Both sides of DX and DR are perfect as well, by Frobenius duality on S and the finite global dimension of B. Every term of either regular test is therefore perfect on the required side. For the opposite test we must prove eventual vanishing. Its cone has the two components

    C′_S=cone(V⊗_B DV→DS),         C′_B=cone(U⊗_S DU→DB).

On a recurrent vertex i the first evaluation is invertible after multiplication on the left by eᵢ. Dualizing its component at k identifies it with the identity functional for End_B(Vᵢ)=k if k=i, and a map between zero complexes otherwise. Indeed RHom_B(Vᵢ,Vₖ) is orthogonal for distinct recurrent indices by the Serre description above. For nonrecurrent k the same vanishing follows from Zₖⱼ=0 by Serre duality, for the successor j of i. The second cone satisfies Vᵢ⊗_B C′_B=0 for recurrent i. Its evaluation becomes the single map

    RHom_B(Vᵢ,Pⱼ)⁎ ⊗ₖ Pⱼ → ν_B Vᵢ

where the star is derived k-duality. Under the Serre pairing this is the ordinary derived evaluation RHom_B(Pⱼ,ν_B Vᵢ)⊗Pⱼ→ν_B Vᵢ. This identification follows from the bimodule action eval(u⊗λ)(b)=λ(bu) on U⊗DU, applied to a projective representative of Vᵢ. Since ν_B Vᵢ is a shift of Pⱼ and RHom_B(Pⱼ,Pⱼ)=k, evaluation is invertible.

Thus both C′_S and V⊗_B C′_B have only nonrecurrent left components. The acyclic part of the graph kills them after finitely many left tensors by Z, and no path from a recurrent vertex enters that part. This gives Xⁿ⊗_R(C′_S⊕C′_B)=0 for large n and proves finite right regular dimension. The opposite algebra satisfies the same hypotheses, giving the equivalence in both directions.

For a single S of dimension greater than one there can be no arrow at all under the finite-side hypothesis. Conversely if V⊗_B U=0 and the two S-sides are projective, X³=0 in the derived category. All individually required terms are perfect on both sides as above, proving the stated single-block characterization.

## Canonical implications

A nonscalar local Frobenius auxiliary algebra cannot produce a first finite regular side over a finite-global-dimension base with zero cross products and a nonprojective opposite bridge. Allowing any number of local Frobenius factors, including fields, still gives symmetry: the only persistent derived tensor paths allowed by one finite side are isolated cycles over scalar factors.
