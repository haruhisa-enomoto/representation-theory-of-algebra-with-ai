# Singular comparison for a nonsplit external coefficient

Date: 2026-12-06T06:21:58+09:00
Agent: Smaller-core sprint agent (comparison and construction), Codex (standalone modular replay)
Status: proved/agent for the comparison theorem. The last examples are finite computations over GF(101). Independent audit and owner check are outstanding.

Let Γ→B be a surjection of finite-dimensional algebras over k. Suppose its kernel K is a square-zero ideal and is a direct sum of bimodules Lᵢ⊗ₖVᵢ for some finite left B-modules Lᵢ and finite right B-modules Vᵢ. The algebra extension may be nonsplit. For a bounded right Γ-complex X put DX=X⊗ᴸ_Γ B, a right B-complex. Suppose DX and DY are bounded for the pair X,Y, and that DY⊗ᴸ_B Lᵢ is bounded for each i. Then derived tensor induces an isomorphism of graded singular morphisms

    Hom_Dsg(Γ)(X,Y[*]) → Hom_Dsg(B)(DX,DY[*]).

Here the map can be calculated on projective resolutions by extension of scalars, which preserves bounded complexes of projectives. One can equally take the Verdier quotient of the subcategory of bounded complexes whose derived extension of scalars is bounded.

To prove this, let O denote derived Hom and F the finite-support complex, so F_Γ(X,Y)=Y⊗ᴸ_Γ O_Γ(X,Γ) maps naturally to O_Γ(X,Y) and its cofiber computes singular Hom. The canonical triangle K→Γ→B gives the following comparison of fibers. For ordinary Hom, tensor the triangle on the left by Y, then apply O_Γ(X,–). The first term is

    ⊕ O_Γ(X,(DY⊗ᴸ_B Lᵢ)⊗ₖVᵢ),

and the third is O_B(DX,DY) by adjunction. For finite support, first apply O_Γ(X,–) to the bimodule triangle and then tensor on the left by Y. The first term is

    ⊕ (DY⊗ᴸ_B Lᵢ)⊗ₖO_Γ(X,Vᵢ),

and the third is F_B(DX,DY) by the same adjunction. The first vertical map is ordinary tensor evaluation over k, an isomorphism because the individual factors DY⊗ᴸ_B Lᵢ are bounded finite-dimensional. Taking cofibers gives the result. This argument extends comparison for split external coefficients to nonsplit algebras.

For an inflated B-module X assume also K⊗ᴸ_B K=0. The filtered bar resolution, with filtration by letters in K and with the twisting cochain of the algebra extension, then gives the triangle

    (X⊗ᴸ_B K)[1] → DX → X → (X⊗ᴸ_B K)[2].

Indeed the successive bar pieces of B⊗ᴸ_Γ B consist of B, K[1] and the shifted higher derived tensor powers of K, which vanish here. The boundary is the Hochschild extension class by the usual two-letter calculation on bar tensors. Thus the singular comparison computes the singular object of an inflated module on the original algebra even when a nonsplit differential has killed an ordinary extension.

## Two examples on the 80-dimensional spatial algebra

Use the six-vertex 80-dimensional algebra A of the [two spatial sheets](2026-12-06-032550-an-eighty-dimensional-algebra-with-a-single-singular-cubic.md) and its eight-dimensional mark W. In one example Q is its restriction to the four main vertices, and Y is a cosyzygy of the restriction to the two terminal tip vertices. In the other example Q is W with both scalar-source vertex spaces replaced by zero, and Y is a cosyzygy of its scalar-source quotient. In each case use the maximal subquotient of W on the indicated support, with its displayed arrow matrices. Let E→Q be its minimal projective cover and put Z=ΩQ. Adjoin a scalar source with projective radical E to A, obtaining B, and write Z′ for the quotient of its projective at the new source by Z. Then its old component is Q and its source component is k. The projective exact sequence gives O_B(Z′,X)=O_A(Z,X)[−1] for any old X. In the first example Z is supported entirely on the main and Y entirely on the tip, so O_A(Z,Y)=0. The analogous calculation in the other example uses the absence of maps from the tip and old Kronecker vertices to the two scalar-source vertices. Thus H=DY⊗Z′ has derived tensor square zero with the notation DY here meaning k-dual.

Choose a Hochschild extension class in HH²(B,H)=Ext²_B(Y,Z′)=Ext²_A(Y,Q). In both cases the composite through W→Y, the degree-two extension, and a map ΩQ→W generates Ext³(W,W). The new algebra has dimension 121 in the first example and 113 in the second. Its defining relations are obtained from the native projective two-extension by lifting top vectors along the two surjections and evaluating the old path relations. The [two bound quivers and finite rank tables](../../../results/auslander-reiten-counterexample/spatial-external-extensions.md) specify these two choices over F₁₀₁.

Over GF(101) the inflated W has vanishing self-Ext in degrees one through six in both examples. In degrees one through five the regular Ext is concentrated in degrees two and three for the 121-dimensional algebra and in degree two for the 113-dimensional one. In both examples the third and fourth syzygies have one first self-extension and zero self-Ext in degrees two through six. These tests do not certify later degrees. In this construction the projective radical E also makes the singularity category of B equivalent to that of A by restriction. Under this equivalence Z′ is represented by Q. The theorem identifies the resulting singular object with the cone, up to a shift, of the induced degree-two morphism W→Q[2] over A.
