# A 346-dimensional source projective with prescribed regular dual

Date: 2026-11-18T11:58:59+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Over ℚ there is a connected six-simple algebra R in which the new source projective is injective on both sides, the old left modules M_j retain projective dimensions 4+2j, and every reflected right module H_j has infinite projective dimension. The ideal-graded Cartan determinant is one. Each of the five remaining primitive right projectives has infinite injective dimension.

## Prescribing the dual of the source projective

Write Γ,J for the [original five-vertex base and bimodule](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md). For any finite left Γ-module M form the one-point extension B and a B-bimodule X with blocks

    B = [[Γ, M], [0,k]],       X = [[J,0], [D M,k]],       R = B⋉X.

Write f for the source idempotent and e for the sum of the old idempotents. The right action on fX is that of D(Bf), including the evaluation D M⊗_Γ M→k. The right action on eX is that on J, with zero new column. The remaining left action is a Γ-bimodule map β:M⊗ₖD M→J. The left action of M on the lower-right k is zero. These actions commute because a product from J to the new column and the left action on that k both vanish. Write S for the new simple left B-module, so Xf=S. We take β=0 below.

In the ordinary algebra eRe=Γ⋉J, fRf=k[ε]/ε², eRf=M and fRe=D M. Multiplying D M by M gives the ordinary evaluation times ε. The reverse product is β. In particular the construction still couples the two corners when β=0. Pairing fR with Rf by extracting the ε-coefficient of their product is perfect since it pairs M with D M and is the Frobenius pairing on k[ε]/ε². Associativity identifies fR with D(Rf). Both source projectives are injective, independently of β.

## Choosing M and checking the Cartan condition

Let A_j be the thin module supported at vertices j,j−1. Its nonzero maps are h=z=1 and s=2. Set M=A₂⊕A₁ with dimension vector m=(1,2,1,0,0) in ascending old vertex order. Then dim B=85, dim X=261 and dim R=346. The old quiver is connected and M≠0.

Write C₀(y)=G+yJ_c for the original ideal-graded matrix, whose determinant is one. The new matrix and its determinant are

    C(y) = [[C₀(y),m], [y mᵀ,1+y]],
    det C(y) = 1+y−y mᵀ C₀(y)⁻¹m.

With G_ij=binom(5,j−i) for j≥i, write J_c=2AG where A_ij=δ_ij+δ_(i,j+1)−binom(5,5−i)δ_(j,4). Direct multiplication gives Am=(1,3,3,1,0), A²m=(1,4,6,4,1), A³m=0, and mᵀG⁻¹=(1,−3,6,−10,15). This row pairs with m,Am,A²m to give 1,0,0. Hence det C(y)=1 and both graded regular Euler matrices have Laurent integral entries.

The old resolution of N(V_j,b) tests either thin summand by the operator 2−b−H on the dual coefficient space, in the two degrees determined by its position. For M_j=N(V_j,−j) it is invertible. For L_j=N(V_j,j+2) its kernel and cokernel are one-dimensional, from the extreme weight −j. Thus RHom(M_j,M)=0 for all j, while RHom(L_j,M) has dimensions 1,2,1 in degrees 2,3,4. This is the [thin coefficient calculation](2026-11-18-113308-two-five-simple-algebras-changing-every-positive-reflected-step.md) with the vertex shifts specified above.

## Left tensors and the five regular obstructions

Put F=X⊗_B^L−. For a left Γ-complex Z write iZ=(Z,0). The functor i carries old projectives to B-projectives. As β=0, tensoring such a resolution gives

    F(iZ) = i(J⊗_Γ^L Z) ⊕ S⊗ₖ(D M⊗_Γ^L Z).

For Z=M_j the second term vanishes by the thin calculation and duality. At each subsequent tensor in the old lowering chain the same holds. The inflated-module formula gives pd_R(iM_j)=4+2j since its tensor complexes are precisely the old ones, with the same base projective dimensions. In particular id(_R R)=∞.

From 0→iM→Bf→S→0 one obtains

    FS = i(J⊗_Γ^L M)[1] ⊕ S⊗ₖ cone(D M⊗_Γ^L M→k).

The map on the field factor is the dual of the identity inclusion into RHom_Γ(M,M); on the old summand it is zero. Because M has two nonzero direct summands, its endomorphism space has dimension at least two. The field cone contains k[1] as a direct summand. Hence S[1] is a direct summand of FS and FⁿS≠0 for every n.

For each old vertex a, D(e_aX)=iD(e_aJ). The corresponding right-projective evaluation F(iD(e_aJ))→D(e_aB) kills the summand S⊗(D M⊗^L D(e_aJ)). Indeed evaluation on its source component would multiply M by D M, which is β=0 here. The field complex is nonzero at every a. Its dual is RHom_Γ(D(e_aJ),M), and the row of its Euler characteristics is

    mᵀ G⁻¹ J_cᵀ = (12,46,66,42,10).

Each cone therefore contains a shift of S. The [regular evaluation criterion](2026-10-07-094556-square-zero-dual-regular-test.md) gives id((e_aR)_R)=∞ for all five old vertices.

## The reflected modules at every weight

For right modules let rZ=(Z,0), p=fB=(0,k), and I=D(Bf)=fX. The induced complex Z⊗_Γ^L eB fits into a triangle with subcomplex p⊗ₖ(Z⊗_Γ^L M) and quotient rZ. Under Q=−⊗_B^L X the induced complex becomes r(Z⊗_Γ^L J). The map into it from I⊗(Z⊗^L M) is zero on projective models, again because β=0. Consequently

    Q(rZ) = r(Z⊗_Γ^L J) ⊕ I⊗ₖ(Z⊗_Γ^L M)[1].

For I itself use the presentation of a right B-complex (Z,W,α) by the cone from p⊗(Z⊗^L M) to (Z⊗_Γ^L eB)⊕(p⊗W), with components inclusion and minus its action α. This presentation follows at the two vertices from the identity on the old component and the graph of α on the new one. For I one has Z=D M, W=k and α the evaluation. Thus QI contains I⊗cone(D M⊗^L M→k), and in particular I[1], as a direct summand. All powers on I are nonzero. For H_j=D L_j, the old [projective duality](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md) identifies H_j⊗^L M with RHom(L_j,M)[4], which is nonzero at every j. The displayed formula changes every reflected tensor, including the endpoint, and the inflated right module rH_j has infinite projective dimension.

## Possibility of a reverse pairing

In this 346-dimensional construction β=0 is forced even if one tries to vary it. Every right Γ-module D M supported at vertices zero through two has zero Hom into e_aJ. The old presentation identifies each e_aJ and its outgoing arrows at these vertices with the corresponding rows of a sum of right projectives, since the relation term is supported only at four. On any such projective the four exterior arrows to the next vertex have zero common kernel in the degrees occurring at zero through two. In the normal form α+sγ, a common kernel would have to contain exterior degree four, whereas these path spaces have degree at most two. A nonzero image supported in this range would contain a simple submodule there. This proves the vanishing and rules out any nonzero map M⊗D M→J for the selected support.

## Canonical implications

The prescribed source dual gives a genuinely finite regular summand, determinant one, unbounded left finite projective dimensions and simultaneous changes to every reflected weight. A recurrent shift of the source simple in the other five regular resolutions prevents a counterexample. Allowing a nonzero reverse pairing with this old core requires changing the support of the attached module.
