# Endomorphisms of F with identity action on projective classes

Date: 2026-12-29T20:10:12+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Use the minimum model B⊂F of 2026-12-12-213539 over algebraically closed k, with genuine stages and the two signs at the cut. As usual the labels are the relative simples. In this note modules are finite unless otherwise stated, and D denotes vector-space duality.

**Theorem.** Every unital k-algebra endomorphism φ:F→F inducing the identity on K₀(proj F) is an automorphism. In fact

    φ(S(U))=S(U)

for the largest stage of every sufficiently long label U of either sign. On each such U twisting by φ on B gives an isomorphic module. Every endomorphism with finite-order action on K₀ is likewise an automorphism.

The key point is preservation and reflection of both signs on all modules of one fixed stage containing φ(B). This step works even without the condition on K₀.

## Both signs for any φ

Take a fixed genuine stage A⊂F containing φ(B). Write R(Y) for a left A-module restricted along φ on B. The hypothesis in the present section is only that φ is a unital k-algebra endomorphism.

Then
```
    Y∈t_A   iff   R(Y)∈t,        Y∈f_A   iff   R(Y)∈f.
```
This applies also to objects with any later action.

To see the t assertion in the forward direction take the B–A bimodule J={}_φ A with left action via φ on B. We have

    F⊗_B J⊗_A F ≅ {}_φ F

by the epimorphism B→F, since the left action on the right-hand F extends to an F-action via φ. Thus there is no nonzero B–A bimodule map J→F⊗ₖF with the outer actions. Indeed such a map would induce a nonzero F-bimodule map out of {}_φ F to F⊗ₖF. Since Fᵉ is simple, taking a finite sum and composing with right multiplications in Fᵉ gives a surjection onto Fᵉ. This is impossible by finite generation on the right.

In particular there are no maps J→N⊗ₖD P for N a negative B-label, P a positive A-label, since these factors embed into F on their respective sides. Equivalently Hom_B(R(P),N)=0 for all such pairs, by adjunction. Testing all negative labels gives R(P)∈t. Then R(t_A)⊂t by the ordinary label filtrations. Applying the argument to the opposite map gives R(f_A)⊂f. Exactness and faithfulness now give both reverse implications, by taking the cut sequence in A-mod. This also proves that the torsion radical commutes with the restriction.

For any stage C, and any genuine stage A containing φ(B), it follows that

    A + A φ(C) A                                                   (1)

is a genuine stage. To prove it, take a finite stage L containing both. The displayed sum is initially an A-subbimodule of L. Its quotient by A is generated as an A-bimodule by a φ(B)-bimodule image of C/B. Thus every left A-map to a member of f_A is zero, since restriction on the right and composition C/B→L/A would give left φ(B)-maps from a torsion module into the torsion-free class. More explicitly, for a given A-map and each fixed a∈A, precompose by c↦φ(c)a+A. This kills all generators. Hence the left condition holds. The other condition follows in the opposite algebra. The stage criterion of 2026-12-12-213539 now proves the assertion, including closure under multiplication.

## Fixing the labels

Assume from now on the identity action on K₀(proj F). For every idempotent e of B, φ(e)F and eF have the same right projective class. The left projective hypothesis gives this also on the right by duality on projectives. By the projective lattice isomorphism from A to F, for Y an A-module we have

    dim φ(e)Y=dim eY

by tensoring right projectives with Y. Thus R(Y) has the original B-composition class of Y.

Every sufficiently long B-label U admits A. Its B-restriction belongs to 𝒦, the testing class of the oriented equal-class property. Thus R(U)≅U over B. For positive U there is a nonzero map R(U)→U since R(U) belongs to t⊆𝒦, and it is epic by the positive label test. For negative U use a nonzero map U→R(U), automatically monic. Equal ordinary dimensions give the claimed isomorphism.

## The largest stage

Let U be any sufficiently long negative label, so A⊆C=S(U), and R(U)≅U. In particular R(U) admits C, by transport along this isomorphism. Choose a negative label Y admitting a stage containing A, C and φ(C), long enough to contain U by a B-monomorphism i:U→Y. The map i is A-linear by the target sign and therefore

    R(i):R(U)→R(Y)

is B-linear too. Now R(Y) has a C-action via φ|_C and lies in f. The transported action on R(U) and this action make R(i) C-linear, again by the target sign. Thus i(U) is stable under φ(C) in Y. It is stable under A as well. Hence U admits the genuine stage (1). By maximality this forces φ(C)⊆C. As F is simple, φ is injective, so φ(C)=C.

The positive argument uses a long positive Y surjecting onto U and preservation of its kernel, applying the source sign twice. Equivalently dualize the preceding argument. The largest stages at the sufficiently long labels exhaust F by 2026-12-15-235429. Thus φ is onto. If a power of φ induces the identity on K₀, apply the result to that power.

This result does not assume every endomorphism has finite order on K₀, nor that any of these automorphisms is inner.

## Finite-order criterion on the entire lattice

In fact for any unital endomorphism φ:F→F, the following are equivalent.

1. φ is an automorphism.
2. Its action on K₀(proj F) has finite order.
3. It fixes some nonzero strict separator for (t,f), viewed as a real projective class.

To see 1 implies 2, let ψ=φ^{-1}. Choose A with φ(B),ψ(B)⊂A and a stage L containing A and φ(A). If Y is any negative L-label, Y^φ has an A-action via φ|A and belongs to f by the first part. Every proper f-quotient of it is automatically A-linear. Applying ψ on B to this quotient gives a proper f-quotient of Y, hence is zero. Thus Y^φ is a negative label. The same argument with torsion submodules proves the positive-label assertion. All sufficiently long labels admit L, so twisting sends the finite set of labels of each sufficiently large fixed dimension to itself. This set is finite since every label in the tail lies in 𝒦, and two such labels of the same sign and class are isomorphic by the oriented Hom test. The map is injective. Indeed a B-isomorphism between two twists of the same sign is automatically A-linear for the transported actions, and applying ψ gives the original isomorphism. The composition vectors of every tail span the whole lattice by the signed filtration argument of 2026-12-12-213539. A common finite power thus fixes a spanning set, since twisting acts by the transpose of the projective map in dual coordinates. This proves 2.

For any endomorphism the action on weights preserves the cone of strict separators. Indeed such a separator evaluates with the required signs after twisting on all long labels. This suffices on the entire torsion pair. Each signed shorter label vector, using a minus sign on negative labels, is a sum with positive coefficients of signed vectors in that tail. To obtain the sum, embed a fixed short negative into a long negative and filter the torsion quotient by positives, or project a long positive onto a short positive and filter the kernel by negatives. Eliminate remaining short vectors by induction on their strictly decreasing absolute weights, with only finitely many possible at bounded length. Thus 2 implies 3 by averaging the orbit.

Suppose φ fixes a strict separator θ. Choose A containing φ(B). Among negative labels of size at most d choose those minimizing p=−θ. The minima tend to zero and their dimensions tend to infinity by 2026-12-12-213539 applied with this separator. Thus for d large the list is finite, nonempty, and every member U admits A. Its twist R(U) lies in f, has the same size and same p. It must be a negative label, since a filtration of length greater than one would give smaller p. Hence twisting acts on this finite list. Choose a cycle, and let C be the largest stage admitting the whole cycle. Such a maximum exists since it contains A, every stage in question lies in S(U) for any one member, and the admitting stages are closed under sums.

For each U in the cycle, U and R(U) both admit C. Apply the embedding argument of the preceding section. Each U admits A+Aφ(C)A. Hence φ(C)⊆C, with equality as before. The same holds for every sufficiently large d and a cycle chosen there. These common largest stages are cofinal, since the dimensions of all labels in the lists tend to infinity. Thus φ is surjective.

This also proves that every K₀-trivial automorphism preserves S(U) for every A-label U if A is sufficiently late and contains φ(B). In the first implication the use of K₀ need not assume any finiteness of the automorphism group.
