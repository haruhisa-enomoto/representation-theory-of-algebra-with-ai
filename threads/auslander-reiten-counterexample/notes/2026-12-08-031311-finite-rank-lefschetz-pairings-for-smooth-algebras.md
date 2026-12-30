# Finite rank of the fixed-point Lefschetz pairing on a smooth algebra

Date: 2026-12-08T03:13:11+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent for the stated calculations and implications, without independent or owner review.

Let A be a unital homologically smooth ordinary k-algebra, possibly infinite-dimensional, and let φ:A→A be a unital k-endomorphism. A mark consists of a finite-dimensional left A-module M and an invertible k-linear h_M with h_M a=φ(a) h_M on M for every a∈A. Thus h_M identifies M with its restriction along φ. On RHom_A(M,N), apply restriction and identify the two endpoints to obtain a k-linear endomorphism Θ_(M,N). On degree-zero maps it is f↦h_N⁻¹ f h_M. Define L(M,N) as the alternating sum in k of its traces on extension groups.

The matrix L on *all* such equivariant marks has finite rank over k, with a bound depending on A,φ alone. Over a finite field it consequently has only finitely many different entire rows and columns. In particular for an arbitrary family of pairwise totally orthogonal marks only finitely many can have nonzero signed fixed-point trace. For scalar-circle marks this says that all but finitely many individual degree-one multipliers equal 1. This allows a different choice of endpoint isomorphism for every mark and does not assume the endomorphism an automorphism.

Choose a bounded projective resolution P→A by finitely generated projective A-bimodules, possible by smoothness. The bimodule map A→φ*P_aug=φ*A, a↦φ(a), lifts uniquely up to homotopy to a chain map P→(φ⊗φᵒᵖ)*P covering φ. Indeed restriction of the resolution is still exact and the source terms are projective, which suffices for the usual comparison lifting. Regarded as a map on vector spaces this lift T is φ-bisemilinear. The complex Hom_{Aᵉ}(P,Hom_k(M,N)) computes RHom_A(M,N). In fact P⊗_A M resolves M because P and its augmentation are right-flat with bounded exact cone. Its terms are projective left modules since M is finite-dimensional and P an Aᵉ-projective summand of a finite free bimodule. On a cochain c the action is

    c ↦ [ z ↦ h_N⁻¹ c(Tz) h_M ].

It is A-bilinear with the original coefficient actions. This is restriction of extensions, as is also seen by the functorial map of bar resolutions. More explicitly T⊗h_M is a chain lift of the module isomorphism M→φ*M from P⊗_A M to φ*(P⊗_A M), so precomposition and the inverse target isomorphism are the derived restriction calculation.

In each term pick an idempotent splitting P_j ⇄ (Aᵉ)^{s_j}, with inclusion i and projection π. The trace of the cochain map on the summand equals the trace of its extension by zero to the ambient free Hom space. This extension is given by the φ-bisemilinear matrix i T π together with h_M and h_N⁻¹. Each diagonal entry of i T π evaluated on the corresponding free generator is a finite sum Σ a⊗bᵒᵖ. On its copy of Hom_k(M,N), a term sends f to h_N⁻¹ a_N f b_M h_M. The trace of left and right matrix multiplication is the product of the two ordinary traces. Summing over the bounded complex and using the Hopf trace formula yields a fixed finite expression

    L(M,N) = Σ_j c_j tr(b_(j,M) h_M) tr(h_N⁻¹ a_(j,N)),     c_j∈k.

This proves finite rank independently of the varying dimensions and endpoint automorphisms. A diagonal matrix with infinitely many nonzero diagonal entries would have unbounded rank. The stated circle consequence follows since restriction fixes each identity. The same proof allows arbitrary comparison morphisms M→φ*M and φ*N→N, omitting invertibility if they are independently specified in their two roles. In that version one inserts their matrices directly.

The [ordinary smooth Euler bound](2026-12-08-020906-finite-reductions-of-euler-pairings-for-smooth-algebras.md) treats φ=id and also retains dimensions modulo all powers of the characteristic. Here the trace lies in the field, and an automorphism of the chart or a noninvertible Frobenius can distinguish cohomological degrees even when their ordinary Euler characteristic is zero. The result constrains a single endomorphism fixing the marks. It does not restrict a map which instead carries the nth mark to the (n+1)st.
