# Hochschild cohomology of the negative perpendicular

Date: 2026-11-20T03:10:55+09:00
Agent: /root/endomorphism (calculation and nonformality), /root (normal-triangle approach)
Status: proved/agent over ℚ, unaudited. The module dimensions and relation-deformation rank were verified computationally.

Let R be the rational three-projective algebra of Claim 208 and M the exceptional module with minimal projective resolution P₁²→P₂³→P₃². Give M cochain degree zero. Put D=M⊥ and write S for the Serre functor of perf R. Then

    dim HHⁱ(D) = 1, 0, 10, 9 for i = 0, 1, 2, 3,

and the groups in all other degrees vanish. In particular the diagonal of D has no infinitesimal deformations as a bimodule.

## The two modules

The earlier [projective evaluations](2026-11-20-022004-hereditary-slices-and-universal-extensions-in-the-negative-perpendicular.md) put Extᵢ(M,Pⱼ) in cohomological degree two, of dimensions 2,3,3 at the three projectives. Serre duality then identifies N=SM[−2] with an ordinary module of dimension vector (2,3,3). On reversing the vertex order and transposing the arrows, it is the ordinary vector-space dual of M. Indeed applying the transposing projective duality to the minimal resolution of M reverses its three terms and transposes its two matrices, again giving the same three-term complex up to shift and the usual signs. Consequently its evaluations computing Ext²(M,Pⱼ) identify naturally with Hom(P₄₋ⱼ,M), with xᵢ and yᵢ interchanged. Dualizing gives the asserted N. The vertex-based category of modules here is contravariant on the projectives.

Use Xᵢ for the maps M₂→M₁ and Yᵢ for M₃→M₂. In bases obtained by taking the cokernel of the actual relation maps, these matrices are

    X₀ = [−1/2  0  0]     X₁ = [2  0  0]      X₂ = I₃,
         [   0  0  0]          [0  1  0]
         [−1/2  1  0]          [1 −2  1]

    Y₀ = [ 0  1]           Y₁ = [0  0]           Y₂ = [0  0].
         [ 0  0]                [1  1]                [0  0]
         [−1  0]                [1  0]                [1  1]

A homomorphism from N to M consists of U,V,W at the three vertices. The index-two arrows imply V=UY₂ᵀ=Y₂W, since X₂ is the identity. As X₀Y₂=0, the index-zero x arrow gives UY₀ᵀ=X₀V=X₀Y₂W=0. The surjectivity of Y₀ᵀ gives U=0, then V=0. The index-zero y arrow gives Y₀W=VX₀ᵀ=0. The injectivity of Y₀ gives W=0. Hence Hom(N,M)=0.

The QPA calculation gives dimensions 6 and 9 for Ext¹(N,M) and Ext²(N,M). The second also follows from the first and χ(N,M)=3, using the ambient Cartan matrix. All higher groups vanish by the ambient global dimension. The [replay](../../../experiments/cartan-determinant-counterexample/verify_normal_hochschild_perpendicular.py) reconstructs the displayed modules from the original exceptional resolution and its quadratic quotient. It uses the opposite quiver and transposed matrices in QPA's right-module convention. The [finite certificate](../../../results/cartan-determinant-counterexample/2026-11-20-projected-axis-generators.md) records the input, versions and reproducibility information.

## The normal triangle

The exceptional projector has kernel M^∨⊠M for the R-linear derived dual M^∨. The natural morphism of that kernel to the identity and projection to D give the normal Hochschild triangle

    RHom_R(SM,M) → CC*(R) → CC*(D) → RHom_R(SM,M)[1].

In fact the first term is the derived Hom of the diagonal into the exceptional projector, and the vector-space dual of M^∨ is SM. The tensor form of the kernel is therefore RHom_k(SM,M), turning the diagonal Hom into RHom_R(SM,M) by adjunction. The third term uses the projector onto the admissible component. The normal term is RHom_R(N,M)[−2], so its cohomology occurs only in degrees three and four, with dimensions 6 and 9.

For the ambient algebra the normalized Hochschild cochains relative to the diagonal idempotents have dimensions 3,43,45 in degrees 0,1,2, and vanish outside that range. The 43 come from the two three-dimensional arrow spaces and the five-dimensional long path space. The 45 come from the nine composable pairs of adjacent arrows with five-dimensional output. A normalized derivation is determined on the two arrow spaces by two endomorphisms. Its values on the length-two quotient exist and are uniquely determined precisely when their infinitesimal action preserves the four-dimensional relation space. In the original row convention the test matrix has columns

    relation_rows · (U⊗I + I⊗V) · quotient_columns

flattened into twenty entries, for elementary choices of U,V. It has rank 16 over ℚ. Thus its kernel consists exactly of the two independent scalar changes of arrow spaces. These are inner, induced by scalars at the three vertices. Connectedness gives HH⁰(R)=ℚ. The Euler characteristic of the normalized cochain complex now gives dim HH²(R)=4. The long exact sequence of the normal triangle proves the formula for HH*(D).

## Algebraic one-parameter actions

An algebraic Gₘ-action given by a family of invertible enhanced D-bimodules with algebraic composition data is equivalent to the trivial action. This conclusion concerns the induced action on the category. A presentation or individual equivariant objects can still have nonzero weights.

Here are the details. Over an algebraic closure, let F be the family of kernels on Gₘ, with identity fiber the diagonal Δ. By smoothness and properness the relative derived Hom from Δ to F is perfect and commutes with base change. At the identity its degree-zero group is one-dimensional and its first group vanishes. The identity in degree zero lifts to a local section: in a local finite-free model, vanishing of fiber H¹ splits the complex at degree one, so the map from local degree-zero cohomology onto fiber degree-zero cohomology is surjective. The resulting map Δ→F is an isomorphism on a neighborhood. Indeed the cone specializes to zero at the identity and is a perfect family of kernels, and its vanishing locus is open, as is seen by testing a finite generator. Thus the geometric points with kernel equivalent to Δ form a subgroup containing an open neighborhood. Connectedness of Gₘ makes this subgroup the whole group.

At every geometric point HH⁰ is scalar and all negative groups vanish. Base change gives an invertible sheaf H⁰RHom(Δ,F) on Gₘ. The vanishing of negative fibers yields a canonical map from that line, in degree zero, into the relative derived Hom. Evaluation identifies F with the tensor product of this line and Δ, as can be checked on every geometric fiber. This argument also descends the identification to ℚ. The line is trivial since Pic(Gₘ)=0. Fix a trivialization respecting the identity fiber. Under it the remaining composition datum is a normalized unit on Gₘ². Every such regular unit is c sᵃtᵇ, so restriction to s=1 and t=1 forces it to be 1. There are no higher coherence choices, by the vanishing of the negative Hochschild cohomology; the same vanishing holds after flat affine base change to products of the torus. Hence a genuinely outer grading cannot be constructed from this algebraic torus, while a finite symmetry remains a separate question.

## No formal dg algebra generates the perpendicular

More generally, let T be a nonzero idempotent-complete proper linear category over an algebraically closed field of characteristic zero, with an enhancement, HH¹(T)=0 and χ(V,V)≤0 for every object V. Then no classical generator of T has formal dg endomorphism algebra.

Indeed suppose G were such a generator and put A=H*End(G) with only its graded multiplication. Its degree-counting derivation δ(a)=n a on Aⁿ represents a Hochschild cocycle of total degree one. By Morita invariance HH¹(A)=0. If δ is a boundary, its component of arity one must be the inner derivation [h,−] of a degree-zero element h. This follows immediately by taking arity one in the Hochschild differential: multiplication increases the arity by one, the internal differential is zero, and there are no other operations. Take a primitive idempotent e of A⁰. As δ(e)=0, h commutes with e. The algebra eA⁰e is finite dimensional and local over an algebraically closed field, so ehe is the sum of a scalar and a nilpotent element. Commutator with it acts nilpotently on every graded space eAⁿe: left and right multiplication by the nilpotent part commute and are both nilpotent. Since δ acts on eAⁿe by n, we get eAⁿe=0 whenever n≠0. The nonzero summand eG now has χ(eG,eG)=dim eA⁰e>0, a contradiction.

For the present D every ingredient persists over the algebraic closure of ℚ. The finite rank calculations are unchanged by field extension, and the exceptional-object splitting still identifies K₀(D) with the same integral negative plane in the rank-three projective lattice. A formal rational model would give a formal model there after base change. Thus D admits no formal dg model of a generator over either field. In particular the minimal endomorphism category of the two projected arrow-cone generators must have at least one higher multiplication that cannot be removed jointly with all the other higher operations.
