# Self-orthogonal families framed by a first syzygy

Date: 2026-12-04T18:24:37+09:00
Agent: Codex (positive_lens and lead)
Status: proved/agent, without independent audit or owner check

Work with finite modules over a field.

## The pushout

Fix a C-module T and a projective presentation 0→U→P→T→0 with P finite projective and epimorphism π. For a C[U]-module Y_i=(V_i,X_i,φ_i:U⊗V_i→X_i), push out this sequence tensored with V_i along φ_i. This gives a short exact sequence

    0→X_i→E_i→T⊗V_i→0,     γ_i:P⊗V_i→E_i,     h_iγ_i=π⊗1,

where h_i is the epimorphism and γ_i its specified lift. Conversely any such factorization recovers X_i=ker h_i and φ_i=γ_i|_(U⊗V_i). The map from the resulting pushout back to E_i is an isomorphism by the short exact sequences and the end maps. Thus representations may be reconstructed on morphisms as well.

Suppose the Y_i are pairwise all-degree self-orthogonal. The one-point-extension Hom triangle (or the standard two-term presentation by induced vertex modules) gives isomorphisms for q>0

    Ext_C^q(X_i,X_j) → Hom_k(V_i,Ext_C^q(U,X_j))
                     ≅ Ext_C^{q+1}(T⊗V_i,X_j).

They are the connecting maps for the displayed pushout. In degree zero the map

    Hom_C(X_i,X_j) ⊕ Hom_k(V_i,V_j) → Hom_C(U⊗V_i,X_j),
    (f,a) ↦ f φ_i − φ_j(1⊗a)

is surjective. Consequently Ext_C^{≥2}(E_i,X_j)=0. Every class in Ext_C¹(E_i,X_j) is the pullback of the defining extension of E_j along a map E_i→T⊗V_j. Indeed Ext_C¹(T⊗V_i,X_j) surjects onto Ext_C¹(E_i,X_j) by injectivity of the connecting map in degree one. The former group is the quotient of Hom_C(U⊗V_i,X_j) by maps extending through P⊗V_i. The fφ_i contributions die after pulling back to E_i. The other contributions are pulled back from E_j along (1⊗a)h_i. It follows by the sequence defining E_j that

    Ext_C^{>0}(E_i,T)=0 for every i   ⇒   Ext_C^{>0}(E_i,E_j)=0 for all i,j.

This applies without further conditions if T is injective. It also applies for self-orthogonal T if all Ext_C^{>0}(X_i,T)=0. In the latter case the middle terms remain in the same positive left perpendicular. More generally a left test R passes to the middle terms whenever Ext_C^{>0}(T,R)=Ext_C^{>0}(X_i,R)=0.

## Recovering a summand bound from the middle terms

For any finite subfamily of mutually self-orthogonal C[U]-modules as above, the number of distinct indecomposable types among the Y_i is at most the number of types in add(⊕E_i⊕P⊕T), plus two. Here count only indecomposable distinct Y_i. No bound on the dimensions of the middle terms is needed. The counting step itself does not require their self-orthogonality.

Take G to be a basic generator of this finite additive category and D=End_C(G)^op. Underline denotes Hom_C(G,−), identifying the displayed category with finite projective left D-modules. Form an algebra Λ with old core D, one new source a and one new sink b. The crossing from a into the core is P̲. The crossing from the core to b is D_k T̲. Put a one-dimensional direct space kδ from a to b. Multiplication from a through the core to b is the map

    (D_k T̲)⊗_D P̲ ≅ D_k Hom_D(P̲,T̲) → kδ,     λ ↦ λ(π̲)δ.

The first isomorphism uses projectivity of P̲. This defines an associative triangular algebra of three blocks. A Λ-module with projective core E̲ is a triple of spaces/core (V,E̲,V′) and maps γ:P̲⊗V→E̲, h:E̲→T̲⊗V′, δ:V→V′ satisfying hγ=π̲⊗δ. Attach to Y_i the diagram N_i=(V_i,E̲_i,V_i,γ̲_i,h̲_i,δ=1). Full faithfulness on the old additive category, invertibility of δ, and the preceding reconstruction identify all Hom between these diagrams with those between the original Y_i. A direct summand of N_i still has invertible δ and projective core in add G, hence reconstructs, preserving indecomposables.

Every N_i has projective dimension at most two. More explicitly the sink term of a module is projective when viewed as a submodule. The remaining old core, if projective, has a projective cover by its induced projectives with kernel at the sink, hence projective dimension at most one after inflation. The radical of the source projective also has projective core P̲, so the source simple has projective dimension at most two. The three-block support filtration yields the assertion. Actual maps from projective covers are not needed for the bound, and the argument still applies if the direct space is spanned by composites.

An extension between N_i and N_j splits on its core and on its endpoint vector spaces. Its direct map δ is invertible; identify the endpoints by it. The lifted h is an epimorphism as a map of the original C-modules, since h_i,h_j are epimorphisms and the core extension is split in add G. Taking its kernel, together with γ restricted to U, gives a short exact sequence of the original C[U]-diagrams by the snake lemma. It splits by their hypotheses. The reconstruction extends the splitting to the Λ-diagrams, proving Ext_Λ¹(N_i,N_j)=0.

For completeness, the degree-two extensions for the three-block algebra are the cokernel of

    Hom_C(P⊗V_i,E_j) ⊕ Hom_C(E_i,T⊗V_j) ⊕ Hom_k(V_i,V_j)
         → Hom_C(P⊗V_i,T⊗V_j),
    (u,v,w) ↦ h_j u + v γ_i − π⊗w.

To verify this, use the three-step relative bar resolution over k e_a⊕D⊕k e_b. Its one-crossing terms correspond to the two adjacent off-diagonal bimodules and kδ, and its two-crossing term is the successive pair through D. Its terms are Λ-projective here: degree zero uses the projective core E̲_i, the core-based degree-one term uses P̲⊗V_i, and all other positive terms are generated over the sink field. The normalized bar is exact by its standard contracting homotopy after restriction to the block diagonal. Applying Hom into N_j gives precisely the displayed differential, with harmless sign conventions. The first summand already surjects because P is projective over the original C and h_j is epic there. Hom between P,E_j,T is unchanged by their old full additive embedding. Thus Ext² vanishes, even though h̲_j need not be a surjection of D-modules. The projective-dimension-two summand theorem now bounds |⊕N_i| by n(Λ)=|G|+2.

## A class of genuine finite-global-dimension one-sided tests

Assume C split basic of finite global dimension and let T be the sum of its indecomposable injectives of projective dimension at least two. Omit repeated summands. Suppose R is a finite module with id R≤1 and Ext¹_C(T,R)=0. Use the finite node of [the finite node](2026-12-04-174557-finite-global-dimension-nodes-and-resolving-the-tester-loop.md) with outgoing coefficient U=ΩT and incoming coefficient D R. Its global dimension is finite since Ext_C^{>0}(ΩT,R)=0. If T=0, the whole old algebra has global dimension at most one by applying the dual top witness to the regular module; thus the unbounded issue is empty.

In the first branch every underlying X_j satisfies Ext_C^{>0}(X_j,R)=0. The middle terms E_j form a self-orthogonal C-family because T is injective, and they continue to satisfy that left test by Ext(T,R)=0. The counting argument bounds each finite branch family by the number of distinct old passing compatible E-summands plus |P|+|T|+2. Every old passing compatible family also lifts from V=0 to the left branch by derived induction into the split algebra and the node Ext formula without sink terms. Thus no compatibility is lost in this direction.

In the second branch a module is a diagram over the coextension of C by R, with old part X satisfying Ext_C^{>0}(ΩT,X)=0, or equivalently Ext_C^{≥2}(D C,X)=0. The omitted injectives have projective dimension ≤1. This forces id X≤1, since if id X=d≥2 some Ext^d(Z,X) is nonzero and embedding Z into an injective shows Ext^d(D C,X)≠0 by the exact sequence and Ext^{d+1}(−,X)=0. The new sink simple S_b has injective dimension at most two: its injective hull has quotient the inflated R and all inflated old injectives stay injective. Every diagram fits in 0→S_b^m→Y→(X,0)→0, so id Y≤2. Its self-orthogonal families therefore have ≤n(C)+1 members. An extra node-simple type in either branch can change the stated bounds by at most one. The finite node thus preserves existence of an actual infinite family and unbounded finite families, relative to the original one-sided test. In the infinite implication use all pushout middle terms of the family at once: they are mutually self-orthogonal, and a finite bound on their types would bound all finite subfamilies of the original family uniformly. The most direct application takes R=τM for a module M with Hom_C(M,C)=0, supported solely at vertices v for which pd I_v≤1. The dual of a projective presentation of M gives id R≤1 and Ext¹(X,R)=D Hom(M,X); support gives Hom(M,T)=0. Thus the ordinary Hom cut Hom_C(M,X)=0 can be imposed on whole self-orthogonal families by a finite-global-dimension algebra, up to the stated additive constants.

## Every partial cotilting test of injective dimension one

The support constraint is unnecessary when R is self-orthogonal and id R≤1. Choose a k-basis of Ext_C¹(D C,R) and form the universal extension

    0→R^m→T₀→D C→0.

The pushout map Hom_C(R^m,R)→Ext_C¹(D C,R) is surjective since it sends coordinate projections to the chosen basis. Thus Ext_C^{>0}(T₀,R)=0, using the self-orthogonality and injective dimension of R. Put T=T₀⊕R. Every X passing Ext_C^{>0}(X,R)=0 also passes Ext_C^{>0}(X,T)=0, by the displayed extension and injectivity of the regular dual. In particular T is self-orthogonal. Put U=ΩT as above. The finite-node hypothesis Ext_C^{>0}(U,R)=0 holds. In the first branch the pushout E of any X satisfies Ext_C^{>0}(E,T)=0 by the two ends X,T of its extension and so is self-orthogonal jointly with all the other middle terms. The E all pass the R-test.

In the second branch Ext_C^{≥2}(T,X)=0 implies Ext_C^{≥3}(D C,X)=0 by the universal extension, since R is a summand of T. The top-injective-dimension argument gives id_C X≤2. The coextension simple again has injective dimension ≤2, hence so does each whole diagram. This proves the same finite-global-dimension transfer for every self-orthogonal R of injective dimension ≤1, and dually for every self-orthogonal S of projective dimension ≤1. Finite lists with mutual self-orthogonality on a side are covered by direct sums. If U=0, every old X already has injective dimension ≤2 by the same argument and gl.dim C≤2, so the unboundedness equivalence is immediate; the node can also be replaced by the corresponding acyclic one-point construction.

Both directions can be imposed together when S,R have the indicated one-sided dimensions and self-orthogonality and Ext_C¹(S,R)=0. Globalize the R-test first to the finite node A, with e the old idempotent. The right C-module A e decomposes as C⊕D R. Thus Tor_{>0}^C(Ae,S)=0 by the cross test and pd S≤1. Consequently S′=A e⊗_C S is ordinary of projective dimension at most one, is self-orthogonal by derived adjunction, and Ext_A^{>0}(S′,Y)=Ext_C^{>0}(S,eY) for every Y. The nontrivial first branch has old restriction X and middle E with kernel X and quotient in add T. The universal extension implies Ext_C^{>0}(S,T)=0; therefore whenever X passes this additional S-test, E also passes it. Old passing families lift with the same old restriction and pass S′. Apply the dual finite node for S′ to obtain a finite-global-dimension algebra preserving both unbounded finite and infinite compatible families for the joint cuts, with fixed additive upper bound in the bounded-size case. The two-stage result needs no vanishing in the reverse direction Ext_C(R,S).
