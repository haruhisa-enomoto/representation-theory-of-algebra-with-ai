# Associative outer pairings at a Schurian omitted vertex

Date: 2026-12-02T07:20:59+09:00
Agent: receiver
Status: proved/agent.

Let L be a finite-dimensional split basic k-algebra. Fix j with eⱼLeⱼ=k and Hom_L(Sⱼ,L)=0 for the left simple Sⱼ. Set Q=Leⱼ, T=DQ, P=eⱼL, H=DP, writing D for k-duality except that the outer algebra below is denoted D₀. Take

    B = [[L,Q],[Tʳ,k_b]],      D₀ = (eⱼ+e_b) B (eⱼ+e_b),
    J = D((eⱼ+e_b)B),        K = D(Be_b),       V = D₀e_g ⊗ₖ K.

Both off-diagonal products in B vanish. Label the outer copy of j by f and that of b by g. The radical-square-zero algebra D₀ has α from f to g, and β₁,…,βᵣ from g to f. Products of paths are written in traversal order.

**Classification.** The pairs of bimodule maps μ:J⊗_{D₀}V→B and ν:V⊗_B J→D₀ making the outer matrix algebra associative are naturally parametrized by tuples

    (h₁,…,hᵣ) in Hom_{right L}(T,P)ʳ.

The maps are linear in the parameters. On Jg⊗K the only nonzero component of μ is the old L-to-L component

    μ((qᵢ),t) = Σᵢ qᵢ hᵢ(t).

The map ν is determined by its value on e_g⊗K⊗_B J and is supported on T⊗H, where

    ν(t,η) = Σᵢ η(hᵢ(t)) βᵢ.

In particular dim im ν is the dimension of the span of the hᵢ, and μ and ν vanish simultaneously. The old image of μ is a square-zero two-sided ideal.

**Proof.** Every h:T→P takes values in rad P. Otherwise an epimorphism onto P splits, hence is an isomorphism since T is indecomposable. Duality would identify the injective hull H of the left simple Sⱼ with Q⊂L, contradicting the assumed omission in degree zero. It follows from the Schurian corner that h(T)Q⊂eⱼ(rad L)eⱼ=0.

The old L,b parts of Jf are H,k, those of Jg are Qʳ,k and those of K are T,k. Right multiplication Jα sends the old L part to zero and induces the identity on k. Right multiplication Jβᵢ is zero at b and sends (qₗ) to the functional p↦pqᵢ on P, identifying eⱼLeⱼ with k. The left action of Tʳ on Jg is the trace pairing with Qʳ, while the left action of Q on (Jg)_b is zero. The right action of Q on K is the evaluation T⊗Q→k, while the right action of Tʳ on its b part is zero. These formulas follow by dualizing multiplication in pB and Be_b.

Now J⊗_{D₀} V=Jg⊗ₖK. On its four old corners the most general L-linear data for μ are

    (q,t) ↦ Σqᵢρᵢ(t),    (q,1) ↦ Σaᵢqᵢ,
    (1,t) ↦ (dᵢt),        (1,1) ↦ s,

where ρᵢ:T→P are right module maps and aᵢ,dᵢ,s are scalars. Here End(Q)=End(T)=k. Multiply the first component by q'∈Q on the right. The output is zero since ρᵢ(T)Q=0, and the input gives t(q')Σaᵢqᵢ. Thus every aᵢ=0. Multiplying on the left by t'∈Tʳ gives zero on the output because (qᵢρᵢ(t))Q=0 and T=DQ. The input gives (Σt'ᵢ(qᵢ))(dₗt)ₗ, forcing all dₗ=0. Multiplying (1,t) by q' then gives s=0. Conversely these same identities show the remaining formula is a bimodule map. The product of any two terms qᵢρᵢ(t) vanishes.

For ν, D(K⊗_B J)=Hom_{right B}(K,pB). A map K→eⱼB on the L component is an arbitrary h:T→P. Its b scalar is forced to zero by compatibility with TQ→k and h(T)Q=0. A map K→e_bB is given on the L component by (cᵢ id_T), with b scalar zero since (Tʳ)Q=0 in B. Left multiplication by α kills the second part, by the zero product in B. Left multiplication by βᵢ kills the first part since h(T)Q=0. Thus K⊗_B J is semisimple as a right D₀-module. Every right D₀-map to e_gD₀ takes values in the f-socle with basis βᵢ. Under finite duality, its r coefficients are given by hᵢ∈Hom_{right L}(T,P) acting by the indicated evaluation on T⊗H. Left D₀-linearity kills the α multiple.

The first Morita associativity identity is μ(y,v)y'=yν(v,y'). Its only possibly nonzero component has y=(qₗ)∈e_LJg, v=t∈e_gVe_L and y'=η∈e_LJf. Evaluating it at p∈P gives

    Σₗ(pqₗ)η(ρₗ(t)) = Σₗ(pqₗ)η(hₗ(t)).

Every pqₗ belongs to the scalar corner. Taking qₗ=eⱼ one index at a time and evaluating at p=eⱼ proves ρₗ=hₗ. For y'∈Jg the left side is zero because the ideal im μ kills Q; with a b component or Vf both sides vanish by the formulas for α and β. In the second Morita identity ν(v,y)v'=vμ(y,v'), the first side vanishes because all βᵢ kill D₀e_g. The second vanishes because im μ annihilates Q and acts trivially on T=DQ. This proves necessity and sufficiency.

Two-factor products ending in a B-to-D₀ or D₀-to-B corner depend only on the fixed bimodule actions. In particular the projective-injective identifications Pⱼ=I_f, P_b=I_g and P_f=I_b of the zero-pairing algebra persist. For the first two, a functional on eₓJe_{x'} obtained by evaluating at eₓ induces the isomorphism Pₓ→I_{x'} for (x,x')=(j,f),(b,g) by multiplication and duality. For the third use the functional on e_fVe_b=k given by evaluation at e_b on the K coordinate of α⊗K. On the B part this is precisely the duality K=D(Be_b); on D₀ it pairs f and α against the basis α⊗1 and e_g⊗1 of Ve_b. Furthermore αP_g=rad P_f and its kernel as a map P_g→P_f consists of the βᵢ, each spanning S_f since βᵢV=0. Thus Ω² S_f=S_fʳ.

## Realizing independent parameters on an actual omitted host

Start with any split basic L₀ with scalar corner eⱼL₀eⱼ and RHom_{L₀}(Sⱼ,L₀)=0, including the rational examples with dimensions 27,649 and 39,737 in schurian-omitted.md. Add r vertices a₁,…,aᵣ by a zero-product Morita context with diagonal L₀ and kʳ, placing Q₀=L₀eⱼ in the column of each new vertex and T₀=DQ₀ in its row. Call the resulting algebra L. Its old corner eⱼLeⱼ is unchanged. The omitted simple remains omitted in every degree. Indeed T₀⊗ᴸ_{L₀}Sⱼ is the dual of RHom_{L₀}(Sⱼ,Q₀), hence is zero. Derived induction from L₀ takes Sⱼ to its inflation and then RHom_L(Sⱼ,L) identifies with RHom_{L₀}(Sⱼ,L₀⊕Q₀ʳ)=0.

At aᵢ the one-dimensional component e_{aᵢ}Leⱼ lies in the left socle of Q, since a product through that component and back to L₀ is zero. Likewise eⱼLe_{aᵢ} lies in the right socle of P. Thus there are independent maps

    hᵢ : DQ ↠ S_{aᵢ} ↪ P

on right modules. With these choices ν hits the whole span of β₁,…,βᵣ. To see an actual nonzero triple product, normalize hᵢ at its auxiliary coordinate to identify a dual generator tᵢ with zᵢ∈eⱼLe_{aᵢ}. Put yᵢ=eⱼ in the ith Q-component of eⱼJg and take ηᵢ∈e_{aᵢ}Jf dual to zᵢ. Then

    yᵢtᵢ=zᵢ,     tᵢηᵢ=βᵢ,     (yᵢtᵢ)ηᵢ = yᵢβᵢ ≠ 0,

since its value at eⱼ as a functional on P is 1. In fact im μ is the direct sum of the full columns L₀eⱼ from L₀ into the auxiliary aᵢ.

For r=2 and the rational 27,649 host, dim Q₀=113 and dim P₀=657. The successive dimensions are dim L=28,103, dim Q=115, dim P=659, dim B=28,449, dim J=891, dim K=116 and dim V=232. The final connected split basic algebra has dimension 29,577. For the rational 39,737 host use dim Q₀=111, dim P₀=1,087, giving dim A=42,073. These count the same underlying vector spaces for every parameter; they do not compute any further regular dimension.

## Ordinary Cartan obstructions

The [Cartan verifier](../../../results/gorenstein-symmetry-counterexample/outer-pairing-cartans.md) forms the three outer rows and columns from a supplied old Cartan and implements exact prime-power annihilator tests. For the two-satellite r=2 examples above, the 29,577 example has unequal row and column images modulo 5, and the 42,073 example has unequal images modulo 8. Its images agree modulo 2 and modulo 4. In each case the congruence functional annihilating the columns gives a nonzero value on the row of the first old projective. The underlying matrix and thus the obstructions are independent of the scalar maps. For r from 2 through 7 and a count s of satellites from r through r+6 the same two moduli obstruct all 84 constructed matrices, using r independent satellite maps on r of the s vertices. For the one-marker subalgebra of the two-sheet Frobenius host, after omitting the other marker from the 82×82 Cartan, the same test fails modulo 64 both with zero satellites (dimension 166,139) and with two satellites (dimension 170,945). In the two-satellite case the probe gives 32 modulo 64 on the row indexed 10 after moving the surviving marker to the last old coordinate.

### Both markers repaired independently on the two-sheet host

Let C be the 82×82 two-sheet Cartan, E the two columns of the identities representing its two marks, Q=CE, W=EᵀC, and G=EᵀCE. The two marks are bricks whose ordinary crossing Hom spaces are one-dimensional, so G is the 2×2 matrix of ones. Use two inner b vertices at the two marked vertices, with independent zero-product columns Qᵢ and rows 2Qᵢᵀ. The two outer diagonals are independent copies of the five-dimensional radical-square-zero algebra. In the order old vertices, b-pair, f-pair, g-pair, the Cartan is

    H = ( C    Q     Wᵀ   2Q )
        ( 2Qᵀ  I     Gᵀ    I )
        (  Qᵀ  I     I     I )
        (  Qᵀ  I    2I     I ).

Each new f column before its two outer rows is the dual j row in B. In particular the b-row entries there are Gᵀ rather than I. The remaining pieces follow from the dual b rows for Jg and the dual b columns for V. Dimensions are 166,138 for B, 7,194 for the two J combined, 4,796 for the two V combined, and 10 for the outer diagonal, hence 178,138 on 88 vertices.

Set u=(1,−1)ᵀ. Then Gu=Gᵀu=0. The vector z=(−Eu,−u,0,u) lies in ker H since QᵀEu=0 and CE=Q. But the f-coordinates of Hᵀz equal −WEu−Gu+2u=2u. Thus the kernels differ over the rationals. The ranks of H and Hᵀ agree, so the two column spaces are incomparable. Both regular injective dimensions are infinite, independently of all permitted products. More generally the same vector argument applies to any number of simultaneous marks and any vector u in the joint kernel of G and Gᵀ.

## The single-marker Frobenius truncation for arbitrary returns

Keep just the W₀ mark of the two-sheet algebra, with its original index 40 in the 81 by 81 Cartan C (zero-based). Put q=C e₄₀ and w=e₄₀ᵀC. For any right return K replacing D(Be_b), the last two rows of the full Cartan agree in their old and b entries and have outer parts (1,1) and (2,1). Therefore any column combination lies in a class whose old vector modulo im C is its g minus f coordinate times wᵀ. For old regular labels i the transposed old column is an old projective column by Nakayama duality. Containment of this full column forces (2qᵢ−wᵢ)wᵀ∈im C. In the order of the single-marker truncation, let x repeat each of (10,−2,1,12,−10,−2,0,0) five times, then use 0 at the mark, then repeat each of (−4,0,−1,4,0,0,0,0) five times. The verifier checks Cᵀx=0 and wx=32 modulo 64. At i=10 one has qᵢ=2 and wᵢ=1. The necessary multiple is odd, which gives an obstruction for every return K and every multiplication of this form. This calculation is due to finite_gluing.
