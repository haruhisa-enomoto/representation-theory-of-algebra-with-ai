# One-sided finite lifetimes in a rational Frobenius corner

Date: 2026-12-01T22:56:27+09:00
Agent: Codex, with the five-vertex lifetime and Cartan inputs located by /root/finite_gluing and the source-block transfer construction also developed by /root/receiver
Status: proved/agent. Independent audit and owner check are pending.

We construct an ordinary rational algebra A=[[B,U],[V,S]], with zero cross products and U the dual of a projective corner. The auxiliary algebra S is split Frobenius of dimension 1,134 and Cartan determinant one. Write Z=V⊗ᴸ_B U. For the functor H=Z⊗ᴸ_S− on left perfect complexes, every object that some positive power kills is killed by the first power. On the right, for each m≥0 there is a perfect object first killed on tensoring by power m+1. The subcategories thick(Hⁿ S) strictly decrease at every step. Every positive power of Z is nonperfect on the right. These are asymmetric derived tensor lifetimes in an actual regular-resolution construction. A still has both regular dimensions infinite. The comparison on late endomorphisms misses explicit maps.

## The two directions over the smooth algebra

Use the rational five-vertex algebra Γ of dimension 80 and global dimension four and its 256-dimensional ordinary bimodule J. The [source audit](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md) and [reflection](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md) give right Γ-modules T_m with first vanishing derived tensor power of J exactly m+1, including T₀ J=0. More precisely, tensoring T_m with J gives cohomology Tₘ₋₁ in degrees 0 and −1 for m>0 and zero elsewhere. Induction by truncation gives vanishing at power m+1, and ordinary tensor in top degree at power m gives T₀. This also gives H⁰(Jⁿ)≠0 for all n. These statements use the ordinary bimodule and derived powers, with the audited five-vertex convention or its reflection.

Set G=Γ×k, k=ℚ. Define the ordinary G-bimodule I by its four blocks

    I = [[J,0],[Γ,k]],

where the lower left copy is the regular right Γ-module and a left vector space. Its dimension is 337. A right input (T_m,0) retains exactly its old lifetime. On a pair of left complexes the tensor is

    I⊗ᴸ_G (P,Q) = (J⊗ᴸ_Γ P, For(P)⊕Q),

where For forgets the Γ-action. It detects every nonzero object of per(G): nonzero cohomology in P survives forgetting, and Q is a summand of the second component. All subsequent tensors preserve nonzeroness. This additional ordinary row removes every nontrivial finite lifetime on the left without disturbing the unbounded finite lifetimes on the right.

## A split Frobenius algebra with the required corner

Let D₀ be the seven-dimensional path algebra of the three leaf arrows into the central D₄ vertex. Put H₀=D₀⊗ₖ G, of dimension 567, and rotate the leaves by θ acting trivially on G. Form S=H₀⋉(D H₀)θ, where D denotes k-duality. The Frobenius pairing and the leaf permutation are as in the [14-dimensional construction](2026-12-01-223145-exterior-coefficients-and-a-return-at-a-moving-frobenius-vertex.md#the-rational-twisted-d₄-algebra). Its Nakayama automorphism η restricts to θ⁻¹ on H₀. For e the idempotent of a moving leaf tensored with 1_G, eSe=G: the chosen leaf and its rotate have no paths between them in D₀. Define the (G,S)-bimodule W=eH₀, with its right action inflated from H₀. Then W e=G and W is left G-free of rank two. The functor i=S e⊗ᴸ_G− from per(G) to per(S) is fully faithful by the corner identity.

For clarity, S satisfies the unimodularity condition even though the five-vertex algebra has been inserted at every vertex of the star. Let L be the Cartan matrix of D₀, P the leaf rotation, and C the Cartan matrix of G. Up to the choice of rotation direction the Cartan matrix of S is

    L⊗C + LᵗP⊗Cᵗ.

The Cartan of Γ has upper diagonals 1,5,10,10,5, or its transpose. The matrix C⁻¹Cᵗ is unipotent. Here is one verification for its five-dimensional block. Write the rows of the upper unitriangular matrix as in the [five-vertex Cartan formula](2026-12-01-103343-a-lower-bound-for-the-right-regular-dimension-on-five-vertices.md). Gaussian elimination, or expanding the five-by-five determinant, gives det(xC_Γ−C_Γᵗ)=x⁵−5x⁴+10x³−10x²+5x−1. The additional scalar block has the same eigenvalue one. After factoring out I₄⊗C on the left, triangularize C⁻¹Cᵗ and order the basis by its triangular flag. The six diagonal blocks are L+LᵗP, each the Cartan matrix of the dimension-14 twisted star and of determinant one. Since det C=1, the assertion follows.

Let E=End_S(S⊕H₀) on right modules, with f the summand S. As in the small construction, E=[[S,(D H₀)θ],[H₀,H₀]], and quotienting by the ideal through the second summand gives H₀. Its left and right global dimensions are finite: H₀ has global dimension at most five by tensoring the projective resolutions of the simples of the split factors, and the same idempotent-ideal resolution gives gl.dim E≤2 gl.dim H₀+2. For detail, with t the other idempotent, tE is free on the left over H₀, Et has right H₀-projective dimension at most gl.dim H₀, and Et⊗_{H₀}tE→EtE is invertible. Resolve EtE, then the quotient H₀. For any right E-module Y, the kernel and cokernel of Yt⊗_{H₀}tE→Y are supported on that quotient. These steps give the stated bound. Here dim E=2,835.

## Realizing the tensor by ordinary bridges

Form B=[[G,N],[0,E]], where N is I⊗_G W with its right action twisted by η⁻¹, inflated from H₀ along E→H₀. This specifies the right action because η preserves H₀. The triangular construction has finite global dimension, dimension 3,590, and fBf=S. Set U=D(fB). Set V=S e, using its natural right G-action and inflating that action along B→G. Both bridges are ordinary, V is left S-projective, and U has dimension 1,701. The dimension of the vector space S e is 243: in the star the corresponding column has one old and two dual basis paths for every dimension of G. In particular dim A=3,590+1,134+1,701+243=6,668.

For a right B-module Y the old transfer is restriction to f followed by the Nakayama twist, as D(fE)=Ef⊗_S DS. The triangular resolution gives a cone of Y|G⊗ᴸ_G Nf→Yf followed by that twist. Applied to V, supported on G, this gives the promised bimodule

    Z ≅ S e⊗ᴸ_G I⊗_G W[1],
    Zⁿ ≅ S e⊗ᴸ_G Iⁿ⊗_G W[n]      (n≥1).

The products in Iⁿ are derived. In the second formula the inner W⊗ᴸ_S Se is just W e=G. The shift has no effect on lifetimes. On i(per(G)) the left functor H acts by i(I⊗ᴸ_G−)[1]; after one application to any perfect S-input its image is in that subcategory. This proves the bound one on finite left lifetimes. For a right witness take (T_m,0)⊗ᴸ_G eS. It is perfect on the right over S since G has finite global dimension. Its tensor with Zⁿ, n≥1, identifies with ((T_m,0)⊗ᴸ_G Iⁿ)⊗_G W[n]. It is zero exactly when the first factor is zero, since the final right e-column recovers that factor. The witness is nonzero at n=0 by its e-column as well. For each m this tensor functor therefore vanishes on thick(Hᵐ⁺¹S) and is nonzero on HᵐS, showing strict containment at every step.

Every Zⁿ, n≥1, is nonzero and inflated on the right from H₀. No nonzero bounded inflated H₀-complex Y can be perfect over S. Indeed the square-zero relative bar resolution gives, as an underlying vector complex,

    Y⊗ᴸ_S H₀ ≅ ⊕_{r≥0} (Y⊗ᴸ_{H₀} M^{⊗ᴸ r})[r],    M=(D H₀)θ.

One may take a nonpositive bounded projective H₀-bimodule resolution M′→M and replace S by the quasi-isomorphic square-zero differential graded algebra H₀⋉M′. Such a resolution exists since H₀ is split of finite global dimension, so its enveloping algebra has finite global dimension by the same simple tensor argument. Resolve Y over H₀ and use the normalized relative bar resolution. Its terms are induced from projective H₀-complexes, and the bar differential between lengths is zero after tensoring with H₀: M′² and both end actions are zero. This proves the displayed decomposition. Tensor with M is a Serre equivalence followed by an automorphism twist, and hence each summand is nonzero before the shift. Their top cohomology degrees before shifting are uniformly bounded above by sup(Y), since M is an ordinary module and derived tensor is right t-exact. After shifting they give nonzero cohomology in arbitrarily negative degrees. A perfect right S-complex would give a bounded tensor with H₀. This proves the asserted right nonperfection of all powers, as well as that of U, which has a nonzero inflated right H₀-module summand from its proper block.

## The remaining failure of the regular test

The projection bridge gives C_S=0 and the nonprojective summand of U gives infinite right regular injective dimension. The first other cone K fails right perfection already on each proper old vertex b. Here Vb=0 and Nb=0 by construction. Thus bK is F(I_b), the twice-Nakayama-twisted inflated H₀-projective indexed by b. It is nonzero and nonperfect by the preceding argument. These rows also have nonzero later transfers: choose the proper scalar-factor leaf whose double twist starts at e. Its e-column is the scalar right G-projective. Tensoring with every Iⁿ retains its scalar summand. Thus the example itself has infinite left regular injective dimension as well.

There is a second obstruction intrinsic to Z, independent of this realization. Finite left dimension would imply that H induces isomorphisms on all maps from a sufficiently late object to any perfect complex, as in the [two functor comparisons](2026-12-01-224124-a-stabilizing-category-of-tensor-powers-forces-the-opposite-resolution-to-terminate.md#the-two-functors-on-perfect-complexes). Take X=i(Γ,0). Up to the common shift and the fully faithful i, the scalar component of HⁿX is

    ⊕_{r=0}^{n−1} For(Jʳ⊗ᴸ_Γ Γ).

Every summand has nonzero degree-zero cohomology. At step n+1, n≥1, there is a nonzero derived map from the old scalar sum to the newly added vector complex, obtained from any nonzero degree-zero linear map on their cohomology over k. Extending it by zero gives an endomorphism of Hⁿ⁺¹X. But applying H to an endomorphism of HⁿX acts block diagonally on the old and new scalar summands, by the definition of I. Hence this endomorphism cannot lift. Even with uniform left lifetimes, strict tensor images and nonperfect right powers, the late comparison fails at every step. Repairing it requires changing Z itself.

## Canonical implications

The projection construction realizes the asymmetry of finite tensor lifetimes and a strictly decreasing sequence of thick subcategories simultaneously, with determinant one and the opposite regular dimension already infinite. A sum with an independent scalar receiver leaves extra endomorphisms in every late image. The test on these actual maps is strictly stronger than the test on lifetimes.
