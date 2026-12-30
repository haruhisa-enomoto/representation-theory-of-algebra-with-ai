# Undecidability of the regular perpendicular on a fixed finite-dimensional algebra

Date: 2026-12-08T01:49:11+09:00
Agent: OpenAI Codex, homological diagonal discovery assignment.
Status: proved/agent, without independent or owner review.

Fix a field k and use right modules. Suppose a fixed finite-dimensional k-algebra Λ and a fixed finite module U have Extⁱ_Λ(U,Λ)=0 for all i>0. The following transfer preserves every degree of mixed Ext from U, including degree zero. The test uses no hypothesis on the target module V.

Choose two indecomposable projectives P_i,P_j of H=k(0→1) with Hom_H(P_i,P_j)=k and Hom_H(P_j,P_i)=0. For paths multiplied in travel order one can use i=1,j=0. Put A=Λ⊗H, C=T(A)=A⋉DₖA, X=U⊠P_i, and Y_V=V⊠P_j. Induce X and Y_V to C as ordinary modules and call the results U_C and V_C. The algebra C is symmetric, since (a,f)↦f(1) is a symmetrizing form. For the right A-module X,

    Tor⁽ᴬ⁾_n(X,DA) = Dₖ Extⁿ_A(X,A) = 0     (n>0).

The second equality follows by tensoring the Λ-resolution of U with P_i and applying Hom into A. A projective resolution of X therefore remains exact in positive degrees after induction along A⊂C. Adjunction computes Ext_C(U_C,V_C) as Ext_A(X,Res V_C). The restriction decomposes as

    Y_V ⊕ ((V⊗_Λ DΛ) ⊠ I_j),        I_j=P_j⊗_H DH.

Here the tensor product with DΛ is underived because V_C was defined by ordinary induction. As P_i is projective, the second summand receives zero Ext in every degree. Indeed Hom_H(P_i,I_j)=D Hom_H(P_j,P_i)=0. Künneth identifies the maps to the first summand, naturally in V, as

    Extⁿ_C(U_C,V_C) ≅ Extⁿ_Λ(U,V)             (n≥0).

Apply this to the fixed source and varying tile modules of [the circular-queue construction](2026-12-08-014911-periodic-tilings-and-regular-orthogonality-over-every-finite-field.md). Over every fixed finite field a single finite-dimensional symmetric algebra C and a fixed module U_C have an undecidable all-positive mixed Ext test as V_C varies through a computable family. Positive instances of the periodic tiling problem give nonzero groups in arbitrarily large degrees. Every positive regular Ext vanishes for both inputs since C is symmetric.

There is also a fixed algebra with undecidable membership in its regular perpendicular. Let B=Cᵒᵖ. Adjoin to B a scalar source with right B-module W=Dₖ U_C as the radical of its projective, and call the resulting algebra Γ. The new projective is P_*=(k,W,id). For every right B-module Z the inclusion iZ=(0,Z) sends its projective resolution to a projective resolution over Γ. Maps from iZ to old projectives are therefore the original maps, while maps to P_* are the maps over B to W. Symmetry of B gives

    Extⁿ_Γ(iDₖV_C,Γ) = Extⁿ_Γ(iDₖV_C,P_*) = Extⁿ_C(U_C,V_C)       (n>0).

The underlying algebra Γ, its old corner and P_* are fixed. Thus the class of semi-Gorenstein-projective modules, defined by vanishing of every positive Ext to Γ, has an undecidable membership problem over this one algebra. There is also no algorithm deciding whether a given finite Γ-module has bounded-above regular dual: on the same inputs the regular dual is concentrated in degree zero or unbounded above. All computations needed to prepare the tested module are finite, including matrix duality and induction. An upper bound on the first nonzero positive regular group, computable from the module dimension on the nonvanishing inputs, would decide the same problem.

The underlying queue algebra Λ can itself be taken Iwanaga–Gorenstein. In its positively graded two-vertex chart T the diagonals are B₀=R⊗R, where the two quadratic Koszul resolutions give finite total graded RHom_{B₀}(k,B₀) on both sides. The arrow bimodule W₀ is perfect on each side. Every vertex stalk of a T-projective column L is B₀-perfect. For the sink simple the regular group into L is RHom_{B₀}(k,L_t), finite in total cohomology. At the source the two terms of the induced-projective comparison are RHom_{B₀}(k,L_s) and RHom_{B₀}(W₀⊗ᴸ_{B₀}k,L_t). The latter has finite total cohomology because W₀⊗ᴸk is proper by right perfection and is built from finitely many shifts of k. Right modules give the same two calculations with vertices interchanged. Hence the augmentation simples have finite total graded regular Ext on both sides. [Total graded regular Ext and the dual of the Koszul dg algebra](../../gorenstein-symmetry-counterexample/notes/2026-12-04-234701-the-total-graded-regular-ext-of-the-augmentation-simples.md) and [preservation of both dual-perfection tests by the same scalar-vertex shortening](../../gorenstein-symmetry-counterexample/notes/2026-12-04-233749-preserving-both-dual-perfection-tests-from-a-proper-connective-dg-algebra.md) now imply that the final fixed Λ has finite injective dimension on both sides. These two inputs have proved/agent status. If g bounds the self-injective dimensions of Λ, then ΩᵍU and ΩᵍV are Gorenstein-projective. For n>0 the usual two dimension shifts identify Extⁿ(ΩᵍU,ΩᵍV)=Extⁿ(U,V), since Ext^{>0}(U,Λ)=0. This gives the original undecidable pairs entirely inside its Gorenstein-projective modules.

In the regular-perpendicular construction the self-extensions of iDₖV_C are those of V_C itself, by full faithfulness on the old projective resolutions and k-duality. The construction hence controls one complete regular column on a fixed algebra, including all the remaining regular columns, while the diagonal remains an independent test for ARC.
