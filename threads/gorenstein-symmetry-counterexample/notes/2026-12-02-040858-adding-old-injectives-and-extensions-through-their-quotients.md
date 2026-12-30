# Adding both an old injective and an extension through its quotient

Date: 2026-12-02T04:08:58+09:00
Agent: Codex finite_side
Status: proved/agent, with computational evidence where indicated. Independent audit and owner check pending.

Let R denote the 336-dimensional rational algebra. We use right modules and write Pᵢ=eᵢR, Iᵢ=D(Reᵢ), S=S₄ and U=DT₄. Fix an active eight-dimensional interval extension Z₈, and put W=Ω(DZ₈). The established SL₂ equivalence transports the calculation to every active line. The quiver presentation and orientation are those of the terminal interval comparisons. We order the fixed modules by P₀,…,P₄,S,U,W,I₀,…,I₄, and put the source in the row of each Hom matrix.

## The old injectives

All maps from an old injective into R⊕S⊕U⊕W vanish. In particular End_R(R⊕DR) is the triangular algebra with diagonal R,R and off-diagonal DR, up to interchanging the two diagonal vertices. It has infinite regular injective dimension on each side. Indeed for a triangular algebra A=[[R,M],[0,R]] with first diagonal idempotent e, Ae is free as a right R-module. The exact right-module functor N↦Ne thus sends projectives to projectives. On the right injective D(Ae) it takes the value DR. The old left regular injective dimension was infinite, so this injective has infinite projective dimension. The reflected statement at the second idempotent uses the old right regular injective dimension.

In End_R(R⊕S⊕U⊕W⊕DR) the projective test at each old vertex does have its named injective partner, by Hom_R(−,Iᵢ)=D Hom_R(Pᵢ,−). Nevertheless the full endomorphism algebra has dimension 1444 and Cartan determinant 30. Even adding only selected injectives gives unequal row and column lattices in all 32 cases. One may in addition choose any subset of the three modules obtained by applying right-left duality and the vertex-reversing anti-involution to S,U,W. The old projective and injective labels are exchanged by i↔4−i. The two groups of terminal summands have disjoint supports {0,1} and {3,4}; all cross maps are zero. These facts give the Hom matrices of all 256 choices from the original 13×13 matrix. In every case the column Hermite normal forms of C and Cᵀ differ. Finite injective dimension on either side would force equality of the two lattices: a finite resolution yields one inclusion and their maximal nonzero determinantal divisors are equal. Thus all 256 examples have both regular injective dimensions infinite.

## A two-way connection through the injective quotient

Let K=I₁/S₁ and retain I₁. The vector of K is (15,12,2,0,0), and W has vector (0,0,0,9,13). The dimensions of Ext¹(W,Iⱼ/Sⱼ) are (0,4,0,6,0). Write E=Ext¹(W,K). Every nonzero ξ∈E gives an exact sequence

    0 → K → Bξ → W → 0.

Here I₁→K→Bξ is nonzero, and Bξ surjects onto W, which embeds in a projective. Thus the bridge has an incoming map from the selected injective and an outgoing map to the old regular module. The composite vanishes by Hom(I₁,R)=0.

The disjoint supports give Hom(K,W)=Hom(W,K)=0. Consequently a morphism Bξ→Bζ is a pair (a,b)∈End(K)⊕End(W) such that aξ=ζb. The End dimensions are 51 and 37, and the ordinary trace forms of both have rank one, so each is absolutely local with residue field ℚ. In a QPA basis ξ₁,…,ξ₄ of E, the four middle terms have endomorphism dimension 87. Hence for each ξᵢ the image of (a,b)↦aξᵢ−ξᵢb is the line spanned by ξᵢ. The radicals preserve every one of these lines and act nilpotently there, hence kill E. The images of a and b on all of E are just their residue scalars. It follows that Bξ is absolutely indecomposable for every nonzero ξ, with endomorphism dimension 87: for ξ=ζ the two residues must coincide, leaving a local endomorphism algebra. Distinct lines yield nonisomorphic modules, with Hom dimension 86 in each direction.

The fixed modules have the same Hom dimensions with every Bξ. For instance maps W→Bξ correspond to the 36-dimensional radical of End(W), since Hom(W,K)=0 and the radical kills ξ. Maps from each Iⱼ land in K since Hom(Iⱼ,W)=0. Maps from Bξ to each Pⱼ factor through W because K is an injective quotient and Hom(I₁,Pⱼ)=0. The S-socle calculation uses Ext¹(S,K)=0. The remaining entries follow from the disjoint supports and projective or injective evaluation. In the chosen ordering the incoming column and outgoing row are, respectively,

    (15,12,2,9,13,9,0,36,10,51,105,110,51),
    (43,91,85,41,8,4,5,37,15,12,2,9,13).

Choose any set of old injectives containing I₁ and retain R⊕S⊕U⊕W. For an arbitrary finite set of n distinct nonzero rational extension lines, let F denote the fixed Cartan matrix, b the incoming column and c the outgoing row, all restricted to the selection. The module block is I_n+86·11ᵀ. Direct reduction to the constant-vector line gives determinant d₀+nd₁, where d₀=det F and d₁=d₀k, k=86−cF⁻¹b. With E₀=F⁻¹Fᵀ, the fixed square block of C⁻¹Cᵀ is

    (N₀+nN₁)/(d₀+nd₁),
    N₀=d₀E₀,   N₁=d₀(kE₀−F⁻¹b(bᵀ−cE₀)).

The three coefficient arrays are integral after the displayed scaling. For a nonsingular integral result its denominator divides every entry of d₁N₀−d₀N₁. The checker takes their gcd, visits all its signed divisors, and separately rules out an integral n≥1 with zero determinant. None of the 16 selections admits n≥1 with integral fixed block. For the full generator-cogenerator the determinant is 30−420n and the gcd is 60. Thus every resulting endomorphism algebra has both regular injective dimensions infinite. Repeating a line changes multiplicities and preserves the Morita class.

The rational calculations are verified-computationally in the stated scope. The arguments using the module matrices and the Schur complement are proved/agent. See the [rational certificate and reproduction commands](../../../results/gorenstein-symmetry-counterexample/injective-bridges.md) and the [original terminal construction](2026-12-02-034129-two-independent-returns-resolve-the-projective-at-the-last-interval.md).
