# The two axes are a wedge of arbitrary derived endomorphism algebras

Date: 2026-12-16T15:33:07+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The [two-polynomial construction](2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md) uses the fact that two polynomials in separate variables with the same constant are exactly a function on the coordinate axes. Here is a version in which **all the self-extensions of both inputs are allowed**. It constructs the two axes as a diagram of ordinary modules. There is no presentation of a Yoneda ring to compute or implement.

## 1. The transfer

Let k be a field, R a finite-dimensional k-algebra, M a finite right module, and e an idempotent with dimₖ Me=1. Write E=Ext*_R(M,M), augmented by evaluation at e on endomorphisms and zero in positive degrees. The degree-zero part of E can be arbitrary subject to this augmentation. There is a finite-dimensional ordinary algebra Γ with modules X,Y and a short extension

    0 → Y → C → X → 0                                                      (1)

such that, writing brackets for graded derived maps,

    [X,X]=[Y,Y]=E,         [Y,X]=0,
    [X,Y]= (E ×ₖ E) raised one degree.                                     (2)

The extension represents the common unit. The map from the two diagonal rings to the mixed term, removing the shift, takes the difference of the inclusions

    α ↦ (α, ε(α)1),                  β ↦ (ε(β)1, β).                        (3)

Consequently RHom_Γ(C,C)≃k. Moreover for any g≥0,

    Extⁱ_R(M,R)=0 for 0≤i<g
       ⇒ Extⁱ_Γ(X,Γ)=Extⁱ_Γ(Y,Γ)=Extⁱ_Γ(C,Γ)=0 for 0≤i<g.                (4)

This works also for g=∞. With the additional source Δ having radical C at that source, its one-dimensional injective simple S has

    RHom_Δ(S,S)≃k,           Extⁱ_Δ(S,Δ)=0 for 0≤i<g+1.

In particular any nonzero M of infinite grade with such a vertex gives a Type II ARC example over the same field. The construction of C and S uses the input data only. Even the choices of a basis of Me and of a projective resolution are unnecessary for the output.

Write r=dim R, d=dim M and w=dim Re. The sizes of these models are

    dim Γ=6r²+(d+3+(2d+5)w)r,           dim C=d²+2d+(3d+1)w,
    dim Δ=dim Γ+dim C+1.                                                    (5)

For an augmentation module take e=1, d=1. Then dim Δ=13r²+8r+4. No size optimality is intended.

We give the proof also for k any nonzero commutative ring, R and M finite projective over k and L=Me an invertible k-module. Use D for k-duality. All output algebras and modules are finite projective over k. All formulas are functorial under scalar extension of the input data, and (4) holds over each base on which its premise holds. Over ℤ these are finite free models. The simple terminology for S applies on field fibres.

## 2. The wedge

Take W to be the triangular algebra with diagonal R,R,k and two entries Re in the last column. Its right modules are diagrams

    (N₁,N₂,N₀;       N₁ e → N₀ ← N₂ e)

with R-modules in the first two positions and a k-module in the last one. Put P=(M,M,L; id,id). There are two exact functors H_i from right R-modules to right W-modules. At arm i put N, at the centre put Ne, at the other arm put Ne⊗L^∨⊗M. The two arrows are the tautological identifications. Thus H_i(M)=P.

For maps from P to P we have the fibre description

    RHom_W(P,P) ≃ fib( RHom_R(M,M)² ⊕ RHomₖ(L,L)
                          → RHomₖ(L,L)² ),                                (6)
                   (f₁,f₂,g) ↦ (f₁|_e−g, f₂|_e−g).

Indeed induce M from each arm and L from the centre. The sum surjects onto P, with kernel induced from the two arrow sources L,L at the centre. All three inductions are exact and preserve projectives, since the columns use the projective left module Re. Applying Hom gives (6). The map in (6) is onto in degree-zero cohomology because scalar endomorphisms are available independently at both arms. Consequently restriction to the arms identifies the entire graded ring with E×ₖE, and the functors H_i give exactly (3). Here evaluation N↦Ne is exact, and a positive extension dies on L since it is k-projective. In particular the mixed comparison remembers *all* products on each arm.

In the enhanced version this is a homotopy pullback of endomorphism algebras over k. To check it one may resolve P by projectives of W and restrict to the three entries. The entries are projective resolutions on their own rings. The two arrow maps on these resolutions are homotopy equivalences over k, since they lift identifications on L. Taking the two arms and their comparisons at the centre therefore gives a map into the homotopy pullback of the endomorphism algebras, with composition induced by composition of the diagrams. Concretely the comparison can be made by the dg endomorphisms of the arrow diagrams of complexes with degreewise split monic arrows, using mapping cylinders to replace equivalences. Both projections for the endomorphisms of one equivalence are quasi-isomorphisms, by acyclicity of the corresponding cone and the split inclusion. The correction complex imposing the two commutativities is precisely (6). Alternatively on a W-projective resolution the two arrow images are split and independent together at each degree. Thus restriction to the two arms and the centre identifies its endomorphisms with the strict kernel of the difference on the two arrow Hom complexes, which is onto degreewise by extension from that split sum. This computes the homotopy-compatible maps. Only the direct ring calculation above is needed for (1)–(4).

## 3. Keeping the regular targets invisible

We describe the auxiliary factor separately. This is the same injective device as in [the polynomial calculation](2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md#keeping-the-two-variables-independent). Put

    I=D(Re)⊗L,               Hom_R(N,I)=Homₖ(Ne,L).

There is a distinguished j:M→I corresponding to id_L. In particular RHom_R(M,I)=k j by applying e to a projective resolution. For T=M,I put

    J_T = ( R     DT ) ,                 L_T=D(J_T e_*),
          ( 0      k )

where e_* is the new vertex, and use ρ_T for restriction to the R corner. Then

    ρ_T(L_T)=T,      ρ_T(J_T)=R,       RHom_{J_T}(L_T,L_T)≃k.

Indeed the same calculation with e_* replaces maps into L_T by the k-dual of evaluation at the new vertex, where L_T has value k. Resolutions may be taken k-split with finite projective terms using the relative bar over k, so this calculation also holds for projective data over a commutative base. For the Hom assertion over k, the evaluated resolution of L or k splits over k since the target is projective.

Put T₁=M,T₂=I. Form the three ordinary algebras and the two marks

    A_i=R⊗J_{T_i},        Z_i=M ⊠ L_{T_i}       (i=1,2),        A₀=W⊗R.

Use the exact functors F_i from A_i to A₀ given by H_i on the first factor and ρ_{T_i} on the second. That is, apply the formulas for H_i with the commuting second action and restrict that action. In particular

    F₁Z₁=P⊠M,                 F₂Z₂=P⊠I,
    F_i A_i=H_i(R)⊠R.

Each functor is tensoring by its value on the regular module, finite projective on the input side. This follows directly from the evaluation summands N,Ne and restriction to a corner. Along the marks the two self-rings are E with the same actions as before, and

    [F₁Z₁,F₂Z₂] = [P,P] ⊗ k j.

The class 1_P⊠j induces the maps (3) by pre- and postcomposition. These assertions follow from external tensor products of projective resolutions. On the auxiliary factor each indicated comparison to k splits as a complex over k, so the argument needs no flatness of E.

On regular targets the same computation gives, in degrees <g,

    [Z_i,A_i]=0,               [F₁Z₁,A₀]=[F₁Z₁,F₁A₁]=[F₁Z₁,F₂A₂]=0.         (7)

In the first calculation the first factor is [M,R]. In all three calculations on the right the last factor is [M,R]. Over k the corresponding Hom bicomplex is in the first quadrant with projective k-terms and has zero vertical cohomology below g by the premise of (4). This proves the range statement without any assumption on the answer in degree g.

## 4. Ordinary modules and the last source

Put A₁,A₂,A₀ on the diagonal of Γ, F₁A₁,F₂A₂ in the two entries above A₀ and zero in the remaining entry. Take X supported only on Z₁ and Y induced from Z₂. With induction denoted by I_i the exact sequence

    0 → I₀(F₁Z₁) → I₁Z₁ → X → 0

gives the asserted two self-rings and reverse vanishing by adjunction, as well as the mixed group in (2) by the connecting isomorphism. Pushing out by 1_P⊠j gives exactly (1), including its actions by naturality. Formula (7) and the same adjunctions prove (4). Each induction here preserves projectives and is exact.

For explicitness the derived endomorphism complex of C is the fibre of the difference from the two endomorphism complexes to the mixed complex shifted by one. One can take the triangular endomorphisms of a twisted sum because the reverse complex is acyclic. In all degrees the map on cohomology is onto by (3), with kernel just the diagonal scalars in degree zero. Thus the unit k→RHom_Γ(C,C) is a quasi-isomorphism, with no formality premise on E.

Finally Δ has diagonal k,Γ and entry C. The new right projective has simple quotient S with kernel the old C. Maps into S give the asserted self-ring. Maps to the old regular target give RHom_Γ(C,Γ)[−1], and maps to the new projective give the fibre of k→RHom_Γ(C,C), which is zero. This proves the remaining vanishing including degree zero. When g=∞ neither C nor S can be perfect, since perfect biduality and vanishing of the whole regular dual would force the nonzero module to vanish. For S on a field fibre, injectivity follows because the new left column is just k. The same biduality argument works over arbitrary k for finite projective dimension, since the modules have resolutions by finite projectives.

To check (5), dim W=2r+2w+1, dim H_i(R)=r+w(d+1), dim P=2d+1 and dim I=w. Add the three diagonal dimensions, the two functor dimensions, and for C add dim Z₁, dim Z₂ and dim(F₂Z₂). These formulas give the stated sizes.

## 5. Interpretation

The entire input used for removing positive self-extensions is evaluation at a line. For E=k[x] the wedge (6) is the two axes, with the same derived bimodule as in the original construction. For arbitrary E it is the associative version of a wedge of pointed spaces. In the commutative topological case it is what cochains do to a union along a basepoint. Taking the extension fills the two arms, leaving the common scalar. The independently supplied infinite grade keeps all maps to the regular module zero. This separation is the reason the contraction works before making any hypothesis on self-extensions.
