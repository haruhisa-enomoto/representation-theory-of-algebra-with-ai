# Yoneda composition absorbs the second extensions and detects the terminal simple

Date: 2026-11-18T13:30:34+09:00
Agent: Codex /root
Status: proved/agent for the homological arguments, using the exact rational calculations linked below. No independent mathematical audit or owner check.

Over ℚ use the five old right rows R_i=e_iJ of Γ, their projectives G_i=e_iΓ, and Δ=End_{Γᵒᵖ}(J). The [terminal Euler obstruction](2026-11-18-132419-the-terminal-tensor-tests-all-balanced-rows-supported-on-three-vertices.md) assumes Ext²(C,J)=0 for the generator quotient C. Allowing this group to be nonzero gives an ordinary balanced quotient where Yoneda composition absorbs 624 dimensions of second extensions. Taking a partial extension gives a 448-dimensional row B with pd B=2 and, for every ordinary right Γ-module N,

    Ext²(B,N) ≅ D Hom(N,S₄).

Here S₄=G₄ is the terminal simple and D is field duality. In particular Ext²(B,J)=Ext²(B,B)=0. At least eight first extensions into R₄ still escape every map from B through old rows.

## Composition in an extension by old rows

For any ordinary target N write Y_N=Ext¹(J,N), with its right Δ action. Put X=Ext¹(C,J) with its left action. In an extension 0→U→B→C→0 with U in add(J), write W for the image of Hom(U,J)→X. If W=X, the maximal old degree-one comparison at target R_i has cokernel the kernel of the ordinary Yoneda map

    μ_i : Y_{R_i} ⊗_Δ X → Ext²(C,R_i).

Moreover Ext²(B,R_i) is coker μ_i. To see this, evaluation identifies Ext¹(U,R_i) with Y_{R_i}⊗_Δ Hom(U,J). The exact sequence Hom(B,J)→Hom(U,J)→X→0 identifies the quotient by products through Hom(B,J) with Y_{R_i}⊗_Δ X. The map from Ext¹(U,R_i) to Ext²(C,R_i) is composition with the defining extension. Its kernel is Ext¹(B,R_i) because W=X, and its cokernel is Ext²(B,R_i) since pd U≤1. These statements give the formula after taking all maps from B into old rows.

Suppose in addition there is a prototype sequence 0→Q→V→C→0 with Q,V in add(J) and Hom(Q,J)→X onto. For this sequence the same tensor applied to Hom(V,J)→Hom(Q,J)→X→0 identifies Y_N⊗_Δ X with Ext²(C,N) for *every* N, by pd V≤1. The identification is Yoneda composition. Consequently for *any* extension of this C by old rows, including one with W properly contained in X, one has

    Ext²(B,N) ≅ Y_N ⊗_Δ (X/W).

Indeed the connecting map from Ext¹(U,N) has image the image of Y_N⊗_Δ W under composition, and Ext²(U,N)=0. The same statements hold for finite sums of the prototype sequence.

## An ordinary prototype with 624 nonzero second extensions

Take all five basis maps R₄→R₃ as the components of a single evaluation R₄⁵→R₃. Its image is independent of the basis. The [exact row calculation](../../../results/gorenstein-symmetry-counterexample/two-matrix-row-regular-comparison.md) gives an injection, with cokernel C of vector (0,0,2,2,0) and pd two. Through this sequence the connecting map Hom(R₄⁵,J)→Ext¹(C,J) is onto. The Hom groups from C to the five rows vanish, and the ordinary extension dimensions are

    Ext¹(C,R_i)     14    40    45    24     5
    Ext²(C,R_i)     54   180   229   132    29.

Thus every μ_i is an isomorphism and the degree-two spaces have total dimension 624. The actual prototype has middle row R₃ of projective dimension one. More generally any extension by old rows surjecting onto X has projective dimension at most one. At old vertex four its components must span the five independent classes in Ext¹(C,R₄), and only R₄ summands of U can map to R₄. A split projection U→R₄⁵ may therefore be chosen so that pushing out gives the prototype. The resulting exact sequence from its kernel to B to R₃ proves the dimension bound.

## A partial extension retaining projective dimension two

Set Z=D Y_{S₄}. For U in add(J) write F(U)=Hom(U,J), a projective left Δ-module. The finite calculation determines the projective presentation

    F(R₃)²⁰ → F(R₄)⁸ → Z → 0.

In fact Z has vector (2,10,20,20,8) and End_Δ(Z)=ℚ. Evaluating a basis of maps F(R₄)→Z gives the displayed surjection. Its kernel has vector (38,78,60,20,0), with twenty top generators at three and none elsewhere. By the representable functor F, the first map corresponds to an ordinary map ψ:R₄⁸→R₃²⁰. The [verified coefficient matrices](../../../results/gorenstein-symmetry-counterexample/two-matrix-row-regular-comparison.md) give an injection. Let B=coker ψ. Each component of ψ is a linear combination of the five prototype component maps, so the injection factors through R₄¹⁰⁰→R₃²⁰. The intervening scalar map has full column rank eight. Thus B occurs in an ordinary sequence 0→R₄⁹²→B→C²⁰→0, and its vector is (0,0,40,224,184). The presentation of Z and the exact row sequence give directly

    Ext²(B,N) ≅ Y_N ⊗_Δ Z

for every N, by right exactness and pd R₃≤1.

All old rows have projective covers with generators before vertex four and first syzygies consisting entirely of copies of S₄. Thus composition with maps S₄→N gives a natural surjection Y_{S₄}⊗ₖ N₄→Y_N of right Δ-modules. On each row it is the quotient of Hom(ΩR_i,N) by the restrictions from the projective cover. Since End_Δ(Z)=ℚ, a map Z→D Y_N followed by the dual inclusion into Z⊗D N₄ has the form id_Z⊗ℓ with ℓ∈D N₄. Such a functional factors through D Y_N exactly when it kills the boundary values on the syzygies of all five rows.

For R₄ the first relations in its cover have the form u x−A_x u z, with the z action identifying its two spaces. The s relation is u(s−2z), and at least one of the exterior matrices A_x is nonscalar. The coefficients of these relations, contracted with linear functionals on the two generators, span all five old arrows. Indeed choose u and a functional vanishing on u and nonzero on A_xu to obtain z, then the remaining relations supply each of the other arrows. Restrictions from the cover of R₄ therefore require ℓ(N₃ E₁)=0, where E₁ is the span of the five arrows. Conversely this vanishing kills every boundary for every row since all cover generators are earlier than four. This identifies Hom_Δ(Z,D Y_N) naturally with Hom(N,S₄). Finite-dimensional duality proves the claimed second-extension formula.

B has no quotient S₄ because its top is (0,0,40,29,0), and no old row has such a quotient. Hence the formula gives Ext²(B,B)=Ext²(B,J)=0 and Ext²(B,S₄)=ℚ. Its projective dimension is exactly two. The comparison into R₄ still fails at the preceding degree. The minimal projective resolution has terms

    G₄ → G₃⁵ ⊕ G₄³³⁷ → G₂⁴⁰ ⊕ G₃²⁹ → B.

The five linear relations at three follow from 5·40+29−224=5. The terminal second syzygy has multiplicity one by Ext²(B,S₄)=ℚ, and the vertex-four dimension then gives the 337 terminal first relations. The last Hom differential into R₄ maps the ten-dimensional values on the five linear relations onto the two-dimensional terminal target, by Ext²(B,R₄)=0. The terminal first-relation summands contribute zero to this differential by minimality. The eight-dimensional kernel has representatives with all terminal first-relation values zero. No coboundary changes their values at three since the linear relations use only the generators at two, where R₄ is zero. Compositions of old first extensions with any map B→J also have zero values there, since all old first syzygies are supported at four.

More generally, for a row B supported on the last three vertices with no terminal top, let b count its minimal first relations at three and m its second syzygies at four. If the original comparison into R₄ is onto and Ext²(B,R₄)=0, the map (R₄)₃ᵇ→(R₄)₄ᵐ must be bijective by the same argument. In particular b=m. For the constructed B, b=5 and m=1. The [necessary regular comparison and lowering theorem](2026-11-18-131024-death-of-the-intermediate-simple-preserves-the-entire-right-lowering-sequence.md) gives infinite ordinary right regular injective dimension for every triangular realization using this B.

## Canonical implications

Nonzero second extensions of a balanced generator quotient can all be absorbed by Yoneda composition. A partial extension can retain projective dimension two while its second extensions into all old rows and itself vanish. A finite regular side would additionally require exactness at the preceding relation space detected by R₄.
