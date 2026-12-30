# Simple-top restrictions prove finite detection for all joint line tests

Date: 2026-11-18T16:07:21+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Use the crossed tensor tests S⊆E⊗P, T⊆E⊗Q for commuting finite algebras L,R. Write S_E,T_E for their coefficient supports, obtained by contracting with every functional on P,Q. Suppose P,Q and E are nonzero. If P or Q has dimension zero, add an unused coordinate to that auxiliary space. Consider the two subspaces

    C = soc_L(L T_E),                 D = soc_R(R S_E).

These are submodules for both actions. Assume

    (C⊗P) ∩ S = 0,                    (D⊗Q) ∩ T = 0 .

**Theorem.** Under these conditions every arbitrary witness gives a finite witness over the original field, for arbitrary L,R. In particular this proves finite detection for all P=Q=k tests with disjoint joint submodules S,T, without any splitting assumption. In that case the two matrix dimensions can each be bounded by dim E max(dim L,dim R) over the original field. For arbitrary P,Q the same bound holds over the algebraic closure, and restriction from a bounded finite extension suffices over the original field.

There is a more precise sufficient hypothesis using individual simple types and contractions. For each simple B_j over L put C_j=soc_(L,j)(L T)⊆E⊗Q, where the subscript denotes the sum of submodules isomorphic to B_j. Require that functionals λ∈Q* satisfying

    ((1⊗λ) C_j ⊗ P) ∩ S = 0

separate C_j, meaning their contractions have zero common kernel there. Dually, for every simple A_i over R require that the functionals μ∈P* for which ((1⊗μ) soc_(R,i)(R S) ⊗ Q)∩T=0 separate soc_(R,i)(R S). These conditions imply the same finite detection and bound. The two hypotheses using C,D above imply the individual conditions, since contraction sends simple submodules into the corresponding socle or to zero.

## A finite restriction or an incoming edge

By the [invariant pairing construction](2026-11-18-160555-invariant-row-and-column-spaces-give-exact-expansion-inequalities-on-both-diagonal-modules.md#passing-to-the-two-module-actions), an arbitrary witness supplies nonzero modules X,Y and an equivariant pairing b:Y×X→E. Its projected column map on X⊗P and projected row map on Y⊗Q are injective. Choose a finite R-submodule X'⊂X with simple top A_i. We may start with a simple submodule; thereafter we use quotients of the corresponding indecomposable projectives.

Let H be the image of Y in Hom_R(X',E) under the pairing. It is a finite L-module. Evaluation on H×X' has injective projected column map, since it recovers the original one on X' after precomposition by Y→H. If its projected row map is also injective, this is already the required finite witness. Otherwise its kernel contains a nonzero z∈H⊗Q with z(X')⊂T, viewing H⊗Q inside Hom_R(X',E⊗Q). The generated L-submodule Lz consists of maps taking values in L T. Take a simple submodule B_j⊂Lz. All its evaluations on X' land in C_j, since each evaluation is L-linear. The individual separation condition gives a contraction λ nonzero on some such evaluation and with ((1⊗λ)C_j⊗P)∩S=0. In the simpler hypothesis every contraction has this last property on C_j.

The contraction gives a nonzero L-map B_j→H, necessarily injective. Evaluating on its image gives a nonzero R-map from X' into Hom_L(B_j,E). Its image X'' consists of maps with values in (1⊗λ)C_j. Consequently the map X''⊗P→Hom_L(B_j,(E⊗P)/S) is injective: its unprojected version is the evident inclusion, and its possible values are disjoint from S. Every nonzero quotient of X' retains the simple top A_i, so X'' admits an epimorphism to A_i. This constructs an incoming edge j→i of the [finite sufficient graph](2026-11-18-160604-alternating-simple-factors-construct-finite-witnesses-for-split-bimodule-tests.md#upper-and-lower-graphs-without-joint-splitting).

Lift the projective cover of B_j along the surjection from the preimage of this B_j in Y. Its image Y' is a finite submodule of Y with simple top B_j and a surjection onto the chosen simple. This step does not require B_j itself to lift as a submodule.

## The outgoing edge and the return to a repeated simple class

Let K be the image of X in Hom_L(Y',E). Evaluation on K,Y' retains the injective projected row map from the original witness. If its projected column map is injective, the finite pair again gives a witness. Otherwise a nonzero tensor in K⊗P takes values on Y' in S. Take a simple R-submodule A_h of its R-span and contract by one of the separating μ. This embeds A_h into K. The resulting nonzero quotient Y'' of Y' is a submodule of Hom_R(A_h,E) with simple top B_j and injective map Y''⊗Q→Hom_R(A_h,(E⊗Q)/T), by the second separation condition. It gives the outgoing edge h→j. Lifting a projective cover back into X gives a new finite X' of simple top A_h. The same argument starts again.

There are only finitely many simple classes on the two sides. Thus either a finite restriction works, or these backwards edges give a directed cycle. Use a simple directed cycle and the [two evaluation pairings on its simple quotients](2026-11-18-160604-alternating-simple-factors-construct-finite-witnesses-for-split-bimodule-tests.md#turning-a-cycle-into-a-finite-witness). On finite direct sums of the constructed X'' and Y'', one equivariant pairing has injective projected columns and another has injective projected rows. The intersection of the two open conditions gives a common pairing over the algebraic closure. For joint S,T and P=Q=k the incoming edges take values in T and the outgoing edges in S, so adding the two maps gives a common pairing over k itself.

## Size and field bounds

At either restriction step the module of simple top is a quotient of its indecomposable projective cover, and has dimension at most dim R or dim L. Its partner is a submodule of its vector-space Hom to E. Hence each side has dimension at most b=dim E max(dim L,dim R). On a simple cycle the sum of all X'' dimensions is at most dim E times the sum of the dimensions of its distinct B_j, hence at most dim E dim L. Indeed the semisimple regular quotient of L contains every simple with positive multiplicity. The bound on the sum of all Y'' dimensions is dim E dim R.

For a cycle over a finite field, take the first pairing plus t times the second. A projected-column maximal minor has nonzero constant term and a projected-row maximal minor has nonzero leading term. Their product has degree at most b(dim P+dim Q). Any extension with more than this many elements supplies a good t. Thus a degree at most max(1,⌈log₂(1+b(dim P+dim Q))⌉) suffices before finite restriction, which multiplies the multiplicities by that degree. The joint-line case and the terminating restrictions need no such extension.

## Canonical implications

Every disjoint pair of jointly invariant multiplicity-one subspaces satisfies finite detection even in wild type and over nonsplit fields. The argument tests a bounded simple-top restriction or passes to a finite graph edge. For arbitrary test multiplicities its failure requires a simple isotype whose allowable coefficient contractions do not jointly separate the corresponding socle.
