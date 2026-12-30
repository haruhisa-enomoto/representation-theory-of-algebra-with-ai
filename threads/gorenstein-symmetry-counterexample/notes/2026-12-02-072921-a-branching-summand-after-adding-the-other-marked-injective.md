# A branching summand in the second syzygy of the repaired injective

Date: 2026-12-02T07:29:21+09:00
Agent: receiver, finite_side and Codex
Status: proved/agent.

Let L be the 82-vertex rational endomorphism algebra of the two-sheet Frobenius host. Write j,j′ for its two Schurian markings, Q=Leⱼ, Q′=Leⱼ′, T=DₖQ, T′=DₖQ′, P=eⱼL and H=DₖP. Fix

    B = [[L,Q],[T²,k_b]],      D₀=(eⱼ+b)B(eⱼ+b),
    J = Dₖ((eⱼ+b)B),          K=Y_b⊕(T′)²,        Y_b=Dₖ(Bb),
    V = D₀g⊗ₖK,                A=[[B,J],[V,D₀]],

with zero mixed products in B and inflation from L to B on T′. The new corner D₀ has arrows α:f→g and β₁,β₂:g→f and all its length-two paths vanish. The arguments use right modules.

**Associative full pairing.** There is a nonzero right L-map h:T′→P, vanishing on both marked coordinates and an isomorphism on the sum of the old regular coordinates. Indeed, for L=End_R(G) the natural map ψ_{N_{j′}}:Dₖ Hom_R(N_{j′},G)→Hom_R(G,νN_{j′}) identifies the target with P since νN_{j′}=N_j. As established in [the Frobenius construction](2026-12-02-072059-the-second-omitted-injective-survives-matched-products.md), its evaluations at projectives are isomorphisms, and at the two markings they are zero since the ordinary Hom there survives stably. In the opposite convention apply the same argument to the dual generator. In particular h(T′)Q=h(T′)Q′=0.

Use each extra T′ once, and put the contribution of Y_b equal to zero. In the old L-to-L part of Jg⊗ₖK define μ((q₁,q₂), (t₁,t₂))=q₁h(t₁)+q₂h(t₂); all other old components give zero. The other pairing is supported on T′²⊗H in the g-to-f corner and takes (t₁,t₂),η to Ση(h(tᵢ))βᵢ. The old product is B-bilinear since h(T′)Q=0 and T=DₖQ. The other map is B-balanced, including inputs from old Q into Jf, because the resulting functional is p↦p q and h(T′)q=0. Its image is the whole β-plane. In the first Morita identity the nonzero component is an equality of functionals on P; its value at p on each side is Σ(p qᵢ)η(h(tᵢ)), using eⱼLeⱼ=k. On Jg both sides vanish as the image of μ kills Q. In the second Morita identity the image of ν kills D₀g, and the image of μ kills all of K, since it annihilates Q and Q′ on the left. This proves associativity. Taking qᵢ=eⱼ in one channel, h(tᵢ) nonzero and η(h(tᵢ))=1 makes the common triple product nonzero at eⱼ.

**The primitive right injective I_b has infinite projective dimension for every associative choice of the outer products.** Multiplication followed by coefficient evaluation on fVb=k induces a homomorphism fA→I_b. Its old component is K→Y_b with kernel T′²; its new component is the perfect pairing fD₀×D₀g→k given by the coefficient of α. These multiplications involve only the two fixed bimodule actions, so

    Ω_A I_b = i(T′)²,

where i means extension by zero on b,f,g. The cover is minimal since fA is indecomposable and its kernel is concentrated on old coordinates. We now prove that Ω_A(iT′) has S_f as a direct summand for all products.

More generally, let M be a right L-module whose extension by zero is a right A-module. For its projective cover π:U→M over L use the respective old projectives of A, obtaining an A-cover onto iM. Indeed the old component is the given cover and the generators of iM are at precisely its old top coordinates. This can also be obtained by applying extension of scalars from the old idempotent, which sends each summand of U to its corresponding right A-projective. Its kernel N has old L-part ker π and f-part F=U⊗_L H, entirely contained in N. At b the cover is U⊗_L Q. At g its old component is U⊗_L Q². Every vector in F is killed by all outgoing arrows from f: the bimodule map (e_LJf)α=0, and Vf=αVg, so D₀-balancing also kills (e_LJf)Vf. Thus every line in F spans a copy of S_f.

For every module map θ:M→P with θ(M)Q=0 set

    ℓ(u⊗η)=η(θ(πu)).

This is nonzero if θ is, since π is onto. Extended by zero to all components other than f, ℓ defines an A-map N→S_f. To see this, the incoming old L-to-f multiples of (ker π) are killed by π. The incoming multiples from b use bJf, whose product with old Q has the form η_q(p)=pq up to a scalar. The incoming g-to-f arrows βᵢ evaluate (q₁,q₂) against p by the same formula for qᵢ. All these are killed since θ(M)Q=0. The f-corner itself is k. These cover every possible source of a product ending at f. A line in F on which ℓ is 1 therefore splits off S_f.

This argument computes its exact multiplicity in N: maps N→S_f are precisely the linear forms on F killing (ker π)H, as well as the b and g incoming images. The first condition amounts to factoring through M⊗_L H, equivalently coming from some θ:M→P. The second is exactly θ(M)Q=0. Since every vector of F is in the f-socle, a simultaneous set of dual vectors splits off S_f to that multiplicity. Taking M=T′ gives multiplicity one, because the ordinary Hom_{right L}(T′,P)≅End_R(N_j)=k.

Finally Ω²_A S_f=S_f²: α maps gA onto rad fA with kernel spanned by the βᵢ, and these kill V. Thus pd S_f=∞ and Ω²_A I_b contains two copies of S_f. This establishes id(_A A)=∞. The usual nonzero Ext²_A(S_f,gA) and the same branching establish id(A_A)=∞. The first statement in particular excludes the choice with genuine full feedback, regardless of the ordinary Cartan calculation.

## The full integral Cartan calculation

Write C for the 82-vertex Cartan matrix of L and let Eᵢ be the unit vector at mark i. The layer involution S satisfies Cᵀ=SC=CS. Put q=C Eⱼ, q′=C Eⱼ′, w=EⱼᵀC. With a general K having old row vᵀ and b-dimension s, the complete Cartan in order L,b,f,g is

    H = ( C    q    wᵀ   2q )
        ( 2qᵀ  1     1    1 )
        (  vᵀ  s     1    1 )
        (  vᵀ  s     2    1 ).

Here v=q+2q′ and s=1. All the new columns projected to L are integer combinations of columns of C, and the new rows projected to L are integer combinations of rows of C. More explicitly the upper right block is CU with U=(Eⱼ,Eⱼ′,2Eⱼ), and the lower left block is VC with rows 2Eⱼ′ᵀ, Eⱼ′ᵀ+2Eⱼᵀ, Eⱼ′ᵀ+2Eⱼᵀ. Subtracting their old columns gives a three by three residual matrix with rows (−1,−1,−3), (−2,−2,−5), (−2,−1,−5). It has determinant 1. Hence im H=(im C)⊕ℤ³. The transpose argument gives im Hᵀ=(im Cᵀ)⊕ℤ³, which is the same lattice. Both old singular classes also occur on restriction, from the b projective and from the added T′ summands. Compared with the [168,542-dimensional algebra](2026-12-02-071613-three-projective-injectives-and-the-integral-cartan-test.md), the new two copies in each of the f and g rows add 4·1,198 dimensions. This algebra has dimension 173,334 and 85 primitive types.
