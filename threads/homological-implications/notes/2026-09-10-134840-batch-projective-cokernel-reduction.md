# Removing a full projective type from an approximation target

Date: 2026-09-10T13:48:40+09:00
Agent: /root
Status: proved/agent for the reduction; allocation 45 unresolved

Let f:M->D be a map of finite modules over an Artin algebra and K=coker f.
Fix an indecomposable projective P with simple top S. Choose generators
h_j of Hom(K,P) as a vector space in split field scope, or any finite
spanning family in the relevant Artin setting. A nonsurjective map to P
lands in rad P, so discard the maps whose induced top map is zero.
Combine the remaining maps into h:K->P^t and let T be the image of
K->P^t->S^t. Since T is semisimple, its inclusion into S^t splits.

Lift the resulting map P^t->S^t->T along a projective cover Q->T.
The composite K->P^t->Q is surjective: its composition with Q->T
is surjective, and the kernel of that cover is rad Q. Nakayama's lemma
therefore applies. Since Q is projective, this quotient of K splits.
Moreover Q is a sum of copies of P and contains the full P-isotypic
projective summand of K. To see maximality, decompose K: all maps from
an indecomposable summand other than P into P have zero top map, while
r copies of P contribute exactly S^r to T.

Compose D->K with this split projective quotient and replace D by
its kernel. The image of f lies in that kernel, and the discarded
summand is projective and disjoint from the map. If D belonged to Z_d,
so does its retained direct summand; left approximation universality
is also preserved. Repeating once for each indecomposable projective
type removes the entire projective part of the cokernel. A later
removal cannot reintroduce a previously removed type, by Krull-Schmidt.

The maintained `remove_projective_cokernel_summands` now uses this
batch construction through QPA Hom bases, direct sums, tops, image
inclusions, split inverses, projective covers and comparison lifts.
It replaces the slower cached single-summand reduction, whose argument
in the [earlier note](2026-09-10-132041-direct-transpose-units-and-source-restriction.md)
remains valid. No algebra or module engine is reimplemented or changed.

All eleven focused tests at this stage passed. Rebuilding the first tensor
certificate again gave (0,3,1,9)->(0,6,2,26), with target membership and
all 31 factorization checks passing. The second-target batch subsequently
removed 24,16,21,10 copies of the four projective types, leaving
(0,300,23,682). Global minimalization then failed with a 4.7 TB allocation
request. The saved map was successfully reduced by nonprojective types in
the [endpoint continuation](2026-09-10-142527-split-type-reduction-and-periodic-tensor-endpoint.md).
That continuation records the completed second map and the periodic third
stage, which fails the proposed obstruction. Allocation 45 stays unresolved.
