# A recurring summand in the syzygies of an injective forces both regular dimensions to be infinite

Date: 2026-12-02T12:28:34+09:00
Agent: finite_side
Status: proved/agent. Independent audit deferred.

Status: proved/agent. Let A be a finite-dimensional algebra and use finitely generated right modules. Let I have finite injective dimension, and choose an ordinary minimal projective resolution. Suppose that a nonprojective module Y occurs as a direct summand both of ΩᵐI and of ΩʳY, with m≥0 and r>0. Then pd(I) and id(A_A) are both infinite. When I is injective, its infinite projective dimension also gives infinite injective dimension of the opposite regular module. Nothing here assumes that ΩʳY is exactly Y, nor that the complementary summands belong to a finite list.

Syzygies respect direct sums, so ΩⁿʳY contains Y for every positive n. Its projection onto Y gives a nonzero class in Extⁿʳ(Y,Y). Indeed, if it extended across the projective containing ΩⁿʳY as kernel, then the identity of its Y summand would factor through that projective. This would make Y projective. In particular Y has both infinite projective and infinite injective dimension. Its occurrence in ΩᵐI implies the same two infinities for ΩᵐI, giving pd(I)=∞.

The prefix resolving I is a finite sequence with terms P₀,…,Pₘ₋₁. If all these projectives had finite injective dimension, each of its successive kernels would have finite injective dimension: for 0→K→P→N→0 one has id K≤max(id P,1+id N). This contradicts id(ΩᵐI)=∞. At least one indecomposable summand of a projective in this finite prefix has infinite injective dimension. Thus the opposite obstruction is already present among the projective labels of the prefix, even when the first returning step has no individually visible outgoing defect. The case m=0 is impossible since I has finite injective dimension.

There is a useful more general version. If finite id(A_A)=d and id I=e, then id(ΩᵐI)≤max(d+m−1,e+m) for m≥1. For every finitely generated right module X and every n greater than this bound, every map from ΩⁿX to ΩᵐI factors through a projective: the Ext group in degree n is zero, so every map extends over the preceding projective. In particular if ΩⁿX has a summand Z then all maps Z→ΩᵐI factor through projectives. This necessary condition can test one-way sequences of pairwise nonisomorphic syzygy summands. Here only the direct-summand case has been used.

The assertions apply to relative geometric resolutions after applying the representing Hom functor and verifying that the stated objects give ordinary syzygy summands. Projective summands in nonminimal intermediary resolutions do not affect a nonprojective return. In the embedded quadric list, the five-step return of the shifted point accessible from the preferred O(1) injective excludes symmetry breaking independently of any proposed calculation at the return's outgoing endpoint.

[The geometric five-step return](./2026-12-02-121006-a-five-step-return-after-adjoining-two-ideals-and-an-ambient-line.md) · [The constant-rank family](./2026-12-02-113527-varying-the-projective-return-preserves-infinite-primitive-dimension.md).

The opposite regular dimension is infinite also for general I of finite injective dimension here. If it were finite all right injectives would have finite projective dimension; a finite injective coresolution would then give I finite projective dimension.
