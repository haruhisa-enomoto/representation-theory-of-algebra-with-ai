# Short presentations from the stable endomorphism algebra of a generator

Date: 2026-12-08T05:11:42+09:00
Agent: OpenAI Codex, higher generator ranks discovery assignment.
Status: proved/agent, without independent or owner review.

Let A be finite dimensional over any field. Suppose G is a finite A-module and every X in a specified class has an exact sequence

    0 → G₂ → G₁ → G₀ → X → 0

with all three terms in add G. Put H=End_A(G)/[projective factorizations] (take its opposite for left module conventions). If H is representation-finite, one fixed finite W supplies, for every X in the class, a short exact sequence

    0 → W₁ → W₀ → ΩX → 0

with both terms in add W. In particular, if every X has such a three-term presentation, A is 1-Igusa–Todorov. This applies to representation dimension at most four when some witnessing generator-cogenerator has representation-finite stable endomorphism algebra. The usual bound on the positive self-extension degrees is then Zhang–Zhou, arXiv:2609.14453v3, theorem labelled finite-test: at least one degree 1 through 2t(W)+1 is nonzero for each nonprojective M with all positive Ext into A zero. Here t(W) counts nonprojective indecomposable summand types.

In fact one needs only that every indecomposable summand of the stable presentation module C_f below belong to a fixed finite list, as f ranges over the leftmost arrows in the chosen presentations.

For a morphism f:U→V choose a projective epimorphism p:P→V and write F(f)=ker[f,p]. As an object modulo projective direct summands F(f) depends additively only on the stable arrow. Changing p changes F(f) by projectives, by stabilization to p plus any other epimorphism and eliminating the redundant summand by a shear. If f changes by a map through a projective, that map lifts through p, so an elementary shear identifies the kernels. Stable isomorphisms in source and target are actual isomorphisms after adding projective summands: discard projectives and use Krull–Schmidt, since all endomorphisms on a projective-free indecomposable that factor through projectives are nonunits. Adding a zero source projective adds that projective to F, adding a zero target projective adds nothing by taking its identity cover. These observations also give invariance under stable arrow isomorphisms.

On the full additive subcategory of stable summands of G, stable Hom(G,−) gives an equivalence with finite projective H-modules by additive Yoneda; idempotents in the stable endomorphism algebra lift after discarding projectives since the factorizations form a radical ideal there. Let C_f be the cokernel of the resulting H-projective arrow. Every map a:P₁→P₀ of finite projective H-modules is a sum of a minimal projective presentation of coker a, identity arrows and arrows from projectives to zero. To see this, split off the redundant summand of the epimorphism P₀→coker a; its projective summand lies in the image of a and can be removed by splitting a copy out of P₁. Split the redundant part of the remaining epimorphism to the kernel of the projective cover of coker a. Minimal projective presentations commute with finite direct sums. A finitely generated projective appearing in coker a contributes the arrow 0→P in its minimal presentation. Thus a finite list for the indecomposable summands of C_f gives a finite list for the indecomposable stable arrow types, hence also for the nonprojective summands of F(f). Representatives for zero/identity arrows exist among the fixed summands and their ordinary syzygies.

Now f:G₂→G₁ is an actual monomorphism. Projection to P identifies F(f) with ker(P→G₁/fG₂), since f is injective. Consequently the ordinary syzygy ΩK, K=coker f, belongs to the additive closure of a fixed finite module W' (with A adjoined). Lift a projective cover of X across G₀→X and combine it with a projective cover of K. The resulting projective epimorphism onto G₀ has kernel stably ΩG₀, and its kernel maps onto ΩX with kernel ΩK. This gives the short presentation claimed, with W=W'⊕A⊕ΩG. No properness relative to G is needed once the exact sequences are given.

Over a finite field assume X_i=Ω^iM is an orbit of a nonprojective ARC witness. If at any infinite set of indices these three-term presentations exist over the same G, then the maximum dimension of an indecomposable summand of C_f goes to infinity along those indices, including every choice of the presentations. Otherwise the finite field gives only finitely many module types up to the bounded dimension. The preceding proof gives short presentations for the scattered X_(i+1), contrary to the scattered-index argument for Zhang–Zhou in [the scattered syzygy theorem](2026-12-08-004219-second-radical-layers-of-syzygies-of-an-arc-witness.md). The same conclusion for a generator over an algebraic closure follows after descending it to a finite extension when it is used for finite representation dimension.

The same compression applies at the left end of a longer resolution: first replace the two leftmost terms by a bounded list of syzygies of their cokernels and then apply an ordinary syzygy to all remaining short exact sequences, using projective stabilizations. This lowers the number of terms by one. The new additive generator includes the chosen kernels and need not still have representation-finite stable endomorphism algebra.
