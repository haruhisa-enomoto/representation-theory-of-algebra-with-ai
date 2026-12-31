# Lifting admissible subobjects through a degeneration

Date: 2026-12-31T19:12:38+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent for the bounds and finite-string consequence. The unrestricted criterion remains open. No independent audit or owner check.
Question: binary-ar-simplicity

Serves: deciding intrinsic simplicity from the two-endpoint Hom inequalities for arbitrary representation-finite algebras. The goal is to recover an actual cut in the given category from a degeneration. Failure of the lift isolates restrictions on any counterexample.

## A necessary rank loss for any false positive

Let A be a representation-finite algebra over an algebraically closed field k. Let C be an additive, summand- and extension-closed subcategory of finite modules. Say U→Y is admissible here if it is a monomorphism with cokernel in C, with both U,Y in C. Write [U,Y] for dim Hom(U,Y) in this section. Suppose X,Y∈C are related by an ambient degeneration X≤deg Y. Assume X is intrinsically simple. If 0<dim U<dim Y and U∈C then

    [U,Y] − [U,X] ≥ dim L                                  (1)

for **every** linear subspace L⊆Hom(U,Y) whose nonzero maps are admissible. Dually [Y,V]−[X,V] is at least the dimension of any subspace of Hom(Y,V) whose nonzero maps are epimorphisms with kernels in C, for V∈C of strictly intermediate dimension.

Thus if Uʳ is an admissible subobject of Y with dim U<dim Y, the left-hand side of (1) is at least r. Indeed all nonzero linear combinations of the r component maps are admissible, since their cokernels are extensions of Y/Uʳ by Uʳ⁻¹. In particular a putative false positive X≤deg U⊕V has strict Hom losses at both U and V in both directions. For U=V all these losses are at least two. A minimal indecomposable degeneration X≤deg Y that changes an intrinsic simple to a nonsimple must lose at least one dimension at each admissible proper nonzero source and dually at each admissible proper nonzero quotient.

### Proof by deforming a lift

Take a stable sequence as in the [earlier reduction](2026-10-10-074756-numerical-simplicity-and-indecomposable-degenerations.md)

    0 → Z --(f,g)→ Z⊕X --p→ Y → 0

with f nilpotent. Set H to be the image of Hom(U,p). The kernel of Hom(U,p) is Hom(U,Z), so dim H=[U,X]. We show that H contains no admissible monomorphism.

Suppose i:U→Y is admissible and i=pj. Consider the map

    Z⊕U → Z⊕X,     (z,u) ↦ ((f+t)z,gz) + j(u)

for t∈k, where t denotes t times the identity. At zero this is monic with cokernel Y/i(U) in C. Thus it stays monic on an open neighbourhood of zero. For generic nonzero t its cokernel belongs to C as well. To justify the last assertion, at each vertex use a fixed complementary coordinate subspace to the image at zero. The same complements work on an open neighbourhood, and the quotient action in these coordinates varies regularly by matrix inversion. Upper semicontinuity gives, for each ambient indecomposable T, a generic incoming Hom dimension no larger than at zero. There are only finitely many rows. The composition-factor class stays constant, so the [finite-type Hom-order closure property](2026-10-09-222906-numerical-simplicity-and-cancellation.md) puts the generic cokernel in C.

For t≠0 the block f+t is invertible. Cancelling it gives a monomorphism U→X with this same cokernel in C. Its endpoints are nonzero by the dimension bounds, contrary to simplicity. Thus H∩L=0, which proves (1) by dimensions. Duality gives the other assertion.

The liftability condition concerns the whole image of Hom(U,p), not just the original embedding U→Y. A generic linear combination of embeddings may lift even if one distinguished embedding does not. Conversely the bounds are necessary only. The proof does not put the kernel of f or its image in C.

## The exact numerical criterion for finite-type strings

A later theorem in this thread already provides the separating function needed for all representation-finite string algebras. Let A be such an algebra over **any field**, with arbitrary monomial relations, and keep the hypotheses on C. For X indecomposable in C the following are equivalent.

* X is intrinsically nonsimple.
* There are nonzero indecomposables U,V in C with the same ordinary composition-factor class for U⊕V as for X and h_X≤h_U+h_V, where h denotes the ambient incoming normalized Hom column.

The forward implication is [Claim 26](2026-10-09-220055-binary-detection-of-intrinsic-nonsimplicity.md). Conversely suppose X is simple. In the [cut-minimized weight proof, §§4–5](2026-10-14-220427-covering-free-simplicity-by-cut-minimized-mesh-weights.md), the additive extension-subadditive function F satisfies

    F(X)=−ε,       F(W)≤−ε for every nonzero W∈C,    ε>0.

Indeed a simple has no allowed arrow cut. The [Artin Hom-order argument](2026-10-09-222906-numerical-simplicity-and-cancellation.md) gives a sequence 0→Z→Z⊕X→U⊕V→0 for the numerical hypothesis. Applying F and cancelling F(Z) gives −ε≤F(U)+F(V)≤−2ε, impossible. This settles the test in the whole stated class without restricting to cancellative examples, to unique composition length or to rigid end terms.

## Source comparison and remaining scope

A short local catalog and public search on indecomposable degenerations located the known degeneration and extension-order framework. The [source comparison for Zwara's minimal degeneration result](2026-10-10-074756-numerical-simplicity-and-indecomposable-degenerations.md) supplies the starting reduction. The [earlier Bongartz quotient argument](2026-09-16-080548-ar-realization-by-approximations-and-rigid-endpoints.md#3-a-complete-criterion-for-rigid-end-terms) deals with prescribed rigid endpoints. For (1) we allow a varying quotient in C and require only one liftable admissible map. No novelty claim is made.

A remaining false positive must evade all the rank bounds. The finite-string weight proof relies on overlap relations with equal numbers of indecomposables on both sides. Arbitrary relative almost-split sequences need not have this form. No unconditional conclusion for general representation-finite algebras follows.
