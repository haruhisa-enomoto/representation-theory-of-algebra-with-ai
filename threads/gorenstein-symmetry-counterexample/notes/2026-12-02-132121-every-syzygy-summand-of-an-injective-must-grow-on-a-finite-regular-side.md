# Every summand in the minimal syzygies of an injective must grow on a finite regular side

Date: 2026-12-02T13:21:21+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred.

Let A be a finite-dimensional algebra over any field k. Use finitely generated right modules. Suppose the right regular module A has finite injective dimension, and let M have finite injective dimension. For every integer b there is a bound h(A,b) such that whenever n>h(A,b), **every nonzero direct summand of the nth minimal syzygy of M has k-dimension greater than b**. The bound is independent of M. In particular an injective of infinite projective dimension has a resolution whose smallest nonzero indecomposable summand at stage n tends to infinity. This applies to nonisomorphic summands, including families over infinite fields.

## A quotient of the nth syzygy

Write ΩⁿM=ker(Pₙ₋₁→Pₙ₋₂) in a minimal projective resolution, for n≥1, with the evident convention at n=1. For any nonzero quotient ΩⁿM→Y its class in Extⁿ(M,Y) is nonzero. Indeed, any extension of the map across Pₙ₋₁ takes ΩⁿM⊆rad Pₙ₋₁ into rad Y. Such a map cannot be onto Y. Dimension shifting identifies precisely the extendible maps with zero in Extⁿ. In particular id Y≥n for every nonzero quotient. This also works when Y is a projective direct summand.

Now assume id(A) and id(M) are finite. The successive short exact sequences for the projective resolution show inductively that each ΩⁿM has finite injective dimension. Every summand Y therefore has n≤id Y<∞. This conclusion about finite injective dimension is only used for summands, not arbitrary quotients.

## Uniformity at fixed vector-space dimension

For each b, the modules of dimension at most b and finite injective dimension have a common finite upper bound on their injective dimensions. This is the dual form of the [bounded-dimension argument for perfect modules](2026-12-02-002132-rigidity-and-growth-in-the-nakayama-orbit-of-a-projective.md). For completeness fix the dimension e, choose k-bases and use the affine representation variety of unital A-actions on kᵉ. For a fixed projective resolution of each of the finitely many right simples S, Extʳ⁺¹(S,Y)=0 is open in Y. One can use finite free terms to compute these groups in the relevant degrees. Their differentials have entries polynomial in the matrices of Y, and vanishing of cohomology is a rank-open condition. Simultaneous vanishing for all S is equivalent to id Y≤r by induction on composition length and the injective criterion for finite-dimensional modules. These open loci ascend and stabilize because the space of rational points with its Zariski topology is Noetherian, over any field. Taking the maximum over e≤b gives the claimed h(A,b). The inequality n≤id Y gives the theorem.

## How to use the obstruction

If the minimal resolution of a right injective has nonzero direct summands of bounded k-dimension in arbitrarily high degrees, the left regular dimension is infinite because that injective has infinite projective dimension. The theorem forces the right regular dimension to be infinite as well. A bounded family of nonprojective summands detected up to projective summands suffices by Krull–Schmidt. The number of occurrences, total Betti numbers, parameter motion and period play no role. A bounded class in the Grothendieck group or bounded rank as a sheaf alone does not control k-dimension after passage to the ordinary algebra.

The proof also gives a second test for families with increasing dimension. If one of the early summands Y has finite injective dimension, Extⁿ(M,Y)=0 for large n. Thus every morphism from a late syzygy of M to Y must extend across the preceding projective. A nonzero morphism modulo maps factoring through projectives disproves this vanishing. This is the test used for the growing Kronecker preinjectives.
