# Removing a socle direction of arbitrary rank by a Kronecker source

Date: 2026-11-18T15:46:41+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let R⊆End_k(E) be a finite coefficient action. Suppose 0≠p∈R has p²=0 and kp is a two-sided ideal. Set r=rank(p:E→E). Every scalar test on E with finite cross-orthogonal incoming and outgoing objects gives a finite cross-orthogonal ordinary pair on a triangular algebra. Its upstream block is the path algebra of the r-arrow Kronecker quiver and its downstream block is R'=R/kp. Existence of a nonzero common orthogonal is equivalent on these two tests in finite dimension, and separately in arbitrary dimension. In particular every geometric nonsemisimple basic coefficient action admits this reduction. One can choose any eligible p, including one of minimum rank.

Consequently finite detection holds over every field if the geometric downstream quotient is representation-finite and r≤2, or if r=1 and the downstream quotient is geometrically string or Dynkin or Euclidean hereditary. The positive cases have no restriction on the number or multiplicities of the original tests. The full conjecture still requires handling unbounded r and unrestricted downstream quotients.

## The module on the Kronecker quiver

Write H=im p and L=ker p. Identify E/L with H using p and choose vector-space splittings E=H⊕C⊕H in top-to-bottom order, with C representing L/H. Write π:E→H for the top quotient and ι:H→E for the bottom inclusion, so p=ιπ. Since kp is a two-sided ideal, for x∈R there are characters τ,σ with px=τ(x)p and xp=σ(x)p. The matrices of x and p are consequently

        τ(x)1     0      0               0   0   0
          a_x    d_x     0               0   0   0
          b_x    e_x   σ(x)1             1   0   0 .

An upstream module is S=(U,V,u:U→H⊗V), after choosing a basis of H. Define a downstream module G(S) on the space U ⊕ (C⊗V) ⊕ ((H⊗V)/im u). An element x∈R acts by

    (s,m,[z]) ↦ (τ(x)s, (a_x⊗1)u(s)+(d_x⊗1)m,
                    [(b_x⊗1)u(s)+(e_x⊗1)m+σ(x)z]).

The scalar action on the last coordinate makes this independent of the representative z. Block multiplication of the matrices of x gives the action law. In particular the top-to-bottom block of a product xy is b_x τ(y)+e_x a_y+σ(x)b_y. The element p acts by u(s) modulo im u and hence by zero. Thus the action is through R'.

A map of Kronecker modules induces the indicated maps on U,V and the cokernel of u, and commutes with this action. The additive functor G is right exact and commutes with arbitrary sums. Indeed its three underlying vector-space functors are a vertex space, a tensor multiple of the other vertex space, and the cokernel of the natural joint arrow. All preserve cokernels. Thus G is tensor with a finite bimodule over the upstream algebra and R'. Take its value on the upstream regular module with the right action induced by regular endomorphisms and use free presentations. This works also for infinite presentations. Form the finite triangular algebra whose modules are triples (S,Z,m:G(S)→Z), with Z a left R'-module.

## Recovering the original configurations

For an R-invariant K⊆E⊗V put

    U_min(K)=(π⊗1)K,            U_max(K)=(ι⊗1)⁻¹K    in H⊗V.

The stability under p says precisely U_min⊆U_max for this one operator. Both subspaces are functorial in the scalar maps. Choose U between them and take u to be its inclusion in H⊗V. The module G(S) then identifies with (π⊗1)⁻¹U / (ι⊗1)U by the chosen splitting of E. Under this identification R acts by the displayed formula. Arbitrary R'-submodules of G(S) lift to invariant K with U_min(K)⊆U⊆U_max(K), and conversely K gives such a submodule. The map on G(S) induced by an upstream morphism is the one induced by the scalar map on E⊗V. Since u' is injective, that scalar map determines the entire upstream morphism.

Use U_min on the incoming scalar test and U_max on the outgoing one, with the quotient attachment on both. Every scalar map from the first test to a configuration preserves these upstream spaces for *any* intermediate U chosen on that configuration, and the same holds for every scalar map from it to the outgoing test. For example its joint action 1_H⊗f sends U_min of the incoming test into U_min of the configuration. This proves equality of the two Hom spaces on these triples, and also cross-orthogonality. To admit all ordinary modules as candidates, append (S₁,G(S₁),id) to the incoming test, where S₁=(k→0) is the upstream source simple. Append the old injective cogenerator to the outgoing test. The former tests ker u by upstream adjunction. The latter tests the cokernel of the downstream attachment. All new cross Hom spaces vanish because the outgoing u is injective and the incoming attachments are surjective. An ordinary common orthogonal now has u injective and attachment surjective. It is nonzero precisely when V≠0. Lifting its attachment kernel recovers a scalar witness. The constructions preserve finiteness and allow arbitrary spaces. [The two-vertex version for a full space of rectangular operators](2026-11-18-154542-removing-a-rectangular-coefficient-ideal-with-a-two-vertex-source.md)

## Field scope and small ranks

In a geometric split basic nonsemisimple action algebra take the last nonzero radical power Jᵐ. For vertex idempotents e_i,e_j choose any nonzero p∈e_iJᵐe_j. Its span is stable on both sides, since the radical kills it on both sides and the vertex idempotents act by scalars. Also p²=0 and faithful action gives r>0. One can choose p to be a nonzero product of m radical elements between successive vertex idempotents. Its action then factors through each successive quotient JˢE/Jˢ⁺¹E: the remaining m−s factors kill Jˢ⁺¹E. In basic coordinates its rank is at most the smallest composition length of the radical layers of E. In particular length at most five and nonzero second radical allow a rank-one choice. A semisimple coefficient action already has finite detection. The [scalar criterion over each fixed field](2026-11-18-122746-two-orthogonal-submodules-of-tensor-powers-test-full-asai.md) and geometric Morita reduction therefore permit the socle construction on every failing test. Any geometric finite witness descends to a finite extension and restricts to a finite witness over the given field.

When r≤2 the upstream algebra is hereditary of Dynkin or Euclidean type. With representation-finite downstream algebra every torsion-free restriction there has finite representation type. The dual finite-half triangular theorem gives Asai for the whole triangular algebra. For r=1 the upstream algebra is representation-finite, so its torsion restriction always has finite type and a string or finite or tame hereditary downstream algebra suffices. Combining these ordinary results with the equivalence proves the positive cases. [The triangular finite-half criteria](../CLAIMS.md#47-representation-dimension-at-most-three-and-two-representation-finite-quotients-imply-asai) and [the hereditary cuts and their dual](2026-11-18-115549-euclidean-cuts-and-wild-regular-coefficients.md#a-triangular-algebra-with-one-tame-hereditary-block)

## Canonical implications

Every nonsemisimple geometric basic action in the unrestricted scalar test can lose one socle dimension with exact preservation of the two witness questions. The cost is a Kronecker upstream block whose number of arrows is the rank of the chosen operator on the coefficient.
