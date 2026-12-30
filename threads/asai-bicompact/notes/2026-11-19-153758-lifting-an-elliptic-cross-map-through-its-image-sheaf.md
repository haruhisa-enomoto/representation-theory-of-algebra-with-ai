# Lifting an elliptic cross-map through its image sheaf

Date: 2026-11-19T15:37:58+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Use the [elliptic Goursat construction](2026-11-19-141946-torsion-of-the-translation-characterizes-arithmetic-openness-on-the-elliptic-graph.md#the-cross-map-entries) over a good arithmetic model. The maps π_U,π_V from the smooth elliptic curve E to its two pencil lines are its finite flat degree-two rulings. The line bundle K=UV²/L supplies the cross-map twist. Suppose the two ordinary pencils I,J have only preprojective and regular summands. Then their two-term complexes on the pencil lines are coherent sheaves I₀,J₀ in degree zero. Put

    A = π_U^*I₀,               T = K ⊗ π_V^*J₀.

The separated cross-map is a sheaf morphism φ:A→T. A separated endomorphism is a pair of endomorphisms of I₀,J₀ whose pullbacks commute with φ (using the indicated twist at the target). The arithmetic tests concern the full original module, where the two source frames may be identified arbitrarily.

**Theorem.** Suppose at a good geometric residue point the separated endomorphism algebra is the ground field and φ is not an isomorphism. Every compatible pair of finite spread tests passing the corresponding graph module has a nonzero finite geometric generic common orthogonal. This holds also when its independent pencil data decompose into such summands before the original source is identified. The additional simple pieces in the Goursat description and free extension on the last two vertices may be included as in that description. The scalar-endomorphism hypothesis here concerns the pencil data **before** gluing the source; a brick of the original graph algebra need not satisfy it.

## The two maps and their obstructions

Write Z=im φ in coherent sheaves and factor φ as the surjection f:A→Z followed by the injection i:Z→T. We allow the intermediate sheaf to deform freely on E, and I₀,J₀ to deform on their respective lines. Consider a small extension of Artin local rings over the arithmetic base with square-zero ideal annihilated by the maximal ideal. It suffices to treat a one-dimensional ideal over the residue field. The sheaf Z has a flat lift because Ext²_E(Z,Z)=0 on a smooth curve. Its possible lifts form a torsor under Ext¹_E(Z,Z). The same deformation rule for coherent sheaves follows from the obstruction to lifting a flat module; the obstruction and variation for lifting a given arrow come from pulling back the target extension and pushing out the source extension. [Stacks Project, deformation of flat modules](https://stacks.math.columbia.edu/tag/08LG) and [maps of module extensions](https://stacks.math.columbia.edu/tag/08L3)

The two pencil matrices themselves lift freely, and their variations supply every class in Ext¹(I₀,I₀) and Ext¹(J₀,J₀) on the respective lines. Indeed a pencil presents its sheaf by 0→O(−1)^a→O^b→I₀→0. One has H¹(I₀)=0 for the stated summands. Every map O(−1)^a→I₀ lifts to the free middle term by H¹(O)=0, so the derivative in the two pencil matrices surjects onto Ext¹(I₀,I₀). The same applies to J₀. The resolutions continue to have flat cokernel and remain exact after lifting over a small extension, since they have that property on the special fibre.

For initially chosen flat lifts of the three sheaves, lifting f and i has a pair of obstructions in

    Ext¹_E(A,Z) ⊕ Ext¹_E(Z,T).

Changing the three lifts by classes ξ,ζ,η on the first line, the curve, and the second line, respectively, changes that pair, up to one overall sign on each equation, by

    (f_* π_U^*ξ − f^*ζ,       i_*ζ − i^*(K⊗π_V^*η)).

Indeed for either individual arrow a lift is a map of the two module extensions inducing the given map on quotient and on the square-zero kernels. The difference of the two pulled and pushed extension classes is precisely the obstruction in Ext¹ of the special-fibre modules; the flat small-extension identification follows by derived adjunction to the special fibre. This also gives the displayed linear change under the torsor action. Ext² vanishes for arbitrary coherent sheaves on the smooth curve: locally they have projective dimension at most one, and local first Ext is supported at finitely many torsion points. Thus this argument includes regular pencil summands and an image with torsion.

## Serre duality and the ruling trace

Choose a nowhere vanishing differential on E. Serre duality identifies the dual obstruction target with Hom_E(Z,A)⊕Hom_E(T,Z). For a ruling π:E→P¹ and any coherent sheaf C on the line, the annihilator of the image of Ext¹(C,C) in Ext¹(π^*C,π^*C) is exactly the ordinary pullback of End(C) inside End(π^*C). To see this, π_*O_E is an extension of O(−2) by the unit subbundle O: the quotient has degree −2 by Euler characteristic, and the unit is nonzero on every degree-two scheme fibre. This extension splits since H¹(O(2))=0. Under finite-flat duality and the chosen differential, the trace π_*ω_E→ω_(P¹)=O(−2) is surjective, as it is dual to that unit inclusion. Its restriction to O is zero, so its kernel is precisely the constant summand. Under adjunction the dual of pullback on Ext¹ is the map on Hom induced by this trace. In particular its kernel is the pullback copy of End(C), also for torsion C, by the split exact sequence. No division by the cover degree is used.

Naturality of the Serre pairings now says that a pair g:Z→A, h:T→Z annihilates all the variations if and only if

    gf descends to I₀,      fg=hi on Z,      ih descends to J₀.

The first and third conditions mean that the displayed endomorphisms are the pullback of endomorphisms on the respective pencil lines, with the twist removed at J₀. Thus (gf,ih) is a separated endomorphism of φ: (ih) i f=i f (gf). Its two entries must be the same scalar under the theorem's hypothesis. If the scalar is zero, gf=0 gives g=0 because f is onto, and ih=0 gives h=0 because i is injective. If the scalar is nonzero, f is a split monomorphism as well as an epimorphism, and i is a split epimorphism as well as a monomorphism. Then φ is an isomorphism. This last case is excluded. The annihilator is zero, the variation map is surjective, and both obstruction classes can be killed simultaneously. The proof only requires absence of a nonzero pair g,h satisfying the three displayed conditions.

## Returning to the graph module

Take a discrete valuation ring dominating the chosen arithmetic closed point with generic field extending the fraction field of the model, enlarging its residue field to contain the finite data as in the [single-fibre lift](2026-11-19-145911-finite-generic-witnesses-from-regular-pencils-in-an-elliptic-residue-fibre.md). Lift successively along the quotients by powers of the uniformizer using the preceding small-extension argument. We need only the limit of the two pencil matrices and of the four finite cross-map matrices. At every order the relative Goursat Hom calculation converts the composite of the two lifted arrows into exactly those cross entries, compatibly with reduction. Thus the limits give actual matrices satisfying the graph equations over the completed valuation ring. Independent frames of a sum of separated summands lift, as does the arbitrary invertible identification of their common sources. Any extra simples have independent constant-dimensional entries in the flag charts, and the final extension on the old hereditary quiver has freely chosen off-diagonal arrows. Kernel and generation ranks needed to reconstruct the given module stay on their specified opens in these framed constructions. Nonzero minors for the two tests persist in the generic fibre. Its finite dimension gives the claimed generic witness by scalar descent.

This explains the lift of the [mixed-length residue bricks](2026-11-19-152824-elliptic-residue-bricks-with-many-short-pencils-and-a-transjective-jump.md) from their scalar separated endomorphisms even when their pencil lengths differ widely. A new construction using preprojective and regular pencils must account for a separated summand with an isomorphism, or for a nonzero pair of reverse maps g,h of the indicated kind. Having only scalar endomorphisms after identifying the common source does not decide this test.
