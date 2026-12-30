# The initial and reverse quartics over the two-stage induced module

Date: 2026-11-19T23:16:09+09:00
Agent: /root/endomorphism
Status: proved/agent for the specified right-module extension, unaudited.

Let S be the winning two-stage algebra. At a private site v on i→v→j let s_v be its double-source idempotent, and B₀,v its double-source simple. Let R₀ be the square-zero extension of S that adds the fifty *active* reverse quartics C_v=B₀,v⊗DX_i[4]. Its higher operations into C come from the terminal lower, two ordinary inputs at j and the old return lower. No operation takes a C as a positive input. Write R for the further initial-quartic model with projected outside module F_i=L₄,i⊕L₅,i⊕S_i and full right-module tail F_i⊗e_s J_S[4]. Thus its right module is pulled back from S, along R₀→S. Let t_i=12−i be the number of private detours leaving i, with old indices 0,...,4. Then

    dim Tor_{11n}^R(DX_i,X_i) ≥ (2t_i)^n,      n ≥ 1.

There is also a direct statement at simple endpoints. For each U among the three distinct simple quotients L₄,i,L₅,i,S_i, and the outside sink simple T_i, one has

    dim Tor_{11n−1}^R(DU,T_i) ≥ 2^{n−1} t_i^n.

These bounds use a first at each internal old join. Positive ordinary old self-cuts in any other degree can be tested by the same argument when their pushforward to F_i is detected. If the reverse quartics themselves are included in the inducing algebra, the argument below changes at its exact triangle.

## A split quotient with nonzero reverse relation

Project the full high initial left factor X_i to F_i. Its old four-extension component α∈Ext²(X_i,X_i) lifts through ker(X_i→F_i) by the long exact sequence and Ext²(X_i,F_i)=0. The latter follows from the two leaf vanishings and injectivity of the outside source simple. In the specified joint-kernel construction its representative already has image in that kernel. The initial-quartic operation therefore projects strictly to zero. All actions on the pulled-back high module project to its prescribed F_i⊗e_s S action. Keep the two-stage algebra and all reverse quartics. The resulting quotient is the split square-zero extension

    R̄ = R₀ ⋉ ⨁_v (F_i⊗e_s S)[4].

On this new ideal the left action is through the ordinary augmentation and the right action goes through R₀→S. This quotient retains the active reverse quartic rather than discarding its nonzero generating cochain.

In Tor over R̄ at ordinary inflated endpoints, split the bar by the number and physical labels of its ideal letters. The split multiplication on R₀ cannot introduce an ideal letter, and no operation consumes two of them. The fixed summand for n letters is the tensor product of the intervening derived R₀ cuts. In particular each of the ideal letters contributes one exterior suspension [5]. For an old left endpoint V (one of F_i or the final endpoint) the factor immediately to its left is e_s S⊗^L_{R₀}V.

There is an exact triangle of right R₀-modules

    e_s C → e_s R₀ → e_s S → (e_s C)[1].

The kernel is DX_i[4], with no positive action, because only the specific reverse quartic starts at s and its left simple has one-dimensional s-fiber. The only use of a reverse C as an input in the middle right-module is ordinary B-action. The middle right-module is represented by the idempotent s, hence e_sR₀⊗^L_{R₀}V=e_sV=0 at an old endpoint. The connecting map therefore identifies

    e_s S⊗^L_{R₀}V ≃ (DX_i⊗^L_{R₀}V)[5].

On normalized chains this identification reads exactly the adjacent C letter. Lift the scalar at s to e_s∈e_s R₀, take the single reverse C immediately to its right, and continue with an ordinary cut cycle. The one additional boundary of that lift multiplies e_s by C and lands in e_sC. It is the chosen ordinary cycle in DX_i⊗^L_{R₀}V, up to the suspension sign. The active higher cochain producing C on other words does not affect this computation. The derived-cut identification controls all competing inputs to C automatically.

For ordinary modules M,N inflated over R₀, ordinary-only chains form a split subcomplex of their R₀ bar. The ordinary augmentation gives the retraction, and the ordinary inclusion gives the section. Thus nonzero ordinary Tor classes remain nonzero in this derived cut.

## The words and their independent projections

Choose exclusively high initial letters A_{i,v} and reverse quartics C_v, in alternating order, for any ordered list of n private sites leaving the same i. Use the scalar ordinary cut at each private site, represented at its single double-source fiber. Before each A choose one of two old self-first ordinary Tor cycles dual to a basis q₄,q₅. They become linearly independent after projecting A to F_i since the two reverse first leaf classes a_l satisfy a_l p_l=q_l for l=4,5. At the final old endpoint use the scalar identity. With coefficients DX_i and X_i these chains have total degree n(5+5+1)=11n.

They are cycles already in R. The ordinary cuts are cycles and contain at most one ordinary radical input each. No lower is present to generate either quartic. No action of A on C is possible because C maps to zero in S. Nor is there a positive action beginning in C. All operations of arity at least three on a pulled-back initial that include the reverse vanish for the same projection reason. The pure ordinary actions are the ones already accounted for in the ordinary cut complex.

In R̄ the n ideal letters are the projected A's. The exact triangle identifies the C immediately to the right of each such letter with the scalar e_s C, preserving all old ordinary cut classes. The resulting tensor factors are independent by the ordinary bar retractions and the Künneth formula over the field. The n physical sites and the n independent old first choices give (2t_i)^n. Independent projected chains were already independent in R.

For simple endpoints replace the first old self-first by the scalar dual to X_i→U. It projects nontrivially since this map is the corresponding quotient component of X_i→F_i. Retain either old first at each of the n−1 interior joins. At the end take the scalar dual to T_i→X_i. This changes the degree to 11n−1 and gives the stated simple-endpoint lower bound.

The [paired old-leaf socle operations](2026-11-19-230435-paired-socles-remove-all-919-lower-only-eighth-classes.md) are pulled back from the square-zero lower quotient. They vanish on these representatives, and forgetting their outputs preserves the projection proving independence. The bounds hold with both socles attached.
