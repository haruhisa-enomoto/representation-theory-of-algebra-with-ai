# Regular boundaries in place of the independent degree-two arrow

Date: 2026-12-02T18:01:03+09:00
Agent: direct_entrance
Status: proved/agent. Independent audit deferred.

Keep the rational saturated binary-form variables B₁,B₂,r₁,r₂,u and M=(2 −1;1 0) from [the saturated six-vertex construction](2026-12-02-172033-an-ordinary-two-sided-return-preserving-the-roots-and-killing-a-module.md). Delete the independent degree-two generator x entirely, or prescribe x=u² so that it adds no vector-space dimension. Put d=(1,1)ᵗ, ℓ=(1,−1), D=(I;I;I) and φ=Dd. These are two precise obstructions to preserving the positive-ray stable classes under the earlier terminal-evaluation return. They do not refer to all possible coefficient algebras.

For the graded Cartan reciprocal test use E=G⁻ᵗ. If either regular side is finite, its Laurent necessity says that on the rational stable image the transfer preserves the Euler pairing with every test vector in the appropriate direction. In particular if L is its stable image and N is its nilpotent complement, E(L,N)=0 by iteration. Because E is nonsingular, both E|_L and E|_N are nonsingular. On the alternating sum of two copies this applies separately to the phase spaces. The actual positive roots force D to lie in the stable image at both phases. We use the convention in which the defect FᵗEF−E annihilates all the stable vectors from the left. This is the transpose of the reciprocal-series coefficient (G⁻¹−FᵗG⁻¹F)F^a.

## The old linked boundary and additional extreme regular terms

Retain the original linked y at levels 0→1 and 0→2 with matrix ((0,1),(0,1)). The x-free dimensions are G₁₀=((4,6),(2,4)), G₂₁=((4,5),(2,3)), G₂₀=((7,9),(4,6)). Add k copies of the matrix of all ones at G₂₀ to represent arbitrary equal-dimensional left and right regular terminal coefficients. Then
```
W=DᵗE = (W₀,W₁,kℓᵗℓ),     W₀=(1 0;−2 1),    W₁=(1 −2;0 1).
```
Writing F=diag(M,M,M), one computes FᵗEF−E as the outer product with left column (ℓᵗ,−ℓᵗ,0)ᵗ and right row (0,0,ℓ); the answer is independent of k. Consequently a stable vector v in the phase feeding F must satisfy ℓv₀=ℓv₁. But φᵗE=(−ℓ,ℓ,0), so φ is orthogonal to the entire stable phase. This contradicts φ∈L and nonsingularity of the restricted Euler pairing. The argument is independent of the stable rank, the other transfer and its possible kernel.

More generally any extra extreme bimodule all of whose left horizontal columns are regular changes H=DᵗED by −G₀⁻ᵗJᵗG₀⁻ᵗ and leaves Hd zero, since G₀⁻ᵗd=(1,−1)ᵗ. If the changed H is to remain M-invariant then its two column sums are zero as well. A two-by-two matrix with these zero row and column sums is a scalar multiple of ℓᵗℓ; thus the preceding computation covers this additional possibility. If there is no added terminal coefficient, the budget already rules out any completion S with first block row e₂: WS=W forces the second-cut multiplicities in its first later block to be 2,2. Then dim(e_(H,1)Ue_(H,2))=3, less than the four independent operators u,B₁r₁,B₁r₂,B₂r₁ on the growing binary forms.

## Adding a second boundary at the other first-degree transition

The previous rank-one Euler defect of F can be removed entirely in a different finite coefficient. Keep the linked y ideal. Add a second square-zero bimodule with left regular A=(B₁=id,B₂=0) supported at output two. Its right horizontal modules are P_L^K at input one and P_H^K at input zero. On the right take r₁ from the L-generator at level one to the H-generator at level zero, r₂=0 and u to the corresponding B₁ embedding. The right section equations hold, since the H-space at input one is zero. This second term is generated at input one and has no separate degree-two generator. Along with the first linked y it gives
```
G₁₀=G₂₁=(4 6;2 4),       G₂₀=(8 11;5 8).
```
Now F is an E-isometry on the whole six-space. The affine W has the same blocks W₀,W₁ as above and W₂=−ℓᵗℓ. One has H=ℓᵗℓ,
```
φᵗE=(−ℓ,ℓ,0),        (Eφ)ᵗ=(0,−ℓ,ℓ).
```
Suppose a return S fixes D, starts with e₂, and kills v=(d,d,0) as in the earlier genuine ordinary kernel. Set K=S F. Because F is an isometry, the Laurent requirement makes the nonsingular stable and nilpotent subspaces of K Euler-orthogonal from the stable side, and K is an E-isometry on its stable subspace. Moreover D lies in that subspace, K acts there on D by M and its initial component on an arbitrary input t is (Kt)₀=M t₂. The vector v belongs to the nilpotent subspace because Fv=v. There is no possible stable rank.

Rank two fails since E|_D=ℓᵗℓ is singular. Rank five is impossible since the one-dimensional nilpotent space spanned by v is isotropic. In rank four, the nilpotent space has dimension two. If K is zero on it then every t therein has t₂=0. Otherwise t can be chosen with Kt=v, since the kernel in this plane is then Qv, so t₂=d for a normalized generator. In either case all t in the plane satisfy ℓt₂=0. Orthogonality from D forces Wt=0, whence ℓt₀=ℓt₁. Direct computation gives vᵗEt=−ℓt₀+ℓt₁+ℓt₂=0, contradicting nonsingularity of the nilpotent plane.

For rank three set p=D(1,0)ᵗ. Thus Kφ=φ, Kp=p+φ, and E(p,p)=1, while φ is orthogonal to D on both sides. Choose a complement ψ of D in L. Nonsingularity forces both E(φ,ψ) and E(ψ,φ) nonzero. The one-dimensional quotient action on ψ has scalar one, by E-invariance on φ,ψ. Write Kψ=ψ+t p+sφ. Comparing the pairings of p and ψ in both orders gives t=−E(φ,ψ)=−E(ψ,φ), necessarily nonzero. By the two formulas above, if a_i=ℓψ_i then t=a₀−a₁=a₁−a₂. But (Kψ)₀=Mψ₂ forces t=a₂−a₀, yielding t=0 in characteristic zero. This contradiction excludes the remaining rank. The assumptions on the terminal evaluation and the indicated regular kernel are essential to this second test.

## All regular-left replacements in these three blocks

The rank argument in fact applies to arbitrary additions of bimodules that have regular horizontal left columns in all three off-diagonal Cartan blocks, provided the original ordinary kernel v and positive family are retained. No global isometry assumption on F is required. The needed hypothesis on the raw Cartan matrices is simply
```
ℓG₁₀=2dᵗ,       ℓG₂₁=2dᵗ,       ℓG₂₀=3dᵗ.
```
These hold for the saturated x-free coefficient before the extra regular columns and survive any such additions. In particular additions at either first-degree transition are allowed.

First solve the upper triangular linear system Gᵗ(Eφ)=φ, using G₀⁻ᵗd=ℓᵗ. Its three successive blocks from the bottom are ℓᵗ, −ℓᵗ, 0, by exactly those three raw identities. Hence (Eφ)ᵗ=(0,−ℓ,ℓ), and H d=DᵗEφ=0. The individual blocks W_i of W=DᵗE satisfy W₀d=ℓᵗ and W₁d=−ℓᵗ by the inverse of the first two block columns, hence W₂d=0. At the reflection stage the affine vectors D are stable and F acts on each horizontal level by M. The one-stage Laurent Euler condition on these affine vectors therefore requires Mᵗ W_i M=W_i for every i. If it already fails, the proposed finite regular side is excluded. Any 2×2 bilinear form A with this parabolic invariance satisfies dᵗA=−(Ad)ᵗ, by expanding M=I+dℓ. Consequently
```
φᵗE=(−ℓ,ℓ,0),   vᵗE=(−ℓ,ℓ,ℓ),    H=cℓᵗℓ for an integer c.
```
For the middle equality subtract from φ the terminal supported d, whose Euler row is (0,0,−ℓ). The integer c follows from the unitriangular integral Cartan and H d=dᵗH=0.

Apply the preceding stable/nilpotent argument to the full two-step K=SF, which has the outgoing Euler property on its stable phase regardless of F's behavior on other vectors. The positive modules put D within its stable subspace, and the terminal-evaluation return gives (Kt)₀=M t₂. Ranks five, four and two fail without any change. For rank three, in the notation of the preceding paragraph the two comparisons of p,ψ now give c t=a₀−a₁=a₁−a₂, both nonzero by nonsingularity and φ being orthogonal to D. Initial-row transport still gives t=a₂−a₀, so (2c+1)t=0. This contradicts integral c in characteristic zero. It follows that regular-left corrections, even when made on every strip and even when they increase the proposed stable rank, cannot work with this ordinary kernel and endpoint transport. This imposes no such conclusion on a different kernel or a coefficient whose actual horizontal column defects have changed.
