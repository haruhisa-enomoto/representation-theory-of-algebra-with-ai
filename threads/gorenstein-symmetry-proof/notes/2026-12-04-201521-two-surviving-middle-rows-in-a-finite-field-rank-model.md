# A finite field, two surviving middle rows and an intrinsic non-PI algebra

Date: 2026-12-04T20:15:21+09:00
Agent: Codex subagent cubic_rows
Status: proved/agent

## One finite summand in the remaining regular cohomology

Let A be a finite-dimensional algebra over any field, of finite left regular injective dimension, and let X be a nonzero ordinary left module such that every injection of finite right projectives stays monic after tensoring with X. Assume DA⊗X=0. If A has finite right regular injective dimension, then DA⊗ᴸ_A X has **no nonzero summand in the bounded derived category of finite-dimensional modules**. It is also nonzero.

Indeed Hom_A(X,A)=D(DA⊗_A X)=0. If T is a finite left module with Hom_A(T,A)=0, dualizing a finite left projective presentation of T gives an injection between finite right projectives. The kernel after tensoring with X is Hom_A(T,X). Hence Hom_A(T,X)=0 for every such T. In particular X admits no nonzero finite-dimensional direct summand: such a summand would have zero regular Hom and would map into X.

If A has finite regular dimension on both sides, DA is a two-sided tilting complex. Here is the argument for this use. It is a perfect right and left module. As a right module DA has no positive self-Ext by injectivity, its endomorphism ring is A by finite duality, and thick(DA) contains A by its finite right injective resolution. The analogous left statements hold. The two-sided dual of the right perfect DA computes the tensor adjoint, and the derived evaluation and coevaluation are inverse on the regular generator by the preceding endomorphism and generation properties. Tensoring with DA is therefore an equivalence of the unbounded derived categories, with inverse given by a two-sided complex perfect on both sides. Both functors preserve bounded complexes with finite-dimensional cohomology. Thus the inverse image of a putative nonzero finite-cohomology summand of DA⊗ᴸ X is a nonzero finite-cohomology summand of ordinary X. Its cohomology is concentrated in degree zero and finite-dimensional there, contradicting the preceding paragraph. The equivalence also excludes DA⊗ᴸ X=0.

Consequently, under a finite left bound, it suffices for an actual counterexample that DA⊗ᴸ X be zero or have nonzero cohomology only in a single positive homological degree t, with Tor_t(DA,X) having even one nonzero finite-dimensional direct summand. This last condition holds when the nonzero Tor module is supported on a set whose ordinary support quotient is representation-finite. In particular a single loopless primitive of a split basic algebra suffices. In that case the quotient is k because its radical modulo radical square is zero. More generally, an arbitrary module over a representation-finite finite-dimensional algebra C is a direct sum of finite modules. For a quick proof take an additive generator G of C-mod, let E=End_C G and write the arbitrary module as a directed union of its finite submodules. Hom_C(G,−) preserves this union, so it gives a flat right E-module as a direct limit of finite projectives. Any such flat module is projective and a direct sum of finite projectives: choose a sum of primitive projectives mapping isomorphically onto its top and lift to obtain a cover by that sum. Nilpotence of rad E gives surjectivity. Flatness of the target makes the induced map from the top of the kernel injective; this top is zero by the chosen top isomorphism, hence the kernel is zero. Evaluation Hom_C(G,−)⊗_E G→id is an isomorphism on add G and hence on the directed union. This proves the asserted decomposition.

For X the underlying left module of a unital representation A→R, there is another consequence in the case of one finite module repeated. If X≅M⊗_k V for a finite M and nonzero vector space V, the projective matrices inverted on X are exactly those inverted on M. All resulting inverse maps act by the same matrices on every summand M. Thus the image of the ordinary projective universal localization in R is a finite-dimensional algebra, viewed inside End_k(X) by left multiplication. If finitely many distinct finite modules occur, their direct sum gives the corresponding finite-dimensional bound.

The condition here weakens the full regular-row counterexample certificate at dimension two. The [previous source tests](2026-12-04-192031-source-and-sink-tests-and-the-two-dimension-vector-cones.md) provide the projective-injection tests for a hypothetical failure. The new criterion allows precisely described nonzero middle cohomology in a constructed example.

## Four vertices over every finite field

Fix k=F_q and an integer m≥2. Let Λ be the hereditary path algebra with vertices 0,1,2, arrows a₁,…,a_m:0→1 and b,u,v:1→2. A left module has linear maps in the reverse direction. Let Z be the finite left Λ-module with vertex spaces (0,k,k²) and

    b_Z=pr₁,       u_Z=pr₂,       v_Z=pr₁.

Set H=[Λ Z; 0 k], the one-point extension by this left module at a new right sink r. Write P_j=e_jH for right projectives and I_j=D(He_j) for right injectives. The algebra is split, connected and directed, with dimension 4m+10. Its left old simples retain their hereditary projective resolutions since He_i=Λe_i for i old. The new left simple has Z as its first syzygy, so gl.dim H≤2.

The dimension vectors of the right projectives in vertex order (0,1,2,r) are

    P₀=(1,m,3m,0),       P₁=(0,1,3,1),
    P₂=(0,0,1,2),        P_r=(0,0,0,1).

Two genuine minimal right injective resolutions in projectives are

    0 → P_r^m → P₁^m ──(a_i)──→ P₀ → I₀ → 0,
    0 → P_r²  → P₂   ──(b−v)──→ P₁ → I_r → 0.                 (1)

For the first the old row is the usual resolution of the simple injective at source 0. At r the map is k^m→0. For the second the right injective at r restricts to DZ, generated at 1 by its one-dimensional fibre and at r by its evaluation on Z₁. The old cover P₁ restricts to the Kronecker maps e₁,e₂,e₁ with unique kernel b−v in the old vertex-2 fibre. Its map at r is an isomorphism. Multiplication by b−v annihilates Z₂=k², yielding the displayed kernel P_r². Every differential is radical. Thus gl.dim H=2 and both ordinary regular dimensions equal two.

## Finite modules which preserve every projective inclusion

For s tending to infinity let k_s=F_(q^s), h=q^s−1 and let ξ generate k_s^×. On W=k_s^h, use the basis indexed by j modulo h and define Ue_j=ξ^j e_j, Ve_j=e_(j+1). Put d=dim_k W=sh. The operators U,V generate M_h(k_s) as a k-algebra. Indeed UVU⁻¹V⁻¹=ξI so they generate the scalar field k_s (their inverses are powers). Polynomial interpolation in U supplies the h diagonal projections, and powers of V supply the matrix units. In particular no nonzero proper k-subspace of W is invariant under both U and V.

Let X_s have W^m,W,W,0 at the four vertices. Let a_i be the inclusion of W as its ith direct summand in W^m, and put b=1,u=U,v=V. Every finite right-H projective monomorphism remains monic after tensoring with X_s, for every s. To prove this, each nonzero submodule Y⊂X_s admits a nonzero map to H. Regard it as a Λ-module and put y_j=dim_k Y_j. As b is the identity, Y₂⊂Y₁. If y₁>y₂, the hereditary Euler identity gives

    dim Hom_Λ(Y,Z) − dim Ext¹_Λ(Y,Z) = y₁−y₂ > 0.

The map to Z then embeds its image into the left projective He_r. If y₁=y₂>0, then Y₂=Y₁ is invariant under U and V, so equals W, and the a_i span W^m at 0. Thus Y=X_s. A map X_s→Z is determined by a functional f:W→k with fV=f; its component at 2 is (f,fU). This Hom space has dimension s, since the shift has k_s-dimensional coinvariants of dimension one. The last case y₁=y₂=0 has Y supported at the simple left projective He₀. The image of any map from finite T with Hom(T,H)=0 is a quotient of T, hence also has zero regular Hom. It cannot be a nonzero submodule of X_s by what we just proved. The projective transpose test gives the full family of projective-inclusion assertions. Explicitly, for any injective f:P→Q, the left module coker(f*) has zero regular Hom, and its Hom into X_s identifies with ker(f⊗X_s).

## All regular Tor groups

The old right injectives inflate from Λ. For any right Λ-module N and any old-supported left X,

    iN⊗ᴸ_H iX ≅ N⊗ᴸ_Λ X.

Indeed Λ as a left H-module is the projective He for e=e₀+e₁+e₂, so iN⊗ᴸ_H Λ=N. Moreover 0→P_r→I_r→i(DZ)→0 makes the row for I_r have the same derived tensor with X as DZ. Consequently every second Tor vanishes on X_s. The old regular Hom contributions vanish as well. A map to He₀ vanishes since the images of the a_i span W^m. A map to He₁ vanishes at 1 since b=1 and hence vanishes at 0. For He₂ with its three independent arrow inclusions ι_b,ι_u,ι_v, the equations on the two main fibres give f₁=ι_bf₂ and f₁U=ι_uf₂, forcing f₂=f₁=0 and hence f₀=0. At the remaining projective He_r all maps from X_s land in Z, with Hom dimension s as computed.

For a finite right hereditary row N of dimension vector (n₀,n₁,n₂) the tensor Euler form on X_s is (n₂−2n₁)d. The 0-coordinate cancels since x₀=m x₁. Apply this to old I₀,I₁,I₂ and DZ with dimension vectors (1,0,0), (m,1,0), (3m,3,1) and (0,1,2). This gives every dimension over k:

| primitive | Tor₀ | Tor₁ | Tor₂ |
| --- | ---: | ---: | ---: |
| I₀ | 0 | 0 | 0 |
| I₁ | 0 | 2d | 0 |
| I₂ | 0 | 5d | 0 |
| I_r | s | s | 0 |

The total is 7d+2s and dim_k X_s=(m+2)d. In the normalized matrix rank ultraproduct of the End_k(X_s), all projective-inclusion tests are split monic, both rows of (1) split exactly, and the whole regular complex has cohomology only in homological degree one. Its two nonzero primitive components at 1 and 2 have normalized ranks 2/(m+2) and 5/(m+2). All these limit statements use elementary coordinatewise vector-space splittings: coordinate homology of rank o(dim X_s) goes to zero. [Rank ultraproduct and contracting maps](2026-12-04-155415-finite-modules-with-small-total-regular-ext.md)

The resulting total normalized defect 7/(m+2) is optimal for this fixed H among **all** faithfully normalized rank representations contracting the two rows (1). Indeed put x_i=rk(e_i), sum x_i=1. Contraction gives x₀=m(x₁−x_r), x₂=x₁+2x_r, with 0≤x_r≤x₁ and x₁>0. The other injectives have projective classes

    [I₁]=m[P₀]+(1−m²)[P₁]−3[P₂]+(m²+5)[P_r],
    [I₂]=3m[P₀]+(3−3m²)[P₁]−8[P₂]+(3m²+13)[P_r].

These follow from their ordinary dimension vectors and the triangular projective table. Their Euler characteristics after contraction equal −2x₁−x_r and −5x₁−3x_r, so neither row can contract. Total homology rank is at least 7x₁+4x_r. Since (m+2)x₁+(3−m)x_r=1 and 11m−13>0, the lower bound is at least 7/(m+2). Our representation gives equality. Varying m makes this number arbitrarily small at four vertices, while each fixed H has the stated positive lower bound under the two contracted rows.

## The projective rational image has no PI quotient

Let R be this rank ultraproduct, and C⊂R the image of the ordinary universal localization of H at all finite projective matrices invertible over R. The conclusion concerns this intrinsic image, independently of arbitrary operators in R. The images of b:e₂R→e₁R and (a_i):(e₁R)^m→e₀R are invertible. Their inverses therefore belong to the projective-matrix rational image. Since e_r=0, e₂ is full in C. In that corner b⁻¹u and b⁻¹v are the invertible clock and shift. Call their commutator Q, equal at coordinate s to ξI. Each nonzero polynomial f∈k[t] gives an invertible f(Q) at all sufficiently large coordinates since ξ has degree s over k. Therefore f(Q) is invertible in e₂Re₂ and its inverse belongs already to e₂Ce₂.

For completeness this last inclusion for a rational expression follows by block linearization. Every expression formed from matrices over H and inverses of matrices over H invertible over R has the form a+cD⁻¹b with a,b,c,D over H and D invertible over R (all block objects are finite sums of projective summands). Sums use block diagonals. For a product with a′+c′E⁻¹b′ use the upper triangular block with diagonal D,E and upper-right entry −bc′, its left row (c,ac′) and right column (ba′,b′), with constant aa′. If the result is invertible over R then the block matrix with rows (D,b) and (−c,a) is invertible over R, and its inverse has lower-right block equal to the inverse of the expression. This realizes the inverse within the original rational image.

Every finite-matrix realization of this unital corner over any commutative extension K/k is impossible. Over an algebraic closure of K take an eigenvalue λ of the image of Q and its generalized eigenspace. It is invariant under the two invertible operators and their inverses, since Q commutes with both in this corner subalgebra. On its dimension t the commutator relation and determinants imply λ^t=1. This contradicts invertibility of Q^t−1. Since e₂ is full, C has no unital finite-matrix realization over a commutative extension. A nonzero PI quotient would have a primitive quotient finite-dimensional over its center by Kaplansky's theorem, hence such a realization by its regular representation. [Kaplansky, *Rings with a polynomial identity*, Theorem 1](https://doi.org/10.1090/S0002-9904-1948-09049-8)

The separate finite-coordinate projective rational images are the full matrix algebras M_((m+2)h)(k_s). The complete set of blocks is provided by b,(a_i) and their inverses, and the corner is the M_h(k_s) generated above. Conversely all finite-coordinate matrices involved, including inverses, are k_s-linear. Thus the matrix degrees really grow; the finite stages use their respective sets of inverted matrices. They are not quotients of the limit rational image, which has no nonzero finite-dimensional representation.

## Recovering the three-arrow action from the two surviving rows

The two nonzero middle fibres and their arrow action can be calculated explicitly. On the three-Kronecker algebra Γ on vertices 1,2 put M=(W,W;1,U,V). Then X=Λe′⊗_Γ M for e′=e₁+e₂, since the deleted fibre is precisely W^m and its arrows are the coordinate inclusions. The bimodule Λe′ is right Γ-projective (the deleted row restricts to m copies of the vertex-1 projective). On applying the derived Nakayama functor over Λ and restricting to e′, the complex is DΓ⊗ᴸ_Γ M, since e′DΛe′=DΓ. The old-supported tensor computation over H above gives the same old components. This reasoning works without finiteness of W and hence on the rank ring, where the vanishing other vertices make these two components the entire answer.

Write Φ:W³→W, Φ(x_b,x_u,x_v)=x_b+Ux_u+Vx_v, and K=ker Φ with coordinate maps π_i:K→W. In the middle Tor the vertex-1 fibre is K and the vertex-2 fibre is

    J=ker(ψ:K³→W),       ψ(z_b,z_u,z_v)=π_b z_b+π_u z_u+π_v z_v.

The arrows are the three projections J→K. For verification the right hereditary resolution of the vertex-1 injective is P₂³→P₁. For the vertex-2 injective the projective cover P₁³ has kernel P₂⁸, the kernel of the trace functional on the nine source-arrow pairs. On tensoring, the row map applies Φ separately to each of the three rows of a matrix of vectors whose diagonal sum is zero. Its kernel is exactly J. Each arrow maps the second injective to the first by choosing its respective row, giving the indicated row projections. Both Φ and ψ are surjective (for ψ use π_u on (−Ux,x,0)), so at finite stages dim K=2d and dim J=5d.

Conversely these three-arrow maps determine M by two cokernels. Their joint map embeds J in K³ with cokernel W, and the three coordinate summands of K³ recover the maps π_i:K→W on this cokernel. The map (π_b,π_u,π_v) embeds K in W³ with cokernel again W; its three induced arrows are precisely 1,U,V. These two cokernels preserve direct summands. If a summand of (K,J) produced zero at both reconstructed vertices, injectivity of K→W³ on that summand would force its K-component to vanish, followed by its J-component from J→K³. Thus every nonzero finite-dimensional direct summand would give a nonzero finite-dimensional direct summand of M. In a finite summand of M the identity b identifies both fibres, giving a finite-dimensional subspace invariant under U,V, which are invertible on that subspace. The preceding commutator argument with the injectivity of f(Q) on the ambient W excludes it in the rank model. In particular its middle Tor cannot be expressed as a direct sum of finite modules. Even a scalar relation reducing its three middle arrows to two is impossible: their joint injection would embed rank 5/(m+2) in 4/(m+2).

The strict subspace growth used in the projective-inclusion proof has no uniform multiplicative gap. For 1≤a<h let F be the k_s-span of the first a clock basis vectors. Then UF=F and dim_k(F+UF+VF)/dim_k F=(a+1)/a. This tends to one even for a asymptotic to h/2. More precisely let the coordinate projections select the first floor(th) clock vectors at every copy of W, for fixed 0<t<1. Their commutators with U vanish and their commutators with the shift have normalized rank at most 2/h on W. The block projections therefore define an idempotent of rank t in R commuting with every H-action. Left multiplication by it splits the underlying left H-module R. The compressed representation still has the clock-commutator relation and inverts all f(Q), so it retains the same obstruction to finite matrix models, and its normalized two middle ranks are unchanged after dividing by t. Thus strict finite-coordinate growth and irreducibility allow proper summands of every positive relative rank in the limit without producing one finite-dimensional summand.

The example realizes both outer vanishings, all projective-monomorphism tests, two actual projective resolutions of primitive injectives and an intrinsic image with no PI quotient over every finite field. The two remaining middle rows have a strictly positive, sharp defect and reconstruct the noncommutative matrices. For a genuine counterexample it would suffice to arrange one finite direct summand in the sole surviving Tor degree; this construction excludes that possibility on its actual middle module.
