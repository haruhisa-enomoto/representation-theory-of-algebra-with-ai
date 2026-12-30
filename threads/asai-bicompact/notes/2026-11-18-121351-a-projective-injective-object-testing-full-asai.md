# A projective-injective object testing full Asai

Date: 2026-11-18T12:13:51+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

**Theorem.** Over each fixed field k, Asai for all finite-dimensional k-algebras is equivalent to finite length of every projective-injective object in every bicompact HRS heart of such algebras. In the test it suffices to take tilted hearts of the one-relation algebras of global dimension two and height four, over common finite extensions viewed as k-algebras. A failure there can have a projective-injective object E of infinite heart length with End(E) equal to the vertex field, all nonzero-degree derived self-Hom groups zero, simple projective socle and simple injective head. Its ordinary cohomology consists of one copy of the source simple and one copy of the sink simple in consecutive degrees.

## The two descriptions of the relation object

Use the [quartic encoding](2026-11-18-120731-one-relation-socle-quotients-test-asai-over-each-field.md). Work over its vertex field l. The old split three-layer algebra has no isolated vertices; an isolated vertex is a direct product factor l and may be removed from a counterexample. Let w be the new source, z the new sink. Write b for individual arrows out of w and c for individual arrows into z, including all repetitions of the old terminal vertices. There is no direct w-to-z arrow. Write P and I for ordinary vertex projectives and injectives. Let E be the complex in degrees −1 and zero

    ⊕_b P_head(b) → P_w.

Its ordinary cohomology is S_z in degree −1 and S_w in degree zero. Its connecting class in Ext²(S_w,S_z) is nonzero: the kernel line in the displayed minimal projective presentation is precisely the last simple projective in the resolution of S_w. This extension group is one-dimensional. Dually the complex I_z→⊕_c I_tail(c) in degrees −1 and zero has the same cohomologies and represents a nonzero class, by the minimal injective coresolution of S_z. The truncation triangles thus identify the complexes, allowing a scalar on an endpoint.

The endomorphism ring of E is l. The induced endomorphisms on its two ordinary cohomologies are scalars agreeing by the nonzero connecting class. The kernel on these cohomology maps factors through Hom(S_w,S_z[1]), which is zero since there is no direct arrow w→z. Also Hom(E,E[1])=0: maps from the degree-minus-one term to S_w are zero, so maps to P_w factor through the differential by projectivity and vanish modulo homotopy. In degree −1 a possible chain-map component would map P_w into one of the successor projectives, and there is no path backwards to w. Other nonzero degrees vanish by the two-term amplitude. Hence E is exceptional in the bounded derived category.

## Simultaneous projectivity and injectivity

Lift a bicompact counterexample by first undoing the reduction at the sink z and then undoing the reduction at w. The source reduction places S_w in T and τS_w in F, and makes the aggregate b-map surjective on every object of T and injective on every object of F. The dual sink reduction had placed τ⁻¹S_z in T and S_z in F before lifting at w. Both still belong to those classes afterward: S_z and τ⁻¹S_z are supported only on old sinks and z. For the latter use the projective presentation P_z→⊕_c P_tail(c). Those projectives are unchanged on adjoining w. Neither object has space at w or any old source, so its b-aggregate is an isomorphism of zero spaces and it belongs to the embedded reduced category. The old sources and old sinks are disjoint after removing isolated vertices. In particular the c-aggregate is injective on F, by Hom(τ⁻¹S_z,F)=0 and the displayed projective presentation, and it is surjective on T by Hom(T,S_z)=0. These facts use the [reduction interval correspondence](../CLAIMS.md#8-tau-tilting-reduction-preserves-bicompact-counterexamples).

The truncation triangle for E is the heart exact sequence

    0 → S_z[1] → E → S_w → 0.

For X∈T, Hom(E,X[1]) is the cokernel of its b-aggregate and is zero. For Y∈F one has Hom(E,Y[2])=0 by the projective amplitude of E. Thus E is projective in the heart F[1]*T. The injective presentation proves the dual assertion by the c-aggregate injection on F. By the [endpoint length theorem](2026-11-18-121319-specialization-of-heart-subobjects-and-the-two-relation-endpoints.md) both S_w and S_z[1] have infinite length in this failing pair, so E does as well. If full Asai holds, every such heart is length. This proves the equivalence over the fixed field, including restriction from l to k, which preserves the underlying abelian and derived categories of finite-dimensional modules.

## The head and the socle in a minimal three-layer input

The three-layer input can be chosen of minimum dimension among split failures over the algebraic closure. Each old ordinary source simple then belongs to its torsion half, and each old ordinary sink simple to its torsion-free half. Indeed if a source simple is in F, every T-module vanishes at that vertex. Modules on both sides in a nonzero common dimension vector would then lie on the proper vertex quotient. Restriction gives a bicompact pair there, functorially finite by minimality, contradicting numerical disjointness. The sink case is dual. The finite modules, the lifted pair and these finitely many memberships descend to a common finite extension of the original field by scalar extension and the finite membership tests. [Fixed-field descent](2026-11-18-112632-scalar-extension-and-the-three-layer-test-over-each-field.md#fixed-field-forms-of-the-universal-tests)

Let ν be the derived Serre functor over l. Applying ν to the projective presentation of E gives νE=V[1] for V=τS_w, with ordinary exact sequence

    0 → V → ⊕_b I_head(b) → S_w → 0.

The middle module has invertible b-aggregate. In the w-reduction it is a sum of the old source simples, with zero z-space, hence belongs to T. Consequently the sequence gives an epimorphism S_w→V[1] in the tilted heart. The space of these maps has dimension one by Serre duality and Hom(E,S_w)=l. Since E is projective, νE is injective in the heart, either by this duality or by Hom(E,X[−1])=0 for every heart object X.

We show that V[1] is simple. In ordinary representations, at each successor u write B_u for the space of arrows w→u. The vertex space of V at u is B_u* and at w it is the kernel of total evaluation ⊕_u B_u*⊗B_u→l, with the two dual factors interchangeable by the standard vertex identifications. Equivalently the aggregate identifies V_w with the trace-zero hyperplane in the sum of the successor spaces repeated with the arrow multiplicities. This follows from the injective sequence, and each evaluation pairing is nondegenerate.

A pure F[1]-subobject of V[1] is an ordinary submodule V'⊆V with V' and V/V' in F. If all its successor spaces vanish, injectivity of the b-aggregate gives V'=0. Otherwise the total evaluation is nonzero on the sum of those successor subspaces repeated with their multiplicities. Projecting the trace-zero hyperplane to the corresponding successor quotients is therefore surjective. The b-aggregate on V/V' is injective by membership in F, and thus is an isomorphism. In the reduced category this quotient is a sum of old source simples, hence belongs to T. It must be zero. This excludes every proper nonzero pure F[1]-subobject.

For X∈T, Serre duality gives Hom(X,V[1])=D_l Hom(E,X)=D_l Hom(S_w,X). The ordinary simple S_w is injective, so X splits as a sum of copies of S_w and a module having no maps from S_w. A monomorphism X→V[1] in the heart would have to be monic on every such summand. The complementary summand maps to zero, and every nonzero map S_w→V[1] is the preceding epimorphism, between objects with different ordinary cohomology. Thus no nonzero pure T-object is a subobject. An arbitrary heart subobject contains its pure F[1]-part and has pure T quotient; the two exclusions prove simplicity. This argument at a source allowed arbitrary arrow multiplicities. Applying its dual at z proves that ν⁻¹E=τ⁻¹S_z is simple projective. In the dual argument the invertible c-aggregate sums at the old sinks belong to F, since they are precisely the embedded old sink simples and are unchanged by the w-reduction.

Finally Serre duality identifies Hom(E,S) with the dual of Hom(S,νE) for any heart simple S, and dually Hom(S,E) with the dual of Hom(ν⁻¹E,S). Hence the only simple quotient of E is the simple injective νE, with scalar Hom, and its only simple subobject is the simple projective ν⁻¹E, with scalar Hom. These give its simple head and socle. For the head as an actual largest semisimple quotient, projectivity of E and its scalar endomorphisms also show the map onto νE is essential: any proper subobject mapping onto νE would let E lift into that subobject over νE, giving a nonzero scalar endomorphism with proper image. The socle assertion is dual.
