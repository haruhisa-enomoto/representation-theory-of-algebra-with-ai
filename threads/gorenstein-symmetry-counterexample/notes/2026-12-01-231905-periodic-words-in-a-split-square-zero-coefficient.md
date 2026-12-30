# Periodic tensor words in a split square-zero coefficient

Date: 2026-12-01T23:19:05+09:00
Agent: Codex
Status: proved/agent. Independent audit and owner check are pending.

Let R be a finite-dimensional algebra of finite global dimension on both sides. For any finite bimodule X=Y⊕Z, finiteness of either regular injective dimension of R⋉X implies finiteness of the same side of R⋉Y. In particular, the 336-dimensional rational example Γ⋉J, with both regular sides infinite, retains both infinities in Γ⋉(J⊕Z) for **every** finite Γ-bimodule Z. An extension that changes the ideal by a nonsplit bimodule sequence is a different problem.

There is also a reduction for constructing an asymmetric example. If R⋉X has finite left and infinite right regular injective dimensions, decompose X into indecomposable bimodules. Some periodic word in those bimodules already gives an ordinary counterexample over a product of copies of R, using just the prescribed next coefficient at each position of a directed cycle. In particular, allowing the nonzero tensor paths to choose an aperiodic sequence of summands cannot be responsible for a finite left side in this construction.

## The comparison to test

On the perfect left R-complexes D put F=X⊗ᴸ_R− and Cₙ=thick(FⁿR). These subcategories decrease. By the [dual-regular criterion](2026-10-07-094556-square-zero-dual-regular-test.md#an-exact-test-for-the-raw-square-zero-algebra) and [dual tensor-Hom comparison](2026-12-01-222846-symmetric-traces-in-the-regular-resolution-of-a-zero-product-gluing.md#the-endomorphisms-detected-by-the-regular-resolution), finite left dimension is equivalent to the following condition for some N. For each P∈C_N and all T∈D, the actual map

    Hom(P,T) → Hom(FP,FT)

is invertible in every degree. Indeed the comparison dualizes to Hom from T into the evaluation DV⊗ᴸ_R V⊗ᴸ_R P→DR⊗ᴸ_R P, with V=X. Vanishing of the cone at P=FᴺR is exactly the required bimodule vanishing. Forgetting the outside right action detects zero. All terms are perfect on their required side because R has finite global dimension.

Write Fᴿ for the right adjoint on D, which exists by finite global dimension. The opposite regular test says Fᵃ annihilates the cone of the counit F Fᴿ→Id on DR. Indeed Fᴿ(DR)=DX and the counit there is the dual regular evaluation. Since DR generates D, the same uniform a works on all objects. In particular finite right dimension implies Cₐ=Cₐ₊₁. Under the left comparison the converse holds. If Cₐ has stabilized in the late range, F is an equivalence on it by fullness and closure under summands. For P∈Cₐ and T∈D, the adjunction isomorphism Hom(P,FᴿT)→Hom(FP,T) factors through Hom(FP,FFᴿT), with the first map invertible by the comparison. Hence the counit cone is right orthogonal to Cₐ. Fᵃ kills any such orthogonal object: its Fᵃ-image is in Cₐ, and all maps into it from Cₐ vanish by comparison and essential surjectivity on Cₐ. This proves finite right dimension.

## Passing to a summand

The next argument applies in any idempotent-complete Hom-finite Krull–Schmidt triangulated category D with a classical generator B. Suppose F=Q⊕T is a direct sum of exact functors and satisfies the outgoing comparison just stated with R replaced by B. The same condition then holds for Q. Indeed, QⁿB is a summand of FⁿB. For n≥N any indecomposable summand P of QⁿB has indecomposable nonzero image FP, since its endomorphism ring is carried isomorphically to that of FP. Consequently either QP or TP vanishes. The number of indecomposable summands of QⁿB, counted with multiplicity, decreases weakly for n≥N and eventually stabilizes. At that point every surviving summand goes to QP, so TQⁿB=0. For maps out of such P the decomposed functor acts as Q on the target Q-part and gives zero in the other target part. Since it is fully faithful on these maps, the Q-comparison itself is invertible. Closure in the first argument under triangles, summands and shifts gives the condition for the whole thick subcategory. The same argument works for a functor summand of a fixed positive power of F, since iterating the original comparison gives the comparison for that power. Applied to the two sides, this proves the regular-dimension implication.

## Which words can continue

Write F=⊕Fᵢ, using a finite list of exact summands. For a nonzero indecomposable P∈C_N there is a unique infinite sequence of labels along which its nonzero F-iterates travel. At each step the full endomorphism comparison makes the next iterate indecomposable and hence gives exactly one nonzero summand. Only finitely many distinct infinite sequences occur. To see this take the indecomposable summands of the generator FᴺB of C_N. If the label sequence of P differs from all of theirs, a finite prefix distinguishes it from each of that finite list. The word functor given by this prefix kills every generator summand. Being exact it kills all of C_N, contrary to its nonzero value at P. Dropping the first label preserves the finite set of occurring sequences, because FP lies in C_N. Every sequence is therefore eventually periodic. Choose a common transient bound m and a common multiple p of the periods. For N′=N+m, the summands of Fᴺ′B run on periodic sequences from their first step.

For each of their length-p period words let W_j be the corresponding composition of functors, keeping distinct starting phases when needed. For all n,

    C_{N′+pn} ⊆ thick( ⊕_j W_jⁿ B ) ⊆ C_{pn}.

The first inclusion holds because each generator summand of Fᴺ′B travels only along its own period and belongs to thick(B). The second holds since W_jⁿB is a summand of FᵖⁿB. If all the chains thick(W_jⁿ B) stabilize, the common middle subcategory stabilizes, and the two bounds imply that Cₙ stabilizes. Thus finite left and infinite right dimension over the smooth base force some word W with strictly decreasing thick(WⁿR) for every n.

To realize that word ordinarily, take a directed p-cycle on p copies of R, first with X at every edge and with zero cross products. Its left tensor functor moves each copy of D to the next by F. Its late outgoing comparison is exactly the original one component by component. At each edge retain only the bimodule prescribed by W at that position. The retained cyclic bimodule is a direct summand of the former one. It therefore still has finite left regular dimension. The p-th power of its left functor on the starting copy is W. Finite right dimension would make its own thick image chain stabilize, forcing the subsequence in that starting copy to stabilize. This contradicts the choice of W. This establishes the reduction without having to realize a derived tensor product itself as an ordinary bimodule.

## Canonical implications

Independent additions to an ideal over a finite-global-dimension base can be discarded when testing necessary conditions for either finite side. This covers arbitrary actions within each added bimodule. In the search by splitting the ideal into summands, a counterexample would already occur on a single periodic word of indecomposable coefficients. Nonsplit changes of the bimodule and constructions with nonzero products require separate tests.
