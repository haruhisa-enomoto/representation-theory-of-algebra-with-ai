# Which graded dimensions can occur in all negative degrees at once?

Date: 2026-12-14T04:53:43+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check. No computation.

We extend the finite ranks of [claim 57](../CLAIMS.md#57-negative-singular-self-maps-of-an-arc-brick) to sequences of unrestricted support. The construction uses the triangular step in [the disk proof](2026-12-14-023319-disks-realize-the-full-comparison-with-the-degree-zero-ring.md), but the line of disks is replaced by an arbitrary pair of finite modules. The resulting algebra is finite-dimensional even when the ranks grow exponentially. We classify the negative **dimensions**. The construction also gives formality and zero products in negative degrees for a representative of every such sequence. It does not assert that all representatives have these properties.

All algebras are finite-dimensional over a fixed field k and all modules are finite. Use right modules unless specified. For a right module M over A write E_A(M), I_A(M), S_A(M) for all self-maps, maps of finite support and their quotient on a bounded-above finite-type projective resolution. The last computes singular maps. Write M*=RHom_A(M,A). An AR-orthogonal module has Ext^i_A(M,M⊕A)=0 for i>0.

## Statement

**Theorem.** The following sets of sequences (b₀,b₁,…) of nonnegative integers are equal over every field k.

1. The dimensions bₙ=dim H^{−1−n}S_A(M) for M with bounded M*.
2. The dimensions bₙ=dim Torₙ^R(V,U), for an arbitrary finite-dimensional algebra R and finite right V and left U.
3. The dimensions in 1 on **one-dimensional simple ARC counterexamples** with formal singular dg algebra and square-zero negative part.

More precisely, given any such R,V,U and any r≥0, there is a one-dimensional simple ARC counterexample M whose singular dg algebra is quasi-isomorphic to

    k ⊕ kʳ[1] ⊕ ⊕_{n≥0} Torₙ^R(V,U)[n+2]                              (1)

with zero differential and all products between the non-scalar summands zero. The realization has an internal grading with all extra classes in weight one. Its only prerequisite is an algebra Δ and a module N with

    RHom_Δ(N,Δ)=0,                      k → RHom_Δ(N,N) invertible.     (2)

This prerequisite is available over every field by [claim 1](../CLAIMS.md), including via the two-circle construction and the one-dimensional reduction in characteristic zero. Take Δ,N in weight zero.

## Correcting a tensor product without changing any positive Tor

We first record a useful elementary operation. Given a subspace D⊆V⊗_R U, there are finite data R',V',U' with

    V'⊗_{R'} U' ≅ (V⊗_R U)/D,       Torᵢ^{R'}(V',U') ≅ Torᵢ^R(V,U) (i>0).             (3)

Take a free left R-module W of finite rank mapping onto U by β. Lift a basis of D to V⊗_R W, and let L be its span there. Write α:V⊗_R W→Z for the quotient by L. In the upper triangular algebra R'=[[R,W],[0,k]] take the right module V'=(V,Z,α) and the left module U' with column (U,k) and structural map β:W⊗k→U. The vertex presentation for the right module, tensored in the derived sense with U', gives a triangle

    V⊗_R W → (V⊗ᴸ_R U) ⊕ Z → V'⊗ᴸ_{R'} U' → (V⊗_R W)[1].

Indeed induction at each vertex is exact since W is free on the left, and induction sends projectives to projectives. The map on ordinary tensors is (1⊗β,−α). It is injective since 1⊗β is injective on L. Its cokernel is (V⊗_R U)/D since α is onto. The long exact sequence proves (3), including i=1.

Consequently the class of Tor sequences is closed under deleting the first term. Take ΩV for V. Its positive Tor gives the desired shifted sequence in positive degrees. The kernel of ΩV⊗_R U→P⊗_R U, for a projective presentation of V, is Tor₁^R(V,U). Divide out a vector space complement of that kernel by (3). This gives exactly the shifted sequence starting at degree zero. The same device lowers the first dimension to any integer between zero and its given value.

To see 1⇒2, resolve M* by a bounded-above complex P of finite left projectives. Its cohomology vanishes below zero. Thus …→P⁻¹→P⁰→U→0 is a resolution of the cokernel U. The complex M⊗_A P computes I_A(M) by the finite-support evaluation formula. For n≥1 its H^{−n} is Torₙ^A(M,U), and H⁰ is the kernel of M⊗_A U→M⊗_A P¹. In the triangle I→E→S the ordinary term has no negative cohomology. Hence H^{−1−n}S=Torₙ^A(M,U) for n≥1, while H⁻¹S is a subspace of M⊗_A U. Use (3) to keep exactly the dimension of that subspace.

## A source whose dual can be specified

We recall and generalize the triangular step of the disk argument. Let A be any finite-dimensional algebra with a character π:A→k and corresponding right module F such that E_A(F)≃k. Suppose J is a two-sided ideal with

    J⊆ker π,                    ja=π(a)j       (j∈J, a∈A).

Set B=A/J, let L=B⊗N with left A-action through B, and form the ordinary algebra and module

    Γ = [ A     L   ],              M=(F,0).
        [ 0    B⊗Δ  ]

Then M is an AR-orthogonal one-dimensional simple with Hom_Γ(M,Γ)=(J,0)ᵗ as a left module, and I_Γ(M)≃F⊗ᴸ_A J. In particular M is nonprojective since π kills J.

Here no bound on pd_A F is imposed. For target (D,E,α), the Hom from M is the fibre of

    RHom_A(F,D) → RHom_{B⊗Δ}((F⊗ᴸ_A B)⊗N,E).

This follows by resolving the source vertex and correcting the component at the sink, as in the triangular calculation of the disk proof. Against M the second term vanishes. Against the lower regular row the second term vanishes by RHom_Δ(N,Δ)=0. Against the upper regular row the arrow identifies with RHom_A(F,A)→RHom_A(F,B) by (2) and adjunction. For clarity, the tensor factorization of Hom against these two module targets works for infinite resolutions. Resolve F and N in nonpositive degrees, tensor the resolution of F over A with B, and take the external tensor of these projective complexes. This computes the indicated source. A fixed Hom degree into a module uses only finitely many pairs of resolution degrees. Thus applying Hom gives the ordinary tensor of the two complexes of maps. Against the upper row the canonical map uses the identity of N and projection A→B. Its fibre is RHom_A(F,J), concentrated in degree zero because J is a sum of copies of F as a right module. An actual map to the upper row has image in the annihilator J of L, and every j∈J defines such a map. This proves the assertions on the dual and evaluation. Finally tensoring M with a left module supported at the upper vertex reduces to tensoring F over A since the correction at the sink contributes zero. Hence I_Γ(M)≃F⊗ᴸ_A J as asserted.

## Putting the prescribed Tor in the ideal

First extend R by the left module U, with vertex p at the new sink. Among the terms below a zero-size kʳ factor when r=0 is simply omitted. Put

    R₀ = [ R  U ],          D=R₀×kʳ,        W=R₀ p = (U,k)ᵗ,
         [ 0  k ]
    X = (V,0) × kʳ        as a right D-module,
    Y = W × kʳ            as a left D-module.

Regard U as the submodule (U,0)ᵗ of W, supported on the first block. Then Y is projective and X⊗_D Y=kʳ, denoted by H, since (V,0)p=0. On the other hand

    X⊗ᴸ_D U ≃ V⊗ᴸ_R U.                                                 (4)

Indeed the left D-module U is induced from the left R-module U by the column at the first block. This column is right free over R. A projective resolution over R therefore induces an actual resolution, which gives (4).

Add a new vertex e with complementary idempotent f and set

    A=[ k⊕H    X ],               J=[ H  0 ].
      [   Y    D ]                  [ U  0 ]

Here H²=0, k⊕H acts on X,Y through k, the product XY is the quotient to X⊗_D Y=H, and YX=0. These rules are associative. The only overlapping products of opposite corners give zero by HX=YH=0 and YX=0. Use the character π projecting onto k. The displayed J is a two-sided ideal. In particular XU=0 by (V,0)⊗_{R₀}W=0, and right multiplication on J factors through π.

The essential point is the exact sequence

    0 → X⊗_D fA → eA → F → 0.                                         (5)

At e the first map is X⊗_D Y=H→k⊕H. At f it is X→X. The module fA is projective on the left over D since Y is projective. Thus a projective resolution of X induces the rest of a resolution of F entirely in sums and summands of fA. None of those terms maps nontrivially to F, proving E_A(F)≃k.

Compute F⊗ᴸ_A J from (5). Its degree-zero term is H and the preceding resolution terms calculate X⊗ᴸ_D U, shifted by one. The last differential is zero since it lands by multiplication XU. By (4),

    F⊗ᴸ_A J ≃ H ⊕ (V⊗ᴸ_R U)[1].                                       (6)

Apply the triangular step. In I→E→S the degree-zero evaluation is zero, since π kills J. This gives precisely (1) on cohomology. For the multiplication put D,k,X in weight zero and Y,H in weight one. Multiplication is homogeneous, and the entire ideal J has weight one. The projective resolution in (5) uses generators of weight zero. Hence (6) has just weight one. All constructions above preserve the weights, using quotient gradings on B and tensor gradings on Γ. It follows that S has only the unit in weight zero and all extra cohomology in weight one. Work with the quasi-isomorphic dg algebra of finite sums of homogeneous singular cochains, as in [the folded calculation](2026-12-13-231849-the-exact-syzygy-and-the-two-circle-tests-in-the-path-space-construction.md). Take the subalgebra consisting of scalars and all strictly positive weights. Quotient by the acyclic ideal of weights ≥2, and take cycle representatives in weight one. These are quasi-isomorphisms and all products in the extra part are zero. This proves (1) as a statement of dg algebras. Starting from a Tor sequence, take r=b₀ and realize the shifted sequence by (3) before applying (1). This gives 2⇒3. The implication 3⇒1 is immediate.

## Consequences

The dimensions of negative singular self-maps on ARC counterexamples are closed under adding sequences and taking Cauchy products, by using products of algebras and external tensor products respectively on the Tor side. They are closed under shifting to the left by (3) and under shifting to the right by multiplication by z: the series z is obtained from the right simple at the source and the left simple at the sink of the one-arrow path algebra. Equivalently use V=k at the source in the right representation and U=k at the sink in the left representation. The resolution of V reads e_sink R→e_source R.

For any square matrix C of nonnegative integers and nonnegative integer row and column vectors a,b, the sequence aCⁿb occurs. Use the radical-square-zero path algebra with Cᵢⱼ arrows i→j and use the semisimple right and left modules with multiplicities a,b. The n-th syzygy of the right module is semisimple with multiplicities aCⁿ. The differential vanishes upon tensoring with the left module. In particular any sequence of nonnegative integers that is eventually quasipolynomial occurs. To see the last assertion, split into residue classes of a common period. Far enough out, the successive forward differences of each nonzero polynomial subsequence at its starting index are all nonnegative integers through its degree, by its positive leading term. Newton expansion gives a nonnegative combination of the sequences binom(n,j). These count walks from the first to the last vertex of a chain of j+1 vertices with one loop at each and one edge to the next vertex. Replace each edge by a path of the prescribed period with distinct new internal vertices and put a path of the required initial delay before the chain. This realizes each delayed and spaced subsequence. A single finite path realizes a single nonzero coefficient, so finite prefixes and sums are included. This argument uses integer counts in every characteristic.

The example with one vertex and d loops gives dⁿ in degree −1−n, for all n. There is no hypothesis of finite total cohomology in this calculation. The result supplies a construction of every possible dimension sequence, not a claim to decide membership in the class of Tor series by finitely many tests.
