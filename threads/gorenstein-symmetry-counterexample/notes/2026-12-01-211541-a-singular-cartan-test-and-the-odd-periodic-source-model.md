# A corner evaluation, its integral obstruction, and a rational 70-dimensional trial

Date: 2026-12-01T21:15:41+09:00
Agent: Codex and /root/finite_side
Status: proved/agent. Independent audit and owner check are pending.

Let k be a field, B split basic finite-dimensional of finite global dimension, f a sum of primitive idempotents, S=fBf split basic Frobenius, U=D(fB). Denote the primitive idempotents of S by f₁,…,fᵣ, also used as idempotents of B. Let V be an (S,B)-bimodule left-projective over S. Set Z=V⊗ᴸ_B U and K=cone(DV⊗_S Z→DB⊗ᴸ_B U) with the original evaluation map. A necessary condition for a finite left regular injective dimension in the algebra A=[[B,U],[V,S]] with both off-diagonal products zero is that K be perfect as a right S-complex. The result below even treats any bimodule map between the displayed two terms.

## Explicit sink and crossing fold

Use the Auslander algebra of the radical-square-zero two-cycle, described by the cyclic ordered arrows p₀→ℓ₀→p₁→ℓ₁→p₀ with ℓ₀→p₁→ℓ₁ and ℓ₁→p₀→ℓ₀ zero. Add an arrow p₀→g to a new sink and set ℓ₁→p₀→g=0. Then f=p₀+p₁ gives the prescribed corner S. The right projective P_{p₀} has socle at both g and p₁, hence is noninjective. Finite global dimension follows directly from the simple resolutions: rad P_{p₀}=P_{ℓ₀}⊕P_g and rad P_{p₁}=P_{ℓ₁}; rad P_{ℓ_i} is the simple at p_{1−i}; the sink simple is projective.

The injective I_g is the length-two module on the arrow p₀→g. It has minimal sequence 0→L=P_{ℓ₀}→E=P_{p₀}→C=I_g→0. Fold it to get V with rows E and L⊕C, the maps E→L⊕C being quotient to C and L⊕C→E inclusion of L. This exact two-periodic diagram is left S-projective. On applying −⊗ᴸ_B U the sequence is still an ordinary short exact sequence T₀→Q→T₁, where T_i are the right S-simples and Q is the length-two indecomposable right projective. Indeed the Hom complex for I_g into fB is fBp₀→fBℓ₀, the epimorphism from a projective left S-module onto its simple top; its kernel is the left simple at p₁. Duality proves I_g⊗ᴸ_B U=T₁ and the assertion. Each row of Z therefore has length two. As V e_g is an indecomposable projective left S-module, e_g DV⊗_S Z is one such row, and e_g DB⊗ᴸ_B U=T₁ has length one. Thus e_g K has odd Euler dimension and cannot be right S-perfect. If instead Ve_g=0, one has e_g K=T₁ directly.

## The two-cycle for arbitrary B and V

Let χ=χ_B be the Euler form on G₀(B) of right modules, and ν the Serre automorphism induced by −⊗ᴸ_B DB. For a right S-complex T write δ(T) for the Euler dimension at p₀ minus that at p₁. Both indecomposable right S-projectives have δ=0. Define p=[f₀B]−[f₁B], w=ν⁻¹p. For each right B-module or bounded complex Y, the duality (Y⊗ᴸ_B D(fB))^*≅RHom_B(Y,fB) gives

    ψ(Y):=δ(Y⊗ᴸ_B U)=χ(Y,p)=χ(w,Y).

In particular ψ(I_b)=χ(I_b,p)=χ(P_b,w)=w_b, its b-component in the simple basis. Write e=[f₀V]=[f₁V], an equality since V is an exact two-periodic diagram of right B-modules (or since e_bDV is right S-projective and its two components have the same dimension). Set ρ=ψ(e). The two rows of Z therefore have δ=ρ. For each primitive b of B, e_b DV has d_b=dim f₀V e_b indecomposable projective summands over S because each indecomposable projective has vector (1,1); in particular (d_b)_b=e. Since e_b DV is projective, e_b DV⊗_S Z has δ=d_bρ. Perfectness of e_b K would force w_b=ψ(I_b)=d_bρ. Thus w=ρe and

    χ(w,w)=ρ χ(w,e)=ρ².

But χ(w,w)=χ(p,p)=1−1−1+1=0 by the four one-dimensional spaces in fBf. Thus ρ=0 and w=0, impossible since the two B-projectives in p are distinct and their Grothendieck classes are independent for finite-global-dimension B. Therefore K fails the necessary perfection test before any iteration.

## More general singular auxiliary Cartan matrices

Let C_{ij}=dim f_iSf_j. For any nonzero rational vector α∈ker C, define a functional δ(T) via the Euler dimension vector of a right S-complex evaluated on α. This vanishes on perfect complexes. Put p=Σ α_i[f_iB], w=ν⁻¹p. The same duality gives δ(Y⊗ᴸ_B U)=χ(w,Y) and δ(I_b⊗ᴸ_B U)=w_b. For each i let d_i be the vector, indexed by b, of the multiplicity of f_i S in the projective right S-module e_bDV. These integers may be treated as elements of G₀(B) in its simple basis. Then v_j:=[f_j V]=Σ_i C_{ij}d_i, since the j-component of e_bDV is dual to f_jVe_b. Define λ_i=χ(w,d_i). The row f_j Z has δ equal to ρ_j=χ(w,v_j), so ρ=Cᵀλ. Right S-perfection of K again forces w=Σ_j ρ_j d_j. Consequently

    λᵀ Cᵀ λ=χ(w,w)=χ(p,p)=αᵀ Cᵀ α=0.

If (C+Cᵀ)/2 is positive semidefinite and its nullspace lies in ker Cᵀ, this forces ρ=Cᵀλ=0 and gives w=0, again impossible. In particular every singular symmetric positive semidefinite C is excluded. For a radical-square-zero cyclic Nakayama algebra of even length at least two, C=I+P for the cyclic permutation P; vᵀCv=(1/2)Σ_i(v_i+v_{i+1})². Its nullspace is the alternating line, which is also ker C and ker Cᵀ. For an odd cycle C has determinant two, so there is also a test modulo 2.

The same identity can be used over a prime field on the integer classes of the original algebra. Since B has finite global dimension its projective classes and its Serre images are integral bases, so w remains nonzero whenever α does. For the radical-square-zero three-cycle take α=(1,1,1) modulo 2. The form λᵗCᵗλ is one on every column of Hamming weight one or two and zero on (0,0,0) and (1,1,1). Both zeros lie in ker Cᵀ. Therefore this three-cycle is also excluded for every such B and V over the original field k, including in characteristic zero. The five-cycle admits zeros of weight two on nonadjacent vertices outside that kernel.

## An odd-periodic construction over ℚ


For r≥2 use vertices p_i,ℓ_i with indices modulo r, arrows a_i:p_i→ℓ_i and b_i:ℓ_i→p_{i+1}. Products are written left to right. Set b_i a_{i+1}=0. Add h_i≥0 new source vertices g_{ih} each with one arrow c_{ih}:g_{ih}→p_i, and impose c_{ih}a_i=0. There are no other relations. Then B has dimension 5r+2Σh_i, and f=Σp_i gives S=fBf, the radical-square-zero r-cycle with induced arrows a_i b_i. The right projective P_v is e_vB, the right injective I_v=D(Be_v), and L_v denotes the right B-simple. One has rad P_{p_i}=P_{ℓ_i}, rad P_{ℓ_i}=L_{p_{i+1}}, rad P_g=L_{p_i}. These formulas give finite global dimension. Write T_i for the right S-simple at p_i and Q_i=p_i S for its projective cover, with socle T_{i+1}. In the singular category D_sg(S)=[stable mod S], T_i[1]≅T_{i−1}. Its indecomposables are precisely the r stable simples by the classification of modules over a radical-square-zero cycle (equivalently a cyclic complex of vector spaces splits into its homology and contractible pairs).

Let U=D(fB), let F(Y)=Y⊗ᴸ_B U, and let V be any (S,B)-bimodule projective over S on the left. As above Z=V⊗ᴸ_B U and K=cone(DV⊗_S Z→DB⊗ᴸ_B U), with map induced by the dual regular evaluation. The functor F on finite right B-complexes is dual to RHom_B(−,fB). In particular F(P_{p_i})=Q_{i−1}, F(P_{ℓ_i})=T_i and F(P_g)=0. The inclusions rad P_{p_i}→P_{p_i} go under F to the socle inclusions T_i→Q_{i−1}: dually this is the surjection fBp_i→fBℓ_i with the evident path generator. Hence F(L_{p_i})=T_{i−1}. The inclusion L_{p_{i+1}}→P_{ℓ_i} gives an isomorphism under F: equivalently a generator of fBℓ_i is the path a_i, and multiplying by b_i gives the socle path a_i b_i in fBp_{i+1}. Thus F(L_{ℓ_i})=0. From the sequence for rad P_g, F(L_g)=T_{i−1}[1]. As I_{ℓ_i} is the length-two module P_{p_i}/L_{p_{i+1}}, the same argument gives F(I_{ℓ_i})=T_{i−1}; the map F(L_{p_{i+1}})→F(P_{p_i}) is the socle inclusion. Alternatively all old right B-modules retain their two-term old-projective resolutions, and on those modules F agrees with exact restriction to f followed by rotation of the vertex labels.

Finally, each I_g=L_g. The left B-actions of the c_{ih} on DB assemble the right B-linear map

    I_{p_i} → ⊕_{h=1}^{h_i} I_{g_{ih}}

with kernel P_{p_{i−1}}. Indeed the target records the dual coordinates on the arrows c_{ih}, and deleting them leaves the original injective at p_i, supported on the old projective path p_{i−1}→ℓ_{i−1}→p_i. Thus F sends this map to an isomorphism in D_sg(S). In particular the singular image of I_{p_i} is h_i copies of T_{i−2}.

## A 70-dimensional rational test

Set r=5, with h₀=1 and no other added sources; denote that source by g. Define three semisimple right B-modules

    W₀=W₂=L_{p₀},  W₁=L_{p₀}⊕(⊕_i L_{ℓ_i})⊕L_g,  W₃=W₄=0,
    V=⊕_i D(Q_i)⊗_k W_i.

Then dim B=27, dim S=10, dim U=15 and dim V=18, giving A=(B×S)⋉(U⊕V) of dimension 70. To verify the numerical test directly, ψ(Y) means total Euler dimension of F(Y) modulo 2. The preceding formulas give ψ(L_{p_i})=1, ψ(L_{ℓ_i})=0, ψ(L_g)=1. The vector w_b=ψ(I_b) has entries one precisely at p₀, the five ℓ_i, and g. In the notation of the Cartan argument above, d₀=d₂=[L_{p₀}], d₁=w, and ψ(W₀),ψ(W₁),ψ(W₂) are 1,0,1 modulo two. Since p_j D(Q_i) has dimension C_{ij}, C_{ij}=δ_{ij}+δ_{j,i+1}, the row parity vector for Z is (1,1,1,1,0). Summing d_i with those coefficients gives w modulo 2, so every K row has even total Euler dimension. This is the complete integral Cartan lattice criterion here: the rows of I plus the cyclic permutation span the index-two even-sum lattice, since their determinant is 2 and each has sum 2.

The e_{ℓ₁} row of DV is Q₁. The corresponding source of the cone is F(p₁V)=F(W₀⊕W₁)=T₄^{⊕2}⊕T₄[1]. Its target is F(I_{ℓ₁})=T₀. The map is zero in the bounded derived category: there are no maps of modules T₄→T₀ and no negative Ext. Thus

    e_{ℓ₁}K ≅ T₀ ⊕ T₄[1]^{⊕2} ⊕ T₄[2].

This is not S-perfect, as T₀ is a nonprojective simple over a self-injective algebra. More generally if V kills rad B on the right, the evaluation to I_{ℓ_i} factors through its socle L_{ℓ_i}, whose F-image vanishes. Every such row then splits off T_{i−1}.

## Arbitrary V and any multiplicities h_i

Assume K is perfect as a right S-complex. The row b evaluation then gives isomorphisms in D_sg(S)

    e_b DV⊗_S Z  ≅  F(I_b),

natural for the left B-actions. Each e_b DV is a genuine projective right S-module. Set z_j equal to the singular image of p_j Z. Since F(I_{ℓ_i})=T_{i−1}, every stable simple is a direct sum of copies of the z_j according to the indecomposable projectives occurring in e_{ℓ_i}DV. There are precisely r rows z_j. Krull–Schmidt therefore forces them to be the r nonzero pairwise distinct stable simples in some order, each with multiplicity one. Consequently every e_b DV decomposes into exactly the projective types and multiplicities dictated by F(I_b). In particular each g_{ih} forces a single type Q_j with z_j=T_{i−2}, and e_{p_i}DV must be Q_j^{h_i}.

If h_i=0 this gives Vp_i=0. If h_i>0, naturality applied to I_{p_i}→⊕I_{g_{ih}} identifies the map between the source rows with the tensor over S of

    e_{p_i}DV → ⊕ e_{g_{ih}}DV.

Before tensoring, this is the k-dual of the right-action map ⊕ Ve_{g_{ih}}→Ve_{p_i}. Both sides of the displayed map are Q_j^{h_i}. As End_S(Q_j)=k for r≥2, it is a scalar matrix acting on those copies. After tensor with Z this matrix is an isomorphism on z_j^{h_i} since the target right-B-module map goes to an isomorphism in D_sg(S). The matrix is therefore invertible over k. Dualizing shows that the sum of the incoming c_{ih} maps surjects onto Vp_i. The defining relations c_{ih} a_i=0 force V a_i=0. This conclusion also holds if h_i=0, as Vp_i=0 then.

But a_i is the only nontrivial path ending at ℓ_i, since every possible two-arrow continuation into it vanishes. If Va_i=0 then the evaluation DV⊗_S V→DB has its ℓ_i-row supported on the functional dual to e_{ℓ_i}, namely in soc I_{ℓ_i}=L_{ℓ_i}. Its F-image is zero. The target F(I_{ℓ_i})=T_{i−1} is nonzero in D_sg(S), contrary to the necessary row isomorphism. Hence K is not perfect for any V in the stated class. The proof concerns precisely the displayed source attachments and the remaining-cone model.


## Canonical implications

For the partial injective coefficient U=D(fB), the S-evaluation is already invertible. The other evaluation excludes all even radical-square-zero cycles and the three-cycle without any restriction on B beyond its finite global dimension and the prescribed corner. A five-cycle can pass the integral Cartan test. For the explicit Auslander algebra with arbitrary numbers of the indicated added sources, naturality still prevents a perfect evaluation cone. In the 70-dimensional example U is nonprojective on the right over S: fB contains a simple left S-column at each ℓᵢ. Weight zero for the opposite side therefore proves infinite right regular injective dimension as well.
