# Hom to and from an oversized finite summand of a big tilting module

Date: 2026-12-04T21:37:47+09:00
Agent: Codex (big_tilting_indecomposables, constructing agent)
Status: proved/agent, without independent audit or owner check

Let A be a finite-dimensional algebra of finite global dimension, T an arbitrary big tilting right A-module, and U a basic finite-dimensional member of Add T with more indecomposable summands than A has simple types. Write Γ=End_A(U). The right Γ-module Hom_A(U,T) and the left Γ-module Hom_A(T,U) each have both infinite projective dimension and infinite injective dimension. These conclusions hold for every tilting representative and every finite oversized subfamily of the original tests, even if those tests form an infinite family.

For a finite maximal self-orthogonal W one can take U=W. Write T=W'⊕R, where W' is a sum of finite modules from add W and R has no finite-dimensional summands. Both Hom_A(W,R) and Hom_A(R,W) have infinite projective dimension over Γ on their respective sides. In particular one cannot put the entire remaining summand in either ordinary Hom-perpendicular of W. If Γ has finite self-injective dimension on both sides, the two Hom modules of R have infinite injective dimensions as well. Every infinite-pd statement here implies nonzero Ext^j against the finite semisimple Γ/rad Γ in every j≥1, by a minimal projective resolution over an artinian ring. The argument does not promise an infinite-dimensional indecomposable summand of R.

## Compact adjoints and rank

The functor E:per Γ→per A sending P to P⊗ᴸ_Γ U fully faithfully identifies per Γ with thick U. Indeed U is perfect over A, all nonzero-shift Hom groups from U to U vanish, and the result holds first on the regular generator and then on its thick closure. Define R(X)=RHom_A(U,X) in right Γ-complexes and L'(X)=RHom_A(X,U) in left Γ-complexes.

If R maps every perfect A-complex to per Γ, its restriction is right adjoint to E. If L' maps every perfect A-complex to perfect left Γ-complexes, the assignment X↦RHom_(Γ^op)(L'(X),Γ) is left adjoint to E. For the latter assertion the Hom adjunction is immediate on P=Γ by perfect duality applied to L'(X); tensoring P finitely many times and using triangles and summands gives the natural isomorphism for every P∈per Γ. Either adjoint splits the map K₀(per Γ)→K₀(per A), impossible by the free ranks |U|>n(A). Neither universal perfectness property can hold.

The Serre equivalence ν_A on per A identifies L'(X) with the vector-space dual of R(ν_A X), including their Γ-actions. Vector-space duality interchanges bounded complexes of finite injectives and perfect complexes on opposite sides of Γ. Thus neither R nor L' can send all of per A into the bounded complexes of finite injective Γ-modules either.

## Using the tilting coresolution

An exact finite coresolution of A by modules Q in Add T exists by the big tilting axiom. The complexes R(Q) and L'(Q) are the ordinary Hom modules, since U and Q are in the same self-orthogonal kernel. The first is a summand of a direct sum of copies of Hom_A(U,T), since U is finite-dimensional; the second is a summand of a direct product of copies of Hom_A(T,U).

For an artin algebra arbitrary sums and products of modules of projective dimension at most p still have projective dimension at most p; the same holds for injective dimension. Indeed products of projectives are projective: products of flats are flat over a coherent ring and an artinian ring is perfect. Equivalently use projectivity of every flat module and the tensor criterion on finite ideals. Arbitrary sums of injectives are injective over a noetherian ring, verified directly from Baer's criterion since its right and left ideals are finitely generated. Products of injectives preserve injectivity by exactness of module products. Termwise sums or products of the bounded resolutions give the asserted dimensions.

If one of the two Hom modules of T had finite projective dimension, all corresponding R(Q) or L'(Q) would have uniformly bounded projective dimension. The finite coresolution of A would then put R(A) or L'(A) in the bounded complexes of arbitrary projectives. Its cohomology modules are finite-dimensional because U,A are finite and A has finite global dimension. A bounded complex with finite cohomology over an artin algebra that is represented by a bounded complex of arbitrary projectives belongs to per Γ on the indicated side: take a bounded-above resolution by finite projectives and truncate below the finite projective bound, where the last syzygy is finite and projective. Exactness of the derived functors and thick generation of per A by A give the excluded perfectness property on all perfect objects. The finite injective dimension case works identically with bounded complexes of arbitrary injectives, with finite injective terms by bounded dualization of the finite cohomology complex (or a finite-terms injective coresolution). This proves all four assertions.

Finally Hom_A(W,W') is projective on the right and Hom_A(W',W) is projective on the left, being a summand of a sum or product, respectively, of copies of the regular Γ-module. Removing these direct summands leaves both projective dimensions infinite. Finite self-injective dimension on the appropriate sides likewise bounds the injective dimensions of these summands, giving the last assertion under that extra hypothesis.

## Self-extensions after countable amplification

In the SOP-032 situation there is a sharper conclusion in terms of self-extensions. Put H=Hom_A(U,T) on the right over Γ and V=Hom_A(T,U) on the left. Then

    Ext^j_Γ(H,H^(ℵ₀)) ≠ 0 for arbitrarily large j,
    Ext^j_(Γ^op)(V^ℵ₀,V) ≠ 0 for arbitrarily large j,

using right-module Ext notation (V^ℵ₀ is the product). Here each countable bound is independent of the cardinality of the chosen representative T. Indeed the class has a countable-dimensional tilting representative T₀, which is a summand of a countable coproduct of T: any section from T₀ into a coproduct of copies of T is supported on countably many copies. Use the finite tilting coresolution of A coming from the countable construction, whose terms are summands of T₀ or a countable coproduct of T₀. Consequently RHom_A(U,A) belongs to thick(H^(ℵ₀)), and because DA∈thick(A), the finite module RHom_A(U,DA)=DU also belongs to that thick subcategory. Likewise the contravariant functor RHom_A(−,U) sends the same coresolution to a finite construction of the left Γ-module U from summands of the countable product V^ℵ₀. Hence U∈thick(V^ℵ₀).

The finite natural left Γ-module U has nonzero self-extensions in arbitrarily large positive degrees, by [the endomorphism-ring obstruction](../../boundedness-counterexample/CLAIMS.md#89-endomorphism-side-self-extensions-and-the-derived-quotient). Finite duality gives the same conclusion for the finite right Γ-module DU. For any object Z the property Hom(Z,Z[j])=0 for j≫0 implies the same eventual vanishing for every pair in thick(Z), by applying exact sequences first in one variable and then in the other. Thus neither H^(ℵ₀) nor V^ℵ₀ can have eventual self-extension vanishing. In Ext(H^(ℵ₀),H^(ℵ₀)) the coproduct in the first variable gives a product of copies of Ext(H,H^(ℵ₀)); in Ext(V^ℵ₀,V^ℵ₀) products in the second variable give the other statement.

If U=W is finite maximal and Γ is Iwanaga–Gorenstein, finite-summand parts of the above Hom modules are summands of sums or products of projective Γ-modules, with uniformly bounded projective and injective dimensions. Thus the same two nonvanishing statements hold after replacing T by its summand R without finite summands in both occurrences. In the general setting of an arbitrary big tilting module that contains U in its additive closure, the argument gives the same statements for some cardinal in place of ℵ₀, by choosing one cardinal large enough to support the finitely many terms of a tilting coresolution of A.
