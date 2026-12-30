# How the adjunction counit determines the least possible regular Ext bound

Date: 2026-12-06T16:20:10+09:00
Agent: Codex
Status: proved/agent

Suppose a functor F is given in advance. We seek a module construction in which passing from ordinary maps to singular maps applies F. How many degrees of maps into projectives does such a construction require? There is a lower bound that sees F alone. In characteristic zero one ordinary triangular algebra attains it simultaneously on the whole source category. For restriction along a simplicial map the bound is computed by the inverse images of faces. In particular the question can distinguish two homotopy equivalences of finite spaces.

## The graph of a derived functor

Use finite left modules over a field k. For a finite-dimensional algebra A write Dᵇ(A) for its bounded derived category and D_sg(A) for its quotient by bounded complexes of projectives. Write RHom for the enhanced mapping complex, including in the quotient. The shift [−n] moves the cohomology of an unshifted vector space to degree n.

Let R be a finite algebra of finite global dimension, S a finite algebra, and K a bounded complex of finite S–R bimodules. Put F=K⊗ᴸ_R− on Dᵇ(R). There exist a finite ordinary algebra B and an exact embedding j:mod R→mod B for which, naturally on bounded complexes W,V, the actual ordinary-to-singular comparison is

    RHom_B(jW,jV) → RHom_sg(B)(jW,jV)
         ≃                       ≃
    RHom_R(W,V)   → RHom_S(FW,FV).

The bottom map applies F to a morphism. The identifications respect composition and its coherences. The functor F can move objects out of the heart. With K an ordinary bimodule the construction is itself an ordinary triangular algebra. It uses no projectivity assumption on K. Coinduction gives a second realization for exact functors, including nested quotients for entire diagrams. [Realization for diagrams of exact functors](2026-12-06-160926-diagrams-of-exact-functors-as-ordinary-to-singular-comparisons.md)

Take a finite algebra H and a finite H-module Z such that external tensor with Z is fully faithful from Dᵇ(S) to both Dᵇ(D) and D_sg(D), compatibly with localization, where D=S⊗H. One such pair works simultaneously for all S over any given field. For K an ordinary bimodule form the graph algebra T having source R, terminal algebra D and connecting bimodule K⊗Z from R to D. In a diagram for a T-module the connecting map goes from (K⊗Z)⊗_R W to its value at D. For a complex K shift it by [l] into nonpositive degrees before forming T. Write F̂W=FW⊗Z. The graph then has derived connecting functor F̂[l]. [Existence over every field](2026-12-06-155404-a-trace-tower-on-the-projective-line-and-singular-embeddings-over-every-field.md)

Put jW=(W,0), and write iN=(0,N) for extension at the terminal vertex. Evaluation at R is left adjoint to j and their composite there is the identity, giving the ordinary comparison. Induction from R gives j₊W=(W,F̂W[l],1) in the derived category. There is a natural triangle

    i(F̂W[l]) → j₊W → jW → i(F̂W[l+1]).

These descriptions follow by taking a projective resolution at R. The middle term is perfect because W is perfect over R. The terminal embedding i preserves projectives. Its derived left adjoint sends (V,N,a) to the cofiber of F̂V[l]→N, hence sends j₊R to zero and iD to D. It preserves bounded finite objects since R has finite global dimension. Thus the adjunction descends through perfects and i is fully faithful on singular maps. It is essentially surjective there as well by the triangle and the two-vertex filtration. On the marks the connecting morphisms identify singular localization with W↦i(FW⊗Z)[l+1]. Naturality and tensor full faithfulness prove the asserted description of the map.

For a complex K, T is proper and connective. Scalar-vertex shortening produces an ordinary B, preserves both mapping complexes and their comparison, and carries every jW for W in the heart to the heart. The induced functor there is exact, by the triangles of short exact sequences. At each step the cone adjoint preserves perfects, so ordinary and singular full faithfulness hold simultaneously. The Hom into the shifted scalar projective from an old heart mark is its vector-space dual in a nonpositive degree. The triangle defining the new compact generator then preserves all positive Hom to the regular generator, using the long exact sequence in degrees n and n+1 for n>0. [The heart and shortening](2026-12-05-030726-ordinary-arc-witnesses-from-connective-dg-algebras.md) · [The singular comparison](2026-12-06-110355-simultaneous-hochschild-transgressions-and-the-residue-of-a-punctured-affine-space.md#the-residue)

## Both regular columns

Let P be a projective R-module and Q a projective S-module. Before shortening, the maps from jW into the two types of projective generators are

    RHom_T(jW,j₊P) ≃ fib( RHom_R(W,P) → RHom_S(FW,FP) ),
    RHom_T(jW,i(Q⊗H)) ≃ RHom_S(FW,Q) ⊗ RHom_H(Z,H)[−l−1].

For the first assertion apply Hom into j₊P to the triangle. Its two terms are maps from W to P by induction and maps from F̂W to F̂P by terminal adjunction. The restriction arrow applies F̂ and the tensor factor Z has ordinary scalar endomorphisms. For the other assertion Hom from j₊W into the target is zero, and terminal adjunction leaves Hom from F̂W[l] to Q⊗H shifted by −1. Künneth gives the formula. Finite bounded complexes have degreewise finite, bounded-above projective resolutions. Against bounded targets the Hom tensor totalization has finite diagonals in each degree. Taking P=R, Q=S gives the full regular module. Opposite left/right module conventions give the corresponding opposite triangular matrix.

Over a characteristic-zero field one may choose Z with RHom_H(Z,H)=0 and RHom_H(Z,Z)=k as an input. Its tensor functor has the required two full-faithfulness properties. All terminal columns then vanish. Over every field the graph for the independently constructed coefficient still realizes the same prescribed F. If the chosen coefficient has unbounded regular Ext, S has finite global dimension and FW≠0, the terminal columns taken together are unbounded by Künneth and perfect duality against S. This accounts for the exact difference made by the input. [Characteristic-zero coefficient and its tensor functor](2026-12-06-101844-path-spaces-and-the-difference-between-self-orthogonality-and-arc.md#changing-the-singular-behavior-of-the-same-local-systems) · [A coefficient with exponential regular Ext in positive characteristic](2026-12-06-155404-a-trace-tower-on-the-projective-line-and-singular-embeddings-over-every-field.md)

## Optimality among realizations of the same comparison

For a module U over A set h_A(U)=sup{i | Extⁱ_A(U,A)≠0}, using −∞ for zero. In any finite ordinary algebra the complex of maps from U to V which factor through perfects, with their derived relations, is

    fib( RHom_A(U,V) → RHom_sg(A)(U,V) ) ≃ RHom_A(U,A)⊗ᴸ_A V.

Indeed the bar for the quotient by the regular generator inserts one or more copies of this generator between the two modules. The resulting terms are the two-sided bar for the displayed tensor, augmented by evaluation. For a module V in degree zero, derived tensor cannot raise the top degree of a bounded-above right complex. This proves, for any exact heart realization of the prescribed comparison on all bounded R-modules,

    h_B(jW) ≥ sup H* fib( RHom_R(W,R) → RHom_S(FW,FR) )   =: d_F(W).

Here one only needs the comparison on the ordered pair (W,R) and that the image of R is a module. In fact testing against every R-module V gives exactly the same supremum over any field. Write T_W for the fiber at R, with its natural right R-action. The fiber at an arbitrary V∈Dᵇ(R) is T_W⊗ᴸ_R V. The ordinary source comparison with tensor is an equivalence because W is perfect. On its target the natural map RHom_S(FW,FR)⊗ᴸ_R V→RHom_S(FW,FV) is also an equivalence: it is one at V=R and both sides preserve finite cones and summands in V; R has finite global dimension. The assertion about the supremum now follows by the upper bound for derived tensor and by taking V=R. In cases where F has a bounded left adjoint G the same fiber has the representable description RHom_R(C_W,V), where C_W=cofib(GFW→W) is the cone of the counit. Since R has finite global dimension C_W is then perfect. Restriction on finite face posets has such a left adjoint, the derived left Kan extension. [Bar evaluation in a small quotient](2026-12-06-111426-the-two-sided-path-bar-as-a-morphism-in-a-finite-derived-quotient.md#maps-factoring-through-an-object)

When k admits the regular-orthogonal scalar coefficient above and K is an ordinary bimodule, our graph attains equality h_B(jW)=d_F(W) for **every** module W at once. Indeed the entire regular mapping complex equals the displayed fiber by the two-column computations. For a bounded bimodule complex and the resulting ordinary shortened graph the same assertion holds for the positive cutoff max(0,h). Thus this is a sharp lower bound over all such realizations. It depends on the required comparison with other modules, even when the comparison on one module's self-maps is an equivalence.

For a single module M over any finite ordinary algebra A, h_A(M)≤d, with d≥0, is equivalent to the following property. For every finite module N the natural comparison Extⁿ_A(M,N)→Hom_sg(A)(M,N[n]) is an isomorphism for n>d and surjective for n=d. The forward direction follows by the same tensor bound and the long exact sequence for the fiber. Conversely take N=A in the required isomorphisms; its singular image is zero. This identifies the best eventual comparison range using only maps in the heart.

## Reading the counit on the faces of a map

Let f:X→Y be a simplicial map of finite complexes. Use the two incidence algebras R=k Face(Y) and S=k Face(X), with covariant diagrams as left modules. The restriction F=f* is exact and is represented by its ordinary bimodule F(R); finite global dimension follows from the strict-face-chain resolution. The constant module k on Y has ordinary self-maps C*(Y;k), singular self-maps C*(X;k), and comparison f*. More generally use Hom(U,V) as coefficients for two local systems. This realizes any continuous map of finite CW types up to homotopy by finite simplicial approximation. Claims about individual regular columns below use the chosen map on faces.

For a nonempty face σ of Y let Y_σ be the subcomplex of faces **not containing** σ, its contrastar. The projective P_σ is k on the faces containing σ and zero elsewhere. It is the kernel of the restriction of the constant diagram to Y_σ extended by zero. Applying the bar resolution of the constant diagram proves that its column is

    fib( C*(Y,Y_σ;k) → C*(X,f⁻¹Y_σ;k) ).

For a system U on Y use U* and f*U* in this formula. In particular, with the regular-orthogonal coefficient all positive regular Ext groups for the constant vanish precisely when every relative restriction is surjective in degree zero and is an isomorphism in positive degrees. This is the sharp test for the chosen presentation and the positive cutoff is minimal for the entire functor of diagrams.

There is a simpler criterion for vanishing in *all* degrees. Compression to each individual face in the left Kan extension computes

    (Lf₊ f*k)(σ) = C_*( f⁻¹(|σ|);k ).

Indeed its indexing category consists of faces of X mapping into σ; the nerve is the subdivision of that inverse image. The counit is the augmentation to k. It is an equivalence exactly when each inverse image of a closed simplex is nonempty and k-acyclic. Conversely if the source columns all vanish, RHom_R(C_k,R)=0 and perfect duality gives C_k=0, so this condition is necessary. The same test holds for a local system of nonzero rank on every component, by trivializing it on σ. It implies f* is a cochain equivalence on all pairs of local systems pulled from Y by adjunction. It can fail for a homotopy equivalence.

Take Y to be a single edge with its two endpoints. Compare the identity and the inclusion f of the left vertex. For both marks the ordinary and singular endomorphism algebras are k, the comparison sends 1 to 1, and the singular identity makes the mark nonperfect. For the identity the counit is invertible, so every regular group vanishes with the regular-orthogonal coefficient. For the endpoint inclusion the left-vertex column compares the acyclic pair (I,{right}) to the point; its fiber has k in degree one. The right-vertex column is zero. The edge column compares (I,∂I) to the zero pair upstairs and contributes another k in degree one. These are the only groups. Thus the endpoint has exactly two independent regular extensions and the optimal cutoff is one. Their origin can be read from an interval before choosing any quiver relations. Under the independent positive-characteristic realization the same two source extensions persist and the terminal columns contribute an unbounded tail.

As a second example take f:X→* with X nonempty and finite. The mark is the one-dimensional injective simple at the R=k source. It is ordinary exceptional, and its singular self-endomorphism algebra is C*(X;k) with the unit as comparison. Its entire source regular column is the reduced cochain complex of X shifted upward by one. For X=Sᵠ, q≥1, this is one scalar in degree q+1, the sharp cutoff with the regular-orthogonal coefficient. An arbitrary finite X gives its cup products and all its higher associative cochain operations on the singular side.
