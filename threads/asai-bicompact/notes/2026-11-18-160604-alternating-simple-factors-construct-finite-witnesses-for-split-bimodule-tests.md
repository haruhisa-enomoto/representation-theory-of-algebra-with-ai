# Alternating simple factors construct finite witnesses for split bimodule tests

Date: 2026-11-18T16:06:04+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let L,R commute on the finite space E. Take subspaces S,T⊂E with S∩T=0, corresponding to the [matrix test](2026-11-18-160103-disjoint-tensor-extensions-test-the-row-and-column-spaces-of-one-unrestricted-matrix.md) with P=Q=k. Assume first that S,T are invariant under both actions. Put D=E/S and F=E/T. Use one vertex for each simple left R-module A_i and each simple left L-module B_j, in two disjoint vertex sets over the given field. Draw the arrows

    j→i   if A_i is a composition factor of Hom_L(B_j,D) as an R-module,
    i→j   if B_j is a composition factor of Hom_R(A_i,F) as an L-module.

**Theorem.** Every arbitrary-dimensional nonzero witness forces a directed cycle in this graph. If S and T split as submodules for the joint L,R action, the converse holds with a finite witness. Thus existence in arbitrary dimension, existence in finite dimension and the directed-cycle condition are equivalent over every field. There is no representation-type assumption on either action. More generally, it suffices on the chosen cycle that the maps

    Hom_L(B_j,E) → Hom_L(B_j,D),      Hom_R(A_i,E) → Hom_R(A_i,F)

have respectively R-linear and L-linear sections on those vertices. The second sufficient graph below allows partial lifts even when these maps have no sections. Taking unused copies of either test, equivalently S⊗P and T⊗Q for nonzero P,Q, leaves the conclusion unchanged.

## Why an infinite witness gives a cycle

The [invariant row and column pairing](2026-11-18-160555-invariant-row-and-column-spaces-give-exact-expansion-inequalities-on-both-diagonal-modules.md#passing-to-the-two-module-actions) gives nonzero modules X over R, Y over L, and an E-valued pairing linear over the two actions. Its projections give injections

    X → Hom_L(Y,D),          Y → Hom_R(X,F).

Both maps are linear over the relevant second action because S,T are joint submodules. For an arbitrary module let its simple support here mean the union of composition-factor supports of its finite-dimensional submodules. These supports are nonempty for nonzero modules over a finite algebra.

Suppose i is in the support of X, and choose a finite submodule X₀ containing that composition factor. Restriction to a finite L-submodule Y₀⊂Y still gives an injection X₀→Hom_L(Y₀,D). Indeed finitely many evaluations separate the finite-dimensional image of X₀, and the L-module they use in the argument Y is finite-dimensional. Filter Y₀ by a composition series. From 0→A→B→C→0 there is an injection Hom_L(C,D)→Hom_L(B,D) with quotient a submodule of Hom_L(A,D). All these are R-maps. It follows that A_i occurs in Hom_L(B_j,D) for some simple B_j in the support of Y. Every supported i therefore receives an edge from a supported j. Interchanging the roles gives the same conclusion for each supported j. There are finitely many simple classes, so this nonempty set of vertices contains a directed cycle. This argument applies to the original field, including nonsplit simple modules.

## Turning a cycle into a finite witness

Take a simple cycle alternating j_s→i_s→j_(s+1) cyclically. Choose an R-submodule X_s⊂Hom_L(B_(j_s),D) with an epimorphism π_s:X_s→A_(i_s). Choose an L-submodule Y_(s+1)⊂Hom_R(A_(i_s),F) with an epimorphism ν_(s+1):Y_(s+1)→B_(j_(s+1)). These choices exist because an occurrence in a composition series gives precisely such a submodule with a simple quotient. Put X=⊕X_s and Y=⊕Y_s.

Into D define the bilinear map Σ_s x_s(ν_s(y_s)). Its column map on X is injective because restricting to the single coordinate Y_s tests x_s on all of B_(j_s). Into F use Σ_s y_(s+1)(π_s(x_s)). Its row map on Y is injective for the same reason. Both pairings are equivariant for the two actions. If the two quotient maps split as joint modules, lift both pairings to E using the sections. Sections of the displayed Hom maps on the chosen vertices suffice as well, by lifting the respective evaluations before composing with the simple quotient.

In the vector space of all equivariant E-valued pairings on these same finite modules, full column rank after projection to D is a nonempty open condition, and full row rank after projection to F is another. Over an infinite field their intersection has a rational point since a nonzero polynomial cannot vanish on an entire affine space. Over a finite field take a finite extension on which the intersection has a point. Restriction gives a finite witness over k by the [matrix-to-module equivalence](2026-11-18-160103-disjoint-tensor-extensions-test-the-row-and-column-spaces-of-one-unrestricted-matrix.md#the-actual-two-tests). In particular for E=S⊕T one can take the sum of the two pairings directly over k, placing the incoming one in T and the outgoing one in S. Its multiplicities are at most Σ_s dim Hom_L(B_(j_s),D) and Σ_s dim Hom_R(A_(i_s),F), respectively.

## Upper and lower graphs without joint splitting

For the general finite data P,Q and singly invariant S⊆E⊗P, T⊆E⊗Q, there is a sufficient graph on the same simple classes. Draw j→i if a finite R-submodule X_s⊂Hom_L(B_j,E) surjects onto A_i and the map

    X_s⊗P → Hom_L(B_j,(E⊗P)/S)

given by evaluation and projection is injective. Draw i→j if a finite L-submodule Y_s⊂Hom_R(A_i,E) surjects onto B_j and the corresponding map with Q and T is injective. A directed cycle in this graph gives a finite witness. The two constructions on a cycle now already take values in E. In the first projection testing separately on Y_s certifies injectivity on X_s⊗P, and in the second testing on X_s certifies injectivity on Y_(s+1)⊗Q. Taking the intersection of the two nonempty opens gives the asserted witness.

For a necessary graph fix 0≠p∈P and 0≠q∈Q. Set S_p={e:e⊗p∈S}, T_q={e:e⊗q∈T}. Replace S_p by its largest R-invariant submodule and T_q by its largest L-invariant submodule. These are joint submodules by commutation. Projection to the resulting quotients still gives injections on X and Y because the original tensor injections restrict to X⊗p and Y⊗q. The first graph argument now applies. The same nonempty simple supports of X,Y must meet its predecessor condition for every p and q. For P=Q=k and joint S,T this necessary graph is exactly the displayed one. When the simple Hom maps have sections, every indicated necessary edge lifts to the sufficient graph. Thus a failure for joint line tests would require a directed cycle of composition factors while every such cycle loses at least one of the required lifts.

## Canonical implications

For two split joint submodules the question reduces to a finite graph of simple composition factors even when both diagonal algebras are wild. The cycle construction uses submodules having the indicated simple quotients and gives explicit finite modules on which the two projected injections can hold together.
